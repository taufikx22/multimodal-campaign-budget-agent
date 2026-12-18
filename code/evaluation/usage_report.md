# Usage and estimated cost

Run decfinal (scored), 500 requests.
Cached tokens are included in input. Output excludes separately listed reasoning.
Costs use recorded standard rates. Missing telemetry is excluded from known totals.

|Provider / model / role|Calls|Retries|Input|Output|Reasoning|Cached|Unknown calls|USD|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|nvidia / nvidia/nemotron-3.5-super-vl-120b-a12b / planner|696|11|2245716|411203|520737|212464|51|0|
|nvidia / nvidia/nemotron-3.5-super-vl-120b-a12b / reviewer|211|2|791543|89180|143481|52032|3|0|
|nvidia / nvidia/nemotron-3.5-super-vl-120b-a12b / media|184|7|158468|29421|0|0|25|0|
|nvidia / nvidia/nemotron-3.5-super-vl-120b-a12b / visual_review|122|4|673005|51674|87447|4336|8|0|
|groq / openai/gpt-oss-120b / reviewer|44|0|117201|6388|4442|512*|0|0|
|groq / openai/gpt-oss-120b / planner|16|0|44246|2761|3672|1024*|0|0|
|munito / deepseek-ai/deepseek-v4.1-flash-1017 / planner|495|1|1651829|299691|12581|617088|94|0|
|nvidia / nvidia/nemotron-3.5-lightning-30b-a3b / planner|66|1|333538|34130|0|130944|1|0|
|Total|1834|26|6015546|924448|772360|1018400*|182|0|

* Some calls omitted this optional breakdown. The figure sums reported values only.
Known tokens 7712354, average 15424.71 per request.
Estimated USD 0, average 0.0000000 per request.
Incomplete usage. Reconcile unknown calls with the provider before submission.

## Requests without provider usage

The following attempted requests have no per-call provider token report. The known totals above exclude them. Provider account totals may include probes and other activity and cannot be assigned to individual attempts.

|Provider|Last recorded result|Attempts|
|---|---|---:|
|munito|quota_daily|92|
|munito|transient|2|
|nvidia|provider_rejected|3|
|nvidia|quota_minute|39|
|nvidia|transient|8|
|nvidia|unreturned|38|
