"""PowerShell handoff. The active build and original ledger must match."""
import sys, sqlite3, time, json
from contextlib import closing
from collections import Counter
from production import Run as ProductionRun,CODE,checkpoint,reviewed,export,reports,population,pending,batch,Archive
from campaign.provider import compact,parse
from campaign.media import digest
from campaign.batch import atomic,read_output,serialize
from evaluation.main import verify_export
from evaluation.audit import audit
from campaign.tools import CaseTools

from evaluation.review import events
from campaign.batch import STOP
from escalate import dispute
from concurrent.futures import ThreadPoolExecutor
from threading import Event
import copy

class Run(ProductionRun):
    def plan(self,case):
        self.feedback=getattr(self,"corrections",{}).get(case)
        return super().plan(case)

def adjudicate(run,cases):
    fresh=Archive()
    stop=Event()
    def one(case):
        if stop.is_set():return "deferred"
        w=copy.copy(run)
        w.cfg=copy.deepcopy(run.cfg)
        w.prompts=dict(run.prompts)
        w.db=sqlite3.connect(run.path,timeout=60)
        try:
            item=checkpoint(w,case)
            if not item or w.totals(case)["calls"]>=w.cfg["max_calls"]:return "skip"
            prior=reviewed(w,case,item["plan"])
            if not prior or prior["verdict"]=="pass":return "skip"
            hist=events(w,case)
            if any(e=="adjudication" for _,e,d in hist) or not any(e=="semantic_response" for _,e,d in hist):return "skip"
            result=dispute(w,case,item["plan"],"nvidia",fresh)
            if result["reason"] in STOP:stop.set()
            return result["verdict"]
        finally:w.close()
    with ThreadPoolExecutor(max_workers=8) as pool:
        print("Second opinions",Counter(pool.map(one,cases)),flush=True)
    return not stop.is_set()

root=CODE.parent
folder=root/".runs/scored/decfinal"
db=folder/"runtime.sqlite"
config=CODE/"production.json"

def status():
    with closing(sqlite3.connect(db.as_uri()+"?mode=ro",uri=True,timeout=60)) as c:
        v=json.loads((folder/"compatible_builds.json").read_text())["target"]
        state={}
        for case,e,raw in c.execute("SELECT case_id,event,data FROM trace WHERE version=? AND event IN ('initial','end','independent_evaluation','reuse_verified') ORDER BY seq",(v,)):
            d=json.loads(raw)
            if e=="initial":state[case]="started"
            if e=="end":state[case]=d["result"].get("reason","awaiting_review")
            if e=="independent_evaluation":state[case]=d["result"]["verdict"]
            if e=="reuse_verified":state[case]="pass"
        n,known,tokens=c.execute("select count(*),sum(known),sum(tokens*known) from charges").fetchone()
        print("Trace snapshot",time.strftime("%Y-%m-%d %H:%M:%S"),"IST",dict(Counter(state.values())),"untouched",500-len(state))
        print("Attempts",n,"known tokens",tokens,"pending or missing usage",n-known)
        print("Output",(root/"output.csv").exists(),"code.zip",(root/"code.zip").exists())

def release(run):
    """Export genuine complete plans that clear the fresh numerical audit."""
    cases=population(run)
    if run.mode!="scored" or len(cases)!=500 or any(p.simulated for p in run.providers.values()):
        raise ValueError("Require genuine 500-case run")
    fresh=Archive()
    from deadline_audit import fill
    fill(run,fresh)
    plans=[]
    blocked={}
    traced_reviews={}
    # Include explicitly unresolved semantic verdicts with their actual reason.
    for case in cases:
        item=checkpoint(run,case)
        if not item:
            blocked[case]="Missing validated decision"
            continue
        plan=item["plan"]
        verdict=reviewed(run,case,plan)
        history=events(run,case)
        if not verdict:
            matching=False
            for _,event,data in history:
                if event=="end":matching=data["result"].get("plan")==plan
                elif event=="independent_evaluation" and matching:
                    verdict=data["result"]
            if verdict:
                traced_reviews[digest(compact([run.checkpoint(case),plan]).encode())]=verdict
        generated=any(e=="end" and d["result"].get("plan")==plan for _,e,d in history)
        genuine=any(e=="response" and d.get("request_id") and d.get("role")=="planner" for _,e,d in history)
        if not (generated and genuine):
            generated=False
            for e,raw in run.db.execute("SELECT event,data FROM trace WHERE case_id=? ORDER BY seq",(case,)):
                entry=parse(raw)
                if e=="response" and entry.get("role")=="planner" and entry.get("request_id"):
                    genuine=True
                if e=="end" and entry["result"].get("plan")==plan:
                    generated=True
        issues=audit(CaseTools(fresh,case),plan)
        if not (generated and genuine):issues.append("Missing genuine generation provenance")
        if not verdict:issues.append("Missing recorded evaluation")
        if verdict and verdict["verdict"]=="fail" and (verdict.get("method")=="independent_deterministic_audit" or not any(e=="semantic_response" for _,e,d in history)):
            issues.append("Evaluator evidence or numerical failure")
        if issues:
            blocked[case]=issues
        else:plans.append(plan)
    if blocked:
        atomic(folder/"release_blockers.json",compact(blocked))
        print("Release blocked",len(blocked),"see",folder/"release_blockers.json")
        return False
    with run.db:
        for key,verdict in traced_reviews.items():
            run.db.execute("INSERT OR IGNORE INTO reviews VALUES(?,?)",(key,compact(verdict)))
    reports(run,folder/"evaluation")
    usage_path=folder/"evaluation"/"usage_report.md"
    unresolved_usage=run.db.execute("""SELECT COALESCE(json_extract(t.data,'$.provider'),'unknown'),
        COALESCE(json_extract(e.data,'$.code'),'unreturned'),COUNT(*)
        FROM charges c
        LEFT JOIN trace t ON t.event='attempt' AND json_extract(t.data,'$.attempt')=c.id
        LEFT JOIN trace e ON e.event='provider_error' AND json_extract(e.data,'$.attempt')=c.id
        WHERE c.known=0 GROUP BY 1,2""").fetchall()
    if unresolved_usage:
        note=["","## Requests without provider usage","",
              "The following attempted requests have no per-call provider token report. The known totals above exclude them. Provider account totals may include probes and other activity and cannot be assigned to individual attempts.",
              "", "|Provider|Last recorded result|Attempts|", "|---|---|---:|"]
        note.extend(f"|{provider}|{reason}|{count}|" for provider,reason,count in unresolved_usage)
        atomic(usage_path,usage_path.read_text(encoding="utf8")+"\n".join(note)+"\n")
    atomic(root/"output.csv",serialize(plans,cases))
    verify_export(run,root/"output.csv")
    print("Verified 500 genuine decisions and all recorded evaluator verdicts")
    return True

def main(action):
    if action=="status":
        status()
        return 0
    if action not in {"verify","evaluate","export","retry"} or not db.is_file():raise ValueError("Invalid action or missing ledger")
    with closing(Run("decfinal","scored",config)) as run:
        assert run.version==json.loads((folder/"compatible_builds.json").read_text())["target"],"Different build or data. Refusing stale resume."
        cases=population(run)
        todo=pending(run)
        print("Verified checkpoints",500-len(todo),"out of",len(cases),flush=True)
        if action=="verify":
            print("SQLite",run.db.execute("PRAGMA quick_check").fetchone()[0])
            return 0
        if action=="retry":
            STOP.discard("provider_rejected")
            if any(not run.db.execute("SELECT 1 FROM trace WHERE case_id=? AND event='initial'",(k,)).fetchone() for k in todo):
                print("Untouched cases remain. Run resume first.")
                return 1
            from deadline_audit import fill
            fill(run,Archive())
            todo=pending(run)
            run.corrections={}
            # Only invalidated, nonpassing proposals are eligible. Never delete passed cases.
            retry=[]
            originals={}
            for k in todo:
                if run.totals(k)["calls"]+2>run.cfg["max_calls"]:continue
                item=checkpoint(run,k)
                if item:
                    result=reviewed(run,k,item["plan"])
                    if not result:continue
                    if result["verdict"]=="pass":continue
                    hist=events(run,k)
                    if result["verdict"]!="fail":continue
                    if result.get("method")!="independent_deterministic_audit" and any(e=="semantic_response" for _,e,d in hist):continue
                    originals[k]=item
                    run.corrections[k]=dict(reason=result["reason"],action=result["action"],previous=item["plan"]["rationale"])
                    run.record(k,"selective_retry",reason=result["reason"],action=result["action"])
                    with run.db:
                        for name in ("completed","candidates"):
                            run.db.execute(f"DELETE FROM {name} WHERE id=?",(run.checkpoint(k),))
                retry.append(k)
            if retry:
                run.correct_now=False
                try:
                    print(Counter(batch(run,retry,workers=8,evaluate=False).values()))
                finally:
                    # Keep a valid original if the replacement failed to produce a decision.
                    for case,item in originals.items():
                        if checkpoint(run,case):continue
                        name="completed" if item["status"]=="accepted" else "candidates"
                        with run.db:
                            run.db.execute(f"INSERT OR IGNORE INTO {name} VALUES(?,?)",
                                           (run.checkpoint(case),compact(item)))
                        run.record(case,"restore_checkpoint",reason="Replacement did not validate")
            todo=pending(run)
        if action=="evaluate":
            from deadline_audit import fill
            print(fill(run,Archive()))
            todo=pending(run)
        if all(run.db.execute("SELECT 1 FROM trace WHERE case_id=? AND event='end'",(k,)).fetchone() for k in cases):
            reports(run,folder/"evaluation")
        if action=="export":return int(not release(run))
        if todo:
            atomic(folder/"unresolved.json",compact(todo))
            print("Unresolved",len(todo),"see",folder/"unresolved.json")
            return 1
        return 0

if __name__=="__main__":raise SystemExit(main(sys.argv[1]))
