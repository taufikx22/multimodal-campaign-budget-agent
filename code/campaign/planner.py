"""The model selects evidence and proposes all decisions. Only tools do arithmetic."""
from collections import Counter

from . import media
from .decision import SUBMIT
from .provider import compact, parse
from .tools import CaseTools
from .validation import verdict


def prompt_numbers(value, key=""):
    """Display numeric tools in contract types. Validation still uses exact source decimals."""
    if isinstance(value, dict):
        return {k: prompt_numbers(v, k) for k, v in value.items()}
    if isinstance(value, list):
        return [prompt_numbers(v) for v in value]
    if isinstance(value, str) and key in ("value", "spend_usd", "limit", "budget_usd",
                                         "remaining", "rollout", "cap", "used", "secondary_limit_pct"):
        try:
            return float(value)
        except ValueError:
            pass
    return value


def initial(tools):
    view = tools.overview()
    # Keep the complete Markdown once, plus raw question and structured request.
    view["brief"] = {k: view["brief"][k] for k in ("text", "path")}
    view["limits"] = list(tools.current.values())
    view["shared"] = tools.constraints()["shared"]
    for row in view["deliveries"]:
        did = row["delivery_id"]
        selected = tools.resolve(did)
        ad = tools.ads[row["ad_id"]]
        outcome, review = selected["outcome"], selected["review"]
        row.update(date=selected["delivery"]["delivery_date"],
                   assets=[p.rsplit(".", 1)[-1] for p in ad["assets"]],
                   brand=ad["brand"], outcome=outcome["status"], review=review["status"],
                   event_count=(outcome["row"] or {}).get("count"),
                   audit_counts=[(review["row"] or {}).get(k) for k in ("numerator", "denominator")])
    return view


def execute(run, case):
    tools = CaseTools(run.archive, case)
    bundle = initial(tools)
    ids = [i for i,d in tools.deliveries.items() if tools.scopes[d["scope_id"]]["eligible"]]
    if ids:
        bundle["calculated"] = tools.individual_metrics(ids)
        run.record(case,"precompute",ids=ids)
    run.record(case, "initial", tools=["overview", "constraints", "resolve"], evidence=bundle)
    contracts = dict(tools.contracts(), inspect_media=media.MEDIA, submit_plan=SUBMIT)
    messages = [{"parts": [{"text": "Overview and constraints already retrieved. " + compact(prompt_numbers(bundle))}]}]
    repeats, used, observed = Counter(), [], {}
    if ids:
        used.append(("individual_metrics",dict(delivery_ids=ids)))
        run.record(case,"tool",name="individual_metrics",args=dict(delivery_ids=ids),
                   result=bundle["calculated"],automatic=True)
    rounds = corrections = 0
    while True:
        reply = run.infer(case, "planner", messages, contracts)
        if reply.finish != "STOP":
            return dict(status="incomplete", reason="generation_" + reply.finish)
        submit = len(reply.calls) == 1 and reply.calls[0]["name"] == "submit_plan"
        if reply.calls and not submit:
            rounds += 1
            if rounds > run.cfg["max_rounds"] or len(reply.calls) > 24:
                return dict(status="incomplete", reason="tool_limit")
            responses = []
            for call in reply.calls:
                name, args = call["name"], call["args"]
                if not isinstance(name, str) or not name.isidentifier():
                    return dict(status="incomplete", reason="malformed_call")
                key = (name, compact(args) if not isinstance(args, dict) else
                       compact(dict(sorted(args.items()))))
                repeats[key] += 1
                if repeats[key] > 2:
                    return dict(status="incomplete", reason="repetitive_tool")
                try:
                    if not isinstance(args, dict):
                        raise ValueError()
                    if name == "overview" and not args:
                        result = {"available": "Full overview in initial message. Use individual_metrics for separate alternatives."}
                    elif name == "inspect_media":
                        result = media.inspect(tools, args, run, case)
                        observed.setdefault(args["delivery_id"], []).append(result)
                    else:
                        result = tools.call(name, **args)
                    used.append((name, args))
                except (KeyError, ValueError, TypeError, ArithmeticError, OSError):
                    result = {"error": "Tool or arguments invalid, outside case/window or unavailable"}
                responses.append(dict(name=name, id=call.get("id"), result=prompt_numbers(result)))
                run.record(case, "tool", name=name, args=args, result=result, round=rounds)
            if rounds >= 3:
                responses[-1]["result"] = dict(responses[-1]["result"],
                    remaining_tool_rounds=run.cfg["max_rounds"]-rounds,
                    next_step="Avoid redundant history. Verify positive allocation lines with check_budget, then submit_plan.")
            messages.extend([{"continuation": reply.continuation}, {"parts": responses}])
            continue
        try:
            plan = reply.calls[0]["args"] if submit else parse(reply.text)
        except (ValueError, RecursionError):
            validation = dict(errors=["expected_single_json_object"], holds=[])
            plan = None
        else:
            validation = verdict(plan, tools, used, observed)
        run.record(case, "validation", native_submission=submit, draft=plan if isinstance(plan, dict) else None,
                   correction=corrections, **validation)
        if not validation["errors"]:
            if validation["holds"] == ["narrative_approval"]:
                return dict(status="review_required", plan=plan, holds=validation["holds"])
            if validation["holds"]:
                return dict(status="incomplete", reason="advanced_review", holds=validation["holds"])
            return dict(status="accepted", plan=plan,
                        scope="Structural and numerical checks only. Semantic evaluation outstanding.")
        if corrections >= run.cfg["corrections"]:
            return dict(status="incomplete", reason="validation", errors=validation["errors"])
        corrections += 1
        if submit:
            messages.extend([{"continuation": reply.continuation}, {"parts": [
                dict(name="submit_plan", id=reply.calls[0].get("id"), result=validation)]}])
            continue
        if reply.continuation and reply.text:
            messages.append({"continuation": reply.continuation})
        messages.append({"parts": [{"text": "Correct the draft. Use tools as needed. " +
                                    compact(validation)}]})
