# Missing Program READMEs - Summary

**Date:** 2025-11-25

## Overview

Identified and created missing README files for programs that didn't have documentation in `docs/programs/`.

## Programs Missing READMEs (Before)

### From src/ directory (45 total Python files)

**Missing READMEs created (10 files):**
1. ✅ `workflow_from_tstc.py` → `README_workflow_from_tstc.md`
2. ✅ `pom_from_workflow.py` → `README_pom_from_workflow.md`
3. ✅ `specs_from_pom.py` → `README_specs_from_pom.md`
4. ✅ `steps_from_gherkin.py` → `README_steps_from_gherkin.md`
5. ✅ `testdata_binder.py` → `README_testdata_binder.md`
6. ✅ `generate_runtime_support.py` → `README_generate_runtime_support.md`
7. ✅ `platform_setup.py` → `README_platform_setup.md`
8. ✅ `e2e_workflow_orchestrator.py` → `README_e2e_workflow_orchestrator.md`

**From root directory (4 total Python files):**
9. ✅ `run_pipeline.py` → `README_run_pipeline.md`
10. ✅ `run_pipeline_workflow.py` → `README_run_pipeline_workflow.md`

**Utility/Library files (no README needed):**
- `embedding_client.py` – Internal utility for embeddings
- `llm_client.py` – Internal LLM client wrapper
- `llm_telemetry.py` – Internal telemetry/logging
- `locator_utils.py` – Internal locator utilities
- `mcp_connector.py` – Internal MCP connector
- `retrieval.py` – Internal retrieval utilities
- `test_data_utils.py` – Internal test data utilities
- `llm_config_validate.py` – Internal config validator
- `streamlit_app.py` – UI application (separate documentation)

**Legacy/Deprecated files (no README needed):**
- `orchestrator.py` – Legacy orchestrator (replaced by e2e_orchestrator.py)
- `generate_utils-old.py` – Old version (replaced by generate_utils.py)

**Other files (no README needed):**
- `generate_allpairs.py` – Specialized utility (not in main pipeline)
- `generate_navigation_locator.py` – Specialized utility (not in main pipeline)
- `pre_check.py` – Internal validation utility

## New README Files Created

### Workflow-Based Generate Pipeline (6 files)

1. **docs/programs/README_workflow_from_tstc.md**
   - Program: `src.workflow_from_tstc`
   - Purpose: Build workflow JSON from enriched TS/TC
   - Used in: Generate mode (workflow version)

2. **docs/programs/README_pom_from_workflow.md**
   - Program: `src.pom_from_workflow`
   - Purpose: Generate POMs from workflow JSON
   - Used in: Generate mode (workflow version)

3. **docs/programs/README_specs_from_pom.md**
   - Program: `src.specs_from_pom`
   - Purpose: Generate Playwright specs from POMs
   - Used in: Generate mode (workflow version)

4. **docs/programs/README_steps_from_gherkin.md**
   - Program: `src.steps_from_gherkin`
   - Purpose: Generate Cucumber steps (workflow-aware)
   - Used in: Generate mode (workflow version)

5. **docs/programs/README_testdata_binder.md**
   - Program: `src.testdata_binder`
   - Purpose: Bind test data to features
   - Used in: Generate mode (workflow version)

6. **docs/programs/README_generate_runtime_support.md**
   - Program: `src.generate_runtime_support`
   - Purpose: Generate runtime support files
   - Used in: Generate mode (workflow version)

### Orchestrators and Utilities (4 files)

7. **docs/programs/README_e2e_workflow_orchestrator.md**
   - Program: `src.e2e_workflow_orchestrator`
   - Purpose: Standalone orchestrator for workflow-based Generate
   - Used in: Generate mode (workflow version)

8. **docs/programs/README_platform_setup.md**
   - Program: `src.platform_setup`
   - Purpose: Bootstrap folder structure for new projects
   - Used in: Initial setup

9. **docs/programs/README_run_pipeline.md**
   - Program: `run_pipeline.py` (root)
   - Purpose: Convenience wrapper for Inspect → Model → Assert
   - Used in: Batch processing

10. **docs/programs/README_run_pipeline_workflow.md**
    - Program: `run_pipeline_workflow.py` (root)
    - Purpose: Convenience wrapper for complete pipeline with workflow-based Generate
    - Used in: Batch processing

## Mode-Level README Updates

### Updated Files

1. **docs/README_Learn.md**
   - Added program documentation section
   - References: codegen_with_screenshots, generate_screens_ocr

2. **docs/README_Generate.md**
   - Added workflow-based Generate pipeline section
   - References: All workflow-based programs (7 new programs)
   - Organized into Standard vs Workflow-Based sections

### Verified Files (Already Complete)

- **docs/README_Inspect.md** – Already references all 4 Inspect programs
- **docs/README_Model.md** – Already references all 7 Model programs
- **docs/README_Assert.md** – Already references all 3 Assert programs
- **docs/README_Evolve.md** – Already references all 3 Evolve programs

## Total Program READMEs

**Before:** 29 program READMEs
**After:** 39 program READMEs
**New:** 10 program READMEs created

## Documentation Structure (Updated)

```
docs/
├── programs/
│   ├── README_codegen_with_screenshots.md (Learn)
│   ├── README_generate_screens_ocr.md (Learn)
│   ├── README_generate_scenario_doc.md (Inspect)
│   ├── README_generate_business_rules.md (Inspect)
│   ├── README_generate_roles.md (Inspect)
│   ├── README_generate_app_flow.md (Inspect)
│   ├── README_generate_alias_mapping.md (Model)
│   ├── README_codegen_to_json.md (Model)
│   ├── README_generate_screens_json.md (Model)
│   ├── README_enrich_navigation_locator.md (Model)
│   ├── README_enrich_app_flow.md (Model)
│   ├── README_generate_component_registry.md (Model)
│   ├── README_filter_context.md (Model)
│   ├── README_generate_ts_tc_initial.md (Assert)
│   ├── README_generate_ts_tc_enriched.md (Assert)
│   ├── README_mcp_to_json.md (Assert)
│   ├── README_generate_ui_components.md (Generate - Standard)
│   ├── README_generate_utils.md (Generate - Standard)
│   ├── README_gherkin_from_tstc.md (Generate - Standard)
│   ├── README_stepdefs_from_gherkin.md (Generate - Standard)
│   ├── README_pom_generator.md (Generate - Standard)
│   ├── README_reuse_index.md (Generate - Standard)
│   ├── README_reuse_rewriter.md (Generate - Standard)
│   ├── README_pw_spec_from_gherkin.md (Generate - Standard)
│   ├── README_cucumber_config_from_registry.md (Generate - Standard)
│   ├── README_workflow_from_tstc.md (Generate - Workflow) ✨ NEW
│   ├── README_pom_from_workflow.md (Generate - Workflow) ✨ NEW
│   ├── README_specs_from_pom.md (Generate - Workflow) ✨ NEW
│   ├── README_steps_from_gherkin.md (Generate - Workflow) ✨ NEW
│   ├── README_testdata_binder.md (Generate - Workflow) ✨ NEW
│   ├── README_generate_runtime_support.md (Generate - Workflow) ✨ NEW
│   ├── README_e2e_workflow_orchestrator.md (Orchestrator) ✨ NEW
│   ├── README_merge_roles.md (Evolve)
│   ├── README_merge_business_rules.md (Evolve)
│   ├── README_merge_locators.md (Evolve)
│   ├── README_platform_setup.md (Setup) ✨ NEW
│   ├── README_run_pipeline.md (Utility) ✨ NEW
│   ├── README_run_pipeline_workflow.md (Utility) ✨ NEW
│   └── README_preflight_validator.md (Utility)
```

## Summary

All key programs now have comprehensive README documentation in `docs/programs/`. Mode-level READMEs properly reference all program READMEs. The documentation is complete and consistent across the entire platform.

