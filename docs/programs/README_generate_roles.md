# README_generate_roles

**Program:** `src.generate_roles`

Generates a **Roles** markdown file capturing personas and permissions for a given scenario.

## What it does
- Analyzes `functional/scenarios/scenario_<suffix>.txt` and/or `scenario_doc_<suffix>.md`.
- Identifies **roles/personas** (e.g. `Customer`, `Admin`, `Approver`).
- Summarizes capabilities and constraints per role.
- Writes `roles_<suffix>.md` under the roles folder.

## Typical usage
- Direct:
  - `python -m src.generate_roles --project <project> --scenario-suffix <suffix> --llm <provider>`
- Via orchestrator (recommended):
  - `python -m src.e2e_orchestrator --mode Inspect --project <project> --scenario-suffix <suffix> --llm <provider>`

## Inputs
- `<project>/functional/scenarios/scenario_<suffix>.txt`
- Usually also benefits from:
  - `<project>/functional/scenarios/scenario_doc_<suffix>.md`

## Outputs
- `<project>/functional/roles/roles_<suffix>.md`

## Where it is used
- **Inspect mode** – to capture who does what.
- **Assert mode** – TS/TC generation can specialize flows per role.
- **Evolve mode** – roles merged into `global/roles_Global.md`.

