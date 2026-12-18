"""Pool counts before division. Numeric outputs use decimal strings or integer counts."""
from decimal import Decimal

from .constraints import D


def ratio(n, d):
    return None if n is None or not d else str(D(n) / D(d))


def maturity(states):
    for state in ("unavailable", "pending", "partial_window"):
        if state in states:
            return state
    return "confirmed"


def pooled(parts, key):
    snapshots = [p[key] for p in parts]
    rows = [s["row"] for s in snapshots if s["row"]]
    state = maturity([s["status"] for s in snapshots])
    def basis(r):
        # A correction to retained units does not redefine the qualifying event.
        text = r.get("measurement_definition") or ""
        return None if text.startswith("Signed return reconciliation.") else text or None

    signatures = {(r.get("event"), basis(r), r.get("metric"),
                   r.get("window_days")) for r in rows}
    conflict = len(signatures) > 1 and state == "confirmed"
    if conflict:
        state = "unavailable"
    return dict(status=state, incompatible=conflict,
                report_ids=[r["report_id"] for r in rows],
                resolutions=[dict(delivery_id=p["delivery"]["delivery_id"],
                                  **{k: v for k, v in p[key].items() if k != "row"})
                             for p in parts]), rows


def aggregate(request, parts):
    if not parts or len({p["delivery"]["delivery_id"] for p in parts}) != len(parts):
        raise ValueError("Expected distinct deliveries")
    primary, outcomes = pooled(parts, "outcome")
    secondary, reviews = pooled(parts, "review")
    spend = sum(D(p["delivery"]["spend_usd"]) for p in parts)
    q = sum(r["count"] for r in outcomes) if primary["status"] == "confirmed" else None
    obj = request["objective"]
    value = q
    unit = "count"
    if obj == "cost_per_outcome":
        value, unit = ratio(spend, q), "USD"
        if q == 0:
            primary.update(status="unavailable", reason="Zero qualifying outcomes")
    elif obj == "net_value":
        unit, value = "USD", None
        if any(p["terms"][0] is None for p in parts):
            primary.update(status="unavailable", reason="Missing applicable unit contribution")
        elif q is not None:
            gross = sum((D(p["terms"][0])-D(p["terms"][1] or 0))*p["outcome"]["row"]["count"]
                        for p in parts)
            value = str(gross-spend)
    elif obj != "max_confirmed_outcomes":
        raise ValueError("Unknown objective")
    primary.update(name=obj, unit=unit, value=value, qualifying_outcomes=q, spend_usd=str(spend),
                   event=request["success_event"],
                   definitions=[r["measurement_definition"] for r in outcomes])
    n = d = rate = passes = None
    op = request["secondary_operator"]
    if op not in ("<=", ">="):
        raise ValueError("Invalid operator")
    if secondary["status"] == "confirmed":
        n = sum(r["numerator"] for r in reviews)
        d = sum(r["denominator"] for r in reviews)
        rate = ratio(100*n, d)
        boundary = D(request["secondary_limit_pct"])*d
        passes = 100*n <= boundary if op == "<=" else 100*n >= boundary
    secondary.update(name=request["secondary_metric"], unit="percent", value=rate,
                     numerator=n, denominator=d, operator=op, limit=request["secondary_limit_pct"],
                     meets_limit=passes, windows=[r["window_days"] for r in reviews],
                     inputs=[(r["numerator"], r["denominator"]) for r in reviews])
    totals = {}
    for key in ("impressions", "clicks", "interactions", "video_starts"):
        counts = [p["delivery"][key] for p in parts]
        totals[key] = None if None in counts else sum(counts)
    totals["ctr_pct"] = ratio(100*totals["clicks"], totals["impressions"])
    return dict(primary=primary, secondary=secondary, engagement=totals,
                delivery_ids=[p["delivery"]["delivery_id"] for p in parts],
                terms=[p["terms"] for p in parts], case_id=request["case_id"],
                limit_ids=[p["limit"]["limit_id"] for p in parts if p["limit"]])


def projection(price, metrics, contribution=None, incentive=None):
    from .constraints import cents
    cost = cents(price)
    p = metrics["primary"]
    spend = D(p["spend_usd"])
    q = p["qualifying_outcomes"]
    if q is None or not spend:
        return dict(status="unavailable")
    count = int(cost*q // spend)
    net = None if contribution is None else str(count*(D(contribution)-D(incentive or 0))-cost)
    return dict(status="projected", price=str(cost), qualifying_outcomes=count, net_value=net,
                delivery_ids=metrics["delivery_ids"], report_ids=p["report_ids"],
                limit_ids=metrics["limit_ids"], case_id=metrics["case_id"])
