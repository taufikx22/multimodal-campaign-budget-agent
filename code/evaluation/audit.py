"""Second-pass arithmetic from a fresh release index, independent of planner verdicts."""
from decimal import Decimal
from datetime import date, timedelta
from math import ceil
import re

from campaign.constraints import cents
from campaign.decision import SUBMIT
from campaign.experiments import quotes
from campaign.options import match_menu
from campaign.tools import validate


def D(x):
    return Decimal(str(x))


def snapshot(rows, field, name, day):
    series = [r for r in rows if r[field] == name and r["reported_on"] <= day]
    if field == "event":
        series = [r for r in series if r["stage"] == "outcome" and not
                  (r["measurement_definition"] or "").lower().startswith(
                      ("operational dashboard", "dashboard placeholder", "provisional browser"))]
        signed = [r for r in series if (r["measurement_definition"] or "").lower().startswith("signed ")]
        series = signed or series
    return max(series, key=lambda r: r["reported_on"], default=None)


def audit(t, plan):
    issues = []
    def check(ok, reason):
        if not ok:
            issues.append(reason)

    def same(actual, expected, label):
        if expected is None:
            check(actual is None, label)
        else:
            check(actual is not None and abs(D(actual)-expected) <= Decimal("0.00501"), label)

    validate(plan, SUBMIT["parameters"])
    r = t.req
    q = r["question"]
    check(plan["case_id"] == r["case_id"] and bool(plan["rationale"].strip()), "case or rationale")
    refs = {x["source_id"] for x in plan["evidence_refs_json"]}
    check(refs and refs <= t.registry.records.keys(), "invalid citation or cutoff")
    check(all(x["detail"].strip() for x in plan["evidence_refs_json"]), "empty evidence detail")
    purchases = {}
    for item in plan["allocations_json"]:
        key = item["scope"]["scope_id"], item["ad_variant_id"]
        cost = cents(item["allocation_usd"])
        check(key not in purchases and key in t.placements and cost > 0, "duplicate or unknown allocation")
        purchases[key] = cost
    remaining = D(r["budget_usd"]) - sum(purchases.values())
    check(remaining == cents(plan["unallocated_budget_usd"]), "rollout balance")
    for sid, scope in t.scopes.items():
        total = sum(v for (s, _), v in purchases.items() if s == sid)
        if total:
            check(scope["eligible"] == 1 and (scope["max_spend_usd"] is None
                  or total <= D(scope["max_spend_usd"])), "ineligible or scope cap " + sid)
    group = re.search(r"shared cap covers (ad_\d+) and (ad_\d+)", q)
    if group:
        versions = [(when, D(price)) for when, price in re.findall(
            r"shared cap published and effective on ([\d-]+) \w+ \$(\d+)", q) if when <= t.day]
        check(versions and sum(v for (_,a),v in purchases.items() if a in group.groups())
              <= max(versions)[1], "shared cap")
    menu = match_menu(t, plan["allocations_json"])
    if menu:
        n = sum(x["numerator"] for x in menu["legs"])
        d = sum(x["denominator"] for x in menu["legs"])
        check(d > 0 and 100*n <= D(r["secondary_limit_pct"])*d, "portfolio threshold")
    seen = set()
    for row in plan["decision_metrics_json"]:
        sid, ad = row["scope"]["scope_id"], row["ad_variant_id"]
        key = sid, ad
        check(key in t.placements and key not in seen, "unknown or repeated metric")
        seen.add(key)
        ids = [i for i,x in t.deliveries.items() if (x["scope_id"],x["ad_id"]) == key]
        check(ids and sorted(row.get("delivery_ids", ids)) == sorted(ids), "cohort mismatch")
        reports, reviews = [], []
        spend = sum(D(t.deliveries[i]["spend_usd"]) for i in ids)
        for i in ids:
            h = t.histories[i]
            reports.append(snapshot(h["outcome_reports"], "event", r["success_event"], t.day))
            reviews.append(snapshot(h["secondary_reports"], "metric", r["secondary_metric"], t.day))
        def state(rows, field):
            if not rows or None in rows or any(x[field] is None and not x["settles_on"] for x in rows):
                return "unavailable"
            return "pending" if any(x[field] is None for x in rows) else "confirmed"
        ps, ss = state(reports,"count"), state(reviews,"numerator")
        count = sum(x["count"] for x in reports) if ps == "confirmed" else None
        if len({(x["measurement_definition"] or "").split("Signed return reconciliation.")[0]
                for x in reports if x}) > 1 and ps=="confirmed":
            ps,count = "unavailable",None
        if len({x["window_days"] for x in reviews if x}) > 1:
            ss = "unavailable"
        n = d = pct = passed = None
        if ss == "confirmed":
            n = sum(x["numerator"] for x in reviews)
            d = sum(x["denominator"] for x in reviews)
            if d:
                pct = D(100)*n/d
                threshold = D(r["secondary_limit_pct"])*d
                passed = 100*n <= threshold if r["secondary_operator"] == "<=" else 100*n >= threshold
            else:
                ss = "unavailable"
        limit = max((x for x in t.limits if x["scope_id"] == sid and x["ad_id"] == ad
                     and max(x["reported_on"], x["effective_on"]) <= t.day),
                    key=lambda x:(x["effective_on"],x["reported_on"]), default=None)
        value = count
        margin = None
        if r["objective"] == "cost_per_outcome":
            value = spend/count if count else None
            if count == 0:
                ps = "unavailable"
        if r["objective"] == "net_value":
            unit = r["outcome_value_usd"]
            if not unit:
                signed = re.search(r"effective on ([\d-]+) are ([^.]+)", q)
                if signed and signed[1] <= t.day:
                    m = re.search(r"\$(\d+)(?: per qualifying unit)? for "+ad+r"\b", signed[2])
                    unit = m[1] if m else None
                if limit:
                    m = re.search(r"Contribution is \$([\d.]+) per", limit["reason"])
                    if m:
                        unit = m[1]
            if unit:
                margin = D(unit)-D(r["incentive_cost_usd"] or 0)
            else:
                ps = "unavailable"
            value = count*margin-spend if margin is not None and count is not None else None
        primary, secondary = row["primary"], row["secondary"]
        check(primary["name"] == r["objective"] and primary["status"] == ps and
              primary["unit"] == ("count" if r["objective"]=="max_confirmed_outcomes" else "USD"),
              "primary definition " + ad)
        check(secondary["name"] == r["secondary_metric"] and secondary["status"] == ss
              and secondary["meets_limit"] is passed and secondary["unit"]=="percent"
              and secondary["operator"] == r["secondary_operator"]
              and D(secondary["limit"]) == D(r["secondary_limit_pct"]), "secondary definition " + ad)
        same(primary["value"],value,"primary value " + ad)
        same(secondary["value"],pct,"secondary value " + ad)
        for field, expected in (("qualifying_outcomes",count),("spend_usd",spend)):
            if field in row:
                check(row[field] is None if expected is None else
                      row[field] is not None and D(row[field]) == expected, field)
        check(secondary.get("numerator",n)==n and secondary.get("denominator",d)==d, "audit population")
        if key not in purchases:
            check("forecast" not in row, "unfunded forecast")
            continue
        cost = purchases[key]
        check(menu or (ps=="confirmed" and count and passed), "unsupported funding " + ad)
        check(all(x["report_id"] in refs for x in reports+reviews if x), "uncited funding " + ad)
        min_count = re.search(r"at least (\d+) confirmed outcomes", q)
        if min_count:
            check(count and count >= int(min_count[1]), "minimum count")
        if "zero live-mode" in q:
            for i in ids:
                extra = snapshot(t.histories[i]["secondary_reports"],"metric","live_mode_misrouting_rate",t.day)
                check(extra and extra["numerator"] == 0, "additional safety audit")
        if limit:
            check(limit["limit_id"] in refs and (limit["max_spend_usd"] is None
                  or cost <= D(limit["max_spend_usd"])), "ad cap or missing clearance")
            check(limit["remaining_capacity"] is None, "capacity unavailable or conversion unverified")
        fixed = limit and limit["reason"].startswith(("Signed indivisible booking", "Signed account finance"))
        if fixed or menu:
            f = row["forecast"]
            check(f["unit"]=="count" and f["status"]=="projected", "projection units")
            if fixed:
                expected = int(cost*count//spend)
                check(len(purchases)==1 and cost==D(limit["max_spend_usd"]) and f["basis_id"]==ids[0]
                      and f["qualifying_outcomes"]==expected and expected>0, "indivisible projection")
                if margin is not None:
                    check(expected*margin > cost and D(f["net_value_usd"])==expected*margin-cost,"booking net")
            else:
                check(f["basis_id"]==r["case_id"] and [f["numerator"],f["denominator"],f["qualifying_outcomes"]]
                      == menu["by_scope_n_d_q"][sid], "menu projection")
        else:
            check("forecast" not in row, "unsupported projection")
    check(seen and purchases.keys() <= seen, "missing decision metrics")
    analyzed = [x for x in plan["comparisons_json"] if x["status"]=="analyzed"]
    check({x["comparison_id"] for x in analyzed}==t.tests.keys() and len(analyzed)==len(t.tests),
          "comparison coverage")
    for item in analyzed:
        cid = item["comparison_id"]
        check(cid in refs and set(item["arms"])=={x["arm_id"] for x in t.tests[cid]} and
              all(x["delivery_id"] in refs or x["delivery_id"] in item["finding"] for x in t.tests[cid]),
              "assignment or arm mismatch")
    props = [x for x in plan["comparisons_json"] if x["status"]=="proposed"]
    evidence = quotes(t, remaining)
    if evidence["condition"]:
        check(bool(props)==evidence["condition"]["met"], "test gate")
    if evidence["alternatives"]:
        check(len(props)==1, "priced test")
    for x in props:
        check(x["comparison_id"] is None and len(set(x["arms"]))==2 and len(x["varied"])==1
              and x["held_fixed"] and x["decision_rule"].strip(), "test design")
        if not evidence["alternatives"]:
            check("estimated_cost_usd" not in x and "fits_deadline" not in x, "unsupported test quote")
            continue
        offer = next(v for v in evidence["alternatives"] if v["slot"]==x.get("slot","quoted"))
        # Independently recompute the price from the original signed clause.
        record = t.source(offer["source_id"])["record"]
        terms = record.get("reason",record.get("question",""))
        if offer["slot"] == "quoted":
            per = re.search(r"\$(\d+)(?: of media)?(?: for each arm| per arm|-per-arm)",terms)
            fee = re.search(r"(?:setup is |one-time )\$(\d+)",terms)
            cost = 2*D(per[1]) + (D(fee[1]) if fee else 0)
        else:
            cost = D(re.search(re.escape(offer["slot"])+r" costs \$(\d+) total",terms)[1])
        check(cost==D(offer["estimated_cost_usd"]), "signed price basis")
        check(offer["source_id"] in refs and D(x["estimated_cost_usd"])==cost and
              D(x["available_for_test_usd"])==remaining and
              x["fits_budget"] is (cost<=min(remaining,D(offer["allowance_usd"]))), "test price")
        if "start" in offer:
            days = ceil(offer["required"][0]/offer["throughput"][0])
            ready = date.fromisoformat(offer["start"]) + timedelta(days=days+offer["review_days"])
            check(x["start"]==offer["start"] and x["review_days"]==offer["review_days"]
                  and x["required_per_arm"]==offer["required"][0]
                  and x["available_per_arm"]==offer["available"][0]
                  and x["daily_per_arm"]==offer["throughput"][0], "signed inventory or timing")
            check(x["ready"]==ready.isoformat() and x["delivery_days"]==days and
                  x["fits_deadline"] is (ready.isoformat()<=offer["deadline"]) and
                  x["fits_inventory"] is (offer["available"][0]>=offer["required"][0]), "test schedule")
    for rec in plan["creative_recommendations_json"]:
        check(rec["ad_variant_id"] is None or rec["ad_variant_id"] in refs & t.ads.keys(),
              "unlinked creative")
    for test in analyzed:
        check(not (len(test["varied"]) > 1 and re.search(
            r"\b(solely|alone caused|proved that)\b", test["finding"], re.I)), "unisolated causal claim")
    return issues
