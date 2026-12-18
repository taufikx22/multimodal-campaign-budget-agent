"""Native structured decision handoff. Domain checks remain independent."""
from .tools import STRING, obj


def optional(required, **extra):
    spec = obj(required)
    spec["properties"] = dict(required, **extra)
    return spec


def array(items):
    return {"type": "array", "items": items}


NUM = {"type": "number"}
BOOL = {"type": "boolean"}
PLACEMENT = dict(ad_variant_id=STRING, scope=obj({"scope_id": STRING}))
BASE = dict(name=STRING, unit=STRING, value=dict(NUM, nullable=True),
            status=dict(STRING, enum=["confirmed", "pending", "partial_window",
                                      "unavailable", "projected"]))
SECONDARY = dict(BASE, operator=STRING, limit=NUM, meets_limit=dict(BOOL, nullable=True))
FORECAST = optional(dict(status=STRING, basis_id=STRING, unit=STRING, qualifying_outcomes=NUM),
                    net_value_usd=NUM, numerator=NUM, denominator=NUM)
METRIC = optional(dict(PLACEMENT, primary=obj(BASE),
                       secondary=optional(SECONDARY, numerator=dict(NUM, nullable=True),
                                          denominator=dict(NUM, nullable=True))),
                  forecast=FORECAST, delivery_ids=array(STRING), qualifying_outcomes=dict(NUM, nullable=True),
                  spend_usd=NUM)
COMPARISON = optional(dict(status=dict(STRING, enum=["analyzed", "proposed"]),
                           comparison_id=dict(STRING, nullable=True), arms=array(STRING),
                           varied=array(STRING), held_fixed=array(STRING)),
                      decision_rule=STRING, finding=STRING, estimated_cost_usd=NUM,
                      available_for_test_usd=NUM, fits_budget=BOOL, fits_deadline=BOOL,
                      timing=STRING, sample_sizes=STRING, slot=STRING, start=STRING, ready=STRING,
                      fits_inventory=BOOL, required_per_arm=NUM, available_per_arm=NUM,
                      daily_per_arm=NUM, review_days=NUM, delivery_days=NUM)
CREATIVE = optional(dict(ad_variant_id=dict(STRING, nullable=True), element=STRING,
                         proposed_change=STRING), reference=STRING, source_id=STRING, reason=STRING)
SUBMIT = dict(description="Submit the entire structured decision alone after tool checks.",
              parameters=obj(dict(case_id=STRING,
                                  allocations_json=array(obj(dict(PLACEMENT, allocation_usd=NUM))),
                                  unallocated_budget_usd=NUM, decision_metrics_json=array(METRIC),
                                  comparisons_json=array(COMPARISON),
                                  creative_recommendations_json=array(CREATIVE),
                                  evidence_refs_json=array(obj(dict(source_id=STRING, detail=STRING))),
                                  rationale=STRING)))
