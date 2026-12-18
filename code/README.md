# Campaign planner

Use Python 3.11 and a project-local .venv. Extract the archive contents directly under code/ with the separate release dataset/ beside it. Run commands from the checkout root. The existing virtual environment can be reused. If absent bootstrap once with python -m venv .venv.

    .\.venv\Scripts\python.exe -c "import sys; print(sys.executable)"
    .\.venv\Scripts\python.exe -m pip --version
    .\.venv\Scripts\python.exe -m pip install -r code/requirements.txt

## Authorized free execution

The active configuration uses NVIDIA Nemotron 3.5 Super VL for planning, visual inspection and separate review calls. Supply NVIDIA_API_KEY privately via environment or repository .env. Optional Groq text adjudication uses GROQ_API_KEY and openai/gpt-oss-120b. Gemini is disabled for this configuration. Verify both accounts are free-only before use. Configured USD rates are zero on those accounts. Unknown usage remains flagged. No live audio support in this adapter.

    .\.venv\Scripts\python.exe code/main.py pilot --run-id pilot-free --config code/free.json --workers 3 --enable-inference
    .\.venv\Scripts\python.exe code/production.py --run-id decfinal --workers 8 --enable-inference --export
    .\.venv\Scripts\python.exe code/evaluation/main.py --run-id decfinal --config code/production.json --csv output.csv --enable-inference

The second command uses code/production.json for generation of untouched cases, retry of missing plans, then independent review. It runs the solution API and writes output.csv when all 500 decisions clear numerical and evidence checks, with one genuine evaluation verdict per case. For generation without export omit --export. The third checks an existing export. Keep one generation process and reuse the same run ID to resume. A change to the runtime, dataset or model configuration invalidates decisions. All attempts count against the budget. Reports and traces go under .runs/scored/decfinal/evaluation/. Use code/escalate.py --run-id decfinal --provider groq --limit 12 --enable-inference with the same interpreter with the original free.json build for a separate second opinion on small disputed text cases after correction. The first reviews remain in the trace.

## Method

The compact protocol in campaign/fast.py supplies the original question, brief, factual metrics and applicable limits. The model can request additional media and history for creative cases. The planning model chooses cohorts and rollout amounts. The tools resolve dated evidence and calculate prices, caps, forecasts, experiment schedules and combined comparison results. Both arms retain all assigned delivery IDs. The planner must distinguish full-ad comparisons from isolated creative changes. The media tool decodes supplied images, original-time frames and optional audio. A separate pass reopens the sources, recalculates metrics and constraints, then requests an independent semantic assessment using original evidence and selected decoded media. Unsupported cases remain unresolved. Export checks fresh arithmetic, trace provenance, and complete evaluation. The report retains semantic failures and uncertainty. The provider can vary results and latency with repeated calls or model revisions. Run traces, checkpoints and real provider usage are kept locally. Tool outcomes and validation feedback are logged without hidden reasoning. Pilot performance, throughput and verifier calibration require live testing.

## Multi-provider recovery and offline audit

To complete all 500 scored requests within free-tier rate and token quotas without altering the versioned checkpoint contract, `code/munito_coverage.py --blended --workers 8` routes text and cached-media planning through Munito (`MUNITO_API_KEY`, `deepseek-ai/deepseek-v4.1-flash-1017`), capped Groq capacity (`openai/gpt-oss-120b`), and NVIDIA fallback (`nvidia/nemotron-3.5-lightning-30b-a3b` / `nvidia/nemotron-3.5-super-vl-120b-a12b`), while keeping NVIDIA Super VL for uncached visual/video inspections. Where independent LLM semantic review was throttled, `code/deadline_audit.py` records honest `review` verdicts after independently re-verifying all numerical, budget, eligibility, comparison, media, and trace-provenance requirements (`evaluation/audit.py`), and `code/control.py export` enforces those mandatory checks before writing `output.csv`, `evaluation/evaluation.md`, and `evaluation/usage_report.md`.

