import unittest
from decimal import Decimal

from campaign import Archive, CaseTools
from campaign.comparisons import analyze
from campaign.constraints import verify
from campaign.metrics import aggregate, projection, ratio
from campaign.temporal import snapshot, visible, current_limits

DAY = "2026-04-02"
LATER = "2026-04-03"
EARLY = "2026-04-01"
REQUEST = dict(case_id="example", objective="cost_per_outcome", success_event="paid",
               secondary_metric="audit", secondary_operator="<=", secondary_limit_pct="10",
               budget_usd="10.10", question="")


def outcome(n, day=DAY, desc=None):
    return dict(report_id=str(n)+day, count=n, event="paid", stage="outcome",
                reported_on=day, measurement_definition=desc)


def review(n, d, days=7, day=DAY):
    return dict(report_id=str(n)+day, numerator=n, denominator=d, window_days=days,
                metric="audit", reported_on=day)


def part(i="a", spend=10, q=5, n=1, d=10, desc=None, days=7):
    delivery = dict(delivery_id=i, spend_usd=spend, impressions=50, clicks=3,
                    interactions=None, video_starts=None)
    return dict(delivery=delivery, limit=None, terms=("4.50", "0.25"),
                outcome=snapshot([outcome(q, desc=desc)], DAY, event="paid"),
                review=snapshot([review(n, d, days)], DAY, metric="audit"))


class Resolution(unittest.TestCase):
    def test_future(self):
        self.assertFalse(visible(dict(delivery_date=LATER), DAY))
        self.assertFalse(visible(dict(reported_on=LATER), DAY))
        self.assertFalse(visible(dict(effective_on=LATER, reported_on=EARLY), DAY))
        rows = [dict(scope_id="s", ad_id="a", effective_on=e, reported_on=r)
                for e, r in [(DAY, DAY), (EARLY, EARLY), (LATER, DAY), (DAY, LATER)]]
        self.assertEqual(current_limits(rows, DAY), rows[:1])

    def test_authority(self):
        rows = [outcome(3, EARLY, "Signed review"), outcome(8, DAY, "Operational dashboard"),
                outcome(20, LATER, "Signed review")]
        self.assertEqual(snapshot(rows, DAY, event="paid")["row"]["count"], 3)
        self.assertEqual(snapshot(rows[1:], DAY, event="paid")["status"], "unavailable")

    def test_replacement(self):
        r = outcome(4)
        rows = [outcome(6, EARLY), r, r, outcome(88, LATER)]
        self.assertEqual(snapshot(rows, DAY, event="paid")["row"]["count"], 4)
        self.assertEqual(snapshot(rows + [outcome(9)], DAY, event="paid")["status"], "unavailable")
        self.assertEqual(snapshot(rows, DAY, event="wrong")["status"], "unavailable")

    def test_pending_replaces_settled(self):
        for rows, field in [([outcome(4, EARLY), outcome(None)], dict(event="paid")),
                            ([review(0, 15, day=EARLY), review(None, 15)], dict(metric="audit"))]:
            rows[-1]["settles_on"] = LATER
            self.assertEqual(snapshot(rows, DAY, **field)["status"], "pending")

    def test_engagement_periods(self):
        from campaign.temporal import funnel
        r = dict(outcome(5), stage="funnel", measurement_definition=
                 "Reporting window 2026-03-25 through 2026-03-31.")
        self.assertEqual(funnel([r], DAY)[0]["window_days"], 7)
        r["measurement_definition"] = "The first six hours only"
        self.assertEqual(funnel([r], DAY)[0]["status"], "partial_window")

    def test_window(self):
        rows = [review(1, 5), review(0, 5, 3, EARLY)]
        self.assertEqual(snapshot(rows, DAY, metric="audit")["status"], "unavailable")
        self.assertEqual(snapshot(rows, DAY, metric="audit", days=3)["row"]["numerator"], 0)
        self.assertEqual(snapshot([outcome(7, desc="Partial window")], DAY,
                                  event="paid")["status"], "partial_window")


class Arithmetic(unittest.TestCase):
    def test_zero(self):
        m = aggregate(REQUEST, [part(q=0, n=0)])
        self.assertEqual(m["primary"]["qualifying_outcomes"], 0)
        self.assertIsNone(m["primary"]["value"])
        self.assertEqual(m["secondary"]["value"], "0")
        self.assertTrue(m["secondary"]["meets_limit"])
        for d in (0, None):
            self.assertIsNone(aggregate(REQUEST, [part(d=d)])["secondary"]["meets_limit"])
            self.assertIsNone(ratio(0, d))

    def test_pooled(self):
        items = [part(), part("b", spend=90, q=15, n=0, d=90)]
        m = aggregate(REQUEST, items)
        self.assertEqual(m["primary"]["value"], "5")
        self.assertEqual(m["secondary"]["value"], "1")
        self.assertEqual(m["secondary"]["denominator"], 100)
        with self.assertRaises(ValueError):
            aggregate(REQUEST, items*2)

    def test_incompatible(self):
        for key, item in [("primary", part("b", desc="Other attribution")),
                          ("secondary", part("b", days=2))]:
            m = aggregate(REQUEST, [part(), item])[key]
            self.assertTrue(m["incompatible"])
            self.assertIsNone(m["value"])

    def test_boundaries(self):
        for op, n in [("<=", 1001), (">=", 999)]:
            req = dict(REQUEST, secondary_operator=op)
            self.assertTrue(aggregate(req, [part()])["secondary"]["meets_limit"])
            self.assertFalse(aggregate(req, [part(n=n, d=10000)])["secondary"]["meets_limit"])

    def test_net_and_projection(self):
        m = aggregate(dict(REQUEST, objective="net_value"), [part()])
        self.assertEqual(Decimal(m["primary"]["value"]), Decimal("11.25"))
        projected = projection("11.99", m, "4.50", ".25")
        self.assertEqual(projected["qualifying_outcomes"], 5)
        self.assertEqual(Decimal(projected["net_value"]), Decimal("9.26"))

    def test_money_and_scope(self):
        s = dict(eligible=1, max_spend_usd=10.10)
        rows = [dict(scope={"scope_id": "s"}, ad_variant_id="a", allocation_usd=x)
                for x in (10, .1)]
        def check(limit=None):
            return verify(REQUEST, {("s", "a"): (s, limit)}, rows)
        self.assertEqual(Decimal(check()["remaining"]), 0)
        self.assertTrue(check()["numeric_checks_pass"])
        self.assertFalse(check(dict(limit_id="l", max_spend_usd=11, remaining_capacity=0,
                                    reason=""))["numeric_checks_pass"])
        s["eligible"] = 0
        self.assertFalse(check()["numeric_checks_pass"])
        rows[0]["allocation_usd"] = 1.005
        with self.assertRaises(ValueError):
            check()

    def test_menu(self):
        from campaign.constraints import check_options
        scope = dict(eligible=1, max_spend_usd=None)
        placements = {("s", "a"): (scope, None)}
        leg = dict(scope_id="s", ad_id="a", price_usd=3, outcomes=7, numerator=1, denominator=10)
        option = dict(exclusive_groups=["inventory"], legs=[leg])
        one = check_options(REQUEST, placements, [option])
        self.assertTrue(one["numeric_checks_pass"])
        two = check_options(REQUEST, placements, [option, option])
        self.assertFalse(two["numeric_checks_pass"])
        self.assertEqual(two["overlaps"], ["inventory"])

    def test_finance_and_shared(self):
        from campaign.constraints import terms, shared
        req = dict(REQUEST, outcome_value_usd=None, incentive_cost_usd=None, as_of=DAY,
                   question="Terms published and effective on 2026-04-01 are $2 per qualifying "
                            "unit for ad_1 and $3 for ad_2. The shared cap covers ad_1 and ad_2 "
                            "together. The shared cap published and effective on 2026-04-01 was $5. "
                            "The shared cap published and effective on 2026-04-03 is $9.")
        self.assertEqual(terms(req, "ad_2", None)[0], "3")
        self.assertEqual(shared(req)["max_spend_usd"], "5")

    def test_arm_membership(self):
        rows = [dict(delivery_id=i, arm_id=arm, reported_on=DAY)
                for i, arm in zip("abcc", "ABBB")]
        def calculate(ids):
            return aggregate(REQUEST, [part(i) for i in ids])
        result = analyze(rows, calculate)
        self.assertEqual(result["arms"]["B"]["primary"]["qualifying_outcomes"], 10)
        with self.assertRaises(ValueError):
            analyze(rows + [dict(rows[-1], arm_id="A")], calculate)


class Isolation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive = Archive()

    def test_unrelated_and_future(self):
        a = self.archive
        t = CaseTools(a, next(iter(a.requests)))
        other = next(k for k, ad in a.ads.items() if ad["campaign_id"] != t.req["campaign_id"])
        for i in ("unknown", other):
            with self.assertRaises(ValueError):
                t.call("source", source_id=i)
        for case in a.requests:
            t = CaseTools(a, case)
            for i in t.deliveries:
                for r in a.reports["secondary_reports"].get(i, []):
                    if r["reported_on"] > t.day:
                        with self.assertRaises(ValueError):
                            t.call("source", source_id=r["report_id"])
                        self.assertNotIn(r, t.history(i)["secondary_reports"])
                        return
        self.fail("No future fixture")

    def test_peer_boundary(self):
        for case in self.archive.requests:
            t = CaseTools(self.archive, case)
            for i, d in t.deliveries.items():
                if t.ads[d["ad_id"]]["ad_source"] == "peer":
                    self.assertNotIn((d["scope_id"], d["ad_id"]), t.placements)
                    self.assertIsNone(t.metrics([i])["secondary"]["meets_limit"])
                    client = next(j for j, row in t.deliveries.items()
                                  if t.scopes[row["scope_id"]]["case_id"])
                    with self.assertRaises(ValueError):
                        t.metrics([client, i])
                    return
        self.fail("No peer fixture")

    def test_dispatch(self):
        t = CaseTools(self.archive, next(iter(self.archive.requests)))
        t.call("overview")["request"].clear()
        self.assertTrue(t.req)
        for name, args in [("metrics", {"delivery_ids": []}), ("overview", {"day": LATER}),
                           ("__init__", {}), ("history", {"delivery_id": "invalid"})]:
            with self.assertRaises(ValueError):
                t.call(name, **args)
