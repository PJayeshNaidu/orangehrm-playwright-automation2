# README_generate_business_rules

**Program:** `src.generate_business_rules`

Generates a **Business Rules** markdown file for a given scenario suffix.

## What it does
- Reads `functional/scenarios/scenario_<suffix>.txt` and/or `scenario_doc_<suffix>.md`.
- Extracts and normalizes business rules implied by the scenario (pre‑conditions, validations, calculations, outcomes).
- Emits concise, bullet‑point rules grouped by topic or screen.

## Typical usage
- Direct:
  - `python -m src.generate_business_rules --project <project> --scenario-suffix <suffix> --llm <provider>`
- Via orchestrator (recommended):
  - `python -m src.e2e_orchestrator --mode Inspect --project <project> --scenario-suffix <suffix> --llm <provider>`

## Inputs
- `<project>/functional/scenarios/scenario_<suffix>.txt`
- Usually also benefits from:
  - `<project>/functional/scenarios/scenario_doc_<suffix>.md`

## Outputs
- `<project>/functional/business_rules/business_rules_<suffix>.md`

## Where it is used
- **Inspect mode** – to document system behavior in rule form.
- **Assert mode** – TS/TC generation uses this file to auto‑derive THEN steps.

