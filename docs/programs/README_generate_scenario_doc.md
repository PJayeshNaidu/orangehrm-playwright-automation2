# README_generate_scenario_doc

**Program:** `src.generate_scenario_doc`

Generates a normalized **Scenario Doc** markdown file for a given scenario suffix.

## What it does
- Reads the raw scenario notes `functional/scenarios/scenario_<suffix>.txt`.
- Optionally consumes embeddings and/or an analysis JSON file for richer context.
- Asks an LLM to structure the notes into a narrative with sections (actors, goals, flows).
- Writes `functional/scenarios/scenario_doc_<suffix>.md`.

## Typical usage
- Direct:
  - `python -m src.generate_scenario_doc --project <project> --scenario-suffix <suffix> --llm <provider> [--embeddings-path ... | --analysis-path ...]`
- Via orchestrator (recommended):
  - `python -m src.e2e_orchestrator --mode Inspect --project <project> --scenario-suffix <suffix> --llm <provider>`

## Inputs
- `<project>/functional/scenarios/scenario_<suffix>.txt`
- Optional:
  - `<project>/functional/functional_doc_embeddings.lance`
  - `<project>/functional/functional_doc_analysis.json`

## Outputs
- `<project>/functional/scenarios/scenario_doc_<suffix>.md`

## Where it is used
- **Inspect mode** – first step in building functional understanding.
- Downstream: Assert and Model read the scenario doc for TS/TC and enriched flows.

