"""Filter publication before resolving authority. ISO dates are calendar days."""


import re
from datetime import date


def visible(row, cutoff):
    return all(row[k] <= cutoff for k in ("delivery_date", "reported_on", "effective_on")
               if k in row)


def snapshot(rows, cutoff, *, event=None, metric=None, days=None):
    if (event is None) == (metric is None):
        raise ValueError("Specify an event or a secondary metric")
    candidates = []
    for r in rows:
        if not visible(r, cutoff):
            continue
        if event is not None:
            if r["stage"] != "outcome" or r["event"] != event:
                continue
        elif r["metric"] != metric or (days is not None and r["window_days"] != days):
            continue
        candidates.append(r)
    ids = [r["report_id"] for r in candidates]

    def result(status, why, row=None):
        return dict(status=status, reason=why, row=row, considered_ids=ids)

    if not candidates:
        return result("unavailable", "No matching published snapshot")
    why = "Latest published replacement in matching series"
    if event is not None:
        def definition(r):
            return (r.get("measurement_definition") or "").lower()
        candidates = [r for r in candidates if not definition(r).startswith(
            ("operational dashboard", "dashboard placeholder", "provisional browser"))]
        if not candidates:
            return result("unavailable", "Only operational counts")
        signed = [r for r in candidates if definition(r).startswith("signed ")]
        if signed:
            candidates = signed
            why = "Latest signed reconciliation over operational or provisional exports"
    elif len({r["window_days"] for r in candidates}) > 1:
        return result("unavailable", "Specify review window")
    latest = max(r["reported_on"] for r in candidates)
    top = [r for r in candidates if r["reported_on"] == latest]
    if len({r["report_id"] for r in top}) != 1:
        return result("unavailable", "Conflicting simultaneous reports")
    row = top[0]
    value = row["count" if event is not None else "numerator"]
    if value is None:
        return result("pending" if row.get("settles_on") else "unavailable", why, row)
    if metric is not None and not row["denominator"]:
        return result("unavailable", "Missing or zero denominator", row)
    if event and "partial window" in definition(row):
        return result("partial_window", why, row)
    return result("confirmed", why, row)


def current_limits(rows, cutoff):
    grouped = {}
    for row in rows:
        if visible(row, cutoff):
            grouped.setdefault((row["scope_id"], row["ad_id"]), []).append(row)
    return [max(group, key=lambda r: (r["effective_on"], r["reported_on"]))
            for group in grouped.values()]


def funnel(rows, cutoff):
    """Return separate series. No automatic conversion of sessions into outcomes."""
    groups = {}
    for r in rows:
        if r["stage"] == "funnel" and visible(r, cutoff):
            groups.setdefault(r["event"], []).append(r)
    result = []
    for group in groups.values():
        row = max(group, key=lambda r: r["reported_on"])
        text = row["measurement_definition"] or ""
        window = re.search(r"Reporting window ([0-9-]+) through ([0-9-]+)", text)
        status = "confirmed"
        if row["count"] is None:
            status = "pending" if row.get("settles_on") else "unavailable"
        elif "first six hours" in text or "partial window" in text.lower():
            status = "partial_window"
        elif text.startswith(("Dashboard placeholder", "Provisional ", "Planning deck")):
            status = "unavailable"
        days = None
        if window:
            days = (date.fromisoformat(window[2]) - date.fromisoformat(window[1])).days + 1
            if window[2] > cutoff or days <= 0:
                status = "partial_window"
        result.append(dict(row, status=status, window_days=days,
                           window=list(window.groups()) if window else None))
    return result
