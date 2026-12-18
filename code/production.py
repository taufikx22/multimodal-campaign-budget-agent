"""Two waves of genuine inference. Keep verified results when changing only generation settings."""
import argparse
import json
from contextlib import closing
from collections import Counter
from pathlib import Path
from campaign.runtime import Run as BaseRun,CODE
from campaign.provider import compact,parse
from campaign.media import digest
from campaign.batch import batch,checkpoint,reviewed,population,export
from campaign.tools import CaseTools
from evaluation.audit import audit
from evaluation.reports import reports
from campaign.store import Archive

from campaign.provider import Failure
from campaign.batch import STOP
from campaign.compatible import GATES, Gate
from concurrent.futures import ThreadPoolExecutor
import copy
import time
from evaluation.review import review

class SpacedGate(Gate):
    """Space dispatches after cooldown instead of releasing all waiting workers."""
    def wait(self, tokens):
        while True:
            with self.lock:
                now=time.monotonic()
                if self.blocked:
                    raise Failure("quota_daily")
                while self.events and self.events[0][0]<=now-60:
                    self.events.popleft()
                next_dispatch=self.events[-1][0]+60/self.rpm if self.events else now
                ready=max(self.pause,next_dispatch)
                if len(self.events)>=self.rpm:
                    ready=max(ready,self.events[0][0]+60)
                if now>=ready:
                    self.events.append((now,tokens))
                    self.daily+=tokens
                    return
            time.sleep(min(max(ready-now,.05),.5))

class Run(BaseRun):
    def infer(self,case,role,messages,tools=None):
        if role=="planner" and self.cfg["roles"]["planner"]["output"]==3000 and not tools and len(messages)==1:
            try:request=parse(messages[0]["parts"][0]["text"].split("\n",1)[0])
            except (ValueError,KeyError,TypeError):request={"catalog":True}
            if (not request.get("comparisons") and "options" not in request
                    and not request.get("experiment_before_rollout",{}).get("alternatives")
                    and "catalog" not in request):
                self.cfg=copy.deepcopy(self.cfg)
                self.cfg["roles"]["planner"]["output"]=2800
        # Split large image requests without dropping original frames or context.
        if role=="visual_review":
            parts=messages[0]["parts"]
            images=sum("bytes" in x for x in parts)
            if images>10:
                groups=[]
                for part in parts[1:-1]:
                    if "text" in part:groups.append([])
                    groups[-1].append(part)
                assessments=[]
                chunks=[]
                for group in groups:
                    if not chunks or sum("bytes" in x for x in chunks[-1]+group)>10:chunks.append([])
                    chunks[-1].extend(group)
                for group in chunks:
                    prompt="Inspect ONLY these original frames and panels against the proposal. Return JSON with delivery IDs, observed details and timestamps, unsupported visual claims, uncertainty. Other panels are checked separately. No final verdict."
                    result=super().infer(case,role,[dict(parts=[parts[0],*group,dict(text=prompt)])])
                    if result.finish!="STOP":raise Failure("invalid_response")
                    assessment=parse(result.text)
                    assessments.append(assessment)
                    self.record(case,"visual_audit",assessment=assessment)
                messages=[dict(parts=[parts[0],dict(text="Independent visual findings from all original panels: "+compact(assessments)),parts[-1]])]
                role="reviewer"
        return super().infer(case,role,messages,tools)

def preserve(run,fresh):
    # A local, signed-off dependency manifest identifies the exact old and new builds.
    manifest=run.path.parent/"compatible_builds.json"
    if not manifest.exists():return
    versions=parse(manifest.read_text())
    if versions["target"]!=run.version:return
    for case in population(run):
        if checkpoint(run,case):continue
        old=versions["previous"]
        key=digest(compact([old,run.archive.requests[case]]).encode())
        data=run.db.execute("SELECT data FROM completed WHERE id=?",(key,)).fetchone()
        if not data:continue
        plan=parse(data[0])["plan"]
        rid=digest(compact([key,plan]).encode())
        record=run.db.execute("SELECT data FROM reviews WHERE id=?",(rid,)).fetchone()
        if not record or parse(record[0])["verdict"]!="pass":continue
        if audit(CaseTools(fresh,case),plan):continue
        if not run.db.execute("SELECT 1 FROM trace WHERE case_id=? AND version=? AND event='response'",(case,old)).fetchone():continue
        new=run.checkpoint(case)
        with run.db:
            run.db.execute("INSERT INTO completed VALUES(?,?)",(new,data[0]))
            run.db.execute("INSERT INTO reviews VALUES(?,?)",(digest(compact([new,plan]).encode()),record[0]))
        run.record(case,"reuse_verified",previous=old,review_key=rid)
    # The decoded content, model, sampling and observation prompt are unchanged.
    for raw, in run.db.execute("SELECT data FROM trace WHERE version=? AND event='media_cache'",(versions["previous"],)).fetchall():
        d=parse(raw)
        obs=run.cached(d["key"])
        if obs:
            ident=d["identity"]
            ident["version"]=run.version
            run.cache(digest(compact(ident).encode()),obs)

def pending(run):
    result=[]
    for case in population(run):
        item=checkpoint(run,case)
        check=reviewed(run,case,item["plan"]) if item else None
        if not check or check["verdict"]!="pass":result.append(case)
    return result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--run-id",required=True)
    parser.add_argument("--workers",type=int,default=8)
    parser.add_argument("--enable-inference",action="store_true",required=True)
    parser.add_argument("--export",action="store_true")
    args=parser.parse_args()
    with closing(Run(args.run_id,"scored",CODE/"production.json")) as run:
        preserve(run,Archive())
        # The previous run saturated NVIDIA and triggered repeated provider cooldowns.
        GATES["nvidia"]=SpacedGate(6,8)
        for model in run.providers.values():
            model.timeout=55
        run.cfg["retries"]=0
        # Rejected payloads are case-local. Authentication and quota still stop the run.
        STOP.difference_update({"provider_rejected","quota_minute"})
        prior={k for k, in run.db.execute("SELECT DISTINCT case_id FROM trace WHERE event='initial'")}
        for wave in range(4):
            run.correct_now=False
            cases=[case for case in pending(run) if run.totals(case)["calls"]<run.cfg["max_calls"]
                   and ((wave==0 and case not in prior) or (wave==1 and case in prior and not checkpoint(run,case)) or (wave==2 and not checkpoint(run,case)) or (wave==3 and checkpoint(run,case)))]
            if not cases:continue
            if wave==3:
                from deadline_audit import fill
                counts=fill(run,Archive())
            else:
                counts=Counter(batch(run,cases,args.workers,evaluate=False).values())
            print(wave,dict(counts),run.totals(),flush=True)
            if counts["not_started"]:return 1
        remaining=pending(run)
        if args.export:
            from control import release
            if release(run):return 0
        print("Unresolved",len(remaining),flush=True)
        return int(bool(remaining))

if __name__=="__main__":raise SystemExit(main())
