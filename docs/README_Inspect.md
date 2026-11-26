# Inspect Mode: Run e2e_orchestrator

This guide shows how to run the Inspect workflow to generate Scenario Doc, Business Rules, Roles, and App Flow for a scenario suffix (e.g., s001, s002).

Outputs are written to <project>/functional/{scenarios|business_rules|roles|app_flows}.

## Default: Use embeddings (bindings) + scenario markdown files

Prerequisites
- Embeddings dataset exists (default path): <project>/functional/functional_doc_embeddings.lance
- Scenario notes exist: <project>/functional/scenarios/scenario_<suffix>.txt
- LLM provider key is configured in config/llm_config.json (example uses "openrouter").
- Embeddings provider/model available (example uses Azure: text-embedding-3-small).

Pattern (replace <project> and <suffix>):
- python -m src.e2e_orchestrator --mode Inspect --project <project> --scenario-suffix <suffix> --llm openrouter --embeddings-path <project>/functional/functional_doc_embeddings.lance --embed-provider azure --embed-model text-embedding-3-small

Examples
- python -m src.e2e_orchestrator --mode Inspect --project banking_app --scenario-suffix s001 --llm openrouter --embeddings-path banking_app/functional/functional_doc_embeddings.lance --embed-provider azure --embed-model text-embedding-3-small
- python -m src.e2e_orchestrator --mode Inspect --project banking_app --scenario-suffix s002 --llm openrouter --embeddings-path banking_app/functional/functional_doc_embeddings.lance --embed-provider azure --embed-model text-embedding-3-small

What gets generated
- <project>/functional/scenarios/scenario_doc_<suffix>.md
- <project>/functional/business_rules/business_rules_<suffix>.md
- <project>/functional/roles/roles_<suffix>.md
- <project>/functional/app_flows/app_flow_<suffix>.md

## Alternate options

1) No embeddings available? Use analysis JSON (fallback)
- python -m src.e2e_orchestrator --mode Inspect --project banking_app --scenario-suffix s001 --llm openrouter --analysis-path banking_app/functional/functional_doc_analysis.json
- python -m src.e2e_orchestrator --mode Inspect --project banking_app --scenario-suffix s002 --llm openrouter --analysis-path banking_app/functional/functional_doc_analysis.json

2) Different embeddings provider/model (OpenAI example)
- python -m src.e2e_orchestrator --mode Inspect --project banking_app --scenario-suffix s001 --llm openrouter --embeddings-path banking_app/functional/functional_doc_embeddings.lance --embed-provider openai --embed-model text-embedding-3-small
- python -m src.e2e_orchestrator --mode Inspect --project banking_app --scenario-suffix s002 --llm openrouter --embeddings-path banking_app/functional/functional_doc_embeddings.lance --embed-provider openai --embed-model text-embedding-3-small

3) Regenerate only the app flow as plain text (optional, bypasses orchestrator)
- python -m src.generate_app_flow --project banking_app --scenario-suffix s001 --flow-type-txt --llm openrouter
- python -m src.generate_app_flow --project banking_app --scenario-suffix s002 --flow-type-txt --llm openrouter

Notes
- Replace "openrouter" with the provider key you have configured (e.g., openai, azure) in config/llm_config.json.
- If you omit --embeddings-path and embeddings are present at the default location, the tools will use them; when not present, they will gracefully fall back to the supplied --analysis-path (when provided) or built-in minimal behavior.


## What Inspect runs internally (in order)
1) generate_scenario_doc
   - Input: functional/scenarios/scenario_<suffix>.txt [+ embeddings or analysis JSON]
   - Output: functional/scenarios/scenario_doc_<suffix>.md
2) generate_business_rules
   - Input: functional/scenarios/scenario_<suffix>.txt [+ embeddings or analysis JSON]
   - Output: functional/business_rules/business_rules_<suffix>.md
3) generate_roles
   - Input: functional/scenarios/scenario_<suffix>.txt [+ embeddings or analysis JSON]
   - Output: functional/roles/roles_<suffix>.md
4) generate_app_flow
   - Input: functional/scenarios/scenario_<suffix>.txt [+ embeddings or analysis JSON]
   - Output: functional/app_flows/app_flow_<suffix>.md (Mermaid flow + narrative)


## Program documentation

- [generate_scenario_doc](programs/README_generate_scenario_doc.md)
- [generate_business_rules](programs/README_generate_business_rules.md)
- [generate_roles](programs/README_generate_roles.md)
- [generate_app_flow](programs/README_generate_app_flow.md)
