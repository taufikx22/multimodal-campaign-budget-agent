"""Local allowlisted staging. Never uploads or collects active coding sessions."""
import argparse
import hashlib
import json
import re
import tempfile
import zipfile
from pathlib import Path

from campaign.batch import read_output
from campaign.runtime import CODE, redact

ROOT = CODE.parent
FIXED = ("main.py","munito_coverage.py","deadline_audit.py","groq_coverage.py","control.py","production.py","production.json","escalate.py","README.md","requirements.txt","runtime.example.json","free.json","scored.example.json",
         "prompts/media.md","prompts/planner.md","prompts/reviewer.md",
         "evaluation/__init__.py","evaluation/audit.py","evaluation/main.py",
         "evaluation/reports.py","evaluation/review.py")
MODULES = ("__init__","batch","compatible","citations","comparisons","constraints","creative","decision","experiments",
           "fast","media","metrics","options","planner","provider","runtime","store","temporal","tools","validation")


def check_file(root, path):
    if not path.is_file() or path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
        raise ValueError("Unsafe or missing archive member")
    data = path.read_bytes()
    text = data.decode("utf8")
    from campaign.compatible import key
    from campaign.provider import Failure
    try:munito_secret=key("munito")
    except (OSError,Failure):munito_secret=""
    if (len(munito_secret)>=8 and munito_secret in text) or not text.strip() or redact(text)!=text or re.search(
            r"-----BEGIN (?:\w+ )?PRIVATE KEY-----|(?i:(?:password|access_token|api_key|authorization|cookie)[\"']?\s*[:=]\s*[\"'][^\"']{8,})",text):
        raise ValueError("Empty or potentially sensitive archive member")
    return data


def sources(code):
    for name in (*FIXED, *("campaign/"+n+".py" for n in MODULES)):
        yield name, check_file(code,code/name)


def scored(code, evaluation, output):
    from campaign.store import Archive
    ids = {k for k,v in Archive().requests.items() if not v["sample"]}
    if len(ids)!=500 or set(read_output(output))!=ids:
        raise ValueError("Scored CSV coverage")
    check_file(output.parent,output)
    yield from sources(code)
    verdicts={}
    for name in ("evaluation.md","usage_report.md"):
        data = check_file(evaluation,evaluation/name)
        if name=="evaluation.md":
            rows=re.findall(r"^## (case_\d+) (?:\? )?(pass|fail|review)$",data.decode(),re.M)
            verdicts=dict(rows)
            if set(verdicts)!=ids or len(rows)!=len(ids):
                raise ValueError("Verdicts incomplete or duplicated")
        if name=="usage_report.md" and (b"(scored)" not in data or b"|Total|" not in data):
            raise ValueError("Usage totals missing")
        if name=="usage_report.md" and b"Incomplete usage" in data:
            print("Warning: missing provider telemetry disclosed. Check usage_report.md before submission.")
        yield "evaluation/"+name, data
    plans = read_output(output)
    for case in sorted(ids):
        name = "traces/"+case+".jsonl"
        data = check_file(evaluation,evaluation/name)
        matched = reviewed = current = False
        for line in data.splitlines():
            item = json.loads(line)
            payload = item["data"]
            if (item["case_id"] != case or payload["mode"] != "scored"
                    or payload["run_id"] != evaluation.parent.name):
                raise ValueError("Unrelated trace")
            if item["event"]=="end":
                current = payload["result"].get("plan")==plans[case]
                matched |= current
            if item["event"]=="independent_evaluation" and current:
                reviewed = payload["result"]["verdict"] == verdicts[case]
        if not matched or not reviewed:
            raise ValueError("Trace mismatch")
        yield "evaluation/"+name, data


def archive(dest, entries):
    if dest.exists():
        raise FileExistsError("Move the old archive aside first")
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        path = Path(tmp)/"stage.zip"
        hashes = {}
        with zipfile.ZipFile(path,"w",zipfile.ZIP_DEFLATED) as out:
            for name, data in entries:
                if name in hashes or ".." in Path(name).parts or Path(name).is_absolute():
                    raise ValueError("Duplicate or unsafe archive path")
                hashes[name] = hashlib.sha256(data).digest()
                out.writestr(name,data)
        if not hashes:
            raise ValueError("Empty archive")
        with zipfile.ZipFile(path) as z:
            if z.testzip() or set(z.namelist())!=hashes.keys():
                raise ValueError("ZIP verification")
            z.extractall(Path(tmp)/"check")
        for name, h in hashes.items():
            if hashlib.sha256((Path(tmp)/"check"/name).read_bytes()).digest()!=h:
                raise ValueError("Extracted content mismatch")
        path.rename(dest)


def transcripts(root, selected):
    # Explicit paths only, supplied after manual session matching and staged redaction.
    for name in selected:
        path = Path(name)
        if (path.is_absolute() or ".." in path.parts or len(path.parts)<3
                or path.parts[0]!="agent-trace" or path.suffix not in (".jsonl",".json",".txt",".md")
                or path.name.lower() in ("auth.json","config.json","settings.json")):
            raise ValueError("Invalid session selection")
        yield path.as_posix(),check_file(root/"agent-trace",root/path)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scored-run")
    parser.add_argument("--closed-reviewed-sessions", nargs="+")
    args = parser.parse_args()
    if args.scored_run:
        if not re.fullmatch(r"[\w-]+",args.scored_run):
            parser.error("Invalid run ID")
        archive(ROOT/"code.zip",scored(CODE,ROOT/".runs"/"scored"/args.scored_run/"evaluation",
                                       ROOT/"output.csv"))
    elif args.closed_reviewed_sessions:
        log = check_file(ROOT,ROOT/"log.txt")
        archive(ROOT/"agent-trace.zip",transcripts(ROOT,args.closed_reviewed_sessions))
        archive(ROOT/"chat_transcript.zip",[("log.txt",log),("agent-trace.zip",(ROOT/"agent-trace.zip").read_bytes())])
    else:
        print("Dry-run source members",len(list(sources(CODE))))


if __name__=="__main__":
    main()
