# README_e2e_workflow_orchestrator

**Program:** `src.e2e_workflow_orchestrator`

Standalone orchestrator for the **upgraded Generate pipeline** using the workflow-based approach.

## What it does
- Orchestrates the complete Generate mode workflow (10 steps):
  0. `generate_ui_components` (best-effort)
  1. `generate_utils` (best-effort)
  2. `workflow_from_tstc` – Build workflow JSON from enriched TS/TC
  3. `pom_from_workflow` – Generate POMs from workflow JSON
  4. `specs_from_pom` – Generate Playwright specs from POMs
  5. `gherkin_from_tstc` – Generate Gherkin features
  5.1. `testdata_binder` – Bind test data to features
  6. `steps_from_gherkin` – Generate Cucumber step definitions
  7. `reuse_index` – Build reuse index
  8. (skipped) `reuse_rewriter` – not currently run
  9. (skipped) `generate_component_registry` – not currently run
  10. `generate_runtime_support` – Generate runtime support files
- Executes steps sequentially with fail-fast behavior.
- Prints command for each step before execution.
- Supports dry-run mode to preview commands without execution.

## Typical usage
- Direct (from repo root):
  - `python -m src.e2e_workflow_orchestrator --project <project> --scenario-suffix <suffix> --llm <provider> [--ts] [--dry-run]`

## Inputs
- `--project` (required) – Project root folder.
- `--scenario-suffix` (required) – Scenario suffix (e.g., `TransferFunds`).
- `--llm` (required) – LLM provider (e.g., `openrouter`, `azure`, `anthropic`).
- `--ts` (optional) – Emit TypeScript where supported.
- `--python` (optional) – Python executable to use (default: current Python).
- `--dry-run` (optional) – Print steps without executing.

## Outputs
- Complete Generate pipeline outputs:
  - `<project>/workflows/<suffix>.workflow.json`
  - `<project>/pom/pages/*.ts` (POMs)
  - `<project>/pom/workflows/<Suffix>Workflow.ts`
  - `<project>/specs/<suffix>.spec.ts`
  - `<project>/features/tstc_enriched_<suffix>.feature`
  - `<project>/data/<scenario>_Scenario<N>.json`
  - `<project>/steps/steps.generated.ts`
  - `<project>/steps/support/world.ts`, `hooks.ts`
  - `<project>/cucumber.js`
  - And more runtime support files

## Where it is used
- **Generate mode (workflow version)** – alternative to the standard `e2e_orchestrator --mode Generate`.
- Used when testing or validating the workflow-based pipeline.
- Can be integrated into CI/CD for automated test generation.

## Sample call

```bash
# Full Generate pipeline with TypeScript
python -m src.e2e_workflow_orchestrator \
  --project mss_banking_app \
  --scenario-suffix TransferFunds \
  --llm openrouter \
  --ts

# Dry-run to preview commands
python -m src.e2e_workflow_orchestrator \
  --project mss_banking_app \
  --scenario-suffix LoanReqApproval \
  --llm azure \
  --dry-run

# With custom Python executable
python -m src.e2e_workflow_orchestrator \
  --project mss_banking_app \
  --scenario-suffix TransferFunds \
  --llm openrouter \
  --python /usr/bin/python3.11 \
  --ts
```

## Notes
- This is a **Generate-only** orchestrator (does not include Learn, Inspect, Model, Assert, Evolve).
- For the complete pipeline, use `run_pipeline_workflow.py` which calls this orchestrator.
- The workflow-based approach generates POMs and specs from workflow JSON, providing better structure and reusability.
- Once validated, this workflow can be merged into the main `e2e_orchestrator.py`.

