"""Single-process runtime, durable attempts and versioned decisions."""
import os
import threading
import re
import sqlite3
import time
from decimal import Decimal
from pathlib import Path
from uuid import uuid4

from .media import digest
from .provider import Failure, Gemini, compact, parse, credential
from .store import Archive

CODE = Path(__file__).resolve().parents[1]
DEFAULT = CODE / "runtime.example.json"
from .compatible import Compatible
FACTORIES = {"groq": Compatible, "nvidia": Compatible}


def fingerprint(root, files):
    return digest(compact([(p.relative_to(root).as_posix(), digest(p.read_bytes()))
                           for p in sorted(files) if p.is_file()]).encode())


def redact(text):
    secret = credential()
    if secret and len(secret) >= 8:
        text = text.replace(secret, "[redacted]")
    env = CODE.parent / ".env"
    if env.is_file():
        for line in env.read_text(encoding="utf-8-sig").splitlines():
            k, _, v = line.partition("=")
            v=v.strip().strip(chr(34)+chr(39))
            if k.strip() in ("NVIDIA_API_KEY","GROQ_API_KEY") and len(v)>=8:
                text=text.replace(v,"[redacted]")
    for name, value in os.environ.items():
        if len(value) >= 8 and re.search("API_KEY|TOKEN|PASSWORD|SECRET", name, re.I):
            text = text.replace(value, "[redacted]")
    return re.sub(r"(?i)(?:Bearer\s+|sk-|AIza)[A-Za-z0-9._-]{12,}", "[redacted]", text)


def usage(raw, rates):
    if not raw:
        return None
    inputs = raw.get("promptTokenCount")
    outputs = raw.get("candidatesTokenCount")
    thinking = raw.get("thoughtsTokenCount", 0)
    cached = raw.get("cachedContentTokenCount", 0)
    if not all(type(x) is int and x >= 0 for x in (inputs, outputs, thinking, cached)):
        return None
    outputs += thinking
    if cached > inputs or raw.get("totalTokenCount", inputs + outputs) != inputs + outputs:
        return None
    a, b, c = map(Decimal, rates)
    return inputs + outputs, ((inputs-cached)*a + outputs*b + cached*c)/1000000


class Run:
    """Use one Run per namespace. All budget counters span checkpoint versions."""

    def __init__(self, run_id, mode="sample", config=DEFAULT, archive=None, providers=None, root=None):
        if mode not in ("sample", "simulation", "scored") or not re.fullmatch(r"[a-zA-Z0-9_-]+", run_id):
            raise Failure("invalid_namespace")
        self.mode, self.run_id = mode, run_id
        self.cfg = cfg = parse(Path(config).read_text(encoding="utf8"))
        for k in ("max_calls", "max_rounds", "run_tokens", "case_tokens", "timeout"):
            if type(cfg[k]) is not int or cfg[k] <= 0:
                raise Failure("invalid_limits")
        for k in ("retries", "corrections"):
            if type(cfg[k]) is not int or not 0 <= cfg[k] <= 10:
                raise Failure("invalid_limits")
        for k in ("run_usd", "case_usd"):
            if not Decimal(str(cfg[k])).is_finite() or cfg[k] < 0:
                raise Failure("invalid_budget")
        if not isinstance(cfg.get("min_interval_s",0),(int,float)) or cfg.get("min_interval_s",0)<0:
            raise Failure("invalid_interval")
        self.providers = {}
        self.gate = threading.Lock()
        self.next_call = [0.0]
        roles = ["planner", "media"] + (["visual_review"] if providers is None and "visual_review" in cfg["roles"] else [])
        if providers is None or "reviewer" in providers:
            roles.append("reviewer")
        for role in roles:
            spec = cfg["roles"][role]
            if spec["provider"] not in FACTORIES and providers is None:
                raise Failure("unknown_provider")
            provider = (providers[role] if providers else
                        FACTORIES[spec["provider"]](spec["model"], cfg["timeout"]))
            needs = {"tools", "json"} if role == "planner" else {"json"} if role=="reviewer" else {"image","json"}
            if (provider.simulated != (mode == "simulation") or not needs <= provider.capabilities
                    or not 1 <= spec["output"] <= 65536 or type(spec["output"]) is not int):
                raise Failure("invalid_capability_or_mode")
            if not provider.simulated and (provider.name, provider.model) != (spec["provider"], spec["model"]):
                raise Failure("model_mismatch")
            self.providers[role] = provider
        self.prompts = {r: (CODE / "prompts" / (("reviewer" if r=="visual_review" else r)+".md")).read_text(encoding="utf8")
                        for r in self.providers}
        if self.providers["planner"].name in ("nvidia","groq"):
            from .fast import INSTRUCTIONS
            self.prompts["planner"]=INSTRUCTIONS
        self.archive = archive or Archive()
        data = self.archive.root
        self.version = digest(compact([cfg, self.prompts, mode,
            {k: [v.name, v.model, v.rates] for k, v in self.providers.items()},
            fingerprint(CODE, [*Path(__file__).parent.glob("*.py"), *(CODE/"evaluation").glob("*.py"), CODE/"requirements.txt", CODE/"main.py"]),
            fingerprint(data, (p for p in data.rglob("*") if p.name != "sample_output.csv"))]).encode())
        directory = Path(root or CODE.parent/".runs") / mode / run_id
        directory.mkdir(parents=True, exist_ok=True)
        self.path = directory/"runtime.sqlite"
        self.db = sqlite3.connect(self.path, timeout=60)
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS trace(seq INTEGER PRIMARY KEY, case_id, version, event, data);
        CREATE TABLE IF NOT EXISTS charges(id PRIMARY KEY, case_id, tokens INTEGER, usd TEXT, known INTEGER);
        CREATE TABLE IF NOT EXISTS observations(id PRIMARY KEY, data);
        CREATE TABLE IF NOT EXISTS reviews(id PRIMARY KEY, data);
        CREATE TABLE IF NOT EXISTS candidates(id PRIMARY KEY, data);
        CREATE TABLE IF NOT EXISTS completed(id PRIMARY KEY, data);
        """)

    def checkpoint(self, case):
        return digest(compact([self.version, self.archive.requests[case]]).encode())

    def pace(self):
        interval = float(self.cfg.get("min_interval_s", 0))
        if interval and self.mode != "simulation":
            with self.gate:
                time.sleep(max(0, self.next_call[0] - time.monotonic()))
                self.next_call[0] = time.monotonic() + interval

    def close(self):
        self.db.close()

    def record(self, case, event, **fields):
        with self.db:
            self.db.execute("INSERT INTO trace(case_id,version,event,data) VALUES(?,?,?,?)",
                            (case, self.version, event, redact(compact(dict(
                                run_id=self.run_id, mode=self.mode, time=time.time(), **fields)))))

    def cached(self, key):
        row = self.db.execute("SELECT data FROM observations WHERE id=?", (key,)).fetchone()
        return parse(row[0]) if row else None

    def cache(self, key, value):
        with self.db:
            self.db.execute("INSERT OR REPLACE INTO observations VALUES(?,?)",
                            (key, redact(compact(value))))

    def totals(self, case=None):
        rows = self.db.execute("SELECT tokens,usd,known FROM charges WHERE ? IS NULL OR case_id=?",
                               (case, case)).fetchall()
        return dict(calls=len(rows), unknown=sum(not k for _, _, k in rows),
                    reserved_tokens=sum(n for n, _, _ in rows),
                    reserved_usd=str(sum((Decimal(v) for _, v, _ in rows), Decimal(0))),
                    known_tokens=sum(n for n, _, k in rows if k),
                    known_usd=str(sum((Decimal(v) for _, v, k in rows if k), Decimal(0))))

    def reserve(self, case, attempt, tokens, cost):
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            for scope, key in ((case, "case"), (None, "run")):
                total = self.totals(scope)
                if (total["reserved_tokens"]+tokens > self.cfg[key+"_tokens"]
                        or Decimal(total["reserved_usd"])+cost > Decimal(str(self.cfg[key+"_usd"]))):
                    raise Failure("budget_exhausted")
            if self.totals(case)["calls"] >= self.cfg["max_calls"]:
                raise Failure("call_limit")
            self.db.execute("INSERT INTO charges VALUES(?,?,?,?,0)", (attempt, case, tokens, str(cost)))

    def infer(self, case, role, messages, tools=None):
        model = self.providers[role]
        output = self.cfg["roles"][role]["output"]
        request = dict(system=self.prompts[role], messages=messages, tools=tools, output=output)
        tags = dict(role=role, provider=model.name, model=model.model, rates=model.rates)
        for retry in range(self.cfg["retries"]+1):
            attempt = uuid4().hex
            start = time.monotonic()
            phase = "count"
            try:
                if self.totals(case)["calls"] >= self.cfg["max_calls"]:
                    raise Failure("call_limit")
                inputs = model.count(request)
                if type(inputs) is not int or inputs < 0:
                    raise Failure("invalid_preflight")
                # Count the entire prompt, reserve output with a margin for provider overhead.
                maximum = inputs + 256
                upper = (maximum*Decimal(model.rates[0])+output*Decimal(model.rates[1]))/1000000
                self.reserve(case, attempt, maximum+output, upper)
                sent = time.monotonic()
                phase = "generate"
                self.record(case, "attempt", attempt=attempt, retry=retry, preflight=inputs,
                            reserved_usd=str(upper), preflight_s=sent-start, **tags)
                self.pace()
                reply = model.generate(request)
                phase = "response"
                actual = usage(reply.usage, model.rates)
                self.record(case, "response", attempt=attempt, request_id=reply.request_id,
                            revision=reply.version, usage=reply.usage, finish=reply.finish,
                            latency_s=time.monotonic()-sent,
                            estimated_usd=str(actual[1]) if actual else None, **tags)
                if not actual:
                    raise Failure("usage_unavailable")
                with self.db:
                    self.db.execute("UPDATE charges SET tokens=?,usd=?,known=1 WHERE id=?",
                                    (actual[0], str(actual[1]), attempt))
                if actual[0] > maximum+output or actual[1] > upper:
                    raise Failure("reservation_exceeded")
                return reply
            except Failure as exc:
                if str(exc) not in {"call_limit", "invalid_preflight", "budget_exhausted",
                                    "transient", "quota", "quota_daily", "quota_minute", "authentication", "provider_rejected",
                                    "usage_unavailable", "reservation_exceeded", "invalid_response"}:
                    raise Failure("provider_failure") from None
                self.record(case, "provider_error", phase=phase, attempt=attempt, code=str(exc),
                            elapsed_s=time.monotonic()-start, usage=None, **tags)
                if str(exc) not in ("transient","quota_minute") or retry == self.cfg["retries"]:
                    raise
                time.sleep(65 if str(exc) == "quota_minute" else min(2**retry, 8))
            except Exception:
                self.record(case, "provider_error", phase=phase, attempt=attempt,
                            code="provider_failure", elapsed_s=time.monotonic()-start, usage=None, **tags)
                raise Failure("provider_failure") from None

    def plan(self, case):
        from .planner import execute
        if self.providers["planner"].name in ("nvidia","groq"):
            from .fast import execute
        req = self.archive.requests.get(case)
        if not req or req["sample"] != (self.mode != "scored"):
            raise Failure("invalid_case_or_mode")
        key = digest(compact([self.version, req]).encode())
        row = self.db.execute("SELECT data FROM completed WHERE id=?", (key,)).fetchone()
        if row:
            self.record(case, "resume", key=key)
            return parse(row[0])
        candidate = self.db.execute("SELECT data FROM candidates WHERE id=?", (key,)).fetchone()
        if candidate:
            return parse(candidate[0])
        start = time.monotonic()
        try:
            result = execute(self, case)
        except Failure as exc:
            result = dict(status="failed", reason=str(exc))
        except Exception:
            result = dict(status="failed", reason="unexpected_runtime_error")
        if result["status"] in ("accepted", "review_required"):
            serialized = compact(result)
            if redact(serialized) != serialized:
                result = dict(status="failed", reason="sensitive_result")
            else:
                with self.db:
                    if result["status"] == "accepted":
                        self.db.execute("INSERT INTO completed VALUES(?,?)", (key, serialized))
                    else:
                        self.db.execute("INSERT OR REPLACE INTO candidates VALUES(?,?)", (key, serialized))
        self.record(case, "end", result=result, totals=self.totals(case), elapsed_s=time.monotonic()-start)
        return result
