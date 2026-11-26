# README_merge_roles

**Program:** `src.merge_roles`

Merges scenario‑specific `roles_<suffix>.md` into a global `roles_Global.md`, with role‑aware union of permissions.

## What it does
- Parses scenario roles Markdown (or `.txt`) into `role -> [permissions]`.
- Reads existing global roles (if any) and merges permissions per role.
- Falls back to simple line de‑duplication when headings are missing.
- Appends a short per‑scenario merge summary to `global/merge_summary_<suffix>.md`.

## Typical usage
- Direct:
  - `python -m src.merge_roles --project <project> --scenario-suffix <suffix>`
- Via orchestrator (Evolve):
  - `python -m src.e2e_orchestrator --mode Evolve --project <project> --scenario-suffix <suffix>`

## Inputs
- `<project>/functional/roles/roles_<suffix>.md` (or `.txt`).

## Outputs
- `<project>/global/roles_Global.md` (merged/created).
- `<project>/global/merge_summary_<suffix>.md` (roles section appended).

## Where it is used
- **Evolve mode** – first step to accumulate global, de‑duplicated role permissions across scenarios.

