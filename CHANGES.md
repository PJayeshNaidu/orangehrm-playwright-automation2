
runtime_config.json - temperature change
ts_tc_enriched_prompt.jinja2 - to make sure that it sticks to scenario and does not include pre-conditions

generate_app_flow.py - restored from my previous version - address issue after changing runtime_config.json
generate_business_flow.py - restored from my previous version - address issue after changing runtime_config.json
generate_roles.py - restored from my previous version - address issue after changing runtime_config.json
generate_scenario_doc.py - restored from my previous version - address issue after changing runtime_config.json

pom_from_workflow.py - restored from my previous version - to handle execution steps properly
specs_from_pom.py - restored from my previous version - to handle execution steps properly
testdata_binder.py - restored from my previous version - to handle execution steps properly
workflow_from_tstc.py - restored from my previous version - to handle execution steps properly

gherkin_chain_builder - new program to generate composite gherkin feature for the scenario chain
gherkin_from_tstc.py - naming convention of feature file

STATUS:
Playwright - execution working
Cucumber - composite feature created - need to test