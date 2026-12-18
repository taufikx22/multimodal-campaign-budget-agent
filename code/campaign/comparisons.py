from .metrics import maturity


def analyze(rows, calculate):
    arms = {}
    seen = {}
    for row in rows:
        delivery = row["delivery_id"]
        arm = row["arm_id"]
        if delivery in seen:
            if seen[delivery] != row:
                raise ValueError("Conflicting assignment")
            continue
        seen[delivery] = row
        arms.setdefault(arm, []).append(delivery)
    results = {arm: calculate(ids) for arm, ids in arms.items()}
    states = [result[key]["status"] for result in results.values()
              for key in ("primary", "secondary")]
    status = maturity(states)
    if len(arms) != 2:
        status = "insufficient"
    elif status == "confirmed":
        status = "completed"
    elif status == "unavailable" and "confirmed" in states:
        status = "insufficient"
    return dict(status=status, arms=results, assignments=list(seen.values()),
                reported_on=max((r["reported_on"] for r in rows), default=None))
