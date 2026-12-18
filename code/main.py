"""Offline preview by default. Explicitly enable future provider execution."""
import argparse
from collections import Counter
from contextlib import closing
from campaign.provider import Failure, compact
from campaign.runtime import DEFAULT, Run, CODE
from campaign.batch import batch, export
from campaign.store import Archive
from evaluation.reports import reports

PILOT = ("case_01", "case_03", "case_04", "case_12", "case_32", "case_35")


def plan(case_id, run):
    return run.plan(case_id)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("selection", help="pilot, samples, scored, or comma-separated case IDs")
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--config", default=DEFAULT)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--enable-inference", action="store_true")
    parser.add_argument("--export", action="store_true")
    args = parser.parse_args()
    archive = Archive()
    if args.selection == "pilot":
        cases = list(PILOT)
    elif args.selection in ("samples", "scored"):
        cases = [k for k,r in archive.requests.items() if r["sample"]==(args.selection=="samples")]
    else:
        cases = args.selection.split(",")
    if not cases or set(cases)-archive.requests.keys() or len({archive.requests[k]["sample"] for k in cases})!=1:
        parser.error("Select only sample or only scored IDs")
    mode = "sample" if archive.requests[cases[0]]["sample"] else "scored"
    if args.export and args.selection!="scored":
        parser.error("Export requires scored population")
    if not args.enable_inference:
        print(compact(dict(status="offline", mode=mode, count=len(cases))))
        return 0
    try:
        with closing(Run(args.run_id,mode,args.config,archive)) as run:
            results = batch(run,cases,args.workers)
            print(compact(dict(status=Counter(results.values()),usage=run.totals(),
                               unresolved={k:v for k,v in results.items() if v!="pass"})))
            if args.export and "not_started" not in results.values():
                reports(run,run.path.parent/"evaluation")
            if any(v!="pass" for v in results.values()):
                return 1
            if args.export:
                export(run,CODE.parent/"output.csv")
        return 0
    except Failure as exc:
        print(compact(dict(status="failed",reason=str(exc))))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
