# README_testdata_binder

**Program:** `src.testdata_binder`

Binds test data from enriched TS/TC and extracted values to Gherkin features, creating Examples tables and per-scenario test data fixtures.

## What it does
- Reads:
  - Enriched TS/TC markdown (`<project>/tstc/tstc_enriched_<suffix>.md` or `.feature` or `.txt`).
  - Gherkin feature file (`<project>/features/<suffix>.feature` or `tstc_enriched_<suffix>.feature`).
  - Extracted test data from Learn mode (`<project>/data/test_data_extracted_<suffix>.json`).
- Extracts data labels from TS/TC using `data: <label>` pattern.
- Resolves values from extracted test data JSON.
- Generates:
  - Per-scenario test data JSON files (`<project>/data/<scenario>_Scenario<N>.json`).
  - Bound feature file with Examples table (`<project>/features/<suffix>_bound.feature`).
- Handles multiple scenarios within a single feature.
- Safe fallback logic when files are missing.

## Typical usage
- Direct:
  - `python -m src.testdata_binder --project <project> --scenario-suffix <suffix>`
- Via orchestrator (Generate - workflow version):
  - `python -m src.e2e_workflow_orchestrator --project <project> --scenario-suffix <suffix> --llm <provider> [--ts]`

## Inputs
- `<project>/tstc/tstc_enriched_<suffix>.md` (or `.feature` or `.txt`).
- `<project>/features/<suffix>.feature` or `tstc_enriched_<suffix>.feature`.
- `<project>/data/test_data_extracted_<suffix>.json` (optional, from Learn mode).

## Outputs
- `<project>/data/<scenario>_Scenario<N>.json` (per-scenario test data fixtures).
- `<project>/features/<suffix>_bound.feature` (feature with Examples table).

## Where it is used
- **Generate mode (workflow version)** – after `gherkin_from_tstc`, before `steps_from_gherkin`.
- Downstream: Test data fixtures are used by Cucumber steps and Playwright specs.

## Sample call

```bash
# Via orchestrator (recommended)
python -m src.e2e_workflow_orchestrator \
  --project mss_banking_app \
  --scenario-suffix TransferFunds \
  --llm openrouter \
  --ts

# Direct invocation
python -m src.testdata_binder \
  --project mss_banking_app \
  --scenario-suffix TransferFunds
```

