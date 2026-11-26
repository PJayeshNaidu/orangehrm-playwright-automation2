# README_generate_utils


**Program:** `src.generate_utils`

Creates or reuses **utility/helper modules** used by generated stepdefs and specs.

## What it does
- Supports three modes:
  - `generate` (default): emit a standard set of app‑agnostic utilities under `<out>/utils`.
  - `materialize`: write utility code from the registry into `<out>/utils`.
  - `import-only`: create an index that re‑exports helpers from original absolute paths captured in the registry.
- Generates TypeScript or JavaScript modules such as:
  - `actions`, `assertions`, `waits`, `random`, `format`, `strings`.
- Always writes an index file that re‑exports all utilities.

## Typical usage
- Direct:
  - `python -m src.generate_utils --out <project> --mode generate --ts`
  - `python -m src.generate_utils --registry <project>/global/reusable_components.json --out <project> --mode smart --ts`
- Via orchestrator (Generate):
  - `python -m src.e2e_orchestrator --mode Generate --project <project> --scenario-suffix <suffix> [--ts]`

## Inputs
- Optional registry: `<project>/global/reusable_components.json`.

## Outputs
- `<out>/utils/*.ts` or `.js`.
- `<out>/utils/index.ts` or `index.js`.

## Where it is used
- **Generate mode** – before stepdefs and specs are generated, so Gherkin/TS/TC steps can reuse common helpers.

