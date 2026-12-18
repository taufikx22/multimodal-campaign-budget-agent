import csv
import json
import unittest
from collections import Counter
from decimal import Decimal

from campaign import Archive, CaseTools
from campaign.temporal import visible


class WorkedPlans(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive = Archive()

    def test_all_plans(self):
        counts = Counter()
        seen = set()
        with (self.archive.root / "sample_output.csv").open(encoding="utf-8-sig", newline="") as f:
            for plan in csv.DictReader(f):
                case = plan["case_id"]
                self.assertNotIn(case, seen)
                seen.add(case)
                t = CaseTools(self.archive, case)
                cells = {k: json.loads(v) for k, v in plan.items() if k.endswith("_json")}
                with self.subTest(case=case):
                    self.assertEqual(t.req["campaign_id"], t.brief["campaign_id"])
                    budget = t.call("check_budget", allocations=cells["allocations_json"])
                    self.assertTrue(budget["numeric_checks_pass"], budget)
                    self.assertEqual(Decimal(budget["remaining"]), Decimal(plan["unallocated_budget_usd"]))
                cited = {ref["source_id"] for ref in cells["evidence_refs_json"]}
                for ref in cells["evidence_refs_json"]:
                    with self.subTest(case=case, source=ref["source_id"]):
                        record = t.call("source", source_id=ref["source_id"])["record"]
                        self.assertTrue(visible(record, t.day))
                        counts["refs"] += 1
                for entry in cells["decision_metrics_json"]:
                    sid, aid = entry["scope"]["scope_id"], entry["ad_variant_id"]
                    with self.subTest(case=case, placement=(sid, aid)):
                        self.assertIn((sid, aid), t.placements)
                        ids = [i for i, d in t.deliveries.items()
                               if (d["scope_id"], d["ad_id"]) == (sid, aid)]
                        actual = t.call("metrics", delivery_ids=ids)
                        for key in ("primary", "secondary"):
                            expected, got = entry[key], actual[key]
                            for field in ("name", "unit", "status"):
                                self.assertEqual(expected[field], got[field])
                            if expected["value"] is None:
                                self.assertIsNone(got["value"])
                            else:
                                self.assertAlmostEqual(Decimal(str(expected["value"])),
                                                       Decimal(str(got["value"])), delta=Decimal("0.00501"))
                            counts[key + "_cited"] += bool(cited.intersection(got["report_ids"]))
                            for source in got["report_ids"]:
                                row = t.source(source)["record"]
                                self.assertIn(row["delivery_id"], ids)
                                self.assertLessEqual(row["reported_on"], t.day)
                        for key in ("qualifying_outcomes", "spend_usd"):
                            if key in entry:
                                self.assertEqual(Decimal(str(entry[key])), Decimal(actual["primary"][key]))
                        self.assertEqual(entry["secondary"]["meets_limit"], actual["secondary"]["meets_limit"])
                        counts["pairs"] += 1
        self.assertEqual(seen, {k for k, r in self.archive.requests.items() if r["sample"]})
        self.assertEqual((len(seen), counts["pairs"], counts["refs"]), (37, 270, 752))
        self.assertEqual(counts["primary_cited"], 269)
        self.assertEqual(counts["secondary_cited"], 270)
