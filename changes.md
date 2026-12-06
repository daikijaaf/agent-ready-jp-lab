# Change log

Human-readable list of changes. The machine-readable record is
[changes.json](changes.json), which carries the full fields for each
change: datetime, requirement IDs, purpose, change type, author,
outcome metrics before and after, regression result, reviewer,
approver, and the decision with its reason.

Rules for this log:

- One entry per change, appended in chronological order.
- A field whose value is not known is written as 記録なし (no
  record). It is never filled in by guesswork.
- Changes to the evaluation side (the check catalogue, weights,
  thresholds, the token estimator) are recorded separately from
  implementation changes and require human approval.
- A change is adopted only after the regression check passes.
  Outcome metrics are the layer 1 outcome of the README (C12);
  intermediate metrics belong in the breakdown, not here.

## Entries

| Date | Requirements | Purpose | Decision |
| --- | --- | --- | --- |
| 2026-12-07 | FR-02, FR-04 | Evaluation definition: 17 checks with public weights summing to 100 (general 60 + Japanese-specific 40), unknown items excluded as 判定不能 and never guessed, documented token estimator for the G10 agent-tax proxy. | adopted |
| 2026-12-07 | FR-01, FR-03, FR-05 | Initial build of the Python diagnostic engine: GET-only fetching with charset-aware decoding, static parsing, the 17 checks, scoring, Japanese reports, llms.txt draft generator, CLI. Standard library only. 39 tests pass. | adopted |
| 2026-12-06 | FR-06 | Batch measurement of real sites: 8 sites diagnosed and reported with per-item evidence (scores 56–89); 8 pre-substitution fetch failures recorded, not dropped (bot-block page, HTTP 403 group, no-text 202, one timeout with successful retry). Sample llms.txt draft generated from freee. | adopted |
| 2026-12-07 | FR-07, FR-08, FR-09 | Browser app: JavaScript port of all 17 checks (Python is the definition of record), URL mode with CORS fallback to paste mode, bundled measured samples, fixture self-diagnosis mode (verified in headless Chromium: good 97 / bad 18, all 17 items identical to Python), opt-in in-browser LLM (LFM2.5-1.2B-JP-202606-ONNX q4f16) for auxiliary judgment and draft generation only. LLM loading/inference 未検証 in this environment (test browser could not reach external CDNs); model repo and q4f16 file verified via the Hugging Face API. | adopted |
| 2026-12-07 | FR-10 | generate_docs.py (five documents generated from the live check catalogue, results and test counts), pyproject.toml, and these change records. | adopted |
