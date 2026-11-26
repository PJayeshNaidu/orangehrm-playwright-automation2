# Assert Mode: Run e2e_orchestrator

Produce highquality TS/TC and ensure locators are MCPenriched before Generate.

Outputs are written under <project>/tstc and updates under <project>/locators.

## Prerequisites
Run Inspect and Model first, then ensure these exist:
- <project>/functional/scenarios/scenario_doc_<suffix>.md
- <project>/functional/scenarios/scenario_<suffix>.txt
- <project>/functional/app_flows/app_flow_enriched_<suffix>.md
- <project>/functional/business_rules/business_rules_<suffix>.md
- <project>/functional/roles/roles_<suffix>.md
- <project>/locators/navigation_locator.json
- <project>/locators/reusable_components.json
- <project>/locators/slim_locator_<suffix>.json

## Pattern (replace <project> and <suffix>)
- python -m src.e2e_orchestrator --mode Assert --project <project> --scenario-suffix <suffix> --llm openrouter [--mcp-url http://localhost:8000] [--mcp-endpoint /mcp/navigate] [--mcp-inspect-endpoint /mcp/inspect] [--mcp-llm openrouter]

## Examples
- python -m src.e2e_orchestrator --mode Assert --project banking_app --scenario-suffix s001 --llm openrouter --mcp-url http://localhost:8000
- python -m src.e2e_orchestrator --mode Assert --project banking_app --scenario-suffix s002 --llm openrouter --mcp-url http://localhost:8000

## What gets generated/updated
- Generated:
  - <project>/tstc/testc_initial_<suffix>.md
  - <project>/tstc/tstc_enriched_<suffix>.md (final, MCPgrounded)
- Updated in place (with backup in logs/):
  - <project>/locators/navigation_locator.json
- Recomputed:
  - <project>/locators/slim_locator_<suffix>.json

## What Assert runs internally (in order)
1) generate_ts_tc_initial
   - Inputs: scenario_doc_<suffix>.md, scenario_<suffix>.txt, app_flow_enriched_<suffix>.md, business_rules_<suffix>.md, roles_<suffix>.md
   - Output: tstc/testc_initial_<suffix>.md
2) generate_ts_tc_enriched (first pass; unfiltered for MCP hints)
   - Inputs: tstc/testc_initial_<suffix>.md + locators/slim_locator_<suffix>.json
   - Output: tstc/tstc_enriched_<suffix>.md (all scenarios, even when controls are missing or placeholder)
3) mcp_to_json
   - Inputs: tstc/tstc_enriched_<suffix>.md (--tstc) + locators/navigation_locator.json (--locator) [+ optional MCP flags]
   - Output: updates locators/navigation_locator.json (backup created)
4) filter_context
   - Inputs: scenario_<suffix>.txt + app_flow_enriched_<suffix>.md + locators/navigation_locator.json + locators/reusable_components.json
   - Output: recomputes locators/slim_locator_<suffix>.json
5) generate_ts_tc_enriched (second pass; filtered, but tolerant)
   - Inputs: tstc/testc_initial_<suffix>.md + updated locators/slim_locator_<suffix>.json
   - Output: overwrite/write tstc/tstc_enriched_<suffix>.md (final; scenarios only dropped when no control step has a real locator)


## Program documentation

- [generate_ts_tc_initial](programs/README_generate_ts_tc_initial.md)
- [generate_ts_tc_enriched](programs/README_generate_ts_tc_enriched.md)
- [mcp_to_json](programs/README_mcp_to_json.md)
- [filter_context](programs/README_filter_context.md)

## MCP notes
- Pass --mcp-url (and optionally --mcp-endpoint/--mcp-inspect-endpoint/--mcp-llm) to enable locator enrichment via MCP.
- If MCP is not available, mcp_to_json will skip remote calls and rely on heuristics; quality will be lower.

## Next step
- Run Generate mode to create features, POMs, stepdefs, and Playwright specs from tstc_enriched_<suffix>.md and the slim locator:
  - `python -m src.e2e_orchestrator --mode Generate --project <project> --scenario-suffix <suffix> --llm openrouter [--ts]`

