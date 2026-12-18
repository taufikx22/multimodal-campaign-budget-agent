"""Blind semantic audit with fresh evidence. No internal pass flags enter the prompt."""
import json
from campaign import Archive, CaseTools
from campaign.media import extract, digest
from campaign.provider import compact, parse, Failure
from campaign.runtime import redact
from .audit import audit, snapshot


def events(run, case):
    history = []
    for seq, event, data in run.db.execute(
            "SELECT seq,event,data FROM trace WHERE case_id=? AND version=? ORDER BY seq",
            (case, run.version)):
        if event == "initial":
            history.clear()
        history.append((seq, event, json.loads(data)))
    return history


def evidence(t, history, archive):
    retrieved, attached, steps = [], set(), []
    blocks = []
    for seq, event, data in history:
        if event != "tool" or "error" in data["result"]:
            continue
        name, args = data["name"], data["args"]
        steps.append([seq, name])
        if name != "inspect_media":
            retrieved.append([name, args])
            continue
        did = args["delivery_id"]
        info = t.segments(did)
        panel = args.get("panel",0)
        p = archive.root / info["assets"][panel]
        options = {k:v for k,v in args.items() if k not in ("delivery_id","panel")}
        meta, inputs = extract(p, info["extent_ms"], **options)
        if any(data["result"][key] != v for key,v in meta.items()):
            raise ValueError("media drift")
        blocks.append({"text":compact(dict(delivery_id=did, panel=panel, **meta))})
        blocks.extend(inputs)
        attached.add(did)
    # Rebuild alternative costs independently so the reviewer can challenge idle or dominated spend.
    comparators = []
    for i,d in t.deliveries.items():
        if not t.scopes[d["scope_id"]]["eligible"]:
            continue
        h = t.histories[i]
        out = snapshot(h["outcome_reports"],"event",t.req["success_event"],t.day)
        audit_row = snapshot(h["secondary_reports"],"metric",t.req["secondary_metric"],t.day)
        if out and out["count"] and audit_row and audit_row["numerator"] is not None and audit_row["denominator"]:
            comparators.append(dict(delivery_id=i, spend=d["spend_usd"], outcomes=out["count"],
                                    secondary_counts=[audit_row["numerator"],audit_row["denominator"]]))
    original = dict(alternative_bases=comparators, request=t.req, brief=t.brief, records=[t.history(i) for i in t.deliveries],
                    limits=t.limits, planner_retrieval=retrieved)
    return original, blocks, steps, attached


def review(run, case, plan, archive=None):
    if plan.get("case_id") != case:
        raise ValueError("case mismatch")
    review_id = digest(compact([run.checkpoint(case), plan]).encode())
    previous = run.db.execute("SELECT data FROM reviews WHERE id=?", (review_id,)).fetchone()
    if previous:
        return parse(previous[0])
    fresh = archive or Archive(run.archive.root)
    t = CaseTools(fresh, case)
    history = events(run,case)
    issues, steps = [], []
    completed = False
    result = dict(verdict="review", reason="Missing independent verification",
                  sources=[case], action="Repeat audit with complete evidence")
    try:
        issues = audit(t, plan)
        if not any(e=="end" and d["result"].get("plan")==plan for _,e,d in history):
            issues.append("Decision differs from recorded generation")
        original, blocks, steps, attached = evidence(t, history, fresh)
        if not history or history[0][1] != "initial" or not steps:
            issues.append("Missing retrieval trace")
        if not any(e=="response" and d["role"]=="planner" for _,e,d in history):
            issues.append("Missing planner call")
        for rows in t.tests.values():
            for row in rows:
                i = row["delivery_id"]
                if t.history(i)["ad"]["assets"] and i not in attached:
                    issues.append("Missing original comparison media " + i)
        if issues:
            result.update(verdict="fail", reason=", ".join(issues), action="Correct source selection or plan and regenerate")
        else:
            if any(x.get("mime")=="audio/wav" for x in blocks) and "audio" not in run.providers["reviewer"].capabilities:
                raise Failure("audio_unavailable")
            original["accounting_note"]="Original delivery spend is historical only. The REQUEST budget covers ONLY new allocation_usd lines. Caps are additional spend, not inclusive of history."
            original["records"]=[x for x in original["records"] if x["scope"]["eligible"]!=0
                                 or x["delivery"]["delivery_id"] in t.req["reference_ids"] or x["ab_tests"]]
            original["new_spend_limits"]=[dict(scope=s,ad=a,max_new_usd=x["max_spend_usd"],reason=x["reason"]) for (s,a),x in t.current.items()]
            original["accounting_note"]+=" Apply effective new_spend_limits over superseded records. Scope cap applies inclusively, e.g. allocating exactly the cap is legal. Zero means no new dollars. Compare historical cost and historical net using historical spend, not new dollars. Require supported projections and uncertainty if requested."
            parts = [dict(text=compact(dict(original=original, proposed_decision=plan)))] + blocks
            parts.append(dict(text="Return JSON only, lower-case verdict pass, fail or review. Exact format: "+
                              compact(dict(verdict="pass|fail|review",reason="your concrete assessment",sources=[case],action="remedy if needed"))+
                              ". Select the honest verdict independently. Cite exact source IDs."))
            reply = run.infer(case, "visual_review" if blocks and "visual_review" in run.providers else "reviewer", [dict(parts=parts)])
            answer = parse(reply.text)
            if isinstance(answer,dict):
                run.record(case,"semantic_response",response={k:answer[k] for k in result if k in answer})
                if answer.get("verdict")=="pass" and not answer.get("action"):
                    answer["action"]=""
                if isinstance(answer.get("sources"),list):
                    ids=[i for i in answer["sources"] if isinstance(i,str) and i in t.registry.records]
                    if ids:answer["sources"]=ids
            if (reply.finish != "STOP" or not isinstance(answer,dict)
                    or answer["verdict"] not in ("pass","review","fail")
                    or not isinstance(answer["reason"],str) or not answer["reason"].strip()
                    or not isinstance(answer["action"],str)
                    or (answer["verdict"] != "pass" and not answer["action"].strip())
                    or not isinstance(answer["sources"],list) or not answer["sources"]
                    or not set(answer["sources"]) <= t.registry.records.keys()):
                raise ValueError("invalid review")
            result = {k:answer[k] for k in result}
            completed = True
    except Failure as exc:
        result["reason"] = str(exc)
    except (ValueError, LookupError, AttributeError, StopIteration, TypeError, ArithmeticError, OSError):
        result.update(verdict="fail" if issues else "review",
                      reason=", ".join(issues) or "Malformed or unverifiable evidence, decision or reviewer response")
    result.update(case_id=case, steps=steps, mode=run.mode)
    safe = redact(compact(result))
    run.record(case, "independent_evaluation", result=parse(safe))
    if completed or issues:
        with run.db:
            run.db.execute("INSERT OR REPLACE INTO reviews VALUES(?,?)", (review_id, safe))
    return parse(safe)
