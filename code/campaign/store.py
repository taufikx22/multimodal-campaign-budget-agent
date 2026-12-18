"""One read-only release index, shared by all case sessions."""
import csv
import re
import sqlite3
from contextlib import closing
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "dataset"
DIRECTIONS = {"cost_per_outcome": "min", "net_value": "max", "max_confirmed_outcomes": "max"}


def index(rows, key, many=False):
    result = {}
    for row in rows:
        k = row[key]
        if many:
            result.setdefault(k, []).append(row)
        elif k in result:
            raise ValueError(f"Duplicate {key}: {k}")
        else:
            result[k] = row
    return result


def requests(root, sample):
    name = ("sample_" if sample else "") + "marketing_requests.csv"
    with (root / name).open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            for key in ("as_of", "decision_deadline"):
                date.fromisoformat(r[key])
            yield dict(r, sample=sample, direction=DIRECTIONS[r["objective"]],
                       reference_ids=re.findall(r"\bdelivery_\d+\b", r["question"]),
                       outcome_value_usd=r["outcome_value_usd"] or None,
                       incentive_cost_usd=r["incentive_cost_usd"] or None)


def briefs(root):
    for p in (root / "campaign_briefs").glob("*.md"):
        raw = p.read_text(encoding="utf8")
        fields = {key.lower().replace(" ", "_"): val.strip(" \x60")
                  for key, val in re.findall(r"\*\*([^*]+)\*\* (.+)", raw)}
        yield dict(fields, path=p.relative_to(root).as_posix(), text=raw)


class Archive:
    def __init__(self, root=ROOT):
        self.root = Path(root).resolve()
        self.requests = index((r for sample in (True, False)
                               for r in requests(self.root, sample)), "case_id")
        self.briefs = index(briefs(self.root), "campaign_id")
        # Table names are fixed here. No case or tool input reaches SQL.
        def load(table, key, many=False):
            uri = (self.root / (table + ".sqlite")).as_uri() + "?mode=ro"
            with closing(sqlite3.connect(uri, uri=True)) as db:
                db.row_factory = sqlite3.Row
                db.execute("PRAGMA query_only=ON")
                return index(map(dict, db.execute(f'SELECT * FROM "{table}"')), key, many)

        self.scopes = load("case_scopes", "scope_id")
        self.by_case = index(self.scopes.values(), "case_id", True)
        self.ads = load("ads", "ad_id")
        for ad in self.ads.values():
            ad["assets"] = ad["media_path"].splitlines()
            for path in ad["assets"]:
                p = (self.root / path).resolve()
                if not p.is_relative_to(self.root / "media") or not p.is_file():
                    raise ValueError(f"Invalid media path {path}")
        self.deliveries = load("delivery_report", "delivery_id")
        self.by_scope = index(self.deliveries.values(), "scope_id", True)
        self.limits = load("ad_limits", "scope_id", True)
        self.reports = {t: load(t, "delivery_id", True) for t in
                        ("outcome_reports", "secondary_reports", "video_segment_metrics", "ab_tests")}
        self.tests = index((r for group in self.reports["ab_tests"].values()
                            for r in group), "comparison_id", True)
