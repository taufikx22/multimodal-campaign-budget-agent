"""Reports are generated from persisted events, never inferred from drafts."""
from collections import defaultdict
from decimal import Decimal
from campaign.batch import atomic, checkpoint, population, reviewed
from campaign.provider import compact, parse


def ledger(run):
    attempts, responses = {}, {}
    for event, data in run.db.execute("SELECT event,data FROM trace WHERE event IN ('attempt','response')"):
        info = parse(data)
        (attempts if event=="attempt" else responses)[info["attempt"]] = info
    groups = defaultdict(lambda: defaultdict(int))
    for ident, known, usd in run.db.execute("SELECT id,known,usd FROM charges"):
        a = attempts.get(ident,{})
        key = tuple(a.get(k,"unknown") for k in ("provider","model","role"))
        g = groups[key]
        g["calls"] += 1
        g["retries"] += int(a.get("retry",0)>0)
        if not known or ident not in responses:
            g["unknown"] += 1
            continue
        u = responses[ident]["usage"]
        g["input"] += u["promptTokenCount"]
        g["output"] += u["candidatesTokenCount"]
        for name, field in (("reasoning","thoughtsTokenCount"),("cached","cachedContentTokenCount")):
            if field in u:
                g[name] += u[field]
            else:
                g[name+"_unspecified"] += 1
        g["usd"] += Decimal(usd)
    return groups


def usage_report(run, count):
    groups = ledger(run)
    total = defaultdict(int)
    lines = ["# Usage and estimated cost", "", f"Run {run.run_id} ({run.mode}), {count} requests.",
             "Cached tokens are included in input. Output excludes separately listed reasoning.",
             "Costs use recorded standard rates. Missing telemetry is excluded from known totals.",
             "", "|Provider / model / role|Calls|Retries|Input|Output|Reasoning|Cached|Unknown calls|USD|",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    def row(label, g):
        cells = [str(g[k]) + ("*" if g.get(k+"_unspecified") else "") for k in
                 ("calls","retries","input","output","reasoning","cached","unknown","usd")]
        lines.append("|"+label+"|"+"|".join(cells)+"|")
    for key, group in groups.items():
        row(" / ".join(key), group)
        for k,v in group.items():
            total[k] += v
    row("Total",total)
    tokens = total["input"]+total["output"]+total["reasoning"]
    lines += ["", "* Some calls omitted this optional breakdown. The figure sums reported values only.",
              f"Known tokens {tokens}, average {tokens/count:.2f} per request.",
              f"Estimated USD {total['usd']}, average {total['usd']/count:.7f} per request."]
    if total["unknown"]:
        lines.append("Incomplete usage. Reconcile unknown calls with the provider before submission.")
    return "\n".join(lines)+"\n"


def reports(run, directory):
    ids = population(run)
    if run.mode!="scored" or len(ids)!=500:
        raise ValueError("Scored reports require scored mode")
    lines = ["# Independent campaign review", "", "Run "+run.run_id, ""]
    for case in ids:
        result = checkpoint(run,case)
        audit = reviewed(run,case,result["plan"]) if result else None
        if not audit:
            last = run.db.execute("SELECT data FROM trace WHERE case_id=? AND version=? "
                                  "AND event IN ('end','independent_evaluation') ORDER BY seq DESC LIMIT 1",
                                  (case,run.version)).fetchone()
            if not last:
                raise ValueError("Case not attempted "+case)
            attempt = parse(last[0])["result"]
            audit = dict(verdict="review",reason=attempt.get("reason","Missing final review"),
                         action="Resolve generation or verification failure and rerun", sources=[case],
                         steps=attempt.get("steps",[]))
        lines.extend([f"## {case} ? {audit['verdict']}", "", audit["reason"],
                      "Evidence "+", ".join(audit["sources"]),
                      "Trace steps "+", ".join(f"{i} {name}" for i,name in audit["steps"]),
                      "Action "+(audit["action"] or "None"),""])
        records = (compact(dict(seq=i,event=e,version=v,case_id=case,data=parse(d)))+"\n"
                   for i,e,v,d in run.db.execute(
                       "SELECT seq,event,version,data FROM trace WHERE case_id=? ORDER BY seq",(case,)))
        atomic(directory/"traces"/(case+".jsonl"), "".join(records))
    atomic(directory/"evaluation.md","\n".join(lines))
    atomic(directory/"usage_report.md",usage_report(run,len(ids)))
