# README_merge_business_rules

**Program:** `src.merge_business_rules`

Merges scenario‑specific `business_rules_<suffix>.md` into a global `business_rules_Global.md` with simple line de‑duplication.

## What it does
- Reads scenario business rules Markdown (or `.txt`).
- Reads existing global business rules (if any).
- Appends only **new** non‑empty lines to the global file.
- Appends a short per‑scenario merge summary to `global/merge_summary_<suffix>.md`.

## Typical usage
- Direct:
  - `python -m src.merge_business_rules --project <project> --scenario-suffix <suffix>`
- Via orchestrator (Evolve):
  - `python -m src.e2e_orchestrator --mode Evolve --project <project> --scenario-suffix <suffix>`

## Inputs
- `<project>/functional/business_rules/business_rules_<suffix>.md` (or `.txt`).

## Outputs
- `<project>/global/business_rules_Global.md` (merged/created).
- `<project>/global/merge_summary_<suffix>.md` (business‑rules section appended).

## Where it is used
- **Evolve mode** – second step, after roles, to accumulate global business rules across scenarios.

