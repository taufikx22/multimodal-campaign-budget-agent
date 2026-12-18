import os,json
from pathlib import Path
from http.client import HTTPSConnection
from .provider import Failure,Reply,compact

HOSTS={"nvidia":("integrate.api.nvidia.com","/v1"),"groq":("api.groq.com","/openai/v1")}

def key(provider):
    name=provider.upper()+"_API_KEY"
    if os.getenv(name): return os.getenv(name)
    for line in (Path(__file__).resolve().parents[2]/".env").read_text(encoding="utf-8-sig").splitlines():
        k,_,v=line.partition("=")
        if k.strip()==name:return v.strip().strip(chr(34)+chr(39))
    raise Failure("missing_credential")

def send(provider,path,body=None,timeout=45):
    host,prefix=HOSTS[provider]
    conn=HTTPSConnection(host,timeout=timeout)
    try:
        conn.request("POST" if body else "GET",prefix+path,compact(body).encode() if body else None,
                     {"Authorization":"Bearer "+key(provider),"Content-Type":"application/json"})
        response=conn.getresponse()
        headers={k.lower():v for k,v in response.getheaders() if "ratelimit" in k.lower() or k.lower()=="retry-after"}
        raw=response.read()
        try:data=json.loads(raw)
        except ValueError:data={}
        return response.status,data,headers
    finally:conn.close()

import threading,time,base64,re
from collections import deque

class Gate:
    def __init__(self,limit,rpm,tpm=0):
        self.sem=threading.BoundedSemaphore(limit)
        self.lock=threading.Lock()
        self.events=deque()
        self.pause=0
        self.blocked=False
        self.rpm,self.tpm=rpm,tpm
        self.daily=0

    def wait(self,n):
        while True:
            with self.lock:
                now=time.monotonic()
                while self.events and self.events[0][0]<=now-60:self.events.popleft()
                if self.blocked or self.tpm and (n>self.tpm or self.daily+n>180000):raise Failure("quota_daily")
                if now>=self.pause and len(self.events)<self.rpm and (not self.tpm or sum(e[1] for e in self.events)+n<=self.tpm):
                    self.events.append((now,n))
                    self.daily+=n
                    return
            time.sleep(.5)

GATES={"nvidia":Gate(8,36),"groq":Gate(1,25,8000)}

def convert(request):
    messages=[{"role":"system","content":request["system"]}]
    for msg in request["messages"]:
        if "continuation" in msg:
            messages.append(msg["continuation"])
            continue
        parts=[]
        for part in msg["parts"]:
            if "result" in part:
                messages.append(dict(role="tool",tool_call_id=part["id"],content=compact(part["result"])))
            elif "bytes" in part:
                if part["mime"]!="image/jpeg": raise Failure("audio_unavailable")
                parts.append(dict(type="image_url",image_url=dict(url="data:image/jpeg;base64,"+base64.b64encode(part["bytes"]).decode())))
            else:parts.append(dict(type="text",text=part["text"]))
        if parts:messages.append(dict(role="user",content=parts[0]["text"] if len(parts)==1 and "text" in parts[0] else parts))
    return messages

class Compatible:
    simulated=False
    rates=("0","0","0")
    def __init__(self,model,timeout):
        self.name="nvidia" if model.startswith("nvidia/") else "groq"
        self.model,self.timeout=model,timeout
        self.capabilities={"json","tools"}
        if "super-vl" in model:self.capabilities.add("image")
        key(self.name)

    def count(self,request):
        return int(len(compact(request.get("tools")))/3)+sum(
            len(compact(x))/2 if "bytes" not in x else 1800
            for msg in request["messages"] for x in msg.get("parts",[msg])).__ceil__()+len(request["system"])//3+300

    def generate(self,request):
        provider=self.name
        b=dict(model=self.model,messages=convert(request),temperature=.15,max_tokens=request["output"])
        if provider=="nvidia":
            think=request["output"]==3000
            b["chat_template_kwargs"]={"enable_thinking":think}
            if think:b["reasoning_budget"]=850
        else:b["reasoning_effort"]="low"
        if request.get("tools"):
            b["tools"]=[dict(type="function",function=dict(name=n,**spec)) for n,spec in request["tools"].items()]
        else:b["response_format"]={"type":"json_object"}
        gate=GATES[provider]
        with gate.sem:
            gate.wait(self.count(request))
            try:s,d,h=send(provider,"/chat/completions",b,self.timeout)
            except OSError:raise Failure("transient") from None
            if s==429:
                daily=b"per day" in compact(d).lower().encode() or h.get("x-ratelimit-remaining-requests")=="0"
                with gate.lock:
                    gate.blocked=daily
                    gate.pause=time.monotonic()+max(float(h.get("retry-after",60)),60)
                    gate.rpm=max(4,int(gate.rpm*.8))
                raise Failure("quota_daily" if daily else "quota_minute")
            if s in (401,403):raise Failure("authentication")
            if s>=500 or s==408:raise Failure("transient")
            if s!=200:raise Failure("provider_rejected")
        c=d["choices"][0]
        msg=c["message"]
        tools=msg.get("tool_calls") or []
        text=msg.get("content") or ""
        text=re.sub(r"<think>.*?</think>","",text,flags=re.S).strip()
        if text.startswith("```"):text=re.sub(r"^```(?:json)?\s*|\s*```$","",text)
        cont=dict(role="assistant",content=text or None)
        if tools:cont["tool_calls"]=tools
        calls=[]
        for item in tools:
            f=item["function"]
            try:args=json.loads(f["arguments"])
            except ValueError:args=None
            calls.append(dict(name=f["name"],args=args,id=item["id"]))
        u=d.get("usage") or {}
        reasoning=(u.get("completion_tokens_details") or {}).get("reasoning_tokens")
        cached=(u.get("prompt_tokens_details") or {}).get("cached_tokens")
        raw=dict(promptTokenCount=u.get("prompt_tokens"),totalTokenCount=u.get("total_tokens"),
                 candidatesTokenCount=u.get("completion_tokens",0)-(reasoning or 0),headers=h)
        if reasoning is not None:raw["thoughtsTokenCount"]=reasoning
        if cached is not None:raw["cachedContentTokenCount"]=cached
        return Reply(text,calls,d.get("id"),raw,"STOP" if c["finish_reason"] in ("stop","tool_calls") else str(c["finish_reason"]),d.get("model"),cont)
