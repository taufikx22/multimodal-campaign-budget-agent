"""Offline release checks. All model calls are explicitly scripted simulations."""
import csv
import json
import tempfile
import unittest
import zipfile
from copy import deepcopy
from datetime import date
from pathlib import Path
from unittest.mock import patch

from campaign import Archive, CaseTools
from campaign.batch import batch, export, serialize, read_output
from campaign.experiments import price, schedule, quotes
from campaign.options import combinations_for, minimum
from campaign.provider import Failure
from campaign.runtime import CODE, Run
from campaign.validation import verdict
from evaluation.audit import audit
from evaluation.review import review
from evaluation.reports import ledger, usage_report
from package_submission import sources, transcripts, archive, check_file
from tests.test_runtime import Scripted, call


class Release(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a = Archive()
        cls.fixtures = {}
        with (cls.a.root/"sample_output.csv").open(encoding="utf-8-sig",newline="") as f:
            for row in csv.DictReader(f):
                cls.fixtures[row["case_id"]] = {k:json.loads(v) if k.endswith("_json") or
                                               k=="unallocated_budget_usd" else v for k,v in row.items()}

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.temp = Path(tmp.name)

    def simulation(self):
        self.mock = Scripted()
        run = Run("unit", "simulation", archive=self.a, root=self.temp,
                  providers={role:self.mock for role in ("planner","media","reviewer")})
        self.addCleanup(run.close)
        return run

    def test_release_inventory(self):
        prices = schedules = gates = reserved = 0
        for k in self.a.requests:
            t = CaseTools(self.a,k)
            result = t.call("experiment", allocations=[])
            prices += bool(result["alternatives"])
            schedules += any("ready" in x for x in result["alternatives"])
            gates += bool(result["condition"])
            for offer in result["alternatives"]:
                self.assertEqual(float(offer["available_for_test_usd"]),float(t.req["budget_usd"]))
            for i,d in t.deliveries.items():
                if t.ads[d["ad_id"]]["ad_source"]=="peer":
                    continue
                projection = t.booking(i)
                if projection["status"]=="projected":
                    reserved += 1
                    self.assertEqual(type(projection["qualifying_outcomes"]),int)
        self.assertEqual((prices,schedules,gates,reserved),(22,6,20,40))

    def test_signed_inventory(self):
        observed = set()
        for k in self.a.requests:
            t = CaseTools(self.a,k)
            for item in quotes(t,200)["alternatives"]:
                if "ready" in item:
                    observed.add((item["fits_inventory"],item["fits_deadline"]))
                    self.assertLessEqual(t.source(item["source_id"])["record"]["reported_on"],t.day)
        self.assertEqual(observed,{(True,True),(True,False),(False,True)})

    def test_whole_outcome_and_minimum(self):
        counts = [minimum(CaseTools(self.a,k)) for k in self.a.requests]
        self.assertEqual(sum(x>1 for x in counts),40)
        for k, r in self.a.requests.items():
            if r["incentive_cost_usd"]:
                t = CaseTools(self.a,k)
                for i in t.deliveries:
                    p = t.booking(i)
                    if p["status"]=="projected":
                        d = t.deliveries[i]
                        x = dict(ad_variant_id=d["ad_id"],scope={"scope_id":d["scope_id"]},
                                 allocation_usd=float(p["price"])-1)
                        self.assertFalse(t.check_budget([x])["numeric_checks_pass"])
                        self.assertEqual(t.call("alternatives",delivery_ids=[i])["candidates"][0]["projection"],p)
                        return
        self.fail("Missing signed fixture")

    def test_menu(self):
        populations = []
        for k,r in self.a.requests.items():
            if "fixed booking options" in r["question"]:
                groups = list(combinations_for(CaseTools(self.a,k)))
                self.assertEqual(len(groups),7)
                self.assertTrue(all(not g["feasible"] for g in groups if g["overlaps"]))
                for g in groups:
                    self.assertEqual(g["denominator"],sum(x["denominator"] for x in g["legs"]))
                populations.append(sum(x["feasible"] for x in groups))
        self.assertEqual(len(set(populations)),2)

    def test_gate(self):
        results = set()
        for k,r in self.a.requests.items():
            if "settled count of zero" in r["question"]:
                condition = quotes(CaseTools(self.a,k),0)["condition"]
                row = condition["outcomes"][0]["row"]
                results.add(condition["met"])
                self.assertEqual(condition["met"],bool(row and row["count"]==0))
        self.assertEqual(results,{True,False})

    def test_shared_without_individual_breach(self):
        from campaign.constraints import verify
        request = dict(case_id="test",as_of="2026-01-01",budget_usd="150",
                       question="The shared cap covers ad_1 and ad_2 together. "
                                "The shared cap published and effective on 2026-01-01 is $90.")
        placements = {("scope",a):(dict(eligible=1,max_spend_usd=150),None) for a in ("ad_1","ad_2")}
        rows = [dict(ad_variant_id=a,scope=dict(scope_id=s),allocation_usd=50) for s,a in placements]
        self.assertFalse(verify(request,placements,rows)["numeric_checks_pass"])
        rows[0]["allocation_usd"]=40
        self.assertTrue(verify(request,placements,rows)["numeric_checks_pass"])

    def test_original_timestamps(self):
        from campaign.creative import timestamp_supported
        shots = [dict(frame_ms=[8020,9001],window_ms=[7800,12000],reported_ms=[7800,12000])]
        self.assertFalse(timestamp_supported("00:00-00:01",shots))
        self.assertFalse(timestamp_supported("00:01-00:10",shots))
        self.assertTrue(timestamp_supported("00:08-00:09",shots))

    def test_malformed_decision(self):
        plan = deepcopy(self.fixtures["case_35"])
        plan["decision_metrics_json"][0]["primary"]["value"]="1.23"
        with self.assertRaises(ValueError):
            serialize([plan],[plan["case_id"]])

    def test_unrelated_coding_sessions_excluded(self):
        staged=self.temp/"agent-trace"/"fixture"
        staged.mkdir(parents=True)
        for name in ("included","other"):
            (staged/(name+".txt")).write_text("offline fixture")
        names = dict(transcripts(self.temp,["agent-trace/fixture/included.txt"]))
        self.assertEqual(list(names),["agent-trace/fixture/included.txt"])

    def test_parallel_days(self):
        row = schedule(date(2026,1,30),2,[12,15],[11,20],[12,8],date(2026,2,3))
        self.assertEqual(row["delivery_days"],2)
        self.assertFalse(row["fits_inventory"])
        self.assertTrue(row["fits_deadline"])
        self.assertEqual(row["ready"],"2026-02-03")
        self.assertFalse(schedule(date.today(),0,[1,2],[2,2],[0,1],date.today())["fits_deadline"])

    def test_test_spending(self):
        p = price(55,100,arms=[20,25],fee=10)
        self.assertEqual(p["estimated_cost_usd"],"55")
        self.assertTrue(p["fits_budget"])
        self.assertFalse(price(55,54,total=55)["fits_budget"])
        with self.assertRaises(ValueError):
            price(55,100,total=55,fee=1)
        with self.assertRaises(ValueError):
            price(55,100,arms=[12])

    def test_worked_independent_metrics(self):
        for k,p in self.fixtures.items():
            with self.subTest(case=k):
                issues = audit(CaseTools(self.a,k),p)
                self.assertFalse([x for x in issues if x.startswith(("primary","secondary","rollout",
                                                                  "audit population","test price"))],issues)

    def test_independent_negative(self):
        t = CaseTools(self.a,"case_35")
        for mutate in ("cap","cost","threshold","evidence"):
            plan = deepcopy(self.fixtures["case_35"])
            if mutate=="cap":
                plan["allocations_json"][0]["allocation_usd"] += 1
                plan["unallocated_budget_usd"] -= 1
            if mutate=="cost":
                plan["decision_metrics_json"][0]["primary"]["value"] += 1
            if mutate=="threshold":
                plan["decision_metrics_json"][0]["secondary"]["limit"] += 1
            if mutate=="evidence":
                plan["evidence_refs_json"][0]["source_id"]="unknown"
            self.assertTrue(audit(t,plan),mutate)

    def test_test_forged_price(self):
        plan = deepcopy(next(p for p in self.fixtures.values() if any(
            "estimated_cost_usd" in v for v in p["comparisons_json"])))
        test = next(v for v in plan["comparisons_json"] if "estimated_cost_usd" in v)
        test["estimated_cost_usd"] += 1
        self.assertIn("test price",audit(CaseTools(self.a,plan["case_id"]),plan))

    def test_batch_review_resume(self):
        run = self.simulation()
        ids = ["case_35","case_32"]
        for case in ids:
            t = CaseTools(self.a,case)
            p = self.fixtures[case]
            calls = [call("individual_metrics",delivery_ids=list(t.deliveries)),
                     call("check_budget",allocations=p["allocations_json"])]
            if t.tests:
                calls += [call("comparison",comparison_id=i) for i in t.tests]
                calls += [call("inspect_media",delivery_id=i) for i in t.deliveries]
            self.mock.queue.append(calls)
            if t.tests:
                self.mock.queue += [dict(observations=["simulated"],uncertainty="fixture")]*len(t.deliveries)
            self.mock.queue += [[call("submit_plan",**p)],
                                dict(verdict="pass",reason="scripted audit only",action="",sources=[case])]
        results = batch(run,ids)
        self.assertEqual(results,dict.fromkeys(ids,"pass"))
        self.assertNotIn("numeric_checks_pass",str(self.mock.requests[-1]["messages"]))
        self.assertTrue(any("bytes" in x for x in self.mock.requests[-1]["messages"][0]["parts"]))
        totals = run.totals()
        self.assertEqual(batch(run,ids,workers=2),results)
        self.assertEqual(totals,run.totals())
        self.assertEqual(sum(x["calls"] for x in ledger(run).values()),totals["calls"])
        self.assertIn("simulation",usage_report(run,2))
        bad = deepcopy(p)
        bad["decision_metrics_json"][0]["primary"]["value"]=9999
        self.assertEqual(review(run,case,bad)["verdict"],"fail")
        self.assertEqual(run.totals(),totals)
        with self.assertRaises(ValueError):
            export(run,self.temp/"invalid.csv")

    def test_invalid_creative_and_cause(self):
        t = CaseTools(self.a,"case_32")
        p = deepcopy(self.fixtures["case_32"])
        used = [("check_budget",dict(allocations=p["allocations_json"])),
                ("individual_metrics",dict(delivery_ids=list(t.deliveries))),
                ("comparison",dict(comparison_id=next(iter(t.tests))))]
        self.assertIn("inspect_comparison_media",verdict(p,t,used,{})["errors"])
        p["comparisons_json"][0]["finding"]="Framing alone caused the gain."
        self.assertIn("unisolated causal claim",audit(t,p))
        self.assertIn("multiple_changes_do_not_isolate_one_cause",verdict(p,t,used,{})["errors"])

    @patch("campaign.runtime.time.sleep")
    def test_quota_policy(self,sleep):
        run = self.simulation()
        self.mock.queue = [Failure("quota_minute"),Failure("quota_daily")]
        status = batch(run,["case_35","case_32"])
        self.assertEqual(list(status.values()),["failed","not_started"])
        sleep.assert_called_once_with(65)
        self.assertEqual(run.totals()["unknown"],2)

    def test_csv(self):
        ids = list(self.fixtures)
        rows = list(self.fixtures.values())
        path = self.temp/"fixture.csv"
        text = serialize(rows,ids)
        path.write_bytes(text.encode())
        self.assertEqual(read_output(path),self.fixtures)
        with self.assertRaises(ValueError):
            serialize(rows[:-1],ids)
        with self.assertRaises(ValueError):
            serialize(rows+[rows[0]],ids)
        path.write_bytes(text.replace("\n","\r\n").encode())
        with self.assertRaises(ValueError):
            read_output(path)

    def test_package(self):
        items = dict(sources(CODE))
        self.assertTrue({"main.py","evaluation/main.py","README.md","requirements.txt"}<=items.keys())
        self.assertFalse(any(".env" in x or "dataset" in x or "tests/" in x for x in items))
        tmp = self.temp/"dummy.zip"
        archive(tmp,items.items())
        with zipfile.ZipFile(tmp) as z:
            self.assertIsNone(z.testzip())
        bad = self.temp/"bad.txt"
        bad.write_text("Bearer "+"Z"*40)
        with self.assertRaises(ValueError):
            check_file(self.temp,bad)
        with self.assertRaises(ValueError):
            list(transcripts(self.temp,["agent-trace/test/auth.json"]))
