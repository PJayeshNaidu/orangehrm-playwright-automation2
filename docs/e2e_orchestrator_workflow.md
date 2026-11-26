# E2E Orchestrator Workflow: Generate Mode

This document describes the detailed workflow of the **Generate mode** in `src/e2e_orchestrator.py`, which transforms enriched test scenarios and locators into runnable automation assets.

## Overview

Generate mode is the fifth phase in the E2E pipeline (Learn → Inspect → Model → Assert → **Generate** → Evolve). It takes the final enriched TS/TC and slim locator from Assert mode and produces:

- Gherkin feature files
- Cucumber step definitions with runtime support
- Page Object Models (POMs)
- Playwright test specs
- Reusable UI components and utilities
- Test data fixtures
- Test runner configurations

## Entry Point

```bash
python -m src.e2e_orchestrator --mode Generate --project <project> --scenario-suffix <suffix> [--llm <provider>] [--ts]
```

**Required flags:**
- `--mode Generate`
- `--project <project>` - Project directory (e.g., `mss_banking_app`)
- `--scenario-suffix <suffix>` - Scenario identifier (e.g., `TransferFunds`)

**Optional flags:**
- `--llm <provider>` - LLM provider for code generation (e.g., `openrouter`)
- `--llm-config <path>` - Path to LLM configuration JSON
- `--ts` - Generate TypeScript instead of JavaScript

## Prerequisites

Before running Generate mode, ensure these artifacts exist (created by Assert mode):

1. **`<project>/tstc/tstc_enriched_<suffix>.md`** - Final enriched test scenarios and cases
2. **`<project>/locators/slim_locator_<suffix>.json`** - Scenario-focused locator subset
3. **`<project>/global/reusable_components.json`** - Component registry from Model mode

If any are missing, the orchestrator will print an error and exit.

## Generate Workflow: 9-Step Sequence

### Step 1: Generate UI Components (Best-Effort)

**Program:** `src.generate_ui_components`

**What it does:**
- Reads `global/reusable_components.json`
- Generates reusable UI component wrappers (Button, TextBox, Dropdown, etc.)
- Emits under `<project>/ui_components/`
- Creates an index file for easy imports

**Outputs:**
- `<project>/ui_components/*.{ts|js}`
- `<project>/ui_components/index.{ts|js}`

**Mode:** `smart` - imports known components, generates missing ones

### Step 2: Generate Utils (Best-Effort)

**Program:** `src.generate_utils`

**What it does:**
- Reads `global/reusable_components.json`
- Generates utility modules (actions, assertions, waits, random, format, strings)
- Emits under `<project>/utils/`
- Creates an index file for easy imports

**Outputs:**
- `<project>/utils/*.{ts|js}`
- `<project>/utils/index.{ts|js}`

**Mode:** `smart` - imports known utilities, generates missing ones

### Step 3: Generate Gherkin Features

**Program:** `src.gherkin_from_tstc`

**What it does:**
- Converts `tstc/tstc_enriched_<suffix>.md` into Gherkin
- Uses LLM to structure scenarios and steps
- Injects `Examples` tables with `<placeholder>` syntax
- Seeds initial test data from TS/TC data keys

**Inputs:**
- `tstc/tstc_enriched_<suffix>.md`
- `locators/slim_locator_<suffix>.json`
- `global/reusable_components.json`

**Outputs:**
- `features/tstc_enriched_<suffix>.feature`
- `data/test_data_<suffix>.json` (initial seed)

**Flags:** `--auto-examples`, `--test-data-out`, `--test-data-in`

### Step 4: Generate Step Definitions

**Program:** `src.stepdefs_from_gherkin`

**What it does:**
- Reads all `.feature` files under `<project>/features`
- Generates Cucumber step definitions
- Injects deterministic handlers for enriched THEN steps (readonly, mandatory, popup, inline errors, visibility, display values, messages)
- Extends test data with any new keys discovered

**Inputs:**
- `features/*.feature`
- `global/reusable_components.json`
- `locators/slim_locator_<suffix>.json`

**Outputs:**
- `steps/steps.generated.{ts|js}`
- `data/test_data_<suffix>.json` (extended)

**Flags:** `--generate-test-data`, `--test-data-out`

### Step 5: Generate Page Object Models

**Program:** `src.pom_generator`

**What it does:**
- Reads slim locator and features
- Generates POM classes for each page
- Restricts to aliases actually referenced in features
- Attaches enriched metadata (display fields, popups, inline errors, readonly/mandatory flags, component IDs)
- Further refines test data

**Inputs:**
- `locators/slim_locator_<suffix>.json`
- `features/*.feature`
- `global/reusable_components.json`

**Outputs:**
- `pages/**/*.{ts|js}` (one file per page)
- `pages/index.{ts|js}`
- `data/test_data_<suffix>.json` (further refined)

**Flags:** `--generate-test-data`, `--test-data-out`

### Step 6: Build Reuse Index and Rewrite Code (Best-Effort)

**Programs:** `src.reuse_index` + `src.reuse_rewriter`

**What they do:**
- `reuse_index`: Builds compact `global/reuse_index.json` from registry and locators
- `reuse_rewriter`: Rewrites stepdefs/POMs/utils to maximize cross-scenario reuse

**Inputs:**
- `global/reusable_components.json`
- `locators/slim_locator_<suffix>.json`
- `steps/steps.generated.{ts|js}`
- `pages/**`

**Outputs:**
- `global/reuse_index.json`
- Rewritten stepdefs/POMs/utils with imports pointing to reusable assets

### Step 7: Generate Runtime Support (Inline)

**What it does:**
- Orchestrator directly writes Cucumber support files
- `test_data_loader.{ts|js}` - attaches `testData` to Cucumber World
- `hooks.{ts|js}` - Playwright browser/context/page lifecycle

**Outputs:**
- `steps/support/test_data_loader.{ts|js}`
- `steps/support/hooks.{ts|js}`

**Key behavior:**
- `hooks.ts` launches Playwright browser, navigates to `BASE_URL` (defaults to `http://localhost:3000`)
- `test_data_loader.ts` resolves `test_data_<suffix>.json` at runtime, falls back to `test_data.json`

### Step 8: Generate Playwright Specs

**Program:** `src.pw_spec_from_gherkin`

**What it does:**
- Converts Gherkin features into Playwright test specs
- Maps scenarios/outlines to Playwright test cases
- Translates steps into Playwright calls using POMs or direct locators
- Imports test data and locators

**Inputs:**
- `features/tstc_enriched_<suffix>.feature`
- `locators/slim_locator_<suffix>.json`
- `pages/**`
- `data/test_data_<suffix>.json`
- `global/reusable_components.json`

**Outputs:**
- `tests/*.spec.{ts|js}`

**Flags:** `--use-registry-pom`, `--test-data-import-path`, `--locator-import-path`

### Step 9: Refresh Component Registry

**Program:** `src.generate_component_registry`

**What it does:**
- Rebuilds `global/reusable_components.json` using all generated artifacts
- Scans locators, POMs, stepdefs, features, utils, UI components, and fixtures
- Updates metadata (lastScan timestamp, file paths, method names)

**Inputs:**
- `locators/**`
- `features/**`
- `steps/**`
- `pages/**`
- `utils/**`
- `ui_components/**`
- `data/test_data_<suffix>.json`

**Outputs:**
- `global/reusable_components.json` (refreshed)

### Step 10: Generate Test Runner Configs

**Program:** `src.cucumber_config_from_registry`

**What it does:**
- Generates Cucumber and Playwright configuration files
- Wires up step globs, support files, and ts-node when using TypeScript
- Sets testDir and sensible defaults for browsers, reporters, traces

**Inputs:**
- `global/reusable_components.json` (optional)

**Outputs:**
- `<project>/cucumber.js`
- `<project>/playwright.config.js`
- `<project>/playwright.config.ts` (when `--ts`)

## Output Directory Structure

After Generate completes, the project has this structure:

```
<project>/
├── features/
│   └── tstc_enriched_<suffix>.feature
├── steps/
│   ├── steps.generated.{ts|js}
│   └── support/
│       ├── hooks.{ts|js}
│       └── test_data_loader.{ts|js}
├── pages/
│   ├── <PageName>.{ts|js}
│   └── index.{ts|js}
├── tests/
│   └── *.spec.{ts|js}
├── ui_components/
│   └── *.{ts|js}
├── utils/
│   └── *.{ts|js}
├── data/
│   └── test_data_<suffix>.json
├── global/
│   ├── reusable_components.json
│   └── reuse_index.json
├── cucumber.js
└── playwright.config.{js|ts}
```

## Running Generated Tests

### Cucumber-JS

From repository root:

```bash
npx cucumber-js --config <project>/cucumber.js <project>/features
```

The generated `cucumber.js` includes:
- `--require` globs for steps and support
- `ts-node/register/transpile-only` and `tsconfig-paths/register` when using TypeScript

### Playwright

From repository root:

```bash
npx playwright test --config <project>/playwright.config.js
```

Or for TypeScript:

```bash
npx playwright test --config <project>/playwright.config.ts
```

## Test Data Resolution

Generate mode creates a single source of truth for test data:

1. **Primary location:** `<project>/data/test_data_<suffix>.json`
2. **Fallback locations:**
   - `<project>/test_data/test_data_<suffix>.json`
   - `<project>/data/test_data.json`
   - `<project>/test_data/test_data.json`

The `test_data_loader` support file resolves these at runtime and attaches to Cucumber World as `this.testData`.

Playwright specs import the primary location directly.

## Error Handling

Generate mode uses best-effort for some steps:
- UI components generation (Step 1)
- Utils generation (Step 2)
- Reuse index/rewriter (Step 6)
- Registry refresh (Step 9)
- Config generation (Step 10)

If these fail, the orchestrator continues. Core steps (3-5, 7-8) will raise errors and halt execution.

## Next Steps

After Generate:
- **Run tests** using Cucumber or Playwright
- **Evolve mode** (optional) - merge scenario artifacts into global knowledge
- **Iterate** - re-run Generate after updating TS/TC or locators

