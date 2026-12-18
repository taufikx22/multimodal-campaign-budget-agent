"""Money and booking facts. No ordering or allocation strategy."""
import re
from decimal import Decimal

def D(n):
    return Decimal(str(n))


def cents(amount):
    v = D(amount)
    if not v.is_finite() or v < 0 or v != v.quantize(Decimal(".01")):
        raise ValueError("Expected nonnegative whole cents in USD")
    return v


def terms(request, ad_id, limit):
    value = request["outcome_value_usd"]
    if value is None:
        match = re.search(r"published and effective on (\d{4}-\d\d-\d\d) are ([^.]+)",
                          request["question"])
        if match and match[1] <= request["as_of"]:
            value = dict((ad, price) for price, ad in re.findall(r"\$(\d+)(?: per qualifying unit)? for (ad_\d+)", match[2])).get(ad_id)
    if limit:
        m = re.search(r"Contribution is \$([\d.]+) per qualifying order", limit["reason"])
        if m:
            value = m[1]
    return value, request["incentive_cost_usd"]


def shared(request):
    text = request["question"]
    group = re.search(r"shared cap covers (ad_\d+) and (ad_\d+) together", text)
    versions = re.findall(r"shared cap published and effective on ([\d-]+) (?:was|is) \$(\d+)", text)
    valid = [(day, v) for day, v in versions if day <= request["as_of"]]
    if group and valid:
        day, v = max(valid)
        return dict(ad_ids=list(group.groups()), effective_on=day, max_spend_usd=v)


def verify(request, placements, allocations):
    total = Decimal(0)
    checks = []
    amounts = {}
    for item in allocations:
        key = item["scope"]["scope_id"], item["ad_variant_id"]
        if key not in placements:
            raise ValueError("Unknown client placement")
        amount = cents(item["allocation_usd"])
        amounts[key] = amounts.get(key, Decimal(0)) + amount
        total += amount
    def check(label, used, cap):
        if cap is not None:
            checks.append(dict(source_id=label, used=str(used), cap=str(cap), fits=used <= cents(cap)))
    def spent(scope=None, ads=None):
        return sum((cents(x["allocation_usd"]) for x in allocations
                    if (scope is None or scope == x["scope"]["scope_id"])
                    and (ads is None or x["ad_variant_id"] in ads)), Decimal(0))
    checked_scopes = set()
    for (sid, ad), amount in amounts.items():
        if not amount:
            continue
        scope, limit = placements[sid, ad]
        if sid not in checked_scopes:
            check(sid, spent(sid), scope["max_spend_usd"] if scope["eligible"] else 0)
            checked_scopes.add(sid)
        if limit:
            check(limit["limit_id"], amount, limit["max_spend_usd"])
            if limit["remaining_capacity"] == 0:
                check(limit["limit_id"], amount, 0)
            if limit["reason"].startswith(("Signed indivisible booking", "Signed account finance terms")):
                checks.append(dict(source_id=limit["limit_id"], fits=len([a for a in amounts.values() if a])==1,
                                   rule="mutually exclusive full booking"))
                checks.append(dict(source_id=limit["limit_id"], fits=amount == cents(limit["max_spend_usd"]),
                                   rule="full price"))
    cap = shared(request)
    if cap:
        check(request["case_id"], spent(ads=cap["ad_ids"]), cap["max_spend_usd"])
    budget = cents(request["budget_usd"])
    check(request["case_id"], total, budget)
    return dict(case_id=request["case_id"], budget=str(budget), rollout=str(total), remaining=str(budget-total),
                checks=checks, numeric_checks_pass=all(x["fits"] for x in checks),
                pending_review="Creative, positive unit capacity, menu overlaps and narrative restrictions")


def check_options(request, placements, options):
    """Check a caller-transcribed set of fixed options, never pick or infer options."""
    allocations = []
    seen = set()
    overlaps = []
    markets = {}
    for option in options:
        for group in option["exclusive_groups"]:
            if group in seen:
                overlaps.append(group)
            seen.add(group)
        for leg in option["legs"]:
            sid = leg["scope_id"]
            allocations.append(dict(scope={"scope_id": sid}, ad_variant_id=leg["ad_id"],
                                    allocation_usd=leg["price_usd"]))
            if leg["numerator"] > leg["denominator"]:
                raise ValueError("Invalid projected rate counts")
            counts = markets.setdefault(sid, [0, 0, 0])
            for i, key in enumerate(("numerator", "denominator", "outcomes")):
                counts[i] += leg[key]
    result = verify(request, placements, allocations)
    n, d, q = (sum(values) for values in zip(*markets.values()))
    limit = D(request["secondary_limit_pct"]) * d
    meets = 100*n <= limit if request["secondary_operator"] == "<=" else 100*n >= limit
    result.update(status="projected", inputs="Caller supplied, verify against signed plan",
                  overlaps=overlaps, by_scope_n_d_q=markets, qualifying_outcomes=q,
                  numerator=n, denominator=d, portfolio_meets_limit=meets if d else None)
    result["numeric_checks_pass"] &= not overlaps and bool(d) and meets
    return result
