"""Verify signed options directly against source clauses. No ranking or strategy."""
import re
from itertools import combinations
from decimal import Decimal
from .constraints import check_options, verify, cents


def menu(t):
    q = t.req["question"]
    if "fixed booking options" not in q:
        return []
    def leg(region, ad, cost, outcomes, n, d):
        matches = [sid for sid, aid in t.placements if aid == ad and t.scopes[sid]["region"] == region]
        if len(matches) != 1:
            raise ValueError("ambiguous signed market")
        return dict(scope_id=matches[0], ad_id=ad, price_usd=int(cost), outcomes=int(outcomes),
                    numerator=int(n), denominator=int(d))
    options = []
    for price, ad, area, outcomes, den, num in re.findall(
            r"spend \$(\d+) on (ad_\d+) in (.+?) for (\d+) qualifying orders from (\d+) installs with (\d+) expected uninstalls?", q):
        options.append(dict(exclusive_groups=[area], legs=[leg(area, ad, price, outcomes, num, den)]))
    bundle = re.search(r"bundle: spend (.+?)\. The bundle projects (.+?)\.", q)
    if not bundle or "overlaps both standalone buys" not in q or len(options) != 2:
        raise ValueError("Unrecognized signed option terms")
    counts = {area: (n,d) for n,d,area in re.findall(r"(\d+)(?: uninstalls?)? from (\d+) (\w+) installs", bundle[2])}
    legs = [leg(area, ad, cost, outcomes, *counts[area]) for cost,area,ad,outcomes in
            re.findall(r"\$(\d+) on (\w+) (ad_\d+) for (\d+)", bundle[1])]
    if len(legs) != 2:
        raise ValueError("Incomplete bundle")
    options.append(dict(exclusive_groups=list(counts), legs=legs))
    return options


def line_key(allocations):
    return sorted((x["scope"]["scope_id"], x["ad_variant_id"], cents(x["allocation_usd"]))
                  for x in allocations)


def combinations_for(t):
    options = menu(t)
    local = re.search(r"(\d+)% uninstall cap in every funded market", t.req["question"])
    for size in range(1, len(options)+1):
        for group in combinations(options, size):
            data = check_options(t.req, t.placements, group)
            legs = [leg for opt in group for leg in opt["legs"]]
            local_ok = not local or all(100*n <= int(local[1])*d and d > 0
                                        for n,d,_ in data["by_scope_n_d_q"].values())
            data.update(legs=legs, local_pass=bool(local_ok), feasible=bool(
                local_ok and data["numeric_checks_pass"]), inputs="signed request",
                limit_ids=[t.current[x["scope_id"],x["ad_id"]]["limit_id"] for x in legs
                           if (x["scope_id"],x["ad_id"]) in t.current])
            yield data


def match_menu(t, allocations):
    if "fixed booking options" not in t.req["question"] or not allocations:
        return None
    for row in combinations_for(t):
        if row["feasible"] and line_key(allocations) == sorted(
                (x["scope_id"], x["ad_id"], cents(x["price_usd"])) for x in row["legs"]):
            return row
    raise ValueError("No eligible signed menu combination matches the rollout")


def minimum(t):
    match = re.search(r"at least (\d+) confirmed outcomes", t.req["question"], re.I)
    return int(match[1]) if match else 1


def alternatives(t, delivery_ids):
    if len(set(delivery_ids)) != len(delivery_ids):
        raise ValueError("Duplicate delivery")
    rows = []
    for i in delivery_ids:
        h = t.history(i)
        if h["ad"]["ad_source"] != "campaign":
            raise ValueError("Peer is benchmark only")
        m = t.metrics([i])
        d = h["delivery"]
        cap = t.current.get((d["scope_id"], d["ad_id"]))
        project = t.booking(i)
        checks = {"scope": h["scope"]["eligible"] == 1,
                  "confirmed": m["primary"]["status"] == "confirmed",
                  "minimum": (m["primary"]["qualifying_outcomes"] or 0) >= minimum(t),
                  "secondary": m["secondary"]["meets_limit"] is True}
        if cap and cap["remaining_capacity"] is not None:
            checks["capacity"] = False if not cap["remaining_capacity"] else None
        if project["status"] == "projected":
            checks["positive"] = project["qualifying_outcomes"] > 0 and (
                project["net_value"] is None or Decimal(project["net_value"]) > 0)
            checks["price"] = verify(t.req,t.placements,[dict(scope=dict(scope_id=d["scope_id"]),
                ad_variant_id=d["ad_id"], allocation_usd=cap["max_spend_usd"])])["numeric_checks_pass"]
        ceilings = {t.req["case_id"]: cents(t.req["budget_usd"])}
        if not h["scope"]["eligible"]:
            ceilings[d["scope_id"]] = Decimal(0)
        elif h["scope"]["max_spend_usd"] is not None:
            ceilings[d["scope_id"]] = cents(h["scope"]["max_spend_usd"])
        if cap and cap["max_spend_usd"] is not None:
            ceilings[cap["limit_id"]] = cents(cap["max_spend_usd"])
        shared = t.constraints()["shared"]
        if shared and d["ad_id"] in shared["ad_ids"]:
            ceilings["shared"] = cents(shared["max_spend_usd"])
        ceiling = min(ceilings.values())
        rows.append(dict(delivery_id=i, checks=checks, projection=project, limit=cap,
                         standalone_ceiling_usd=str(ceiling),
                         binding=[k for k,v in ceilings.items() if v==ceiling],
                         scope=h["scope"], metrics=m))
    return dict(candidates=rows, signed_combinations=list(combinations_for(t)),
                shared=t.constraints()["shared"], minimum=minimum(t),
                scope="Check creative approvals and local unit conversions separately")
