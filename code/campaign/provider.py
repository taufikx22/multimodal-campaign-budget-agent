"""Provider boundary. No vendor SDK, environment-selected base URL or request logging."""
import base64
import json
import os
from pathlib import Path
from dataclasses import dataclass, field
from datetime import datetime, timezone
from http.client import HTTPSConnection
from typing import Protocol


class Failure(Exception):
    """Only fixed public error codes should cross this boundary."""


@dataclass
class Reply:
    text: str = ""
    calls: list = field(default_factory=list)
    request_id: str | None = None
    usage: dict | None = None
    finish: str = "STOP"
    version: str | None = None
    # Private transport state for native tool continuations. Never serialized to logs.
    continuation: object = field(default=None, repr=False)


class Provider(Protocol):
    name: str
    model: str
    capabilities: set
    rates: tuple  # USD per million input, output, cached input
    simulated: bool

    def count(self, request: dict) -> int: ...
    def generate(self, request: dict) -> Reply: ...


def compact(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def parse(text):
    def unique(items):
        if len(dict(items)) != len(items):
            raise ValueError("duplicate")
        return dict(items)
    value = json.loads(text, object_pairs_hook=unique)
    compact(value)  # reject infinities and NaN
    return value


def schema(node):
    """Convert the tool subset to Gemini Schema. Local validation remains stricter."""
    out = {"type": node["type"].upper()}
    if "properties" in node:
        out["properties"] = {k: schema(v) for k, v in node["properties"].items()}
        out["required"] = node["required"]
    if "items" in node:
        out["items"] = schema(node["items"])
    for k in ("description", "enum", "minimum", "maximum", "nullable"):
        if k in node:
            out[k] = node[k]
    return out


def payload(request):
    contents = []
    for msg in request["messages"]:
        if "continuation" in msg:
            contents.append(msg["continuation"])
            continue
        parts = []
        for block in msg["parts"]:
            if "result" in block:
                response = {"name": block["name"], "response": {"result": block["result"]}}
                if block.get("id"):
                    response["id"] = block["id"]
                parts.append({"functionResponse": response})
            elif "bytes" in block:
                parts.append({"inlineData": {"mimeType": block["mime"],
                                             "data": base64.b64encode(block["bytes"]).decode()}})
            else:
                parts.append({"text": block["text"]})
        contents.append({"role": "user", "parts": parts})
    config = {"maxOutputTokens": request["output"]}
    data = {"systemInstruction": {"parts": [{"text": request["system"]}]},
            "contents": contents, "generationConfig": config}
    if request.get("tools"):
        declarations = []
        for name, tool in request["tools"].items():
            decl = {"name": name, "description": tool["description"]}
            if tool["parameters"]["properties"]:
                decl["parameters"] = schema(tool["parameters"])
            declarations.append(decl)
        data["tools"] = [{"functionDeclarations": declarations}]
    else:
        config["responseMimeType"] = "application/json"
    return data


def normalize(data):
    candidate = (data.get("candidates") or [{}])[0]
    content = candidate.get("content", {})
    parts = []
    for part in content.get("parts", []):
        if not part.get("thought"):
            parts.append(part)
        elif "thoughtSignature" in part:
            # Preserve opaque transport state in place, never private thought text.
            parts.append({"text": "", "thoughtSignature": part["thoughtSignature"]})
    calls = [dict(name=f.get("name"), args=f.get("args", {}), id=f.get("id"))
             for p in parts if (f := p.get("functionCall"))]
    return Reply(text="".join(p.get("text", "") for p in parts), calls=calls,
                 request_id=data.get("responseId"), usage=data.get("usageMetadata"),
                 finish=candidate.get("finishReason", "NO_CANDIDATE"),
                 version=data.get("modelVersion"),
                 continuation={"role": "model", "parts": parts})


def credential(path=None):
    """Read only Gemini settings. Never execute or expand dotenv values."""
    names = ("GEMINI_API_KEY", "GOOGLE_API_KEY")
    for name in names:
        if os.getenv(name):
            return os.environ[name].strip()
    path = path or Path(__file__).resolve().parents[2] / ".env"
    if not path.is_file():
        return None
    values = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        key, sep, value = line.strip().removeprefix("export ").partition("=")
        if sep and key.strip() in names:
            value = value.split("#", 1)[0].strip()
            if len(value) >= 2 and value[0] in ("'", '"') and value[-1] == value[0]:
                value = value[1:-1]
            if value:
                values[key.strip()] = value
    return next((values[k] for k in names if k in values), None)


class Gemini:
    name = "gemini"
    simulated = False
    capabilities = {"tools", "json", "image", "audio"}
    # Standard pricing, https://ai.google.dev/gemini-api/docs/pricing
    catalog = {"gemini-3.5-flash-lite": ("0.30", "2.50", "0.03"),
               "gemini-3.6-flash": ("1.50", "7.50", "0.15")}

    def __init__(self, model, timeout):
        if model not in self.catalog:
            raise Failure("unverified_model")
        self.model, self.timeout, self.rates = model, timeout, self.catalog[model]
        if model == "gemini-3.6-flash" and datetime.now(timezone.utc).year == 2026:
            self.rates = ("0.75", "3.75", "0.075")
        self._key = credential()
        if not self._key:
            raise Failure("missing_credential")

    def metadata(self):
        return self._post(None, None)

    def _post(self, method, body):
        conn = HTTPSConnection("generativelanguage.googleapis.com", timeout=self.timeout)
        try:
            path = f"/v1beta/models/{self.model}"
            headers = {"Content-Type": "application/json", "x-goog-api-key": self._key}
            if method is None:
                conn.request("GET", path, headers=headers)
            else:
                conn.request("POST", path + ":" + method, compact(body).encode(), headers)
            response = conn.getresponse()
            raw = response.read()
            if response.status in (401, 403) or b"API_KEY_INVALID" in raw and response.status == 400:
                raise Failure("authentication")
            if response.status == 429:
                # Never log raw provider errors, project IDs or request content.
                category = "quota"
                for label, pattern in (("daily", b"perday"), ("minute", b"perminute")):
                    if pattern in raw.lower().replace(b" ", b""):
                        category = "quota_" + label
                        break
                raise Failure(category)
            if response.status >= 500 or response.status == 408:
                raise Failure("transient")
            if response.status != 200:
                raise Failure("provider_rejected")
            return parse(raw)
        except (TimeoutError, OSError):
            raise Failure("transient") from None
        except ValueError:
            raise Failure("invalid_response") from None
        finally:
            conn.close()

    def count(self, request):
        nested = dict(payload(request), model="models/" + self.model)
        return self._post("countTokens", {"generateContentRequest": nested})["totalTokens"]

    def generate(self, request):
        return normalize(self._post("generateContent", payload(request)))
