"""Simulated providers only. No network, real inference or scored traces."""
import csv
import io
import json
import os
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
from wave import open as wav_open

from campaign import Archive, CaseTools, media
from campaign.provider import Failure, Gemini, Reply, compact, normalize, payload
from campaign.runtime import DEFAULT, Run, usage
from campaign.validation import verdict


class Scripted:
    name = "offline-simulation"
    model = "fixture"
    simulated = True
    capabilities = {"tools", "json", "audio", "image"}
    rates = ("1", "2", "0.1")

    def __init__(self):
        self.queue = []
        self.requests = []

    def count(self, request):
        return 100

    def generate(self, request):
        self.requests.append(request)
        item = self.queue.pop(0)
        if isinstance(item, Exception):
            raise item
        if isinstance(item, Reply):
            return item
        reply = Reply(request_id="simulated", usage=dict(promptTokenCount=100, candidatesTokenCount=30))
        if isinstance(item, list):
            reply.calls = item
        else:
            reply.text = compact(item)
        reply.continuation = dict(role="model", parts=[{"text": reply.text}])
        return reply


def call(name, **kwargs):
    return dict(name=name, args=kwargs)


class Offline(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive = Archive()
        with (cls.archive.root/"sample_output.csv").open(encoding="utf-8-sig", newline="") as f:
            # A simulated response fixture, never passed to an initial planner prompt.
            sample = next(r for r in csv.DictReader(f) if r["case_id"] == "case_35")
        cls.fixture = {k: json.loads(v) if k.endswith("_json") else
                       float(v) if k == "unallocated_budget_usd" else v for k, v in sample.items()}

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.temp = Path(tmp.name)
        self.provider = Scripted()
        self.session = self.make()
        self.plan = deepcopy(self.fixture)
        self.case = self.plan["case_id"]
        self.tools = CaseTools(self.archive, self.case)
        self.budget = call("check_budget", allocations=self.plan["allocations_json"])
        self.calls = [call("metrics", delivery_ids=[d]) for d in self.tools.deliveries] + [self.budget]

    def make(self, config=DEFAULT):
        run = Run("offline", "simulation", config, self.archive,
                  dict(planner=self.provider, media=self.provider), self.temp)
        self.addCleanup(run.close)
        return run

    def trace(self):
        return [json.loads(d) for d, in self.session.db.execute("SELECT data FROM trace")]

    def test_agent_and_resume(self):
        self.provider.queue = [self.calls, self.plan]
        result = self.session.plan(self.case)
        self.assertEqual(result["status"], "accepted", result)
        self.assertNotIn(self.plan["rationale"], self.provider.requests[0]["messages"][0]["parts"][0]["text"])
        self.assertEqual(self.session.totals()["known_tokens"], 260)
        self.assertAlmostEqual(float(self.session.totals()["known_usd"]), .00032)
        again = self.make()
        self.assertEqual(again.plan(self.case), result)
        self.assertEqual(again.totals()["calls"], 2)
        cfg = json.loads(DEFAULT.read_text())
        cfg["corrections"] += 1
        path = self.temp/"edited.json"
        path.write_text(json.dumps(cfg))
        self.provider.queue = [Failure("authentication")]
        self.assertEqual(self.make(path).plan(self.case)["status"], "failed")

    def test_native_submission(self):
        wrong = dict(self.plan, case_id="invalid")
        self.provider.queue = [self.calls, [call("submit_plan", **wrong)],
                               [call("submit_plan", **self.plan)]]
        result = self.session.plan(self.case)
        self.assertEqual(result["status"], "accepted", result)
        native = payload(self.provider.requests[-1])
        declarations = native["tools"][0]["functionDeclarations"]
        submit = next(d for d in declarations if d["name"] == "submit_plan")
        self.assertEqual(set(submit["parameters"]["required"]), set(self.plan))
        self.assertIn("functionResponse", native["contents"][-1]["parts"][0])

    def test_zero_budget_check_line(self):
        used = [(c["name"], deepcopy(c["args"])) for c in self.calls]
        zero = dict(self.plan["allocations_json"][0], allocation_usd=0)
        used[-1][1]["allocations"].append(zero)
        self.assertFalse(verdict(self.plan, self.tools, used, {})["errors"])
        self.plan["allocations_json"].append(zero)
        self.assertTrue(verdict(self.plan, self.tools, used, {})["errors"])

    def test_unverified_capacity(self):
        key = next(k for k in self.tools.current if k[1] == self.plan["allocations_json"][0]["ad_variant_id"])
        self.tools.current[key] = dict(self.tools.current[key], remaining_capacity=1)
        used = [(c["name"], c["args"]) for c in self.calls]
        result = verdict(self.plan, self.tools, used, {})
        self.assertIn("unit_capacity_conversion", result["holds"])

    def test_unavailable_audio(self):
        t = CaseTools(self.archive, "case_216")
        did = next(i for i in t.deliveries if t.segments(i)["extent_ms"])
        self.provider.capabilities = {"tools", "image", "json"}
        with self.assertRaisesRegex(ValueError, "Audio unsupported"):
            media.inspect(t, dict(delivery_id=did, audio=True), self.session, t.req["case_id"])

    def test_simulated_adapter_request(self):
        with patch.dict(os.environ, {"GEMINI_API_KEY": "simulation"}), patch.object(Gemini, "_post") as post:
            post.side_effect = [{"totalTokens": 12}, {"candidates": [
                {"content": {"parts": [{"text": "{}"}]}, "finishReason": "STOP"}]}]
            model = Gemini("gemini-3.5-flash-lite", 1)
            request = dict(system="observe", messages=[{"parts": [
                {"mime": "audio/wav", "bytes": b"simulated"}]}], output=100)
            self.assertEqual(model.count(request), 12)
            self.assertEqual(model.generate(request).text, "{}")
            body = post.call_args_list[0].args[1]["generateContentRequest"]
            self.assertEqual(body["model"], "models/gemini-3.5-flash-lite")
            self.assertIn("inlineData", body["contents"][0]["parts"][0])

    def test_repairs_and_bad_tools(self):
        bad = dict(self.plan, unallocated_budget_usd=0)
        self.provider.queue = [[call("unknown"), call("source", source_id="not_in_scope"),
                                call("metrics", delivery_ids=[])] + self.calls, "wrong", bad, self.plan]
        self.assertEqual(self.session.plan(self.case)["status"], "accepted")
        self.assertEqual(sum("error" in r.get("result", {}) for r in self.trace()), 3)
        self.assertEqual([r["correction"] for r in self.trace() if "correction" in r], [0, 1, 2])

    def test_invalid_citations_and_metrics(self):
        for change in ("source", "budget", "metric", "ineligible", "null"):
            p = deepcopy(self.plan)
            if change == "source":
                p["evidence_refs_json"][0]["source_id"] = "unrelated"
            if change == "budget":
                p["unallocated_budget_usd"] = -1
            if change == "metric":
                p["decision_metrics_json"][0]["secondary"]["value"] = 0
            if change == "ineligible":
                p["allocations_json"][0]["ad_variant_id"] = "other"
            if change == "null":
                p["decision_metrics_json"][0]["primary"]["status"] = "pending"
            used = [(c["name"], c["args"]) for c in self.calls]
            self.assertTrue(verdict(p, self.tools, used, set())["errors"], change)

    def test_loop(self):
        self.provider.queue = [[call("overview")]]*3
        self.assertEqual(self.session.plan(self.case)["reason"], "repetitive_tool")

    def test_round_limit(self):
        self.session.cfg["max_rounds"] = 1
        self.provider.queue = [[call("overview")], [call("constraints")]]
        self.assertEqual(self.session.plan(self.case)["reason"], "tool_limit")

    def test_bad_json_exhaustion(self):
        self.provider.queue = [Reply(text="{", usage=dict(promptTokenCount=10, candidatesTokenCount=2))]*3
        self.assertEqual(self.session.plan(self.case)["reason"], "validation")
        self.assertFalse(self.session.db.execute("select count(*) from completed").fetchone()[0])

    def test_budgets(self):
        for k in ("case_tokens", "run_tokens", "case_usd", "run_usd"):
            old = self.session.cfg[k]
            self.session.cfg[k] = 0
            self.assertEqual(self.session.plan(self.case)["reason"], "budget_exhausted")
            self.session.cfg[k] = old
        self.assertEqual(len(self.provider.requests), 0)

    def test_no_usage(self):
        self.provider.queue = [Reply()]
        self.assertEqual(self.session.plan(self.case)["reason"], "usage_unavailable")
        self.assertEqual(self.session.totals()["unknown"], 1)
        self.assertIsNone(usage(None, self.provider.rates))

    @patch("campaign.runtime.time.sleep")
    def test_retry(self, sleep):
        self.provider.queue = [Failure("transient"), self.calls, self.plan]
        self.assertEqual(self.session.plan(self.case)["status"], "accepted")
        self.assertEqual(self.session.totals()["calls"], 3)
        self.assertEqual(self.session.totals()["unknown"], 1)
        sleep.assert_called_once()

    def test_secret(self):
        sentinel = "simulated-private-value"
        with patch.dict(os.environ, {"GEMINI_API_KEY": sentinel}):
            self.provider.queue = [RuntimeError(sentinel)]
            self.session.record(self.case, "simulation", text=sentinel)
            self.assertEqual(self.session.plan(self.case)["reason"], "provider_failure")
            self.assertNotIn(sentinel, compact(self.trace()))

    def test_mode(self):
        with self.assertRaises(Failure):
            self.session.plan(next(k for k, v in self.archive.requests.items() if not v["sample"]))

    def test_local_credential_and_redaction(self):
        from campaign.provider import credential
        from campaign.runtime import redact
        path = self.temp/".env"
        path.write_text('export GEMINI_API_KEY="fixture-secret" # comment')
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(credential(path), "fixture-secret")
            with patch("campaign.runtime.credential", return_value=credential(path)):
                self.assertNotIn("fixture-secret", redact("fixture-secret"))
            os.environ["GEMINI_API_KEY"] = "override"
            self.assertEqual(credential(path), "override")

    def test_parallel_signature_round_trip(self):
        parts = [{"functionCall": {"name": "metrics", "id": "x"}, "thoughtSignature": "opaque"},
                 {"functionCall": {"name": "overview", "id": "y"}}]
        reply = normalize({"candidates": [{"content": {"parts": parts}, "finishReason": "STOP"}]})
        responses = [dict(name=c["name"], id=c["id"], result={}) for c in reply.calls]
        data = payload(dict(system="test", output=30, tools=CaseTools.contracts(),
                            messages=[{"continuation": reply.continuation}, {"parts": responses}]))
        self.assertEqual(data["contents"][0]["parts"], parts)
        self.assertEqual([p["functionResponse"]["id"] for p in data["contents"][1]["parts"]],
                         ["x", "y"])

    def test_normalize(self):
        parts = [dict(thought=True, text="omit"), dict(functionCall=dict(name="metrics", args={}),
                                                       thoughtSignature="opaque")]
        reply = normalize(dict(candidates=[dict(content=dict(parts=parts), finishReason="STOP")],
                               responseId="id"))
        self.assertEqual(reply.calls[0]["name"], "metrics")
        self.assertNotIn("omit", compact(reply.continuation))
        self.assertNotIn("opaque", repr(reply))
        self.assertEqual(reply.request_id, "id")
        request = payload(dict(system="s", output=200, tools=CaseTools.contracts(), messages=[
            {"continuation": reply.continuation}, dict(parts=[dict(name="metrics", result={})])]))
        self.assertEqual(len(request["tools"][0]["functionDeclarations"]), len(CaseTools.contracts()))
        self.assertIn("opaque", compact(request))
        self.assertIn("functionResponse", request["contents"][1]["parts"][0])

    def test_cost(self):
        self.assertEqual(usage(dict(promptTokenCount=40, cachedContentTokenCount=10,
                                    thoughtsTokenCount=4, candidatesTokenCount=6, totalTokenCount=50),
                               self.provider.rates)[0], 50)

    def test_adapter_errors(self):
        with patch.dict(os.environ, {"GEMINI_API_KEY": "simulation"}), \
                patch("campaign.provider.HTTPSConnection") as conn:
            provider = Gemini("gemini-3.5-flash-lite", 1)
            response = conn.return_value.getresponse.return_value
            response.read.return_value = b"{}"
            for status, code in [(401, "authentication"), (403, "authentication"), (429, "quota"),
                                 (500, "transient")]:
                response.status = status
                with self.assertRaisesRegex(Failure, code):
                    provider._post("generateContent", {})
        with self.assertRaises(Failure):
            Gemini("unverified", 1)

    def test_image_comparison_loop(self):
        # Only the scripted response uses the worked answer, after retrieval.
        t = CaseTools(self.archive, "case_32")
        case = t.req["case_id"]
        with (self.archive.root/"sample_output.csv").open(encoding="utf-8-sig", newline="") as f:
            sample = next(r for r in csv.DictReader(f) if r["case_id"] == case)
        draft = {k: json.loads(v) if k.endswith("_json") else
                 float(v) if k == "unallocated_budget_usd" else v for k, v in sample.items()}
        calls = [call("comparison", comparison_id=i) for i in t.tests]
        calls.extend(call("metrics", delivery_ids=[i]) for i in t.deliveries)
        calls.extend(call("inspect_media", delivery_id=i) for i in t.deliveries)
        calls.append(call("check_budget", allocations=draft["allocations_json"]))
        self.provider.queue = [calls] + [
            dict(observations=["simulated test only"], uncertainty="fixture")
            for _ in t.deliveries] + [[call("submit_plan", **draft)]]
        result = self.session.plan(case)
        self.assertEqual(result["status"], "accepted", result)
        self.assertEqual(self.session.totals()["calls"], 2 + len(t.deliveries))
        draft["comparisons_json"][0]["arms"][0] = "unassigned"
        used = [(c["name"], c["args"]) for c in calls]
        self.assertIn("arm_membership", verdict(draft, t, used, {})["errors"])

    def test_image_cache(self):
        t = CaseTools(self.archive, "case_32")
        did = next(iter(t.deliveries))
        args = dict(delivery_id=did)
        self.provider.queue = [dict(observations=["simulated"], uncertainty="fixture")]*3
        first = media.inspect(t, args, self.session, t.req["case_id"])
        self.assertEqual(first, media.inspect(t, args, self.session, t.req["case_id"]))
        second = media.inspect(t, dict(args, crop=[0, 0, .5, .5]), self.session, t.req["case_id"])
        self.assertNotEqual(first["observation_key"], second["observation_key"])
        self.session.prompts["media"] += " changed"
        third = media.inspect(t, args, self.session, t.req["case_id"])
        self.assertNotEqual(first["observation_key"], third["observation_key"])
        self.assertEqual(len(self.provider.requests), 3)

    def test_video(self):
        t = CaseTools(self.archive, "case_216")
        entries = [t.segments(i) for i in t.deliveries if t.segments(i)["extent_ms"]]
        self.assertEqual(entries[0]["assets"], entries[1]["assets"])
        for item in entries:
            start, end = item["extent_ms"]
            path = self.archive.root / item["assets"][0]
            meta, parts = media.extract(path, [start, end], frames=3, audio=True)
            self.assertEqual(len(meta["frame_ms"]), 3)
            self.assertTrue(all(start <= v < end for v in meta["frame_ms"]))
            self.assertTrue(start <= meta["audio_ms"][0] < meta["audio_ms"][1] <= end)
            with wav_open(io.BytesIO(parts[-1]["bytes"])) as audio:
                self.assertEqual(audio.getframerate(), 16000)
            with self.assertRaises(ValueError):
                media.extract(path, [start, end], end_ms=end+10)
        with self.assertRaises(ValueError):
            media.extract(path, None, start_ms=100000)
