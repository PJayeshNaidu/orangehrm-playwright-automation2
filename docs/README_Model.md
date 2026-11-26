# Model Mode: Run e2e_orchestrator

Build/merge locators from raw logs, enrich the app flow, create/merge a reusable component registry, and compute a per‑scenario slim locator.

Outputs are written under <project>/{locators, functional/app_flows}.

## Prerequisites
- Scenario notes exist: <project>/functional/scenarios/scenario_<suffix>.txt
- App flow (authored/generated) exists: <project>/functional/app_flows/app_flow_<suffix>.md (from Inspect)
- Raw event log exists (preferred): <project>/raw_logs/app_json_<suffix>.json (from `codegen_with_screenshots.js`)
- Or legacy JS log: <project>/raw_logs/app_json_<suffix>.js (Playwright codegen JS)
- Optional screenshots: <project>/raw_logs/app_json_<suffix>_screens/** (captured by `codegen_with_screenshots.js`)

## Pattern (replace <project> and <suffix>)
- python -m src.e2e_orchestrator --mode Model --project <project> --scenario-suffix <suffix>

## Examples
- python -m src.e2e_orchestrator --mode Model --project banking_app --scenario-suffix s001
- python -m src.e2e_orchestrator --mode Model --project banking_app --scenario-suffix s002

## What gets generated/updated
- <project>/config/alias_mapping.json
- <project>/locators/navigation_locator.json (merged)
- <project>/functional/app_flows/app_flow_enriched_<suffix>.md
- <project>/locators/reusable_components.json (merged/created)
- <project>/locators/slim_locator_<suffix>.json

## What Model runs internally
1) generate_alias_mapping
   - Input: raw_logs/app_json_<suffix>.json **or** app_json_<suffix>.js
   - Output: config/alias_mapping.json (merged)
2) codegen_to_json
   - Input: raw_logs/app_json_<suffix>.json **or** app_json_<suffix>.js + config/alias_mapping.json [+ optional --screens-dir raw_logs/app_json_<suffix>_screens/]
   - Output: locators/navigation_locator.json (merged; pages annotated with `screens` when present)
3) enrich_navigation_locator
   - Input: locators/navigation_locator.json [+ optional raw_logs/screens_ocr_<suffix>.json]
   - Output: locators/navigation_locator.json (updated in place with OCR/LLM‑derived metadata; backup + changelog under logs/)
4) enrich_app_flow
   - Input: locators/navigation_locator.json + functional/app_flows/app_flow_<suffix>.md
   - Output: functional/app_flows/app_flow_enriched_<suffix>.md
5) generate_component_registry
   - Input: locators/
   - Output: locators/reusable_components.json (merged/created)
6) filter_context
   - Input: functional/scenarios/scenario_<suffix>.txt + functional/app_flows/app_flow_enriched_<suffix>.md + locators/navigation_locator.json + locators/reusable_components.json
   - Output: locators/slim_locator_<suffix>.json

## Notes
- If any required input is missing, the orchestrator will print a clear error and exit non‑zero.
- You can re‑run Model as you collect more raw logs; navigation_locator.json will merge incrementally with a backup in logs/.
- Next phase after Model: Assert (to produce TS/TC and MCP‑enrich locators).


## Program documentation

- [generate_alias_mapping](programs/README_generate_alias_mapping.md)
- [codegen_to_json](programs/README_codegen_to_json.md)
- [generate_screens_json](programs/README_generate_screens_json.md)
- [enrich_navigation_locator](programs/README_enrich_navigation_locator.md)
- [enrich_app_flow](programs/README_enrich_app_flow.md)
- [generate_component_registry](programs/README_generate_component_registry.md)
- [filter_context](programs/README_filter_context.md)
