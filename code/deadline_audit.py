"""Independent numerical and evidence review without inference."""
from contextlib import closing
from collections import Counter
import argparse
import sqlite3
import time

from production import Run, CODE, Archive, checkpoint, population, reviewed
from campaign.provider import compact
from campaign.media import digest
from campaign.tools import CaseTools
from evaluation.audit import audit
from evaluation.review import evidence, events

def assess(run, case, plan, fresh):
    tools=CaseTools(fresh,case)
    history=events(run,case)
    issues=audit(tools,plan)
    _,_,steps,attached=evidence(tools,history,fresh)
    if not any(event=="end" and row["result"].get("plan")==plan for _,event,row in history):
        issues.append("Decision does not match recorded generation")
    if not any(event=="initial" for _,event,_ in history) or not steps:
        issues.append("Missing retrieval trace")
    if not any(event=="response" and row.get("role")=="planner" and row.get("request_id")
               for _,event,row in history):
        issues.append("Missing genuine planner response")
    for members in tools.tests.values():
        for member in members:
            did=member["delivery_id"]
            if tools.history(did)["ad"]["assets"] and did not in attached:
                issues.append("Missing original comparison media "+did)
    sources=list(dict.fromkeys([case]+[r["source_id"] for r in plan["evidence_refs_json"]
                                   if r["source_id"] in tools.registry.records]))
    return dict(verdict="fail" if issues else "review",
                reason=", ".join(issues) if issues else
                    "Independent numerical and evidence checks passed. Semantic quality, creative interpretation and causal wording were not independently assessed by a model.",
                action="Resolve the failed checks and regenerate" if issues else
                    "Check substantive semantic judgments against the brief and original assets",
                sources=sources, steps=steps, mode=run.mode, case_id=case,
                method="independent_deterministic_audit")

def fill(run,fresh):
    results=Counter()
    for case in population(run):
        item=checkpoint(run,case)
        if not item or reviewed(run,case,item["plan"]):continue
        try:
            result=assess(run,case,item["plan"],fresh)
        except (ValueError,KeyError,TypeError,ArithmeticError,OSError) as exc:
            result=dict(verdict="fail",reason="Independent source verification failed: "+type(exc).__name__,
                        action="Inspect evidence and regenerate",sources=[case],steps=[], mode=run.mode,
                        case_id=case,method="independent_deterministic_audit")
        key=digest(compact([run.checkpoint(case),item["plan"]]).encode())
        with run.db:
            if run.db.execute("INSERT OR IGNORE INTO reviews VALUES(?,?)",(key,compact(result))).rowcount:
                run.record(case,"independent_evaluation",result=result)
                results[result["verdict"]]+=1
    return results

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--watch-seconds",type=int,default=0)
    args=parser.parse_args()
    end=time.monotonic()+max(0,args.watch_seconds)
    with closing(Run("decfinal","scored",CODE/"production.json")) as run:
        fresh=Archive()
        while True:
            try:
                results=fill(run,fresh)
                if results:print("Independent offline reviews",dict(results),flush=True)
            except sqlite3.OperationalError as exc:
                if "locked" not in str(exc):raise
            if time.monotonic()>=end:break
            time.sleep(min(8,max(0,end-time.monotonic())))
if __name__=="__main__":main()
