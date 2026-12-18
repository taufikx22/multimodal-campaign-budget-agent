"""Bind tools to one case in the host. Only expose call() to a model."""
from copy import deepcopy
from inspect import signature

from . import comparisons, constraints
from .citations import Registry
from .metrics import aggregate, projection, ratio
from .temporal import current_limits, funnel, snapshot, visible


class CaseTools:
    def __init__(self, archive, case_id):
        if case_id not in archive.requests:
            raise ValueError("Unknown case")
        self.req = archive.requests[case_id]
        self.brief = archive.briefs[self.req["campaign_id"]]
        self.day = self.req["as_of"]
        self.registry = Registry()
        add = self.registry.add
        add("request", self.req, "case_id")
        add("brief", self.brief, "campaign_id")
        self.scopes = {}
        self.ads = {}
        self.deliveries = {}
        self.histories = {}
        self.limits = []
        self.tests = {}
        scopes = list(archive.by_case.get(case_id, []))
        refs = set(self.req["reference_ids"])
        if not refs:
            # Some briefs identify the peer by brand and market instead of ID.
            question = self.req["question"].casefold()
            for s in archive.by_case.get(None, []):
                if not s["region"] or s["region"].casefold() not in question:
                    continue
                for d in archive.by_scope.get(s["scope_id"], []):
                    ad = archive.ads[d["ad_id"]]
                    if (ad["campaign_id"] == self.req["campaign_id"] and ad["brand"]
                            and ad["brand"].casefold() in question and visible(d, self.day)):
                        refs.add(d["delivery_id"])
        for did in sorted(refs):
            row = archive.deliveries.get(did)
            if row and visible(row, self.day):
                scope = archive.scopes[row["scope_id"]]
                if scope["case_id"] is None:
                    scopes.append(scope)
        for scope in scopes:
            sid = scope["scope_id"]
            peer = scope["case_id"] is None
            for row in archive.by_scope.get(sid, []):
                did = row["delivery_id"]
                if not visible(row, self.day) or (peer and did not in refs):
                    continue
                ad = archive.ads[row["ad_id"]]
                if ad["campaign_id"] != self.req["campaign_id"] or peer != (ad["ad_source"] == "peer"):
                    raise ValueError("Invalid campaign linkage")
                self.ads[ad["ad_id"]] = ad
                add("ad", ad, "ad_id")
                self.deliveries[did] = row
                add("delivery", row, "delivery_id")
                history = self.histories[did] = {}
                for table, by_delivery in archive.reports.items():
                    records = [r for r in by_delivery.get(did, []) if visible(r, self.day)]
                    history[table] = records
                    for r in records:
                        if table == "ab_tests":
                            self.tests.setdefault(r["comparison_id"], []).append(r)
                        else:
                            add(table, r, "segment_report_id" if table == "video_segment_metrics"
                                else "report_id")
            self.scopes[sid] = scope
            add("scope", scope, "scope_id")
            if not peer:
                for limit in archive.limits.get(sid, []):
                    if visible(limit, self.day) and any(
                        d["scope_id"] == sid and d["ad_id"] == limit["ad_id"]
                        for d in self.deliveries.values()):
                        self.limits.append(limit)
                        add("limit", limit, "limit_id")
        for cid, rows in self.tests.items():
            add("comparison", dict(comparison_id=cid, assignments=rows), "comparison_id")
        self.current = {(r["scope_id"], r["ad_id"]): r for r in current_limits(self.limits, self.day)}
        self.placements = {}
        for d in self.deliveries.values():
            key = d["scope_id"], d["ad_id"]
            scope = self.scopes[d["scope_id"]]
            if scope["case_id"] == case_id:
                self.placements[key] = scope, self.current.get(key)

    def _delivery(self, did):
        if did not in self.deliveries:
            raise ValueError("Delivery unavailable in case at cutoff")
        return self.deliveries[did]

    def overview(self):
        """Request, full brief, scopes, compact delivery index and available comparisons."""
        return dict(request=self.req, brief=self.brief, scopes=list(self.scopes.values()),
                    deliveries=[dict(delivery_id=k, scope_id=d["scope_id"], ad_id=d["ad_id"],
                                     source=self.ads[d["ad_id"]]["ad_source"],
                                     spend_usd=d["spend_usd"]) for k, d in self.deliveries.items()],
                    comparison_ids=list(self.tests), missing_refs=sorted(
                        set(self.req["reference_ids"])-self.deliveries.keys()))

    def source(self, source_id):
        """Verify an exact source ID and return kind and cutoff-visible record."""
        return self.registry.resolve(source_id)

    def history(self, delivery_id):
        """Delivery, scope, ad with ordered assets, and all visible reports by table."""
        d = self._delivery(delivery_id)
        return dict(delivery=d, scope=self.scopes[d["scope_id"]], ad=self.ads[d["ad_id"]],
                    **self.histories[delivery_id])

    def engagement(self, delivery_id):
        """Single-delivery funnel series, observation windows and diagnostic rates."""
        h = self.history(delivery_id)
        d = h["delivery"]
        rows = funnel(h["outcome_reports"], self.day)
        for row in rows:
            row["per_100_impressions"] = None
            if row["status"] == "confirmed" and row["event"] in (
                    "outbound_click", "engagement_interaction", "landing_engaged_session"):
                row["per_100_impressions"] = ratio(100*row["count"], d["impressions"])
        return dict(delivery_id=delivery_id, impressions=d["impressions"], series=rows,
                    interactions_pct=ratio(100*d["interactions"], d["impressions"])
                    if d["interactions"] is not None else None)

    def segments(self, delivery_id):
        """Original-time engagement segments, observed extent and ad asset paths."""
        h = self.history(delivery_id)
        rows = sorted(h["video_segment_metrics"], key=lambda r: r["segment_start_ms"])
        return dict(delivery_id=delivery_id, ad_id=h["ad"]["ad_id"], assets=h["ad"]["assets"],
                    extent_ms=[rows[0]["segment_start_ms"], max(r["segment_end_ms"] for r in rows)]
                    if rows else None, segments=[dict(r, cta_per_100=ratio(
                        100*r["cta_clicks"] if r["cta_clicks"] is not None else None,
                        r["playbacks_at_start"])) for r in rows])

    def resolve(self, delivery_id, metric=None, days=None):
        """Selected outcome and review with reasons. Optional alternate audit name/window."""
        h = self.history(delivery_id)
        d = h["delivery"]
        peer = h["ad"]["ad_source"] == "peer"
        event = self.req["success_event"]
        if peer:
            events = {r["event"] for r in h["outcome_reports"] if r["stage"] == "outcome"}
            if len(events) != 1:
                raise ValueError("Missing or ambiguous peer definition")
            event = next(iter(events))
            if metric is None:
                names = {r["metric"] for r in h["secondary_reports"]}
                metric = next(iter(names)) if len(names) == 1 else ""
        limit = self.current.get((d["scope_id"], d["ad_id"]))
        return dict(delivery=d, limit=limit, terms=constraints.terms(self.req, d["ad_id"], limit),
                    outcome=snapshot(h["outcome_reports"], self.day, event=event),
                    review=snapshot(h["secondary_reports"], self.day,
                                    metric=metric if metric is not None else self.req["secondary_metric"],
                                    days=days))

    def metrics(self, delivery_ids, days=None):
        """Pool distinct client deliveries or one peer. Returns metrics, raw bases and IDs."""
        parts = [self.resolve(i, days=days) for i in delivery_ids]
        peers = [p for p in parts if self.ads[p["delivery"]["ad_id"]]["ad_source"] == "peer"]
        if peers:
            if len(parts) != 1:
                raise ValueError("Peer benchmarks must be separate")
            p = peers[0]
            event = p["outcome"]["row"]["event"]
            metric = (p["review"]["row"] or {}).get("metric")
            benchmark = dict(self.req, objective="cost_per_outcome", success_event=event,
                             secondary_metric=metric)
            result = aggregate(benchmark, parts)
            result["secondary"].update(operator=None, limit=None, meets_limit=None)
            return dict(result, source="peer")
        return dict(aggregate(self.req, parts), source="campaign")

    def individual_metrics(self, delivery_ids):
        """Compute separate placement results for many IDs in one call, without pooling."""
        result = {}
        for did in delivery_ids:
            item = self.metrics([did])
            result[did] = {key: {k: v for k, v in item[key].items()
                           if k not in ("resolutions", "definitions", "windows", "inputs")}
                           for key in ("primary", "secondary")}
            d = self.deliveries[did]
            result[did].update(ad_variant_id=d["ad_id"], scope={"scope_id": d["scope_id"]},
                               eligible=self.scopes[d["scope_id"]]["eligible"])
        return result

    def alternatives(self, delivery_ids):
        """Check selected client alternatives and enumerate signed overlapping options."""
        from .options import alternatives
        return alternatives(self, delivery_ids)

    def experiment(self, allocations):
        """Check signed test costs, gates, rosters and dates after proposed rollout."""
        from .experiments import quotes
        budget = self.check_budget(allocations)
        if not budget["numeric_checks_pass"]:
            raise ValueError("Invalid rollout")
        return quotes(self, budget["remaining"])

    def booking(self, delivery_id):
        """Whole-outcome projection at a signed full booking price, if supplied."""
        p = self.resolve(delivery_id)
        limit = p["limit"]
        if not limit or not limit["reason"].startswith(("Signed indivisible booking",
                                                        "Signed account finance terms")):
            return dict(status="unavailable", delivery_id=delivery_id)
        return projection(limit["max_spend_usd"], self.metrics([delivery_id]), *p["terms"])

    def constraints(self):
        """Request budget, narrative, shared cap, local approvals and revision history."""
        return dict(case_id=self.req["case_id"], budget_usd=self.req["budget_usd"],
                    question=self.req["question"], shared=constraints.shared(self.req),
                    scopes=[s for s in self.scopes.values() if s["case_id"]],
                    limit_history=self.limits, current=list(self.current.values()),
                    historical_spend={k: d["spend_usd"] for k, d in self.deliveries.items()
                                      if self.scopes[d["scope_id"]]["case_id"]})

    def check_budget(self, allocations):
        """Check caller-supplied rollout amounts against numeric caps. No approval implied."""
        return constraints.verify(self.req, self.placements, allocations)

    def check_options(self, options):
        """Verify transcribed fixed option legs, exclusive groups and pooled secondary limit."""
        return constraints.check_options(self.req, self.placements, options)

    def comparison(self, comparison_id):
        """Recorded design, visible membership, maturity and pooled metrics by arm."""
        if comparison_id not in self.tests:
            raise ValueError("Comparison unavailable")
        return dict(comparison_id=comparison_id,
                    **comparisons.analyze(self.tests[comparison_id], self.metrics))

    @classmethod
    def contracts(cls):
        allocation = obj({"ad_variant_id": STRING, "scope": obj({"scope_id": STRING}),
                          "allocation_usd": {"type": "number", "minimum": 0}})
        count = {"type": "integer", "minimum": 0}
        leg = obj(dict(scope_id=STRING, ad_id=STRING, price_usd={"type": "number", "minimum": 0},
                       numerator=count, denominator=count, outcomes=count))
        option = obj(dict(exclusive_groups={"type": "array", "items": STRING},
                          legs={"type": "array", "items": leg, "minItems": 1}))
        types = {"options": {"type": "array", "items": option, "minItems": 1},
                 "delivery_ids": {"type": "array", "items": STRING, "minItems": 1,
                                  "uniqueItems": True},
                 "allocations": {"type": "array", "items": allocation},
                 "days": {"type": "integer", "minimum": 0}}
        result = {}
        for name in NAMES:
            fn = getattr(cls, name)
            args = list(signature(fn).parameters.values())[1:]
            params = obj({a.name: types.get(a.name, STRING) for a in args})
            params["required"] = [a.name for a in args if a.default is a.empty]
            result[name] = dict(description=fn.__doc__, parameters=params)
        return result

    def call(self, name, **kwargs):
        if name not in NAMES:
            raise ValueError("Unknown tool")
        validate(kwargs, self.contracts()[name]["parameters"])
        return deepcopy(getattr(self, name)(**kwargs))


NAMES = ("alternatives", "experiment", "individual_metrics", "overview", "engagement", "source", "history", "segments", "resolve", "metrics",
         "booking", "constraints", "check_budget", "check_options", "comparison")
STRING = {"type": "string"}


def obj(properties):
    return dict(type="object", properties=properties, required=list(properties),
                additionalProperties=False)


def validate(value, schema):
    if value is None and schema.get("nullable"):
        return
    kind = schema["type"]
    if "enum" in schema and value not in schema["enum"]:
        raise ValueError("Invalid enumeration")
    if kind == "object" and isinstance(value, dict):
        if set(schema["required"]) <= value.keys() <= schema["properties"].keys():
            for k, v in value.items():
                validate(v, schema["properties"][k])
            return
    elif kind == "array" and isinstance(value, list) and len(value) >= schema.get("minItems", 0):
        for v in value:
            validate(v, schema["items"])
        if not schema.get("uniqueItems") or len(set(value)) == len(value):
            return
    elif kind == "boolean" and type(value) is bool:
        return
    elif kind == "string" and isinstance(value, str):
        return
    elif kind in ("number", "integer") and type(value) in ((int, float) if kind == "number" else (int,)):
        if value >= schema.get("minimum", float("-inf")):
            return
    raise ValueError(f"Invalid tool argument, expected {kind}")
