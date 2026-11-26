# README_merge_locators

**Program:** `src.merge_locators`

Merges scenario‑level `navigation_locator_<suffix>.json` into the global `navigation_locator.json`, with optional conflict forcing.

## What it does
- Loads a scenario‑specific locator JSON (per suffix).
- Loads (or initializes) the global `navigation_locator.json`.
- Adds missing pages and controls.
- For existing controls:
  - Keeps the global locator by default.
  - Optionally overwrites the global locator when `--force` is passed.
  - Always merges additional metadata fields non‑destructively.
- Writes a detailed per‑scenario merge summary including conflicts.

## Typical usage
- Direct:
  - `python -m src.merge_locators --project <project> --scenario-suffix <suffix> [--force]`
- Via orchestrator (Evolve):
  - `python -m src.e2e_orchestrator --mode Evolve --project <project> --scenario-suffix <suffix> [--force-locators]`

## Inputs
- `<project>/locators/navigation_locator_<suffix>.json`.
- `<project>/locators/navigation_locator.json` (created if absent).

## Outputs
- `<project>/locators/navigation_locator.json` (merged/updated).
- `<project>/global/merge_summary_<suffix>.md` (locator section with notes and conflicts).

## Where it is used
- **Evolve mode** – third step, after roles and business rules, to fold scenario‑specific locators into the global locator map.

