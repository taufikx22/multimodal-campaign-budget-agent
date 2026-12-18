"""Evaluate completed cases using independent evidence and optional CSV comparison."""
import argparse
import sys
from contextlib import closing
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from campaign.batch import batch, checkpoint, population, read_output
from campaign.runtime import Run, DEFAULT
from evaluation.reports import reports


def verify_export(run, path):
    rows = read_output(path)
    if set(rows)!=set(population(run)):
        raise ValueError("Missing or unrelated cases")
    for case, row in rows.items():
        stored = checkpoint(run,case)
        if not stored or stored["plan"] != row:
            raise ValueError("Checkpoint mismatch " + case)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--config", default=DEFAULT)
    parser.add_argument("--csv", type=Path)
    parser.add_argument("--enable-inference", action="store_true")
    args = parser.parse_args()
    if not args.enable_inference:
        parser.error("Review can incur charges. Explicit enablement required.")
    with closing(Run(args.run_id, "scored", args.config)) as run:
        if args.csv:
            verify_export(run,args.csv)
        statuses = batch(run,replay=True)
        reports(run,run.path.parent/"evaluation")
        return int(any(v!="pass" for v in statuses.values()))


if __name__ == "__main__":
    raise SystemExit(main())
