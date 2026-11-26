# README_generate_ui_components

**Program:** `src.generate_ui_components`

Creates or reuses **UI components** (Button, TextBox, Dropdown, Checkbox, Radio, Link, GenericComponent) for the generated Playwright tests.

## What it does
- Supports three modes:
  - `generate` (default): emit generic, app‑agnostic components under `<out>/ui_components`.
  - `materialize`: write component code from the registry into `<out>/ui_components`.
  - `smart`: mix import‑only for known components plus generation for missing ones.
- Emits a TypeScript or JavaScript `index` file that re‑exports all components.

## Typical usage
- Direct:
  - `python -m src.generate_ui_components --out <project>/artifacts --mode generate --components "Button,TextBox,Dropdown" --ts`
  - `python -m src.generate_ui_components --registry <project>/global/reusable_components.json --out <project>/artifacts --mode smart --ts`
- Via orchestrator (Generate):
  - `python -m src.e2e_orchestrator --mode Generate --project <project> --scenario-suffix <suffix> [--ts]`

## Inputs
- Optional registry: `<project>/global/reusable_components.json`.

## Outputs
- `<out>/ui_components/*.ts` or `.js`.
- `<out>/ui_components/index.ts` or `index.js`.

## Where it is used
- **Generate mode** – before stepdefs/POM/spec generation so tests can wrap locators in reusable components.

