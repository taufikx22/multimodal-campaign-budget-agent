"""Fail closed at the boundary between model drafts and numerical acceptance."""
import re
from decimal import Decimal

from .constraints import cents
from .decision import SUBMIT
from .tools import validate
from .experiments import quotes
from .options import match_menu
from .creative import approval_errors, timestamp_supported

ARRAYS = ("allocations_json", "decision_metrics_json", "creative_recommendations_json",
          "comparisons_json", "evidence_refs_json")
FIELDS = {*ARRAYS, "case_id", "unallocated_budget_usd", "rationale"}


class Invalid(ValueError):
    pass


def require(test, code):
    if not test:
        raise Invalid(code)


def string(x):
    return isinstance(x, str) and x.strip()


def number(x):
    return type(x) in (int, float) and Decimal(str(x)).is_finite()


def match(actual, expected, key):
    tol = Decimal("0.00501") if key == "value" else 0
    require(number(actual) and abs(Decimal(str(actual))-Decimal(str(expected))) <= tol,
            "incorrect_" + key)


def placement(x):
    return x["scope"]["scope_id"], x["ad_variant_id"]


def metric_check(row, tools):
    key = placement(row)
    require(key in tools.placements, "unknown_metric_placement")
    available = [i for i, d in tools.deliveries.items() if (d["scope_id"], d["ad_id"]) == key]
    ids = row.get("delivery_ids", available)
    require(isinstance(ids, list) and ids and set(ids) <= set(available), "invalid_metric_cohort")
    if len(available) > 1:
        require("delivery_ids" in row, "identify_cohort_deliveries")
    expected = tools.metrics(ids)
    for field in ("spend_usd", "qualifying_outcomes"):
        if field in row:
            ref = expected["primary"][field]
            if ref is None:
                require(row[field] is None, "unknown_" + field)
            else:
                match(row[field], ref, field)
    for which in ("primary", "secondary"):
        actual, ref = row[which], expected[which]
        for field in ("unit", "name", "status"):
            require(actual[field] == ref[field], "incorrect_" + which + "_" + field)
        if ref["value"] is None:
            require(actual["value"] is None, "expected_null_" + which)
        else:
            match(actual["value"], ref["value"], "value")
        if which == "secondary":
            require(actual["operator"] == ref["operator"] and actual["meets_limit"] is ref["meets_limit"],
                    "incorrect_secondary_constraint")
            match(actual["limit"], ref["limit"], "limit")
            for field in ("numerator", "denominator"):
                if field in actual:
                    if ref[field] is None:
                        require(actual[field] is None, "unknown_" + field)
                    else:
                        match(actual[field], ref[field], field)
    return expected


def check(plan, tools, used, observed):
    require(isinstance(plan, dict) and set(plan) == FIELDS, "eight_output_fields_required")
    try:
        validate(plan, SUBMIT["parameters"])
    except ValueError:
        raise Invalid("schema: use JSON numbers without quotes for value, spend, count and limit. "
                      "Use null for unknown. Omit optional sample_sizes, timing and feasibility unless required. "
                      "Use recorded arm IDs for analyzed arms, and separate proposed comparison for follow-up.")
    req = tools.req
    require(plan["case_id"] == req["case_id"] and string(plan["rationale"]), "case_or_rationale")
    for key in ARRAYS:
        require(isinstance(plan[key], list) and all(isinstance(x, dict) for x in plan[key]), key)
    refs = set()
    for item in plan["evidence_refs_json"]:
        require(string(item["detail"]) and item["source_id"] in tools.registry.records,
                "invalid_evidence_reference")
        refs.add(item["source_id"])
    require(refs, "missing_citations")
    allocations = plan["allocations_json"]
    remaining = plan["unallocated_budget_usd"]
    require(number(remaining), "invalid_remaining_budget")
    budget = tools.call("check_budget", allocations=allocations)
    require(budget["numeric_checks_pass"] and cents(remaining) == Decimal(budget["remaining"]),
            "rollout_cap_or_budget")
    def positive_rows(rows):
        # Order and zero-dollar lines do not change the budget calculation.
        return sorted((placement(x), cents(x["allocation_usd"])) for x in rows if x["allocation_usd"])

    require(any(n == "check_budget" and positive_rows(a["allocations"]) == positive_rows(allocations)
                for n, a in used),
            "call_check_budget_on_final_allocations")
    by_key = {}
    computed = {tuple(sorted(args["delivery_ids"])) for name, args in used if name == "metrics"}
    computed.update((i,) for name, args in used if name == "individual_metrics"
                    for i in args["delivery_ids"])
    for row in plan["decision_metrics_json"]:
        key = placement(row)
        require(key not in by_key, "duplicate_metric_placement")
        by_key[key] = metric_check(row, tools)
    require(by_key, "missing_metrics")
    holds = []
    try:
        portfolio = match_menu(tools, allocations)
        tests = quotes(tools, remaining)
    except (ValueError, IndexError, KeyError, TypeError):
        raise Invalid("Check signed menu, dates and price evidence")
    forecasts = {placement(r): r["forecast"] for r in plan["decision_metrics_json"] if "forecast" in r}
    if portfolio:
        require(req["case_id"] in refs, "cite_signed_menu")
    question = req["question"].lower()
    restrictions = " ".join(r["reason"] for r in tools.current.values()).lower()
    threshold = re.search(r"at least (\d+) confirmed outcomes", question)
    missing = set()
    funded = set()
    for item in allocations:
        key = placement(item)
        require(key not in funded and cents(item["allocation_usd"]) > 0, "duplicate_or_zero_allocation")
        funded.add(key)
        require(key in by_key, "missing_funded_metrics")
        m = by_key[key]
        require(tuple(sorted(m["delivery_ids"])) in computed, "retrieve_funded_metrics")
        for did in m["delivery_ids"]:
            problems = approval_errors(tools, did, observed)
            require(not problems, ",".join(problems)+" "+did)
        primary, secondary = m["primary"], m["secondary"]
        require(portfolio or primary["status"] == "confirmed" and secondary["meets_limit"] is True,
                "unsettled_or_failed_limit")
        require(portfolio or primary["qualifying_outcomes"] > 0, "no_supported_outcomes")
        if threshold and primary["qualifying_outcomes"] < int(threshold[1]):
            raise Invalid("minimum_confirmed_outcomes")
        missing.update(set(primary["report_ids"] + secondary["report_ids"]) - refs)
        if len(m["delivery_ids"]) != sum((d["scope_id"], d["ad_id"]) == key
                                         for d in tools.deliveries.values()):
            holds.append("subset_of_delivery_history")
        if limit := tools.current.get(key):
            if limit["limit_id"] not in refs:
                missing.add(limit["limit_id"])
            if limit["remaining_capacity"] is not None:
                holds.append("unit_capacity_conversion")
            if limit["reason"].startswith(("Signed indivisible booking", "Signed account finance terms")):
                project = tools.booking(m["delivery_ids"][0])
                require(project["status"] == "projected" and project["qualifying_outcomes"] > 0,
                        "unsupported_booking")
                if project["net_value"] is not None:
                    require(Decimal(project["net_value"]) > 0, "nonpositive_booking")
                require(len(funded) == 1 and len(allocations) == 1, "signed_single_booking")
                f = forecasts.pop(key, {})
                require(f.get("status") == "projected" and f.get("basis_id") == m["delivery_ids"][0]
                        and f.get("unit") == "count", "provide_booking_forecast_by_delivery")
                match(f["qualifying_outcomes"], project["qualifying_outcomes"], "forecast_count")
                if project["net_value"] is not None:
                    match(f["net_value_usd"], project["net_value"], "forecast_usd")
                else:
                    require("net_value_usd" not in f, "unsupported_net_value")
                require("numerator" not in f and "denominator" not in f, "use_historical_secondary")
        if portfolio:
            f = forecasts.pop(key, {})
            require(f.get("status") == "projected" and f.get("basis_id") == req["case_id"]
                    and f.get("unit") == "count" and "net_value_usd" not in f, "menu_forecast_required")
            for name, expected in zip(("numerator", "denominator", "qualifying_outcomes"),
                                      portfolio["by_scope_n_d_q"][key[0]]):
                match(f[name], expected, name)
        if "zero live-mode" in question:
            for did in m["delivery_ids"]:
                audit = tools.resolve(did, metric="live_mode_misrouting_rate")["review"]
                require(audit["status"] == "confirmed" and audit["row"]["numerator"] == 0,
                        "additional_audit_failed")
    require(not forecasts, "unsupported_forecast")
    require(not missing, "Add separate evidence_refs_json objects with source_id and grounded detail for: " + ", ".join(sorted(missing)))
    if funded and ("at most one" in question or "single booking" in question):
        require(len(funded) <= 1, "exclusive_bookings")
    if funded and any(s in question + " " + restrictions for s in (
            "placement approval", "clearance", "mandatory", "must show", "production",
            "handoff", "placement review", "approved cue", "rollout-ready")):
        for key in funded:
            for did in by_key[key]["delivery_ids"]:
                ad = tools.history(did)["ad"]
                if ad["assets"] and any(x in question + " " + restrictions for x in (
                        "footage", "visible", "video", "still image", "artwork", "frame", "storefront",
                        "graphic", "on-screen", "crop", "playback")):
                    require(did in observed, "inspect_funded_asset_for_approval")
        holds.append("narrative_approval")
    analyzed = set()
    proposals = []
    for comp in plan["comparisons_json"]:
        for field in ("arms", "varied", "held_fixed"):
            values = comp[field]
            require(isinstance(values, list) and values and all(map(string, values)), "comparison_" + field)
        require(len(comp["arms"]) == len(set(comp["arms"])) == 2, "two_distinct_arms")
        cid = comp["comparison_id"]
        if comp["status"] == "analyzed":
            require(cid in tools.tests and cid in refs and cid not in analyzed, "comparison_id")
            require(any(n == "comparison" and a["comparison_id"] == cid for n, a in used),
                    "retrieve_comparison")
            require(set(comp["arms"]) == {r["arm_id"] for r in tools.tests[cid]}, "arm_membership")
            require(string(comp["finding"]), "missing_finding")
            require(not set(comp).intersection({"fits_budget", "estimated_cost_usd", "available_for_test_usd",
                                               "fits_deadline", "fits_inventory", "decision_rule"}),
                    "keep_test_terms_out_of_historical_findings")
            if len(comp["varied"]) > 1 and re.search(r"\b(?:solely|alone caused|proved that)\b",
                                                     comp["finding"], re.I):
                raise Invalid("multiple_changes_do_not_isolate_one_cause")
            for r in tools.tests[cid]:
                did = r["delivery_id"]
                require(did in refs or did in comp["finding"], "identify_arm_deliveries")
                if tools.history(did)["ad"]["assets"]:
                    require(did in observed, "inspect_comparison_media")
            analyzed.add(cid)
        else:
            require(comp["status"] == "proposed" and cid is None and string(comp["decision_rule"]),
                    "proposed_design")
            proposals.append(comp)
            require(len(comp["varied"]) == 1, "isolate_one_change")
            require("finding" not in comp, "proposed_test_has_no_finding")
            candidates = tests["alternatives"]
            if candidates:
                require(len(proposals) == 1, "one_test_slot")
                require(any(n == "experiment" and positive_rows(a["allocations"]) == positive_rows(allocations)
                            for n,a in used), "call_experiment_for_final_rollout")
                quote = next((x for x in candidates if x["slot"] == comp.get("slot", "quoted")), None)
                require(quote and quote["source_id"] in refs, "identify_and_cite_signed_slot")
                for field in ("estimated_cost_usd","available_for_test_usd"):
                    match(comp[field], quote[field], field)
                require(comp["fits_budget"] is quote["fits_budget"], "incorrect_test_affordability")
                if "ready" in quote:
                    for key in ("start","ready","fits_deadline","fits_inventory","delivery_days","review_days"):
                        require(comp[key] == quote[key], "test_" + key)
                    for key, src in (("required_per_arm","required"),("available_per_arm","available"),
                                     ("daily_per_arm","throughput")):
                        match(comp[key], quote[src][0], key)
            else:
                require(not set(comp).intersection({"estimated_cost_usd","fits_budget","available_for_test_usd","slot"}),
                        "unsupported_experiment_prices")
            if not candidates or "ready" not in quote:
                require(not set(comp).intersection({"start","ready","fits_deadline","fits_inventory",
                        "required_per_arm","available_per_arm","daily_per_arm","delivery_days","review_days"}),
                        "unsupported_test_schedule")
    if tests["alternatives"]:
        require(proposals, "priced_test_required")
    if tests["condition"]:
        require(bool(proposals) == tests["condition"]["met"], "check_settled_zero_test_gate")
        if proposals:
            require(tests["condition"]["ad_id"] in refs, "cite_conditional_ad")
    require(analyzed == set(tools.tests), "missing_recorded_comparison")
    if ("propose" in question or "design a test" in question or "recommend a text-only" in question
            or "per arm" in question) and "test" in question and "only if" not in question:
        require(proposals, "missing_proposal")
    for rec in plan["creative_recommendations_json"]:
        aid = rec["ad_variant_id"]
        require(aid is None or aid in tools.ads and aid in refs, "creative_source")
        require(string(rec["element"]) and string(rec["proposed_change"]), "creative_fields")
        if "source_id" in rec:
            require(rec["source_id"] in refs, "creative_evidence")
        if aid:
            ad = tools.ads[aid]
            if "source_id" in rec and tools.source(rec["source_id"])["kind"] == "video_segment_metrics":
                segment = tools.source(rec["source_id"])["record"]
                require(segment["delivery_id"] in observed
                        and tools.deliveries[segment["delivery_id"]]["ad_id"] == aid,
                        "wrong_segment_context")
            copy_only = re.search(r"copy|sentence|headline|caption|wording", rec["element"], re.I)
            if ad["assets"] and not copy_only:
                require(string(rec.get("reference")), "creative_reference")
                require(any(tools.deliveries[i]["ad_id"] == aid for i in observed), "inspect_creative")
            if any(x.endswith(".mp4") for x in ad["assets"]) and not copy_only:
                inspection = [x for i, clips in observed.items()
                              if tools.deliveries[i]["ad_id"] == aid for x in clips]
                require(timestamp_supported(rec["reference"], inspection),
                        "cite_inspected_original_video_timestamp_MM_SS")
            if copy_only:
                require(any(n == "source" and a["source_id"] == aid or
                            n == "history" and tools.deliveries[a["delivery_id"]]["ad_id"] == aid
                            for n, a in used), "retrieve_actual_copy")
            if re.search(r"spoken|audio|music|voiceover", rec["element"], re.I):
                require(any(tools.deliveries[i]["ad_id"] == aid and any(x["audio_ms"] for x in clips)
                            for i, clips in observed.items()), "inspect_audio")
    if any(x in question for x in ("timestamp", "image detail", "actual footage", "new still-image")):
        require(observed and plan["creative_recommendations_json"], "missing_creative_inspection")
    for did in req["reference_ids"]:
        require(did in refs, "cite_requested_reference_" + did)
        require(any(a.get("delivery_id")==did or did in a.get("delivery_ids",[])
                    or a.get("source_id")==did for _,a in used), "retrieve_reference_" + did)
    if "peer creative" in question or "peer performance" in question:
        if "peer creative" in question:
            require(any(tools.ads[tools.deliveries[i]["ad_id"]]["ad_source"]=="peer" for i in observed),
                    "inspect_peer_asset")
        require(any(tools.ads[d["ad_id"]]["ad_source"] == "peer" and
                    (i in refs or d["ad_id"] in refs) for i,d in tools.deliveries.items()),
                "missing_peer_reference")
    if any(w in question for w in ("follow-up", "a/b test", "how would you test")) and "only if" not in question:
        require(proposals, "missing_follow_up")
    if ("forecast" in question or "uncertainty" in question or "confidence interval" in question):
        holds.append("forecast_or_interval_review")
    for did, inspections in observed.items():
        info = tools.history(did)
        if len(info["ad"]["assets"]) > 1:
            require({x["panel"] for x in inspections} == set(range(len(info["ad"]["assets"]))),
                    "inspect_remaining_carousel_panels")
    return sorted(set(holds))


def verdict(plan, tools, used, observed):
    try:
        holds = check(plan, tools, used, observed)
        return dict(errors=[], holds=holds)
    except Invalid as exc:
        return dict(errors=[str(exc)], holds=[])
    except KeyError as exc:
        return dict(errors=["missing_field:" + str(exc.args[0])[:60]], holds=[])
    except (ValueError, TypeError, ArithmeticError, AttributeError, IndexError):
        return dict(errors=["invalid_field_type_or_identifier"], holds=[])
