"""Release quote extraction and parallel-arm experiment arithmetic."""
import re
from datetime import date, datetime, timedelta
from math import ceil

from .constraints import cents

DAY = r"\d{4}-\d\d-\d\d|(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}"


def calendar(text, year):
    if "-" in text:
        return date.fromisoformat(text)
    return datetime.strptime(f"{text} {year}", "%B %d %Y").date()


def schedule(start, review, required, available, throughput, deadline):
    """Per-arm inputs. Capacity is unique people for the whole slot."""
    if any(len(v) != 2 for v in (required, available, throughput)):
        raise ValueError("two arms required")
    if review < 0 or min(required) <= 0 or min(available + throughput) < 0:
        raise ValueError("invalid schedule")
    days = max(ceil(n / d) for n, d in zip(required, throughput)) if min(throughput) else None
    ready = start + timedelta(days=days + review) if days else None
    return dict(start=start.isoformat(), review_days=review, required=required,
                available=available, throughput=throughput, delivery_days=days,
                fits_inventory=all(n <= a for n, a in zip(required, available)),
                ready=ready.isoformat() if ready else None,
                deadline=deadline.isoformat() if deadline else None,
                fits_deadline=bool(ready and ready <= deadline) if deadline else None)


def price(residual, allowance, *, arms=None, fee=0, total=None):
    if total is None:
        if not arms or len(arms) != 2:
            raise ValueError("both prices required")
        cost = sum(map(cents, arms)) + cents(fee)
    else:
        if arms or fee:
            raise ValueError("total already quoted")
        cost = cents(total)
    room = min(cents(residual), cents(allowance))
    return dict(estimated_cost_usd=str(cost), available_for_test_usd=str(cents(residual)),
                allowance_usd=str(allowance), fits_budget=cost <= room,
                headroom_usd=str(room-cost))


def gate(tools):
    match = re.search(r"for (ad_\d+) only if the current cohort has a settled count of zero",
                      tools.req["question"], re.I)
    if not match:
        return None
    ids = [i for i, d in tools.deliveries.items() if d["ad_id"] == match[1]
           and tools.scopes[d["scope_id"]]["eligible"]]
    rows = [tools.resolve(i)["outcome"] for i in ids]
    return dict(ad_id=match[1], deliveries=ids, outcomes=rows,
                met=len(rows) == 1 and rows[0]["status"] == "confirmed" and rows[0]["row"]["count"] == 0)


def quotes(tools, residual):
    q = tools.req["question"]
    allowance = re.search(r"USD ([\d.]+) ", tools.brief["testing_allowance"])[1]
    year = int(tools.day[:4])
    options = []
    seen = set()
    sources = [(tools.req["case_id"], q)]
    sources.extend((r["limit_id"], r["reason"]) for r in tools.current.values())
    for source, text in sources:
        if text in seen:
            continue
        seen.add(text)
        money = re.search(r"\$(\d+)(?: of media)?(?: per arm| for each arm|-per-arm)", text)
        setup = re.search(r"(?:one-time |setup is )\$(\d+)", text)
        slots = re.findall(r"(\w+) costs \$(\d+) total, needs (\d+)([^.]+)", text)
        if not money and not slots:
            continue
        schedule_args = None
        if "delivery days" in text:
            start = re.search(r"(?:slot is |begins |Start )(" + DAY + ")", text)
            deadline = re.search(DAY, q)
            delay = re.search(r"allow (two|\d+) (?:more )?days after delivery", text, re.I)
            if not (start and deadline and delay):
                raise ValueError("Unresolved signed test calendar")
            schedule_args = dict(start=calendar(start[1], year),
                                 deadline=calendar(deadline[0], year),
                                 review=int(delay[1].lower().replace("two", "2")))
        def add(name, pricing, roster, n=None):
            row = dict(slot=name, source_id=source, **pricing)
            if schedule_args:
                if n is None:
                    n = re.search(r"(?:book|takes) (\d+)", roster)[1]
                stock = re.search(r"(\d+) (?:available|approved unique users) per arm", roster)
                rate = re.search(r"(\d+) (?:assigned )?per arm (?:per|each) day", roster)
                if not stock or not rate:
                    raise ValueError("Unresolved signed inventory")
                row.update(schedule(**schedule_args, required=[int(n)]*2,
                                    available=[int(stock[1])]*2, throughput=[int(rate[1])]*2))
            row["feasible"] = all(row.get(k, True) for k in ("fits_inventory", "fits_budget", "fits_deadline"))
            options.append(row)
        if money:
            fee = int(setup[1]) if setup else 0
            add("quoted", price(residual, allowance, arms=[money[1]]*2, fee=fee), text)
        for name, cost, n, roster in slots:
            add(name, price(residual, allowance, total=cost), roster, n)
    return dict(case_id=tools.req["case_id"], condition=gate(tools), alternatives=options,
                mutually_exclusive=len(options)>1, scope="Feasibility only for stated constraints")
