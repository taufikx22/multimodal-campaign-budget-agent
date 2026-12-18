# Project plan · Are the Campaigns Working?

## Executive summary and status

Phase 1 completed the release inventory, sample arithmetic checks and design. See [DATA_CONTRACT.md](DATA_CONTRACT.md) for measured counts, joins, formulas and exceptions, and [DEVELOPMENT_GUIDELINES.md](DEVELOPMENT_GUIDELINES.md) for session rules. The four starter files were empty. Phase 3 exercised the planner with scripted responses only. Keep one tool-using planner per independent request. The small archive fits in memory. Most complexity comes from decision-specific language, signed revisions, creative approvals and cohort definitions.

## Consolidated offline implementation ? current status

Live verification remains deferred. Keep all future development offline until explicitly authorized. No generation service was used in this implementation phase. Earlier phase sections are historical.

### Implemented paths

- campaign/options.py and constraints.py enforce placement, shared and local limits, signed full-price exclusivity, unit economics and whole-outcome projections. alternatives(delivery_ids) returns selected candidate checks, limiting ceilings and all combinations for signed menu requests. Portfolio approval uses pooled counts and any additional local ceiling. The agent still selects the strategy and amounts. Missing conversion evidence for positive capacity leaves an explicit hold.
- campaign/experiments.py parses dated signed limit reasons and request quotes. experiment(allocations) verifies both parallel arms against the post-rollout balance, testing allowance, unique inventory, throughput, day-zero start, review lag and result deadline. It returns separate mutually exclusive slots, plus any settled-zero gate. Unknown schedules stay absent. The rollout ledger never deducts proposed test spend.
- campaign/creative.py and validation.py check original windows, attachment restrictions, crop and first-second evidence, cited panels, conditional fields, funded cohorts, signed forecasts, comparison IDs, test terms and selected causal claims. Decimal calculations are rechecked on original records. The numerical budget check treats order and extra zero lines as immaterial but exported placements must be positive. Prompt feedback includes missing funded source IDs. Numerical errors trigger bounded correction. Non-numeric creative approval goes to independent review. Other unsupported holds remain incomplete.
- evaluation/audit.py opens a fresh release index through the reviewer, recomputes cohort arithmetic, historical snapshots, costs, limits and inventory and checks the decision against trace history. Release parsing, signed menu and quote extraction are shared with planner tools. The arithmetic audit is separate. evaluation/review.py presents original records and re-decoded, delivery-specific selected media to a separate reviewer request with prompts/reviewer.md. The reviewer receives no planner verdict. It must address evidence, omitted alternatives, causal limits, language/peer fit, creative accuracy and decision quality. A failure cannot be overridden by semantic approval.
- campaign/batch.py supports scoped sample and scored runs, one to four workers, per-worker database connections, shared pacing, trace and checkpoint resume, strict CSV round-trip checks and atomic export. Run IDs isolate ledgers. A changed implementation, prompt, release, role or config invalidates prior decisions. Review results are keyed by decision and version. A retryable review failure can be retried without replanning. Auth failures, unknown/daily quota and exhausted budgets stop additional scheduling. Minute quota has a bounded delay and transient errors use exponential backoff. In-flight concurrent calls can still finish.
- evaluation/reports.py derives case verdicts, steps, trace files and per-role/model token and cost reports from stored attempts. Missing telemetry stays unknown and blocks final packaging. Keep a fresh run ID for frozen submission work. Do not mix revisions or reuse exploratory billing histories for the final report.
- code/package_submission.py uses an explicit source allowlist, checks generated records against scored traces, scans for secrets and tests ZIP extraction and hashes. The source dry run includes 31 files. Tests use temporary archives only. A human must still inspect exports, session relevance, redactions, content and live submission rules.

### Offline results

62 unittest tests passed, zero failures, including all 43 previous checks. All 37 sample plans balanced and 270 metric pairs matched the original regression. Independent arithmetic checked the same samples. One worked example triggers stricter capacity, arm-delivery identification and ad citation checks. This is not an instruction to copy the worked allocation. Verified 22 priced requests including samples, six signed schedules, 20 settled-zero gates, 40 signed projections and distinct portfolio rules on overlapping menus. Simulated end-to-end tests cover ordinary and image-comparison plans, independent review, failure injection, resumability and accounting. The final read-only smoke checked 500 scored requests, 1,584 campaign deliveries, 20 peer contexts, all 33 secondary names and 96 comparisons. Initialization took 0.129 s and checks averaged 1.05 ms per case. No live inference or scored decisions were generated.

### Operating instructions

From the root run the following offline checks.

    .\.venv\Scripts\python.exe -m unittest discover -s code/tests -t code
    .\.venv\Scripts\python.exe code/smoke.py
    .\.venv\Scripts\python.exe code/package_submission.py

See [code/README.md](code/README.md) for exact future authorized pilot, scored and evaluation commands. The scored configuration is an example only. Do not execute live commands under the current suspension. The provider and prompt/schema changes, pacing and reviewer require fresh pilot testing. Remaining risks include unrecognized prose, unsupported unit conversion, ambiguous cohorts, semantic reviewer reliability, media coverage, insufficient quota and provider generation failures. Do not assume numeric validation proves optimal strategy or that all 500 will pass.

Only after a genuine passing run and review, use the package utility with --scored-run final-v1 from the checkout root. Review code.zip, reproduce the documented command from a clean extraction with release inputs, and verify the separate root CSV. After all relevant sessions close, follow agent_trace_instructions.md to stage reviewed and redacted copies. Pass only their explicit agent-trace/<tool>/<session> paths with --closed-reviewed-sessions to build the verified inner and outer archives. Never include live sessions or unrelated files. Submission remains manual or explicitly authorized MCP only.

## Phase 3.1 live verification deferred

Phase 3 offline implementation is complete. Live testing stopped at user request. Continue with isolated scripted responses and offline tests only until instructed. No Phase 4 work started.

The user confirmed Free tier and authorized six samples and preflight. The local Gemini key worked for metadata and token counting. Actual Gemini 3.5 Flash-Lite generation and media calls ran. The saved ledger records transient generation errors on 01 and 32 (exact transport causes unavailable), HTTP 429 on 03 (quota window unknown), tool round exhaustion on 01 and 04, and validation failures on 12, 32 and initially 35. The last already-started 35 attempt finished with numerical acceptance. This does not establish semantic correctness or complete pilot verification. No further live requests or retries authorized. Unknown usage on failed attempts remains unresolved.

Retained local dotenv loading and redaction, parallel signature tests, latency and quota diagnostics, individual_metrics for separate alternatives, compact numeric tool displays, clearer citation errors, round reminders and equivalent budget-check handling for zero-dollar lines. Submitted zero allocations remain invalid. Offline regression suite passed 43 tests. Keep code/preflight.py and live inference disabled during deferral.

## Phase 3 offline integration

One planner uses the Phase 2 case interface, with optional descriptive media calls. Offline implementation and simulated integration are complete. Live verification was subsequently attempted and deferred. No paid inference, scored decisions, evaluator verdicts or submission outputs were produced.

### Call path

- code/main.py exposes plan(case_id, run) and a sample-only command. Construct campaign.runtime.Run(run_id, mode="sample", config=path) once per sequential session, reuse it and close it. Separate namespaces exist for sample, simulation and future scored work. The CLI previews selected IDs by default. The explicit --enable-inference switch can incur charges. Use it only after verifying access and authorization.
- campaign/planner.py binds one CaseTools session. The initial bundle contains the question, full brief, dated placements, scopes, review and outcome states, count bases, current limits, references, comparison IDs and asset types. It omits ranking, worked answers and allocations. The model chooses tools, evidence, cohorts, creative edits, comparison findings, actual spending and rationale.
- The twelve Phase 2 calls are joined by inspect_media and the native submit_plan handoff in campaign/decision.py. The latter carries all eight official fields. A bare JSON draft goes through the same validation. Unknown calls, out-of-case IDs and incorrect arguments receive bounded error feedback. No fallback planner. Prompts live in code/prompts/planner.md and media.md.
- campaign/validation.py checks shape, types, exact case and placement linkage, visible evidence IDs, budget and caps, funded report citations and retrieval, metric recomputation, status, limits, comparison membership, selected creative retrieval and some conditional fields. It checks that check_budget was called with the submitted rollout. Corrections go back to the planner. An accepted checkpoint means structural and numerical checks passed, with semantic evaluation still outstanding.
- Advanced holds return incomplete with a reason and keep the draft in the trace. Known examples include positive capacity conversion, bundled or indivisible forecasts, signed creative approvals, conditional follow-ups, priced inventory and timing. Detection of natural-language conditions is partial. Narrative numerical claims, actual cue fidelity, causal language, control quality, portfolio transcription and proposed test schedules require independent verification. Do not promote checkpoints straight to submission. Current historical validator cannot accept arbitrary projected metrics or undocumented schema extensions.

### Provider and costs

campaign/provider.py defines the provider protocol and a Gemini Developer API REST adapter using standard-library HTTPS, [generateContent](https://ai.google.dev/api/generate-content), [countTokens](https://ai.google.dev/api/tokens) and [native function calling](https://ai.google.dev/gemini-api/docs/function-calling). No provider SDK is installed. Configure planner, media and future reviewer separately in code/runtime.example.json. The reviewer is reserved for later implementation. GEMINI_API_KEY or GOOGLE_API_KEY must be supplied privately at runtime. No keys belong in configuration. Anthropic credential and endpoint variable names were present, with no verified quota, routing or audio capability. No account probes were sent.

The default [Gemini 3.5 Flash-Lite](https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash-lite) supports tool calls, structured responses and text, images and audio. Standard USD per million tokens are 0.30 input, 0.03 cached input and 2.50 output including thinking. [Gemini 3.6 Flash](https://ai.google.dev/gemini-api/docs/models/gemini-3.6-flash) is an optional higher-cost role choice. The adapter uses published 2026 introductory and subsequent standard prices. Recheck [current prices](https://ai.google.dev/gemini-api/docs/pricing), model availability, account tier and provider data-use terms before running. A public free tier does not establish account quota.

Default controls allow 16 generation attempts per case including media, nine tool rounds, two corrections, one transient retry and 75-second HTTP timeouts. Planner output is capped at 6,500 tokens and media at 1,600. Case limits are 120k tokens and $0.09, with 600k and $0.45 across the pilot. These are pilot settings. Authentication and quota errors stop execution. Repeated calls terminate nonproductive loops. Usage is calculated from provider metadata including cached and thinking tokens. Input preflight and maximum output reserve a conservative estimate before dispatch. Missing telemetry, failed attempts and interrupted generations retain reservations and are flagged unknown. Reservations are separate from actual measured totals. External billing controls remain necessary for any paid run.

### Inspection, traces and resume

campaign/media.py loads only the selected delivery and zero-based asset panel. PyAV decodes real image crops and 1?12 video frames per call by original presentation time. Use start_ms/end_ms within delivered intervals for denser sampling and crop as normalized left, top, right, bottom. Audio requests extract synchronized mono 16 kHz WAV. The media model sees only descriptive instructions and selected content. Results retain reported and actual intervals, frame times and uncertainty. These are model observations awaiting semantic verification. Reinspect small text or disputed cues. Actual speech recognition, visual accuracy and live transport remain untested.

campaign/runtime.py stores a local SQLite ledger under .runs/<mode>/<run_id>/runtime.sqlite. Trace events cover initial evidence, attempts, tool arguments and results, observations, validation drafts, errors, corrections and status. Provider signatures stay in memory. Charges, observations and completed decisions have separate tables. Keep a single sequential writer per run. Successful decisions are atomically checkpointed by request and version digest. Matching resume does not replay calls. Changed code, dependency declaration, runtime configuration, model, rates, prompt or release inputs invalidate reuse. Media observation keys additionally include content SHA-256, reported intervals, preprocessing code, selection, decoded times and prompt. For a provider-side model change behind a stable alias bump the configuration revision before reuse. The cache is scoped to a run. No generated CSV or scored trace export yet.

### Verification and pilot

All 40 unittest checks passed, including the 19 prior checks and 21 simulated runtime tests under code/tests/test_runtime.py. Reuse the commands below. Coverage includes two end-to-end scripted sample decisions, actual image and video decoding, audio synchronization, restricted windows, cache invalidation, native response conversion, invalid calls, correction and loop limits, unsupported capacity, simulated HTTP errors, usage, redaction and resume. A separate local decode checked the opening half-second of all 28 videos with audio. No model inspected those clips during development.

Preview the proposed six cases offline from the repository root.

    .\.venv\Scripts\python.exe code/main.py pilot --run-id pilot-preview

The set covers Starbucks comparison/video and pending data (01, 04), Target outcome count (03), Barnes & Noble contribution (12), CHAGEE imagery and confounded arms (32), and Renault local limits (35). Compare worked answers only after generation. At Phase 3 close no Gemini key was available. See the Phase 3.1 update above. At an assumed 45k input and 4.5k output tokens per case including media, six cases would use 270k input and 27k output, approximately $0.1485 at standard Flash-Lite rates before discounts. This is a scenario, not telemetry. No live latency, accuracy or cost extrapolation has been measured.

## Phase 2 implemented foundation

Use one campaign.Archive per process and bind campaign.CaseTools(archive, case_id) in the host. Import with code/ on the module path. The default dataset path is relative to the package. Pass an explicit dataset directory for a different extraction layout. The starter main and evaluator remain untouched.

- code/campaign/store.py loads the two request sets, briefs and eight read-only SQLite indexes. temporal.py applies publication, effective date, series authority and window checks. citations.py holds a per-case registry.
- metrics.py calculates primary, secondary, engagement and projected figures. comparisons.py deduplicates assignments, rejects conflicting memberships and returns both arms. constraints.py checks caller-provided amounts, local and shared caps, fixed bookings and transcribed overlapping options.
- tools.py exposes CaseTools.contracts() for function descriptions and JSON input schemas. Use session.call(name, **arguments) as the only model-facing boundary. Invalid IDs or arguments raise ValueError. Give the model a sanitized tool error. Successful results are JSON-compatible copies. Decimal strings retain precision internally. Convert to contract numeric types in the later output writer.

| Call | Return contract |
|---|---|
| overview() | Request including full question, brief text and fields, scopes, compact client/peer delivery index, missing reference IDs and comparison IDs |
| source(source_id) | Case-authorized kind and original visible record, including campaign ID for brief and ad ID for ordered asset paths |
| history(delivery_id) | Scope, ad, delivery, all cutoff-valid report tables. Empty lists mean no visible rows |
| resolve(delivery_id, metric?, days?) | Selected primary and audit records, status, reason, considered IDs, applicable limit and unit value/incentive pair |
| metrics(delivery_ids, days?) | Aggregate primary and secondary objects with bases, resolutions and source IDs, plus engagement. Peer benchmarks have no client pass flag |
| engagement(delivery_id), segments(delivery_id) | Separate funnel series and periods, or original segment bounds, IDs and CTA rates |
| constraints(), booking(delivery_id) | Budget, signed and historical limits, raw narrative or a signed whole-block projection |
| check_budget(allocations), check_options(options) | Rollout arithmetic and cap checks, or projected counts, overlaps and pooled rate check. Input options contain exclusive_groups and legs with scope_id, ad_id, price_usd, outcomes, numerator and denominator |
| comparison(comparison_id) | Visible design rows, latest publication, maturity and combined arm results |

### Repeatable checks

Run from the checkout root with the existing local environment.

    .\.venv\Scripts\python.exe -m unittest discover -s code/tests -t code
    .\.venv\Scripts\python.exe code/smoke.py

19 tests passed including 18 edge tests and one release regression covering 37 plans, 270/270 metric pairs, all budgets and 752 citation lookups. Tests live in code/tests/test_release.py and test_edges.py. Coverage includes signed versus operational snapshots, future updates, time windows, pending and measured zero, denominators, exact thresholds, arm duplication, isolation, scope caps, option overlap and money precision.

Read-only smoke on 500 scored requests passed with 33 secondary names, 1,584 client deliveries, 20 peer delivery contexts, 18 shared caps, 40 signed projections and 96 comparisons (84 numerically complete, 12 pending). Client primary confirmed/pending/unavailable counts were 1490/32/62, secondary 1520/12/52. One local run measured 0.215 seconds initialization and 1.35 ms per case including checks and serialization. No inference or output generation. No additional packages.

### Phase 2 handoff

Use overview first, then let the model request exact histories, material creative windows and comparison inputs. Bind the case outside tool arguments. Log the tool result and chosen source IDs. Require explicit model justification for comparability, account conditions, exclusions and allocation. A computed number or visible citation alone does not prove suitability. Limit checks cover arithmetic only. The model must transcribe signed menu terms and exclusivity groups, with independent checks against source prose, local portfolio ceilings, positive capacity conversion, creative approvals and test inventory before acceptance. Media paths and segment metrics do not establish asset contents. No provider, optimizer, independent evaluator or generation path was added in this phase.

## Requirements and scope

[Problem](problem_statement.md), [README](README.md), [JSON guide](dataset/output_json.md), [AGENTS](AGENTS.md), [submission](SUBMISSION.md) and [trace export](agent_trace_instructions.md) define the release requirements. Build an agent with brief, performance and creative tools. Use relevant comparisons and evidence through as_of. Deliver 500 grounded allocations through the solution API, whole-agent evaluation with one reasoned verdict per case, scored traces and a single full-run usage report. No published scoring weights, mandated runtime provider, per-case LLM minimum, fixed agent topology or network API protocol were found.

The project additionally requires genuine LLM decisions for every case, independent verification, local Python and cost controls. No conflict identified. Use a callable plan(request) and batch API under the starter CLI unless further official guidance specifies transport. Use LF per SUBMISSION.md despite the checkout's CRLF header.

## Environment and dependencies

Before any Python work check the root .venv, reuse a functioning installation and create one only if needed with `python -m venv .venv`. On Windows run **all** Python work including scripts, tests, evaluation and execution through `.\.venv\Scripts\python.exe`. Verify the executable and pip paths before installing. Never use global pip or alter system packages.

```powershell
.\.venv\Scripts\python.exe -c "import sys; print(sys.executable, sys.prefix)"
.\.venv\Scripts\python.exe -m pip --version
.\.venv\Scripts\python.exe -m pip install -r code/requirements.txt
.\.venv\Scripts\python.exe -m pip check
```

Verified Python 3.11.9 and pip 24.0 locally. PyAV 18.1.1 pinned for media decoding, no system ffmpeg or ffprobe found. Use standard sqlite3, csv, decimal, fractions, datetime, json, hashlib, pathlib and unittest. Add a provider SDK or schema validator only when justified by integration tests. Tiny option sets allow enumeration before considering a solver. Pin every added dependency. Ignore and exclude .venv, installed dependencies, secret .env files, caches and local state from git and staged archives.

## Independent evaluation and tests

Read exported CSV and scored traces using fresh source queries. Implement separate arithmetic and evidence selection checks without trusting planner pass flags. Validate exact header, coverage, JSON types, statuses, conditional fields, citations and source availability. Reconstruct scope and brief, selected snapshots, windows, arm delivery membership, spend, confirmed outcomes, denominators, economics, placements, shared limits, capacity, portfolio constraints and test costs/dates. Compare alternatives for dominated choices, avoidable idle spend and objective mismatch under defensible assumptions.

Use an isolated reviewer with the request, decision, original evidence and relevant media, blinded to internal verdicts. Require source-backed findings on missed evidence, causal claims, peer suitability, creative details, forecast uncertainty, actionable edits and test design. Record pass, fail or needs-review with concrete reasons, relevant trace steps and corrective action. A semantic pass cannot override a numerical failure. Resolve flagged cases upstream and rerun generation and evaluation before packaging.

Test all 37 samples by invariant and supported claim, allowing different justified prose. Inject wrong scope, future rows, duplicated spend, pending-as-zero, switched denominators, invalid pooling, wrong window, unsupported causal claims, cap breaches, overlapping bundles, omitted fees and late tests. Include exact-limit equality, zero denominator, conditional test suppression, unavailable models, interrupted resume and cost deduplication. Require negative controls to fail. Samples alone do not cover the scored constraints.

## Milestones

1. **Phase 2 complete** Built the read-only evidence API, temporal selectors, metric primitives, source registry and sample regression harness. Demonstrate sample arithmetic and negative controls without paid calls or scored decisions.
2. **Phase 3 offline complete** Provider transport, single planner, on-demand creative tools, validation, budget ledger and checkpoints tested with simulated responses.
3. **Next after authorization** Verify the consolidated implementation on the bounded pilot. Calibrate reviewer and resolve numerical or semantic failures before scaling.
4. Freeze versions, execute and resume the authorized scored run, evaluate every case, fix upstream failures and regenerate through the API. Verify usage and coverage.
5. Stage a clean code.zip with runnable contents directly at root, prompts, configuration template, dependency manifest, README with one reproduction command, evaluation instructions, comparison logic, nondeterminism, costs, scored traces and evaluation/{evaluation.md,usage_report.md}. Test clean extraction and reproduction with separately supplied dataset. Keep generated root output.csv separate. After coding sessions close, review exports and build agent-trace.zip then chat_transcript.zip with just log.txt and the inner archive at root. Inspect archives and credentials. No upload without authorization.

## Open risks

Provider availability, pricing and spend authorization are unresolved for later phases. Signed narrative exceptions, ambiguous capacity conversion, mixed assignment windows and similar creative variants pose the largest evidence risks. No universal uncertainty schema, proof of a unique optimal split, or official score weights were found. Preserve assumptions and review conflicts instead of inventing precision. No blocker for local evidence-tool development.

## December 13 free runtime
The participant confirmed free-only accounts. Gemini remains disabled. NVIDIA Lightning and Groq GPT-OSS 120B completed native tool probes. NVIDIA Super VL accepted actual images and took over planning after repeated Lightning format errors. See code/README.md for commands. The fast8 pilot recorded eight genuine responses across three cases, two passes and one reviewer rejection involving a historical spend comparison. Production uses a compact planner with precomputed facts, full panel observation for visual requests, a numerical audit and separate semantic calls. The revised production driver defers correction until after first coverage. The local compatible-build manifest permits reuse of verified decisions and matching media from the first run only for the recorded build pair. Interrupted calls without provider usage remain unknown. No audio inference was verified. The original review and all second opinions are traceable. Release requires all 500 cases to pass.

The Windows task Orchestrate-Decfinal-Resume waits for the existing jobs, then runs a guarded resume. Keep the user signed in and the PC awake. Use code/handoff.ps1 status or verify. After the task exits use resume, evaluate, retry, export and package as needed. Stage only closed coding sessions and review the staged copy before transcript packaging. No final submission was made.

Throughput update. The production driver prioritizes untouched cases, then missing decisions and missing reviews. It batches large visual reviews without dropping frames. Decfinal-TextReview handles limited Groq disputes. Decfinal-Corrections waits on both current workers before one selective retry and conditional packaging. See .runs/scored/decfinal/corrections.log and handoff.log. Numerical checks remain mandatory.

NVIDIA throughput fell from 29 responses per minute to about five after repeated throttles. The independent supervisor now prioritizes generation, then missing plans, then evaluation and schedules bounded Groq coverage. Exports require full genuine decisions, recorded verdicts and a fresh independent numerical audit. Semantic fail and review verdicts remain visible in submission reports, as the release rules require a verdict per case.

Deadline mode uses a scheduled independent numerical and evidence audit for new checkpoints. It records review for unassessed semantics, preserves existing verdicts and defers semantic-only correction. The Groq text worker operates under a 195000-token local cap.

Munito free text planning uses the shared OpenAI-compatible API and preserves the original scored run namespace. The separate scheduled worker is limited to untouched eligible text cases and uses one planning call. The offline audit watcher reviews accepted cases.

The guarded resume command now runs Munito for planning and NVIDIA for media inspection, shares the established media cache and keeps the offline evaluator. Eight workers and up to four model turns per case are enabled.
