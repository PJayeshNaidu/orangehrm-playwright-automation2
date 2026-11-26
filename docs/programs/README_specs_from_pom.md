# README_specs_from_pom

**Program:** `src.specs_from_pom`

Generates Playwright test specs from workflow JSON and POM classes, creating runnable test files.

## What it does
- Reads:
  - Workflow JSON (`<project>/workflows/<suffix>.workflow.json`).
  - Generated POM classes (Pages and Workflow classes).
- Generates Playwright test specs using:
  - LLM-based generation (primary approach).
  - Deterministic template fallback (when LLM fails).
- Creates test structure:
  - Imports Pages and Workflow classes.
  - Imports test data loader utility.
  - Creates `test.describe()` block for the feature.
  - Creates `test()` blocks for each scenario.
  - Instantiates Pages and Workflow objects.
  - Calls workflow methods with test data.
- Uses full LLM telemetry pipeline:
  - `llm_start_run` – starts telemetry run.
  - `llm_log_prompt` – logs prompt and response.
  - `llm_update_run` – updates run with results.
- Falls back to deterministic template if LLM generation fails.

## Typical usage
- Direct:
  - `python -m src.specs_from_pom --project <project> --scenario-suffix <suffix> --input <workflow_json> --out-dir <specs_dir> --llm <provider>`
- Via orchestrator (Generate - workflow version):
  - `python -m src.e2e_workflow_orchestrator --project <project> --scenario-suffix <suffix> --llm <provider> [--ts]`

## Inputs
- `<project>/workflows/<suffix>.workflow.json` (from `workflow_from_tstc`).
- `<project>/pom/pages/Pages.ts` (from `pom_from_workflow`).
- `<project>/pom/workflows/<Suffix>Workflow.ts` (from `pom_from_workflow`).

## Outputs
- `<project>/specs/<suffix>.spec.ts` (Playwright test spec).

## Where it is used
- **Generate mode (workflow version)** – after `pom_from_workflow`, creates runnable Playwright specs.
- Downstream: Specs can be executed with `npx playwright test`.

## Sample call

```bash
# Via orchestrator (recommended)
python -m src.e2e_workflow_orchestrator \
  --project mss_banking_app \
  --scenario-suffix TransferFunds \
  --llm openrouter \
  --ts

# Direct invocation
python -m src.specs_from_pom \
  --project mss_banking_app \
  --scenario-suffix TransferFunds \
  --input mss_banking_app/workflows/TransferFunds.workflow.json \
  --out-dir mss_banking_app/specs \
  --llm openrouter
```

