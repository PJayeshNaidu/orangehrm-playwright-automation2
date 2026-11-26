# README_enrich_app_flow

**Program:** `src.enrich_app_flow`

Merges the authored/generated app flow with the navigation locator to produce an **enriched app flow**.

## What it does
- Reads:
  - `functional/app_flows/app_flow_<suffix>.md` (from Inspect).
  - `locators/navigation_locator.json` (enriched in Model).
- Parses any existing Mermaid flowchart in the input.
- Derives additional nodes and edges from the navigation locator (`pages` + `nextPage`).
- Produces a unified, de‑duplicated Mermaid flow.
- Optionally uses an LLM and templates to refine the flow and Markdown output.

## Typical usage
- Direct:
  - `python -m src.enrich_app_flow --project <project> --scenario-suffix <suffix> --locator <project>/locators/navigation_locator.json --in <project>/functional/app_flows/app_flow_<suffix>.md --out <project>/functional/app_flows/app_flow_enriched_<suffix>.md [--llm <provider>]`
- Via orchestrator (recommended):
  - `python -m src.e2e_orchestrator --mode Model --project <project> --scenario-suffix <suffix> [--llm <provider>]`

## Inputs
- `<project>/functional/app_flows/app_flow_<suffix>.md`.
- `<project>/locators/navigation_locator.json`.

## Outputs
- `<project>/functional/app_flows/app_flow_enriched_<suffix>.md`.

## Where it is used
- **Model mode** – just before `filter_context`.
- **Assert mode** – used as the enriched flow input for TS/TC generation and re‑filtering.

