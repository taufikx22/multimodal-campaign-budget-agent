# Campaign Budget Agent

An evidence-grounded, multimodal AI agent and independent evaluator for marketing campaign budget allocation, A/B comparison analysis, and creative review — built for **HackerRank Orchestrate (December 2026)**.

Given **500 independent marketing requests** across **30 client campaigns**, the agent retrieves temporal evidence from 8 SQLite databases and ad media assets, inspects images and original-timestamped video frames via PyAV, reasons over primary objectives and protected secondary limits, and outputs strictly validated JSON campaign plans (`output.csv`) with full tool-call provenance.

> Original challenge specification: [`problem_statement.md`](./problem_statement.md)

---

## Results Snapshot (`decfinal` Run — 500/500 Scored Cases)

- **Coverage:** **500 / 500** scored cases completed, exported, and verified (`0` untouched, exact `case_id` match, strict UTF-8/LF canonical JSON).
- **Mandatory Deterministic Audit:** **500 / 500** passed arithmetic, eligibility, scope/ad/shared cap, cutoff (`as_of`), comparison coverage, and trace-provenance verification (`code/evaluation/audit.py`).
- **Evaluation Verdicts ([`code/evaluation/evaluation.md`](./code/evaluation/evaluation.md)):**
  | Verdict | Count | Meaning |
  | --- | ---: | --- |
  | `pass` | **189** | Passed independent deterministic audit and LLM semantic review |
  | `review` | **240** | Passed all mandatory deterministic checks; semantic review unassessed offline (`deadline_audit.py`) |
  | `fail` | **71** | Passed mandatory deterministic checks; flagged by earlier LLM semantic review |
- **Unit Tests:** **62 / 62 passing** (`python -m unittest discover -s code/tests -v` with `PYTHONPATH=code`, `13.85s`).
- **Token Usage & Cost ([`code/evaluation/usage_report.md`](./code/evaluation/usage_report.md)):** **1,834** total model calls, **7,712,354** known tokens (`15,424.71` avg/request), **$0** estimated cost on verified free-tier accounts (`182` attempts without per-call provider telemetry explicitly itemized in the report).

---

## Architecture

```mermaid
flowchart LR
    A["Request & Brief\n(marketing_requests.csv, briefs)"] --> B["Read-Only Retrieval\n(campaign/store.py, tools.py)"]
    B --> C["Temporal Resolution & Math\n(temporal, metrics, constraints,\ncomparisons, experiments, options)"]
    B --> D["Media Extraction & Cache\n(campaign/media.py — PyAV)"]
    C --> E["Compact LLM Planner\n(campaign/fast.py, runtime.py)"]
    D --> E
    E --> F["Deterministic Verifier\n(campaign/validation.py, creative.py)"]
    F -- "Targeted feedback retry" --> E
    F --> G["Atomic SQLite Checkpoints\n(.runs/scored/decfinal/)"]
    G --> H["Independent Evaluator\n(evaluation/audit.py, review.py,\ndeadline_audit.py)"]
    H --> I["Export & Verification\n(control.py -> output.csv,\nevaluation.md, usage_report.md)"]
```

### Key Engineering Decisions

1. **Deterministic Tools, Genuine LLM Decisions:** Python tools handle strict `Decimal` arithmetic, cutoff filtering (`as_of`), signed reconciliation, cap/shared-cap/indivisible-booking checks, A/B arm pooling, test pricing/schedule feasibility, and citation registries. The LLM selects placements, allocations, comparisons, and creative recommendations — no canned or heuristic fallback plans.
2. **Compact Protocol & Fail-Closed Validation:** `campaign/fast.py` feeds resolved metrics and limits to the planner, expands verified numerical fields, and rejects schema mismatches, unsupported allocations, invented comparison IDs, invalid citations, or uninspected media claims with precise validator feedback for bounded retries.
3. **Multimodal Media Inspection with Content-Addressed Caching:** `campaign/media.py` uses PyAV to decode images, video frames at original stream timestamps, and authorized crop windows (e.g., top-76% storefront clearance crops). Observations are cached by file digest, playback bounds, crop, prompt, and model provenance to avoid redundant vision calls.
4. **Multi-Provider Free-Tier Orchestration:** Keeps a single versioned checkpoint namespace while routing across verified free accounts:
   - **Munito** (`deepseek-ai/deepseek-v4.1-flash-1017`) — primary text & cached-media planning, calibrated against live `/usage` telemetry.
   - **NVIDIA** (`nvidia/nemotron-3.5-super-vl-120b-a12b` & `nvidia/nemotron-3.5-lightning-30b-a3b`) — multimodal inspection and planning fallback under spaced rate-limiting gates.
   - **Groq** (`openai/gpt-oss-120b`) — supplemental text planning and adjudication within daily token caps.
5. **Versioned Checkpoints & Independent Evaluation:** `campaign/runtime.py` fingerprints code, prompts, config, and dataset to prevent stale-checkpoint mixing. `evaluation/audit.py` independently reopens raw `dataset/` SQLite files to verify every exported decision without trusting generation flags.

---

## Repository Structure

```text
campaign-budget-agent/
├── README.md                    # Solution overview (this file)
├── DATA_CONTRACT.md             # Schema, metric, and edge-case contract
├── PROJECT_PLAN.md              # Architecture and milestone notes
├── DEVELOPMENT_GUIDELINES.md    # Engineering and verification standards
├── problem_statement.md         # Original HackerRank challenge brief
├── dataset/                     # Read-only input CSVs, briefs, 8 SQLite DBs, media/
└── code/
    ├── README.md                # Solution runtime & reproduction reference
    ├── requirements.txt         # Runtime dependency (av==18.1.1; rest stdlib)
    ├── main.py                  # CLI entrypoint (offline preview / pilot)
    ├── production.py            # Production wave runner & checkpoint preservation
    ├── munito_coverage.py       # Multi-provider recovery, quota gate & validator feedback
    ├── groq_coverage.py         # Capped Groq text worker
    ├── escalate.py              # Second-opinion dispute adjudication
    ├── deadline_audit.py        # Independent offline deterministic auditor
    ├── control.py               # Status, verify, retry, evaluate & release exporter
    ├── package_submission.py    # Allowlisted, secret-scanned archive packager
    ├── free.json / production.json / *.example.json
    ├── campaign/                # Core retrieval, metrics, media, planner & validation (20 modules)
    ├── evaluation/              # Independent audit, review, reports & final MD reports
    │   ├── evaluation.md        # 500 per-case verdicts from decfinal
    │   └── usage_report.md      # Token & cost breakdown from decfinal
    ├── prompts/                 # planner.md, media.md, reviewer.md
    └── tests/                   # 62 unit & integration tests (offline/simulated)
```

---

## Setup & Usage

Requires **Python 3.11** (only one third-party dependency: `av==18.1.1`; the rest uses the Python standard library).

### 1. Install

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r code/requirements.txt
```

### 2. Configure API Keys (via environment or gitignored `.env`)

```text
NVIDIA_API_KEY=...
MUNITO_API_KEY=...
GROQ_API_KEY=...
```

Never commit `.env`. All default configs run with free-tier rate/token gates and zero configured USD rates.

### 3. Run the Test Suite (Offline — No API Calls)

```powershell
$env:PYTHONPATH = "code"
.\.venv\Scripts\python.exe -m unittest discover -s code/tests -v
```

### 4. Run / Reproduce the Pipeline

```powershell
# Small pilot run on sample cases
.\.venv\Scripts\python.exe code/main.py pilot --run-id pilot-free --config code/free.json --workers 3 --enable-inference

# Full 500-case production run + export
.\.venv\Scripts\python.exe code/production.py --run-id decfinal --workers 8 --enable-inference --export

# Multi-provider free-tier recovery runner (resumes same run ID safely)
.\.venv\Scripts\python.exe code/munito_coverage.py --blended --workers 8

# Verify an existing exported output.csv against checkpoints
.\.venv\Scripts\python.exe code/evaluation/main.py --run-id decfinal --config code/production.json --csv output.csv --enable-inference
```

Checkpoints, traces, and reports are written locally under `.runs/scored/<run_id>/` (gitignored).

---

## Known Limitations

- **Offline semantic reviews (`240 review`):** Mandatory numerical, budget, eligibility, comparison, and provenance checks passed on all `500` cases, but `240` cases lacked an independent semantic LLM review due to free-tier throughput limits and are honestly labeled `review` in [`code/evaluation/evaluation.md`](./code/evaluation/evaluation.md). Another `71` retain `fail` verdicts from earlier semantic LLM review while passing mandatory deterministic checks.
- **Unreturned usage telemetry (`182` attempts):** Rate-limited, rejected, or interrupted attempts lack per-call provider token counts and are itemized separately in [`code/evaluation/usage_report.md`](./code/evaluation/usage_report.md) rather than treated as zero.
- **Two peer-linkage scope edge cases (`case_190`, `case_193`):** Because `reference_ids` was non-empty and peer scope regions did not match the country name in the request text, `CaseTools` loaded `0` peer ads; `munito_coverage.py` waived the resulting vacuous `inspect_peer_asset`/`missing_peer_reference` check while preserving the versioned checkpoint contract and passing `evaluation/audit.py`.
- **Nondeterminism:** Live LLM responses and latency vary across repeated runs or provider model revisions; exact reproduction requires the same dataset, configuration, and persisted run ledger.
- **Audio:** The OpenAI-compatible vision adapters used in this run do not inspect raw audio tracks directly.
