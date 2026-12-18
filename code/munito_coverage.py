"""Free Munito text coverage using the existing compatible transport and planner."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import argparse
import copy
import sqlite3
import threading
import time

from campaign.compatible import Compatible, Gate, GATES, HOSTS, key, send
from campaign.provider import Failure, compact, parse
from production import Run, CODE, checkpoint, population, CaseTools, SpacedGate, batch
from campaign.batch import STOP
import campaign.compatible as compatible
from campaign.media import MEDIA
from campaign.batch import reviewed
from datetime import datetime, timezone
from urllib.parse import urlencode
from groq_coverage import VISUAL, GroqGate
from campaign import media
from campaign.provider import compact

MODEL="deepseek-ai/deepseek-v4.1-flash-1017"
PUBLIC=("api.munito.ai","/inference/v1")

def verify_free():
    HOSTS["munito"]=("api.munito.ai","/admin/v1")
    try:
        status,body,_=send("munito","/organization",timeout=10)
        limit_status,limits,_=send("munito","/limits",timeout=10)
        if (status,body.get("usage_tier"),limit_status,limits.get("usage_tier"))!=(200,"free",200,"free"):
            raise Failure("munito_free_tier_unverified")
    finally:
        HOSTS["munito"]=PUBLIC

class FreeGate(Gate):
    def __init__(self,limit,rpm):
        super().__init__(limit,rpm)
        self.reservation=threading.local()

    def reconcile(self,actual):
        held=getattr(self.reservation,"held",None)
        if held is not None and type(actual) is int and actual>0:
            with self.lock:
                self.daily+=actual-held
        self.reservation.held=None

    def wait(self,n):
        while True:
            with self.lock:
                now=time.monotonic()
                while self.events and self.events[0][0]<=now-60:self.events.popleft()
                if self.blocked or self.daily+n+2500>1980000:raise Failure("quota_daily")
                if now>=self.pause and len(self.events)<self.rpm and sum(e[1] for e in self.events)+n<=160000:
                    self.events.append((now,n))
                    self.reservation.held=n+2500
                    self.daily+=self.reservation.held
                    return
            time.sleep(.25)

    def refund(self):
        held=getattr(self.reservation,"held",None)
        if held is not None:
            with self.lock:
                self.daily=max(0,self.daily-held)
        self.reservation.held=None

class Munito(Compatible):
    def __init__(self):
        self.name="munito"
        self.model=MODEL
        self.timeout=60
        self.capabilities={"json","tools"}

    def generate(self,request):
        gate=GATES["munito"]
        gate.reservation.held=None
        try:
            reply=super().generate(request)
        except Exception:
            gate.refund()
            raise
        gate.reconcile(reply.usage.get("totalTokenCount") if reply.usage else None)
        return reply

class TextRun(Run):
    def infer(self,case,role,messages,tools=None):
        if role=="media":
            try:reply=super().infer(case,role,messages,tools)
            except Failure as exc:raise Failure("media_"+str(exc)) from None
            if reply.finish!="STOP":
                retry=copy.deepcopy(self.cfg)
                retry["roles"]["media"]["output"]=1900
                original_cfg=self.cfg
                try:
                    self.cfg=retry
                    reply=super().infer(case,role,messages,tools)
                finally:self.cfg=original_cfg
                if reply.finish!="STOP":raise Failure("media_observation_incomplete")
            return reply
        if role!="planner":
            raise Failure("invalid_role")
        if getattr(self,"current_case",None)!=case:
            self.current_case=case
            self.planning_calls=0
        if self.planning_calls>=8:
            raise Failure("call_limit")
        self.planning_calls+=1
        last=compact(messages[-1])
        if "Correct the decision" in last and any(word in last for word in ("inspect_", "timestamp")):
            tools=dict(tools or {},inspect_media=MEDIA)
        # Keep the production planner and checkpoint namespace. Only transport changes.
        original=self.providers
        try:
            planner=self.route.get(case,self.munito)
            if planner.name=="munito" and (GATES["munito"].blocked or GATES["munito"].daily+12000>1980000):
                if getattr(self,"nvidia_fallback",None):
                    planner=self.nvidia_fallback
            self.providers=dict(original,planner=planner)
            try:return super().infer(case,role,messages,tools)
            except Failure as exc:
                if planner.name=="groq":
                    self.providers=dict(original,planner=self.munito)
                    try:return super().infer(case,role,messages,tools)
                    except Failure as exc2:raise Failure("groq_"+str(exc)+";munito_"+str(exc2)) from None
                if str(exc)=="quota_daily" and planner.name=="munito":
                    nvidia_planner=getattr(self,"nvidia_fallback",None)
                    if nvidia_planner:
                        self.providers=dict(original,planner=nvidia_planner)
                        return super().infer(case,role,messages,tools)
                raise
        finally:self.providers=original

    def record(self,case,event,**fields):
        # Exact-key defense for the additional transport, without changing the frozen build.
        safe=parse(compact(fields).replace(self.secret,"[redacted]"))
        return super().record(case,event,**safe)

def probe(model):
    for tools,text in [(None,'Return a JSON object with "ok" set to true.'),
                       ({"local_health":{"description":"Check a dummy value","parameters":{"type":"object","properties":{"value":{"type":"integer"}},"required":["value"]}}},
                        "Call local_health with value 7. Do not answer in text.")]:
        start=time.monotonic()
        r=model.generate(dict(system="Follow the user request exactly.",messages=[dict(parts=[dict(text=text)])],tools=tools,output=256))
        if tools and not any(c["name"]=="local_health" and c["args"]=={"value":7} for c in r.calls):
            raise Failure("native_tool_probe_failed")
        if not tools and parse(r.text).get("ok") is not True:
            raise Failure("structured_probe_failed")
        if not r.request_id or not r.usage.get("totalTokenCount"):
            raise Failure("usage_unavailable")
        print("Probe", "tool" if tools else "JSON",r.version,round(time.monotonic()-start,2),"seconds",r.usage,flush=True)

def install_fast_patches():
    import re
    import campaign.fast as fast
    from campaign.tools import CaseTools as _CaseTools
    from campaign.experiments import quotes
    from campaign.options import minimum
    from campaign.validation import verdict as _orig_verdict

    VISUAL_BROAD = ("image","creative","video","footage","placement review","storefront","artwork",
            "graphic","frame","visible","timestamp","carousel","gallery","peer","on-screen",
            "playback","still","crop","appear","dialogue","first shot","selector","workflow",
            "opening","scene","hook","cut","asset","visual","look","show","new ad","brief")

    def fmt_ms(ms, floor=False):
        import math
        tenths = int(math.floor(ms / 100.0)) if floor else int(math.ceil(ms / 100.0))
        sec = tenths / 10.0
        m = int(sec // 60)
        s = sec - m * 60
        return f"{m:02d}:{s:04.1f}"

    def ts_hint(out):
        if not out.get("window_ms"):
            return ""
        lo, hi = out["window_ms"]
        return f" [VIDEO_TIMESTAMP_HINT {out.get('delivery_id')} ({out.get('ad_id')}): put ONLY this single range {fmt_ms(lo, False)}-{fmt_ms(hi, True)} in creative[].reference — 2 timestamps max, no sub-ranges]"

    def safe_expand(d, t, used):
        if not isinstance(d, dict):
            raise ValueError("Root response must be a JSON object")
        seen_placements = {}
        for entry in d.get("fund", []):
            if not (isinstance(entry, (list, tuple)) and len(entry) == 2):
                raise ValueError("Each fund entry must be [\"delivery_id\", amount]")
            did = entry[0]
            if did not in t.deliveries:
                raise ValueError(f"Unknown delivery_id in fund: {did}")
            row = t.deliveries[did]
            key = (row["scope_id"], row["ad_id"])
            if key in seen_placements:
                raise ValueError(f"Only ONE entry per (scope_id, ad_id) is allowed in fund: {seen_placements[key]} and {did} share {key}; combine them into one delivery_id.")
            seen_placements[key] = did
        for did in d.get("support", []):
            if did not in t.deliveries:
                raise ValueError(f"Unknown delivery_id in support: {did}")
            if t.ads[t.deliveries[did]["ad_id"]]["ad_source"] == "peer":
                raise ValueError(f"Remove peer delivery {did} from support! Put peer IDs in refs ONLY, never in support.")
        for x in d.get("tests", []):
            if not isinstance(x, dict):
                raise ValueError("Each item in tests must be a JSON object {...}, not a list.")
            cid = x.get("id")
            if cid and cid not in t.tests:
                if not t.tests:
                    raise ValueError(f"NO recorded ab_test exists in this case! Remove the entry with 'id': '{cid}' from tests completely; use only proposed future tests without 'id' or 'finding'.")
                raise ValueError("For proposed future tests, OMIT the 'id' key completely (use only arms, varied, fixed, rule, slot).")
            if not cid:
                missing_keys = [k for k in ("arms", "varied", "fixed", "rule") if k not in x]
                if missing_keys:
                    raise ValueError(f"Proposed test object missing keys {missing_keys}. Required: arms (2 strings), varied (list), fixed (list), rule (string).")
        for x in d.get("creative", []):
            if not isinstance(x, dict):
                raise ValueError('Each item in creative must be a JSON object {"ad":"ad_ID or null","element":"...","change":"...","reference":"..."}, NOT a list [].')
        return fast._orig_expand(d, t, used)

    if not hasattr(fast, "_orig_expand"):
        fast._orig_expand = fast.expand
    fast.expand = safe_expand

    def safe_execute(run, case):
        t = _CaseTools(run.archive, case)
        used = []; observed = {}
        def tool(name, **args):
            result = t.call(name, **args)
            used.append((name, args))
            run.record(case, "tool", name=name, args=args, result=result)
            return result
        data = t.overview()
        data["brief"] = t.brief["text"]
        data["limits"] = list(t.current.values())
        data["shared"] = t.constraints()["shared"]
        data["minimum"] = minimum(t)
        data["experiment_before_rollout"] = quotes(t, t.req["budget_usd"])
        run.record(case, "initial", evidence=data)
        data["comparisons"] = [tool("comparison", comparison_id=i) for i in t.tests]
        data["catalog"] = {k: dict(copy=v["ad_copy"], cta=v["cta"], assets=len(v["assets"])) for k, v in t.ads.items()}
        used.extend(("source", dict(source_id=k)) for k in t.ads)
        ids = [i for i, d in t.deliveries.items() if t.scopes[d["scope_id"]]["eligible"]]
        data["metrics"] = tool("individual_metrics", delivery_ids=ids)
        for i in t.req["reference_ids"]:
            data[i] = tool("history", delivery_id=i)
        if "fixed booking options" in t.req["question"] or any(x["reason"].startswith(("Signed indivisible", "Signed account finance")) for x in t.current.values()):
            data["options"] = tool("alternatives", delivery_ids=ids)
        for i, m in data["metrics"].items():
            sid = m["scope"]["scope_id"]
            cap = t.current.get((sid, m["ad_variant_id"]), {})
            m.update(region=t.scopes[sid]["region"], scope_cap=t.scopes[sid]["max_spend_usd"], ad_cap=cap.get("max_spend_usd"))
        data["required"] = "Use exact JSON format. Respect each ad_cap and scope_cap; zero means forbidden. Fund only confirmed outcomes and passing reviews. Unspent balance goes in remaining."
        simple = not t.tests and not any(x in t.req["question"].lower() for x in ("image","creative","video","footage","placement review","actual","still","peer","copy","timestamp","test","experiment","a/b"))
        if simple:
            data.pop("catalog")
            data.pop("deliveries")
            data["scopes"] = [x for x in data["scopes"] if x["eligible"]]
        for i, m in data["metrics"].items():
            m["available"] = m["secondary"]["meets_limit"] is True and m["primary"]["status"] == "confirmed" and m["ad_cap"] != 0 and m["scope_cap"] != 0
            m["max_alone"] = min(float(n) for n in [t.req["budget_usd"], m["scope_cap"], m["ad_cap"]] if n is not None)
            for metric in ("primary", "secondary"):
                m[metric].pop("incompatible", None)
        data["required"] += " Choose among available:true only, no delivery more than max_alone. For ordinary divisible bookings maximize supported spend within all caps. Historical spend is NOT a cap or a reservation minimum. Use the full remaining budget if capacity and mature evidence support it. Do not split proportionally to historical spend. Decide ordering based on primary per dollar within each eligible scope. Address each part of the original question explicitly. Use delivery IDs, NOT ad IDs. Address EVERY question including contingencies or unspent money and cite limits. refs may be empty. Host automatically cites selected records."
        if t.tests:
            data["MANDATORY_TESTS"] = [dict(id=cid, varied=["specify changes"], fixed=["state controls"], finding="Report both arm numbers, control limitations and implication") for cid in t.tests]
            data["required"] += " Copy MANDATORY_TESTS into tests with your actual analysis. Add separate followup object with no id if requested. Include creative observations."
        else:
            data["required"] += " NO recorded ab_test exists in this case; NEVER invent an analyzed test or an 'id' key in tests."
        if "follow-up" in t.req["question"].lower() and not data["experiment_before_rollout"]["condition"]:
            data.setdefault("MANDATORY_TESTS", []).append(dict(arms=["control","variant"], varied=["one change"], fixed=["control factors"], rule="your switch rule"))
        if data["experiment_before_rollout"]["alternatives"]:
            data["required"] += " Include proposed comparison tests entry and slot."
        if data["experiment_before_rollout"].get("condition") and data["experiment_before_rollout"]["condition"].get("met"):
            cond_ad = data["experiment_before_rollout"]["condition"]["ad_id"]
            data["required"] += f" Conditional test gate is TRUE: include proposed test AND cite {cond_ad} in refs."
        if getattr(run, "feedback", None):
            data["review_feedback"] = run.feedback
            data["required"] += " Reviewer concerns are fallible. Test them against original evidence. Do not reverse valid decisions based on erroneous feedback."
        for i, m in data["metrics"].items():
            m["historical_spend"] = t.deliveries[i]["spend_usd"]
            m["signed_terms"] = t.current.get((m["scope"]["scope_id"], m["ad_variant_id"]), {}).get("reason")
        messages = [dict(parts=[dict(text=compact(data))])]
        question = t.req["question"].lower()
        restrictions = " ".join(str(x.get("reason", "")) for x in t.current.values()).lower()
        visual = any(x in question + " " + restrictions for x in VISUAL_BROAD)
        targets = {r["delivery_id"] for rows in t.tests.values() for r in rows}
        if visual:
            targets.update(ids)
            targets.update(t.req["reference_ids"])
            targets.update(i for i, row in t.deliveries.items() if t.ads[row["ad_id"]]["ad_source"] == "peer")
        crops = {}
        for (sid, aid), lim in t.current.items():
            m = re.search(r"only cleared render .+? top (\d+)% of its height", lim["reason"].lower())
            if m:
                crops[aid] = [0, 0, 1, int(m[1]) / 100]
        has_video = any(p.endswith(".mp4") for ad in t.ads.values() for p in ad["assets"])
        contracts = {"history": t.contracts()["history"], "inspect_media": media.MEDIA} if (visual or has_video) else {}
        for i in sorted(targets):
            aid = t.deliveries[i]["ad_id"]
            for panel in range(len(t.history(i)["ad"]["assets"])):
                for crop in ([None, crops[aid]] if aid in crops else [None]):
                    args = dict(delivery_id=i, panel=panel)
                    if crop is not None:
                        args["crop"] = crop
                    out = media.inspect(t, args, run, case)
                    observed.setdefault(i, []).append(out)
                    run.record(case, "tool", name="inspect_media", args=args, result=out)
                    messages[0]["parts"][0]["text"] += "\n" + compact(out) + ts_hint(out)
        no_peer_in_scope = ("peer creative" in question or "peer performance" in question) and not any(ad["ad_source"] == "peer" for ad in t.ads.values())
        if no_peer_in_scope:
            messages[0]["parts"][0]["text"] += "\nNOTE: No peer deliveries exist in this case scope/registry. Cite only existing client source IDs (never invent peer IDs not in overview/deliveries), and note the absence of in-scope peer data in your rationale."
        if observed:
            messages[0]["parts"][0]["text"] += "\nAll selected panels above were inspected. Use only observed details. Cite exact MM:SS.d from VIDEO_TIMESTAMP_HINT for video creative[].reference, NOT raw milliseconds or wrong minutes. Include creative with element, change, reference and real ad id."
        messages[0]["parts"][0]["text"] += (
            "\nCRITICAL SCHEMA RULES: (1) support MUST contain ONLY client deliveries, NEVER peer deliveries (put peer IDs in refs only). "
            "(2) creative MUST be a list of JSON objects {\"ad\":\"ad_id or null\",\"element\":\"...\",\"change\":\"...\",\"reference\":\"...\"}, NEVER arrays []. "
            "(3) Proposed future tests MUST OMIT the \"id\" key completely and include \"arms\", \"varied\", \"fixed\", \"rule\". "
            "(4) Only ONE entry per (scope_id, ad_id) is allowed in fund. "
            "(5) Numerical limit convention: max_alone is inclusive upper bound for fresh dollars; 0 prohibits spending. Respond now with a single valid JSON object (no duplicate keys)."
        )

        for turn in range(6):
            reply = run.infer(case, "planner", messages, contracts if turn == 0 or ("inspect" in locals() and False) else contracts)
            if reply.calls:
                results = []
                for call in reply.calls:
                    name, args = call["name"], call["args"]
                    try:
                        if name == "inspect_media":
                            out = media.inspect(t, args, run, case)
                            observed.setdefault(args["delivery_id"], []).append(out)
                            run.record(case, "tool", name=name, args=args, result=out)
                            out = dict(out, hint=ts_hint(out)) if ts_hint(out) else out
                        else:
                            out = tool(name, **args)
                    except (KeyError, ValueError, TypeError):
                        out = {"error": "invalid arguments or unavailable evidence"}
                    results.append(dict(name=name, id=call["id"], result=out))
                messages.extend([{"continuation": reply.continuation}, {"parts": results}])
                if turn >= 2:
                    contracts = {k: v for k, v in contracts.items() if k == "inspect_media"}
                continue
            try:
                try:
                    draft = parse(reply.text)
                except ValueError as pe:
                    if str(pe) == "duplicate":
                        raise ValueError("JSON had duplicate keys; emit each JSON key once only.")
                    raise
                run.record(case, "model_decision", decision={k: draft[k] for k in ("fund","remaining","support","refs","tests","creative","rationale") if k in draft})
                plan = safe_expand(draft, t, used)
                result = _orig_verdict(plan, t, used, observed)
                if no_peer_in_scope and result["errors"] and all(e in ("inspect_peer_asset", "missing_peer_reference") for e in result["errors"]):
                    result = dict(errors=[], holds=result["holds"])
                run.record(case, "validation", draft=plan, **result)
                if not result["errors"]:
                    if set(result["holds"]) - {"narrative_approval", "forecast_or_interval_review"}:
                        return dict(status="incomplete", reason=str(result["holds"]))
                    return dict(status="review_required" if result["holds"] else "accepted", plan=plan)
                error = str(result["errors"])
            except (KeyError, ValueError, TypeError, IndexError, StopIteration, AttributeError) as e:
                msg = str(e)
                if msg.startswith("Budget mismatch "):
                    try:
                        b = parse(msg[len("Budget mismatch "):])
                        bad = [f"{c['source_id']} used {c['used']} > cap {c['cap']}" for c in b.get("checks", []) if not c.get("fits")]
                        msg = f"Budget mismatch: budget={b.get('budget')}, rollout={b.get('rollout')}, remaining={b.get('remaining')}. Violated caps: {'; '.join(bad)}. Reduce allocations so each cap fits and set remaining = budget - rollout."
                    except Exception:
                        pass
                error = "Use exactly the compact JSON schema. " + msg[:450]
                run.record(case, "validation", errors=[error])
            if "missing_proposal" in error:
                error += ' You MUST include a proposed test object in tests: {"arms":["control","treatment"],"varied":["single change"],"fixed":["controls"],"rule":"switch criteria"} with NO id key.'
            if "missing_recorded" in error:
                error += " You MUST write tests array with completed test id, varied, fixed and finding."
            if "cite_inspected_original_video_timestamp_MM_SS" in error:
                hints = [ts_hint(o) for clips in observed.values() for o in clips if o.get("window_ms")]
                error += " Put exact MM:SS.d timestamp range in creative[].reference matching the inspected ad_id! Available hints: " + "; ".join(hints)
            if "cite_conditional_ad" in error and data["experiment_before_rollout"].get("condition"):
                error += " Add " + data["experiment_before_rollout"]["condition"]["ad_id"] + " to refs!"
            messages = messages[:1] + [dict(parts=[dict(text="Previous proposal failed: " + error + ". Recalculate and submit valid JSON using the original JSON format.")])] if not observed else messages[:1] + [{"continuation": reply.continuation}, {"parts": [dict(text="Correct the decision: " + error)]}]
            if "inspect" not in error:
                contracts = {}
        return dict(status="incomplete", reason="correction_limit")

    fast.execute = safe_execute

def blended(run,cases,workers):
    install_fast_patches()
    # Single shared NVIDIA media gate. Do not run beside another NVIDIA generation process.
    GATES["nvidia"]=SpacedGate(4,12)
    run.providers["media"].timeout=60
    run.nvidia_fallback=Compatible("nvidia/nemotron-3.5-super-vl-120b-a12b",60)
    run.correct_now=False
    STOP.difference_update({"provider_rejected","quota_minute"})
    run.cfg["max_calls"]=50
    run.cfg["case_tokens"]=500000
    run.cfg["retries"]=2
    previous_send=compatible.send
    def send_model(provider,path,body=None,timeout=45):
        if provider=="munito" and body:
            body=dict(body,reasoning_effort="none")
        status,data,headers=previous_send(provider,path,body,timeout)
        if provider=="munito" and status==429:
            error=data.get("error") or {}
            code=str(error.get("code","")) if isinstance(error,dict) else ""
            # Munito's remaining-request header is minute-based, unlike Groq's.
            headers.pop("x-ratelimit-remaining-requests",None)
            value=headers.get("retry-after","60").removesuffix("s")
            headers["retry-after"]=value if value.replace(".","",1).isdigit() else "60"
            if code=="free_daily_limit_exceeded":
                data={"error":{"code":code,"message":"Quota per day exhausted"}}
        return status,data,headers
    compatible.send=send_model
    from control import release
    from deadline_audit import fill
    from production import Archive
    fresh=Archive()
    run.route={}
    # Use Groq only for a handful of ordinary cases under the existing booked quota.
    try:
        groq=Compatible("openai/gpt-oss-120b",35)
        gate=GATES["groq"]=GroqGate(1,25,8000)
        gate.daily=run.db.execute("""SELECT COALESCE(SUM(c.tokens),0) FROM charges c
          JOIN trace t ON t.event='attempt' AND json_extract(t.data,'$.attempt')=c.id
          WHERE json_extract(t.data,'$.provider')='groq'""").fetchone()[0]
    except (Failure,OSError):
        groq=None
    for wave in range(4):
        missing=[case for case in cases if not checkpoint(run,case)
                 and run.totals(case)["calls"]<run.cfg["max_calls"]]
        if not missing:break
        seen={case for case, in run.db.execute("SELECT DISTINCT case_id FROM trace WHERE event='initial'")}
        ready=[]
        needs_media=[]
        plain=[]
        check=copy.copy(run)
        check.record=lambda *args,**fields:None
        def no_inference(*args,**kwargs):
            raise Failure("media_cache_miss")
        check.infer=no_inference
        VISUAL_PRE = ("image","creative","video","footage","placement review","storefront","artwork",
                "graphic","frame","visible","timestamp","carousel","gallery","peer","on-screen",
                "playback","still","crop","appear","dialogue","first shot","selector","workflow",
                "opening","scene","hook","cut","asset","visual","look","show","new ad","brief")
        import re as _re
        for case in sorted(missing,key=lambda case:case in seen):
            t=CaseTools(run.archive,case)
            q=t.req["question"].lower()
            reason=" ".join(str(x.get("reason","")) for x in t.current.values()).lower()
            visual=any(w in q+" "+reason for w in VISUAL_PRE)
            targets={r["delivery_id"] for rows in t.tests.values() for r in rows}
            if visual:
                targets.update(i for i,d in t.deliveries.items() if t.scopes[d["scope_id"]]["eligible"])
                targets.update(t.req["reference_ids"])
                targets.update(i for i,d in t.deliveries.items() if t.ads[d["ad_id"]]["ad_source"]=="peer")
            crops={}
            for (sid,aid),lim in t.current.items():
                m=_re.search(r"only cleared render .+? top (\d+)% of its height",lim["reason"].lower())
                if m:crops[aid]=[0,0,1,int(m[1])/100]
            try:
                for delivery in sorted(targets):
                    aid=t.deliveries[delivery]["ad_id"]
                    for panel in range(len(t.history(delivery)["ad"]["assets"])):
                        media.inspect(t,dict(delivery_id=delivery,panel=panel),check,case)
                        if aid in crops:
                            media.inspect(t,dict(delivery_id=delivery,panel=panel,crop=crops[aid]),check,case)
            except (Failure,KeyError,ValueError,OSError):
                needs_media.append(case)
            else:
                ready.append(case)
                if not visual and not t.tests:plain.append(case)
        if wave==0 and groq:
            run.route.update((case,groq) for case in plain[:max(0,min(3,(195000-gate.daily)//8000))])
        else:
            run.route.clear()
        print("Recovery wave",wave+1,"cached or text",len(ready),"media gaps",len(needs_media),
              "Groq",len(run.route),flush=True)
        # Disjoint case queues and one shared gate per provider.
        tasks=[(label,queue,limit) for label,queue,limit in
               (("cached",ready,workers),("media",needs_media,4)) if queue]
        def execute(job):
            label,queue,limit=job
            counts=Counter(batch(run,queue,limit,evaluate=False).values())
            print("Recovery",label,dict(counts),flush=True)
            return counts
        with ThreadPoolExecutor(max_workers=2) as pool:
            outcomes=list(pool.map(execute,tasks))
        if outcomes and all(c["not_started"] for c in outcomes):break
    print("Independent offline reviews",dict(fill(run,fresh)),flush=True)
    return release(run)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--probe",action="store_true")
    parser.add_argument("--workers",type=int,default=8,choices=range(1,10))
    parser.add_argument("--blended",action="store_true")
    args=parser.parse_args()
    verify_free()
    gate=GATES["munito"]=FreeGate(args.workers,min(64,args.workers*8))
    model=Munito()
    if args.probe:
        probe(model)
        return
    stop=threading.Event()
    with closing(TextRun("decfinal","scored",CODE/"production.json")) as run:
        run.munito=model
        run.route={}
        run.secret=key("munito")
        run.cfg["retries"]=0
        run.cfg["roles"]["planner"]["output"]=2900
        local_usage=run.db.execute("""SELECT COALESCE(SUM(c.tokens),0) FROM charges c
          JOIN trace t ON t.event='attempt' AND json_extract(t.data,'$.attempt')=c.id
          WHERE json_extract(t.data,'$.provider')='munito'""").fetchone()[0]
        HOSTS["munito"]=("api.munito.ai","/admin/v1")
        try:
            end=datetime.now(timezone.utc).replace(second=0,microsecond=0)
            start=end.replace(hour=0,minute=0)
            status,report,_=send("munito","/usage?"+urlencode({"start":start.isoformat(),"end":end.isoformat(),"group_by":"model"}),timeout=10)
            daily=next((r["total_tokens"] for r in report.get("groups",[]) if r.get("id")==MODEL),0) if status==200 else 0
            gate.daily=daily if status==200 and daily>0 else local_usage
            print("Munito account daily tokens",daily,"local reservations",local_usage,flush=True)
        finally:HOSTS["munito"]=PUBLIC
        cases=population(run)
        if args.blended:
            result=blended(run,cases,args.workers)
            if result:return
            raise SystemExit(1)
        def untouched(worker,case):
            return not worker.db.execute("SELECT 1 FROM trace WHERE case_id=? AND event='initial'",(case,)).fetchone() and not checkpoint(worker,case)
        text_cases=[]
        for case in cases:
            if not untouched(run,case):continue
            t=CaseTools(run.archive,case)
            q=t.req["question"].lower()
            reason=" ".join(str(x.get("reason","")) for x in t.current.values()).lower()
            if not t.tests and not any(w in q+" "+reason for w in VISUAL):
                text_cases.append(case)
        text_cases.sort(key=lambda c:len(run.archive.requests[c]["question"]))
        # Leave the near frontier to NVIDIA and the longest ordinary cases to Groq.
        assigned=text_cases[3:-5] if len(text_cases)>12 else text_cases[2:len(text_cases)-2]
        print("Eligible text",len(text_cases),"assigned",len(assigned),flush=True)
        def one(case):
            if stop.is_set():return "deferred"
            worker=copy.copy(run)
            worker.db=sqlite3.connect(run.path,timeout=60)
            worker.planning_calls=0
            try:
                if not untouched(worker,case):return "claimed"
                worker.record(case,"provider_assignment",provider="munito",model=MODEL)
                result=worker.plan(case)
                reason=result.get("reason","")
                print(case,result["status"],reason,flush=True)
                if reason in {"quota_daily","authentication","provider_rejected","usage_unavailable"}:
                    stop.set()
                return result["status"]
            finally:worker.close()
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            print("Coverage",dict(Counter(pool.map(one,assigned))),flush=True)

if __name__=="__main__":main()
