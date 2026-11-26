# README_generate_app_flow

**Program:** `src.generate_app_flow`

Generates an **App Flow** markdown file (with Mermaid diagram + narrative) for a given scenario suffix.

## What it does
- Reads `functional/scenarios/scenario_<suffix>.txt` and/or `scenario_doc_<suffix>.md`.
- Identifies the key screens/pages and transitions described in the scenario.
- Produces a Markdown file with:
  - A Mermaid diagram representing navigation.
  - A supporting narrative of the flow.

## Typical usage
- Direct:
  - `python -m src.generate_app_flow --project <project> --scenario-suffix <suffix> --llm <provider> [--flow-type-txt]`
- Via orchestrator (recommended):
  - `python -m src.e2e_orchestrator --mode Inspect --project <project> --scenario-suffix <suffix> --llm <provider>`

## Inputs
- `<project>/functional/scenarios/scenario_<suffix>.txt`
- Usually also benefits from:
  - `<project>/functional/scenarios/scenario_doc_<suffix>.md`

## Outputs
- `<project>/functional/app_flows/app_flow_<suffix>.md`

## Where it is used
- **Inspect mode** – to produce an initial app flow.
- **Model mode** – `enrich_app_flow` reads this to attach controls and locator metadata.

