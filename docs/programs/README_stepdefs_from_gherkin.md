# README_stepdefs_from_gherkin


**Program:** `src.stepdefs_from_gherkin`

Generates step definitions from features, and injects enhanced assertions and reuse bindings.

## What it does
- Reads:
  - Gherkin features under `<project>/features`.
  - Reusable components registry (`reusable_components.json`).
  - Optional slim locator JSON.
- Calls an LLM to generate baseline stepdefs.
- Post‑processes the result to:
  - Inject deterministic handlers for enriched THEN steps (readonly, mandatory, popup, inline errors, visibility, display values, page messages).
  - Align stepdefs with reusable POMs and utils from the registry.
  - Generate or merge test‑data fixtures when configured.

## Typical usage
- Direct:
  - `python -m src.stepdefs_from_gherkin --features <project>/features --registry <project>/global/reusable_components.json --locator <project>/locators/slim_locator_<suffix>.json --out <project>/steps --llm <provider> [--ts]`
- Via orchestrator (Generate):
  - `python -m src.e2e_orchestrator --mode Generate --project <project> --scenario-suffix <suffix> --llm <provider> [--ts]`

## Inputs
- `<project>/features/*.feature`.
- `<project>/global/reusable_components.json`.
- Optional: `<project>/locators/slim_locator_<suffix>.json`.

## Outputs
- `<project>/steps/steps.generated.[js|ts]`.
- Optional: test‑data fixture JSON.

## Where it is used
- **Generate mode** – after `gherkin_from_tstc`, before POM and spec generation.

