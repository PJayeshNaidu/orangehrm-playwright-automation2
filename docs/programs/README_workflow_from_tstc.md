# README_workflow_from_tstc

**Program:** `src.workflow_from_tstc`

Builds workflow JSON from enriched TS/TC markdown, creating a structured representation of test scenarios with pages, steps, and actions.

## What it does
- Reads:
  - Enriched TS/TC Markdown (`tstc_enriched_<suffix>.md`).
  - Slim locator JSON (`slim_locator_<suffix>.json`).
  - Alias mapping (`alias_mapping.json`).
- Parses TS/TC steps with `[Page | action | control | data: value]` tags.
- Builds a workflow JSON structure with:
  - Feature name and scenarios.
  - Steps with page, action, control, and data fields.
  - Notes for business rules and narrative text.
- Applies intelligent control mapping:
  - First navigate step always has `control=""`.
  - Redirect/navigate verifies mapped to target page.
  - Validation/error verifies attach to error/validation labels.
  - Contains_text verifies attempt label control instead of clickable controls.
- Writes workflow JSON to `<project>/workflows/<suffix>.workflow.json`.

## Typical usage
- Direct:
  - `python -m src.workflow_from_tstc --project <project> --scenario-suffix <suffix> [--input <tstc_path>] [--locator <locator_path>] [--workflow-dir <output_dir>] [--debug]`
- Via orchestrator (Generate - workflow version):
  - `python -m src.e2e_workflow_orchestrator --project <project> --scenario-suffix <suffix> --llm <provider> [--ts]`

## Inputs
- `<project>/tstc/tstc_enriched_<suffix>.md` (enriched test steps/cases).
- `<project>/locators/slim_locator_<suffix>.json` (filtered locators).
- `<project>/config/alias_mapping.json` (control aliases).

## Outputs
- `<project>/workflows/<suffix>.workflow.json` (structured workflow representation).

## Where it is used
- **Generate mode (workflow version)** – first step in the workflow-based pipeline, before `pom_from_workflow`.
- Downstream: `pom_from_workflow` and `specs_from_pom` consume the workflow JSON to generate POMs and Playwright specs.

## Sample call

```bash
# Minimal (auto-resolves paths)
python -m src.workflow_from_tstc --project mss_banking_app --scenario-suffix TransferFunds

# Explicit paths
python -m src.workflow_from_tstc \
  --project mss_banking_app \
  --scenario-suffix TransferFunds \
  --input mss_banking_app/tstc/tstc_enriched_TransferFunds.md \
  --locator mss_banking_app/locators/slim_locator_TransferFunds.json \
  --workflow-dir mss_banking_app/workflows \
  --debug
```

