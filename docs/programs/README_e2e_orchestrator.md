# E2E Orchestrator

## Overview

The **E2E Orchestrator** (`e2e_orchestrator.py`) is the central command-line interface for the AI-powered test automation pipeline. It orchestrates the complete workflow from recording user interactions to generating production-ready test automation assets through six distinct modes.

## Pipeline Modes

The orchestrator implements a **five-mode pipeline**:

```
Learn → Inspect → Model → Assert → Evolve
```

> **Note**: The **Generate** mode is handled separately by `e2e_workflow_orchestrator.py`, which orchestrates the generation of Gherkin features, step definitions, POMs, and Playwright specs.

### 1. **Learn Mode** 
Captures real user interactions as structured JSON logs with screenshots.

**Purpose:**
- Record user journeys using custom Playwright recorder
- Capture DOM events, screenshots, and metadata
- Optionally run OCR on screenshots for text extraction

**Usage:**
```bash
python -m src.e2e_orchestrator \
  --mode Learn \
  --project banking_app \
  --scenario-suffix s001 \
  --url http://localhost:3000 \
  [--run-ocr] \
  [--ocr-overwrite]
```

**Outputs:**
- `raw_logs/app_json_{suffix}.json` - Event log with DOM interactions
- `raw_logs/app_json_{suffix}_screens/` - Screenshot directory
- `raw_logs/screens_ocr_{suffix}.json` - OCR text extraction (if `--run-ocr`)

---

### 2. **Inspect Mode**
Generates functional documentation and analysis from recorded scenarios.

**Purpose:**
- Create scenario documentation from text descriptions
- Extract business rules and user roles
- Generate application flow diagrams

**Usage:**
```bash
python -m src.e2e_orchestrator \
  --mode Inspect \
  --project banking_app \
  --scenario-suffix s001 \
  --llm openrouter \
  [--llm-config config/llm_config.json] \
  [--embeddings-path path/to/embeddings.lance] \
  [--analysis-path path/to/analysis.json]
```

**Outputs:**
- `functional/scenarios/scenario_doc_{suffix}.md` - Scenario documentation
- `functional/business_rules/business_rules_{suffix}.md` - Business rules
- `functional/roles/roles_{suffix}.md` - User roles
- `functional/app_flows/app_flow_{suffix}.md` - Application flow

---

### 3. **Model Mode**
Builds navigation models and component registries from raw logs.

**Purpose:**
- Generate alias mappings for UI elements
- Create navigation locator JSON from recorded events
- Enrich application flows with locator metadata
- Extract reusable UI components
- Filter context for scenario-specific artifacts

**Usage:**
```bash
python -m src.e2e_orchestrator \
  --mode Model \
  --project banking_app \
  --scenario-suffix s001 \
  --llm openrouter \
  [--llm-config config/llm_config.json]
```

**Outputs:**
- `config/alias_mapping.json` - Element alias mappings
- `global/navigation_locator.json` - Global navigation locators
- `functional/app_flows/app_flow_enriched_{suffix}.md` - Enriched flow
- `global/reusable_components.json` - Component registry
- `locators/slim_locator_{suffix}.json` - Scenario-specific locators

---

### 4. **Assert Mode**
Produces validated test scenarios with enriched locators and MCP integration.

**Purpose:**
- Generate initial test scenarios and test cases (TS/TC)
- Enrich TS/TC with locator metadata
- Integrate with Model Context Protocol (MCP) for enhanced locator validation
- Promote synthetic messages and merge them idempotently
- Refresh slim locators with MCP-enriched data

**Usage:**
```bash
python -m src.e2e_orchestrator \
  --mode Assert \
  --project banking_app \
  --scenario-suffix s001 \
  --llm openrouter \
  [--llm-config config/llm_config.json] \
  [--mcp-url http://localhost:8000] \
  [--mcp-endpoint /generate] \
  [--mcp-inspect-endpoint /inspect] \
  [--mcp-llm gpt-4]
```

**Outputs:**
- `tstc/tstc_initial_{suffix}.md` - Initial test scenarios
- `tstc/tstc_enriched_{suffix}.md` - Enriched test scenarios with locators
- Updated `global/navigation_locator.json` - MCP-enriched locators
- Updated `locators/slim_locator_{suffix}.json` - Refreshed scenario locators

**Prerequisites:**
- Scenario documentation (`scenario_doc_{suffix}.md`)
- Scenario text (`scenario_{suffix}.txt`)
- Application flows (raw and enriched)
- Business rules and roles
- Slim locator and navigation locator JSON
- Reusable components registry

---

### 5. **Evolve Mode**
Post-generation refinements and global artifact merging.

**Purpose:**
- Merge scenario-specific roles into global roles
- Merge scenario-specific business rules into global rules
- Merge scenario locators into global navigation locator
- Generate consolidated screens catalog from all recordings

**Usage:**
```bash
python -m src.e2e_orchestrator \
  --mode Evolve \
  --project banking_app \
  --scenario-suffix s001 \
  [--force-locators]
```

**Outputs:**
- Updated `global/navigation_locator.json` - Merged locators
- Updated `global/roles.md` - Merged roles
- Updated `global/business_rules.md` - Merged business rules
- `global/screens.json` - Consolidated screens catalog

**Flags:**
- `--force-locators` - Overwrite conflicting locators with scenario version

---

## Common Arguments

### Required Arguments
- `--mode` - Pipeline mode: `Learn`, `Inspect`, `Model`, `Assert`, `Generate`, or `Evolve`
- `--project` - Path to project directory (e.g., `banking_app`)
- `--scenario-suffix` - Scenario identifier (e.g., `s001`, `s002`)

### Optional Arguments
- `--llm` - LLM provider name (e.g., `openrouter`, `openai`, `anthropic`)
  - Required for: `Inspect`, `Assert`
  - Optional for: `Model`
- `--llm-config` - Path to LLM configuration JSON (default: uses provider defaults)

---

## Complete Workflow Example

### Step 1: Record User Journey
```bash
python -m src.e2e_orchestrator \
  --mode Learn \
  --project banking_app \
  --scenario-suffix s001 \
  --url http://localhost:3000 \
  --run-ocr
```

### Step 2: Generate Documentation
```bash
python -m src.e2e_orchestrator \
  --mode Inspect \
  --project banking_app \
  --scenario-suffix s001 \
  --llm openrouter \
  --llm-config config/llm_config.json
```

### Step 3: Build Models
```bash
python -m src.e2e_orchestrator \
  --mode Model \
  --project banking_app \
  --scenario-suffix s001 \
  --llm openrouter \
  --llm-config config/llm_config.json
```

### Step 4: Validate & Enrich
```bash
python -m src.e2e_orchestrator \
  --mode Assert \
  --project banking_app \
  --scenario-suffix s001 \
  --llm openrouter \
  --llm-config config/llm_config.json \
  --mcp-url http://localhost:8000
```

### Step 5: Merge to Global
```bash
python -m src.e2e_orchestrator \
  --mode Evolve \
  --project banking_app \
  --scenario-suffix s001
```

---

## Project Directory Structure

After running the e2e_orchestrator pipeline (Learn → Inspect → Model → Assert → Evolve), the project directory will contain:

```
banking_app/
├── config/
│   └── alias_mapping.json
├── functional/
│   ├── app_flows/
│   │   ├── app_flow_s001.md
│   │   └── app_flow_enriched_s001.md
│   ├── business_rules/
│   │   └── business_rules_s001.md
│   ├── roles/
│   │   └── roles_s001.md
│   └── scenarios/
│       ├── scenario_s001.txt
│       └── scenario_doc_s001.md
├── global/
│   ├── navigation_locator.json
│   ├── reusable_components.json
│   └── screens.json
├── locators/
│   └── slim_locator_s001.json
├── raw_logs/
│   ├── app_json_s001.json
│   ├── app_json_s001_screens/
│   └── screens_ocr_s001.json
└── tstc/
    ├── tstc_initial_s001.md
    └── tstc_enriched_s001.md
```

> **Note**: Test automation artifacts (features, steps, POMs, specs) are generated by `e2e_workflow_orchestrator.py` in a separate step.

---

## Error Handling

The orchestrator validates prerequisites for each mode:

- **Learn**: Checks if project directory exists
- **Inspect**: Requires `--llm` flag
- **Model**: Requires raw log file and app flow
- **Assert**: Requires all functional documents, locators, and components
- **Evolve**: Merges scenario artifacts into global registries

If prerequisites are missing, the orchestrator exits with a descriptive error message.

---

## Integration Points

### LLM Providers
Configure LLM providers in `config/llm_config.json`:
```json
{
  "openrouter": {
    "api_key": "sk-...",
    "model": "anthropic/claude-3.5-sonnet"
  },
  "openai": {
    "api_key": "sk-...",
    "model": "gpt-4"
  }
}
```

### Model Context Protocol (MCP)
The Assert mode integrates with MCP servers for enhanced locator validation:
- `--mcp-url` - Base URL of MCP server
- `--mcp-endpoint` - Generation endpoint (default: `/generate`)
- `--mcp-inspect-endpoint` - Inspection endpoint (default: `/inspect`)
- `--mcp-llm` - LLM model for MCP operations

### Embeddings
The Inspect mode supports custom embeddings for semantic search:
- `--embeddings-path` - Path to Lance embeddings database
- `--embed-config` - Embeddings configuration file
- `--embed-provider` - Embeddings provider (e.g., `openai`, `cohere`)
- `--embed-model` - Embeddings model name

---

## Advanced Features

### OCR Integration
Use `--run-ocr` in Learn mode to extract text from screenshots:
- Enhances locator generation with visible text
- Improves semantic understanding of UI elements
- Supports accessibility testing
- Use `--ocr-overwrite` to replace existing OCR data

### Component Registry
The Model mode builds a reusable component registry:
- Identifies common UI patterns across scenarios
- Extracts reusable components from raw logs
- Maintains a global registry for cross-scenario reuse
- Filters context to create scenario-specific slim locators

### Idempotent Merging
The Evolve mode merges scenario artifacts into global registries:
- Non-destructive by default
- Use `--force-locators` to overwrite conflicts
- Preserves existing global knowledge
- Consolidates roles, business rules, and locators

---

## Troubleshooting

### Common Issues

**Issue**: `Missing raw log file`
- **Solution**: Run Learn mode first to record user interactions

**Issue**: `Missing app flow file`
- **Solution**: Run Inspect mode to generate functional documentation

**Issue**: `Missing required inputs for Assert phase`
- **Solution**: Run Inspect and Model modes before Assert

**Issue**: `LLM API errors`
- **Solution**: Verify `--llm-config` path and API keys in the configuration file

**Issue**: `MCP connection errors`
- **Solution**: Ensure MCP server is running at `--mcp-url`

**Issue**: `OCR generation fails`
- **Solution**: Verify screenshots exist in `raw_logs/app_json_{suffix}_screens/`

**Issue**: `Component registry not updating`
- **Solution**: Check that locators directory contains valid JSON files

---

## Related Documentation

- **[E2E Workflow Orchestrator](./programs/README_e2e_workflow_orchestrator.md)** - Handles the Generate phase (Gherkin, step definitions, POMs, Playwright specs)
- [Codegen with Screenshots](./README_codegen_with_screenshots.md) - Learn mode recorder documentation
- [Component Registry](./README_component_registry.md) - Reusable components system
- [MCP Integration](./README_mcp_integration.md) - Model Context Protocol details

---

## Workflow Summary

The complete test automation workflow is split between two orchestrators:

1. **e2e_orchestrator.py** (this tool):
   - Learn: Record user interactions
   - Inspect: Generate functional documentation
   - Model: Build navigation models and component registries
   - Assert: Validate and enrich test scenarios
   - Evolve: Merge artifacts into global registries

2. **e2e_workflow_orchestrator.py**:
   - Generate: Create test automation code (features, steps, POMs, specs)
   - Configure: Set up test framework configurations
   - Optimize: Apply reuse patterns and code optimization

---

## License

Part of the MSS QE Scripts Generator project.

