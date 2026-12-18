"""Sequential by default. Each worker owns a connection and runs one case at a time."""
import copy
import csv
import os
import sqlite3
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Event
from .provider import compact, parse
from .store import Archive
from .decision import SUBMIT
from .tools import validate
from .media import digest

HEADER = ("case_id","allocations_json","unallocated_budget_usd","decision_metrics_json",
          "creative_recommendations_json","comparisons_json","evidence_refs_json","rationale")
STOP = {"authentication","quota","quota_daily","quota_minute","budget_exhausted",
        "reservation_exceeded","usage_unavailable","provider_rejected"}


def population(run):
    return [k for k,r in run.archive.requests.items() if r["sample"] == (run.mode != "scored")]


def checkpoint(run, case):
    key = run.checkpoint(case)
    for table in ("completed","candidates"):
        row = run.db.execute(f"SELECT data FROM {table} WHERE id=?", (key,)).fetchone()
        if row:
            return parse(row[0])
    return None


def reviewed(run, case, plan):
    key = digest(compact([run.checkpoint(case), plan]).encode())
    row = run.db.execute("SELECT data FROM reviews WHERE id=?", (key,)).fetchone()
    return parse(row[0]) if row else None


def batch(run, cases=None, workers=1, evaluate=True, replay=False):
    from evaluation.review import review
    cases = population(run) if cases is None else list(cases)
    if not cases or len(cases)!=len(set(cases)) or set(cases)-set(population(run)):
        raise ValueError("Invalid case selection")
    if not 1 <= workers <= 9:
        raise ValueError("Use one to nine workers")
    if run.mode=="scored":
        cases.sort(key=lambda case: (any(run.archive.reports["ab_tests"].get(d["delivery_id"])
                      for scope in run.archive.by_case[case] for d in run.archive.by_scope.get(scope["scope_id"],[])),
                      len(run.archive.requests[case]["question"])))
    stop = Event()
    fresh = Archive(run.archive.root) if evaluate else None
    def task(case):
        if stop.is_set():
            return case,"not_started"
        worker = copy.copy(run)
        worker.db = sqlite3.connect(run.path, timeout=60)
        try:
            result = checkpoint(worker,case) if replay else worker.plan(case)
            if not result:
                return case,"missing"
            status = result["status"]
            if result.get("reason") in STOP:
                stop.set()
            if evaluate and status in ("accepted","review_required"):
                audit = review(worker,case,result["plan"],fresh)
                if audit["reason"] in STOP:
                    stop.set()
                status = audit["verdict"]
                if (status!="pass" and not replay and run.mode=="scored" and not stop.is_set()
                        and getattr(run,"correct_now",True) and worker.totals(case)["calls"]<12 and audit["reason"] not in STOP):
                    worker.feedback=dict(reason=audit["reason"],action=audit["action"],
                                         previous=result["plan"]["rationale"])
                    with worker.db:
                        for table in ("completed","candidates"):
                            worker.db.execute(f"DELETE FROM {table} WHERE id=?", (worker.checkpoint(case),))
                    result=worker.plan(case)
                    status=result["status"]
                    if result.get("reason") in STOP:stop.set()
                    if status in ("accepted","review_required"):
                        second=review(worker,case,result["plan"],fresh)
                        status=second["verdict"]
                        if second["reason"] in STOP:stop.set()
            return case,status
        finally:
            worker.close()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return dict(pool.map(task,cases))


def atomic(path, text):
    path = Path(path)
    path.parent.mkdir(exist_ok=True, parents=True)
    fd, name = tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd,"w",encoding="utf8",newline="") as out:
            out.write(text)
            out.flush()
            os.fsync(out.fileno())
        os.replace(name,path)
    finally:
        Path(name).unlink(missing_ok=True)


def serialize(plans, expected):
    import io
    out = io.StringIO(newline="")
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(HEADER)
    seen = set()
    for plan in plans:
        validate(plan,SUBMIT["parameters"])
        case = plan["case_id"]
        if case in seen or not plan["rationale"].strip() or "\r" in plan["rationale"]:
            raise ValueError("Duplicate case or malformed rationale")
        seen.add(case)
        writer.writerow([compact(plan[k]) if k.endswith("_json") else plan[k] for k in HEADER])
    if seen != set(expected) or len(seen) != len(expected):
        raise ValueError("Incomplete case coverage")
    return out.getvalue()


def read_output(path):
    import io
    raw = Path(path).read_bytes()
    if b"\r" in raw or not raw.endswith(b"\n"):
        raise ValueError("Expected LF records")
    reader = csv.DictReader(io.StringIO(raw.decode("utf8"), newline=""), strict=True)
    if tuple(reader.fieldnames or ()) != HEADER:
        raise ValueError("Invalid header")
    result = {}
    for row in reader:
        if None in row or None in row.values() or row["case_id"] in result:
            raise ValueError("Invalid row")
        for key in HEADER:
            if key.endswith("_json"):
                raw_cell = row[key]
                row[key] = parse(raw_cell)
                if compact(row[key]) != raw_cell:
                    raise ValueError("Noncanonical JSON")
        row["unallocated_budget_usd"] = parse(row["unallocated_budget_usd"])
        validate(row,SUBMIT["parameters"])
        result[row["case_id"]] = row
    return result


def export(run, path):
    ids = population(run)
    if run.mode != "scored" or len(ids)!=500 or any(p.simulated for p in run.providers.values()):
        raise ValueError("Only a complete genuine scored run can export")
    plans = []
    for case in ids:
        result = checkpoint(run, case)
        if not result or result["status"] not in ("accepted","review_required"):
            raise ValueError("Unresolved " + case)
        plan = result["plan"]
        audit = reviewed(run,case,plan)
        if not audit or audit["verdict"] != "pass" or audit["mode"] != "scored":
            raise ValueError("Unverified " + case)
        plans.append(plan)
    text = serialize(plans, ids)
    atomic(path,text)
    if list(read_output(path).values()) != plans:
        raise ValueError("CSV round trip mismatch")
