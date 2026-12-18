"""Use spare Groq budget for genuinely independent text planning."""
from collections import Counter
from contextlib import closing
from production import Run,CODE,checkpoint,population,CaseTools
from campaign.compatible import Compatible,GATES,Gate
import time

DAILY_LIMIT=195000

class GroqGate(Gate):
    def wait(self,tokens):
        while True:
            with self.lock:
                now=time.monotonic()
                while self.events and self.events[0][0]<=now-60:self.events.popleft()
                if self.blocked or tokens>self.tpm or self.daily+tokens>DAILY_LIMIT:
                    raise Failure("quota_daily")
                if now>=self.pause and len(self.events)<self.rpm and sum(e[1] for e in self.events)+tokens<=self.tpm:
                    self.events.append((now,tokens))
                    self.daily+=tokens
                    return
            time.sleep(.5)
from campaign.provider import Failure

VISUAL=("image","creative","video","footage","placement review","storefront","artwork",
        "graphic","frame","visible","timestamp","carousel","gallery","peer","on-screen",
        "playback","still","crop","appear")

class TextRun(Run):
    def infer(self,case,role,messages,tools=None):
        if role=="planner":
            if case in self.sent or tools:raise Failure("call_limit")
            self.sent.add(case)
        req=dict(system=self.prompts[role],messages=messages,tools=tools,output=self.cfg["roles"][role]["output"])
        if self.providers[role].count(req)>7600:raise Failure("invalid_preflight")
        return super().infer(case,role,messages,tools)

def main():
    with closing(TextRun("decfinal","scored",CODE/"production.json")) as run:
        run.sent=set()
        run.cfg["retries"]=0
        run.cfg["roles"]["planner"]["output"]=1700
        run.cfg["roles"]["reviewer"]["output"]=700
        planner=Compatible("openai/gpt-oss-120b",35)
        run.providers["planner"]=run.providers["reviewer"]=planner
        gate=GATES["groq"]=GroqGate(1,25,8000)
        gate.daily=run.db.execute("""SELECT COALESCE(SUM(c.tokens),0) FROM charges c
             JOIN trace t ON t.event='attempt' AND json_extract(t.data,'$.attempt')=c.id
             WHERE json_extract(t.data,'$.provider')='groq'""").fetchone()[0]
        cases=sorted(population(run),key=lambda k:len(run.archive.requests[k]["question"]),reverse=True)
        outcomes=Counter()
        for case in cases:
            if gate.daily+8000>DAILY_LIMIT:break
            if checkpoint(run,case) or run.db.execute("SELECT 1 FROM trace WHERE case_id=? AND event='initial'",(case,)).fetchone():continue
            t=CaseTools(run.archive,case)
            question=t.req["question"].lower()
            restrictions=" ".join(x.get("reason","") for x in t.current.values()).lower()
            if t.tests or any(word in question+" "+restrictions for word in VISUAL):continue
            # Target later cases, well beyond NVIDIA's active frontier.
            earlier=sum(len(run.archive.requests[k]["question"])<len(question)
                        for k, in run.db.execute("""SELECT case_id FROM trace
                             WHERE event='initial' GROUP BY case_id""") if k in run.archive.requests)
            pending_earlier=sum(len(run.archive.requests[k]["question"])<len(question)
                                for k in cases)-earlier
            if pending_earlier<24:continue
            result=run.plan(case)
            outcomes[result["status"]]+=1
            print(case,result["status"],result.get("reason",""),flush=True)
            if result.get("reason") in ("authentication","quota_minute","quota_daily","provider_rejected"):break
        print(dict(outcomes),flush=True)
if __name__=="__main__":main()
