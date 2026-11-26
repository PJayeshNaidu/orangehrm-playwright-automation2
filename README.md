# MSS QE Scripts Generator — Master Architectural & Operational Guide

> **AI-Powered, Deterministic-First End-to-End Test Automation Platform**  
> *Transforming Exploratory User Recordings and Functional Specifications into Resilient, Production-Ready BDD Automation Suites (Cucumber-JS & Playwright).*

---

## Table of Contents

1. [Executive Summary & First Principles](#1-executive-summary--first-principles)
   - [1.1 The Core Problem in Enterprise QE](#11-the-core-problem-in-enterprise-qe)
   - [1.2 The Platform Solution](#12-the-platform-solution)
   - [1.3 Core Architectural Tenets](#13-core-architectural-tenets)
2. [High-Level Architecture Diagrams](#2-high-level-architecture-diagrams)
   - [2.1 System Architecture Topology](#21-system-architecture-topology)
   - [2.2 Data & Artifact Transformation Lifecycle](#22-data--artifact-transformation-lifecycle)
3. [Complete Project Folder Structure & File Inventory](#3-complete-project-folder-structure--file-inventory)
   - [3.1 Visual ASCII Repository Tree](#31-visual-ascii-repository-tree)
   - [3.2 Root Directory Files: Purpose & Functions](#32-root-directory-files-purpose--functions)
   - [3.3 `src/` Directory: Core Python Programs (Every Module Explained)](#33-src-directory-core-python-programs-every-module-explained)
   - [3.4 `src/chatbot_and_artifact/`: RAG & Knowledge Base Engine](#34-srcchatbot_and_artifact-rag--knowledge-base-engine)
   - [3.5 `engine/`: TypeScript Test Execution Framework](#35-engine-typescript-test-execution-framework)
   - [3.6 `playwright-mcp-server/`: Live DOM Inspection Server](#36-playwright-mcp-server-live-dom-inspection-server)
   - [3.7 `prompts/` & `templates/`: AI Prompts & Jinja2 Generators](#37-prompts--templates-ai-prompts--jinja2-generators)
   - [3.8 `config/`: Configuration & Settings](#38-config-configuration--settings)
   - [3.9 `ai/` & `docs/`: AI Memory, Architecture & Program Manuals](#39-ai--docs-ai-memory-architecture--program-manuals)
   - [3.10 Sample & Project Folders (`banking_app/`, `danphee/`, etc.)](#310-sample--project-folders-banking_app-danphee-etc)
   - [3.11 Build & Distribution Folders (`dist/`, `dist_obf/`, etc.)](#311-build--distribution-folders-dist-dist_obf-etc)
4. [Comprehensive Platform Glossary: Core Terms & Concepts Explained from First Principles](#4-comprehensive-platform-glossary-core-terms--concepts-explained-from-first-principles)
   - [4.1 Locators & Multi-Strategy Cascades](#41-locators--multi-strategy-cascades)
   - [4.2 Navigation Locator (`navigation_locator.json`) vs. Slim Locator (`slim_locator.json`)](#42-navigation-locator-navigation_locatorjson-vs-slim-locator-slim_locatorjson)
   - [4.3 Aliases & Control Taxonomy (`alias_mapping.json`)](#43-aliases--control-taxonomy-alias_mappingjson)
   - [4.4 FieldKeys & Semantic Normalization](#44-fieldkeys--semantic-normalization)
   - [4.5 Screens & Screen Catalog (`screens.json`)](#45-screens--screen-catalog-screensjson)
   - [4.6 Reusable Components & Component Registry (`reusable_components.json`)](#46-reusable-components--component-registry-reusable_componentsjson)
   - [4.7 Test Scenarios & Test Cases (Initial vs. Enriched TS/TC)](#47-test-scenarios--test-cases-initial-vs-enriched-tstc)
   - [4.8 Unresolved Steps, Annotations & Reports (`<<UNRESOLVED>>`)](#48-unresolved-steps-annotations--reports-unresolved)
   - [4.9 Workflow AST Model (`workflow.json`)](#49-workflow-ast-model-workflowjson)
   - [4.10 Page Object Models (POMs) & Workflow Page Objects](#410-page-object-models-poms--workflow-page-objects)
   - [4.11 Universal / Generic Step Definitions (`generic.steps.ts`)](#411-universal--generic-step-definitions-genericstepsts)
   - [4.12 Test Data Fixtures, Placeholders & Distribution Strategies](#412-test-data-fixtures-placeholders--distribution-strategies)
   - [4.13 Execution Plans, Scenario Chaining & Composite Features](#413-execution-plans-scenario-chaining--composite-features)
   - [4.14 Human-in-the-Loop (HITL) & Business Outcome Assertions](#414-human-in-the-loop-hitl--business-outcome-assertions)
   - [4.15 Model Context Protocol (MCP) Live DOM Validation](#415-model-context-protocol-mcp-live-dom-validation)
   - [4.16 Retrieval-Augmented Generation (RAG) & Vector Embeddings](#416-retrieval-augmented-generation-rag--vector-embeddings)
   - [4.17 LLM Telemetry, Token Budgets & Prompt Chunking](#417-llm-telemetry-token-budgets--prompt-chunking)
   - [4.18 Direct Module Dispatch Pattern (Nuitka C Binary Execution)](#418-direct-module-dispatch-pattern-nuitka-c-binary-execution)
5. [The Six-Mode Pipeline: Deep Dive](#5-the-six-mode-pipeline-deep-dive)
   - [Mode 1: Learn (Interaction & Metadata Capture)](#51-mode-1-learn-interaction--metadata-capture)
   - [Mode 2: Inspect (Functional Knowledge Synthesis)](#52-mode-2-inspect-functional-knowledge-synthesis)
   - [Mode 3: Model (Navigation & UI Structural Modeling)](#53-mode-3-model-navigation--ui-structural-modeling)
   - [Mode 4: Assert (Test Scenario & Case Formulation)](#54-mode-4-assert-test-scenario--case-formulation)
   - [Mode 5: Generate (Code & Test Asset Compilation)](#55-mode-5-generate-code--test-asset-compilation)
   - [Mode 6: Evolve (Global Knowledge Consolidation)](#56-mode-6-evolve-global-knowledge-consolidation)
6. [End-to-End Execution Sequence, Mid-Steps & Command Reference](#6-end-to-end-execution-sequence-mid-steps--command-reference)
   - [6.1 Chronological Execution Flowchart](#61-chronological-execution-flowchart)
   - [6.2 Complete Step-by-Step Execution Sequence (Start to End)](#62-complete-step-by-step-execution-sequence-start-to-end)
   - [6.3 Mid-Steps, Quality Gates & Decision Protocols](#63-mid-steps-quality-gates--decision-protocols)
   - [6.4 Master Command Cheat Sheet (CLI vs TUI Interactive Menu)](#64-master-command-cheat-sheet-cli-vs-tui-interactive-menu)
7. [Master Artifact Lifecycle: Complete Directory of Inputs, Outputs & Intermediate Files](#7-master-artifact-lifecycle-complete-directory-of-inputs-outputs--intermediate-files)
   - [7.1 Visual Artifact Lineage Flowchart](#71-visual-artifact-lineage-flowchart)
   - [7.2 Prerequisite & Human Inputs](#72-prerequisite--human-inputs)
   - [7.3 Learn Mode Intermediate Artifacts](#73-learn-mode-intermediate-artifacts)
   - [7.4 Inspect Mode Intermediate Artifacts](#74-inspect-mode-intermediate-artifacts)
   - [7.5 Model Mode Intermediate Artifacts](#75-model-mode-intermediate-artifacts)
   - [7.6 Assert Mode Intermediate Artifacts (HITL Quality Gate)](#76-assert-mode-intermediate-artifacts-hitl-quality-gate)
   - [7.7 Generate Mode Intermediate & Code Compilation Artifacts](#77-generate-mode-intermediate--code-compilation-artifacts)
   - [7.8 Evolve Mode Global Consolidation Artifacts](#78-evolve-mode-global-consolidation-artifacts)
   - [7.9 Execution Planning & Chaining Artifacts](#79-execution-planning--chaining-artifacts)
   - [7.10 Runtime Test Execution & Reporting Artifacts](#710-runtime-test-execution--reporting-artifacts)
   - [7.11 Master Artifact Inventory Matrix](#711-master-artifact-inventory-matrix)
8. [Test Execution & Multi-Scenario Chaining Architecture](#8-test-execution--multi-scenario-chaining-architecture)
   - [8.1 Execution Plans & Chaining Mechanics](#81-execution-plans--chaining-mechanics)
   - [8.2 Composite Gherkin Assembly](#82-composite-gherkin-assembly)
   - [8.3 Cucumber-JS Execution Path](#83-cucumber-js-execution-path)
   - [8.4 Playwright Native Execution Path](#84-playwright-native-execution-path)
9. [Runtime Engine & Resilient Page Object Model (POM)](#9-runtime-engine--resilient-page-object-model-pom)
   - [8.1 Unified BasePage Architecture](#91-unified-basepage-architecture)
   - [8.2 Multi-Strategy Locator Cascade](#92-multi-strategy-locator-cascade)
   - [8.3 Complex UI Control Handlers (MUI, AG-Grid, Dialogs)](#93-complex-ui-control-handlers-mui-ag-grid-dialogs)
   - [8.4 Generic Step Definitions Routing](#94-generic-step-definitions-routing)
10. [AI Agents Catalog](#10-ai-agents-catalog)
    - [10.1 Agent Persona Matrix](#101-agent-persona-matrix)
    - [10.2 Detailed Agent Descriptions, Prompts & Collaboration](#102-detailed-agent-descriptions-prompts--collaboration)
11. [Tools & Technology Infrastructure](#11-tools--technology-infrastructure)
    - [11.1 Core Tool Catalog](#111-core-tool-catalog)
    - [11.2 Tool Purpose, Usage, and Justification](#112-tool-purpose-usage-and-justification)
12. [Real-World Sample Walkthrough (Banking App Fund Transfer)](#12-real-world-sample-walkthrough-banking-app-fund-transfer)
    - [12.1 Scenario Definition](#121-scenario-definition)
    - [12.2 Interactive TUI Step-by-Step](#122-interactive-tui-step-by-step)
    - [12.3 Headless CLI Automation Script](#123-headless-cli-automation-script)
13. [Configuration, Tuning & Environment Variables](#13-configuration-tuning--environment-variables)
    - [13.1 `llm_config.json` Specification](#131-llm_configjson-specification)
    - [13.2 `runtime_config.json` Parameters](#132-runtime_configjson-parameters)
    - [13.3 Environment Variables (`.env`)](#133-environment-variables-env)
14. [Standalone Binary Packaging (Nuitka Engine)](#14-standalone-binary-packaging-nuitka-engine)
    - [14.1 The Module Dispatch Problem](#141-the-module-dispatch-problem)
    - [14.2 Direct Importlib Dispatch Pattern](#142-direct-importlib-dispatch-pattern)
    - [14.3 Offline Air-Gapped Distribution](#143-offline-air-gapped-distribution)
15. [Troubleshooting & Diagnostics](#15-troubleshooting--diagnostics)
    - [15.1 Diagnostic Logs (`qe_error.log`, `prompt_logs/`)](#151-diagnostic-logs-qe_errorlog-prompt_logs)
    - [15.2 Unresolved Steps Analysis & Remediation](#152-unresolved-steps-analysis--remediation)
    - [15.3 Common Failure Modes & Solutions](#153-common-failure-modes--solutions)

---

## 1. Executive Summary & First Principles

### 1.1 The Core Problem in Enterprise QE
Automated End-to-End (E2E) testing for modern enterprise web applications is inherently complex, expensive, and fragile:
1. **Flaky Locators**: Automated tests bind directly to brittle CSS selectors, autogenerated class names, or complex XPaths that break on every minor UI release.
2. **Duplication & Code Bloat**: Test engineers rewrite repetitive step definitions, custom page objects, and helper utilities across test suites without centralized reuse.
3. **Impedance Mismatch**: Business requirements describe *intent* ("User submits redemption request"), whereas scripts encode *DOM mechanics* ("click div > div:nth-child(3) > button.MuiButton-root").
4. **Data Hardcoding**: Test data is embedded directly in script code, making cross-environment execution and parameter variations tedious.
5. **Slow Time-to-Market**: Authoring Page Object Models (POMs), step definitions, and test data fixtures manually takes days for each complex multi-page workflow.

### 1.2 The Platform Solution
The **MSS QE Scripts Generator** is an AI-powered, deterministic-first E2E test automation and script synthesis engine. It bridges the gap between manual user actions and industrial-strength BDD test automation (Cucumber-JS + Playwright).

The system records real user browser journeys, enriches them with DOM metadata and screenshots, leverages vector search (RAG via LanceDB) and Large Language Models (LLMs) to infer business rules and personas, synthesizes strongly typed Page Object Models equipped with multi-strategy fallback locators, and outputs canonical Gherkin features with parameterized test data fixtures.

### 1.3 Core Architectural Tenets
The platform is governed by five non-negotiable first principles:
1. **Determinism over Hallucination**: AI is applied strictly for semantic understanding (summarizing user notes, identifying business constraints, translating intent). All code generation (TypeScript classes, Gherkin syntax, Playwright specs) is rendered deterministically through strict Jinja2 templates and programmatic AST parsers.
2. **Intent-First Separation of Concerns**: Pages own *actions* (`BasePage.performAction`); Workflows own *business intent* (`workflow.json`); Feature files define *business outcomes*; Test Data drives *assertions*.
3. **Multi-Strategy Resilient Locator Cascade**: Every UI control is mapped to a priority cascade: `id` &rarr; `data-testid` &rarr; `role` &rarr; `label` &rarr; `placeholder` &rarr; `text` &rarr; `css` &rarr; `xpath`. If a single attribute changes, the test automatically recovers at runtime without failing.
4. **Atomic Modularity & Cross-Scenario Evolution**: Every test scenario is captured as an atomic unit (e.g., `Login`, `NavigateToClientManagement`, `TransferFunds`, `Logout`). Scenario learnings are continuously merged into a global repository (`navigation_locator.json`, `reusable_components.json`), enabling rapid reuse in subsequent test chains.
5. **Zero-Installation Offline Deployment**: The entire platform can be compiled into a standalone Windows binary (`QEScriptsGenerator.exe`) via Nuitka. It embeds an offline Firefox browser (`ms-playwright/`), requiring zero Python or external internet access on locked-down client machines.

---

## 2. High-Level Architecture Diagrams

### 2.1 System Architecture Topology

```mermaid
flowchart TB
    subgraph UserInterface["1. Interaction & Orchestration Interfaces"]
        CLI["Master CLI: src/e2e_orchestrator.py"]
        TUI["Interactive TUI: menu.py (QEScriptsGenerator.exe)"]
        AUTO["Pipeline Runner: run_pipeline.py"]
        WEB["Chatbot Web UI: streamlit_app.py"]
    end

    subgraph CorePipeline["2. Six-Mode Transformation Engine"]
        direction TB
        M1["Mode 1: LEARN\n(Playwright Recorder + OCR)"]
        M2["Mode 2: INSPECT\n(RAG + LLM Knowledge Extraction)"]
        M3["Mode 3: MODEL\n(Alias Mapping + Navigation Locators)"]
        M4["Mode 4: ASSERT\n(TS/TC Formulation + MCP Validation)"]
        M5["Mode 5: GENERATE\n(Workflow + POMs + Features + Specs)"]
        M6["Mode 6: EVOLVE\n(Global Artifact Merging & Reuse)"]
        
        M1 --> M2 --> M3 --> M4 --> M5 --> M6
    end

    subgraph Intelligence["3. AI & Knowledge Base Infrastructure"]
        LLM["LLM Client Engine\n(OpenRouter / Azure / OpenAI)"]
        RAG["Vector DB: LanceDB\n(HNSW / Cosine Similarity)"]
        MCP["Model Context Protocol Server\n(Live DOM Inspection)"]
        TEL["LLM Telemetry & Logs\n(prompt_logs/)"]
    end

    subgraph Execution["4. Test Execution Framework"]
        EP["Execution Plan Generator\n(config_<name>.json -> plan.json)"]
        CHAIN["Composite Gherkin Chain Builder"]
        CUKERUN["Cucumber-JS Plan Runner\n(engine/runner/cucumber_runner_from_plan.js)"]
        PWRUN["Playwright Plan Runner\n(engine/runner/playwright_runner_from_plan.ts)"]
        BASE["engine/core/BasePage.ts\n(Multi-Strategy Fallback Loop)"]
    end

    UserInterface --> CorePipeline
    CorePipeline <--> Intelligence
    CorePipeline --> EP
    EP --> CHAIN --> CUKERUN
    EP --> PWRUN
    CUKERUN --> BASE
    PWRUN --> BASE
```

### 2.2 Data & Artifact Transformation Lifecycle

```mermaid
sequenceDiagram
    autonumber
    actor QA as QA Engineer / Tester
    participant Rec as Learn (codegen_with_screenshots.js)
    participant Inspect as Inspect (LLM + RAG)
    participant Model as Model (codegen_to_json + filter)
    participant Assert as Assert (generate_ts_tc_initial)
    participant Gen as Generate (e2e_workflow_orchestrator)
    participant Run as Test Runner (Cucumber / Playwright)

    QA->>Rec: Perform manual workflow on Target Application
    Rec-->>Model: app_json_<suffix>.json + Screenshots + OCR
    QA->>Inspect: Write scenario notes (scenario_<suffix>.txt)
    Inspect-->>Assert: scenario_doc.md, business_rules.md, roles.md, app_flow.md
    Model-->>Assert: navigation_locator.json, reusable_components.json, slim_locator.json
    Assert-->>Gen: tstc_initial_<suffix>.md (Verified human test cases)
    Gen->>Gen: Compile tstc_enriched.md & workflow.json
    Gen-->>QA: Generated POMs (pages/*.ts), Gherkin (.feature), Specs (.spec.ts), TestData (.json)
    QA->>Run: Launch execution_plan_<name>.json
    Run->>QA: Live Test Results, Step Verification & Tracing
```

---

## 3. Complete Project Folder Structure & File Inventory

### 3.1 Visual ASCII Repository Tree

```text
C:\temp\Packaged-mss-qe-scripts-generator-workflow/
├── .env                                  # Environment secrets (API keys, endpoints)
├── .env.sample                           # Sample environment template
├── .gitignore                            # Git exclusion rules
├── build.bat                             # Nuitka compiler batch script
├── dist_install.bat                      # Target machine first-run installer
├── menu.py                               # Interactive TUI launcher & exe dispatcher
├── run_pipeline.py                       # Automated sequential pipeline runner
├── codegen_with_screenshots.js           # Playwright manual interaction recorder
├── streamlit_app.py                      # Streamlit AI chatbot & RAG interface
├── create_scenario_notes.py              # Helper to create scenario notes
├── create_execution_plan_config.py       # Builder for execution plan configs
├── move_to_src.py                        # Syncs generated assets to project/src
├── pipeline_safe_cleanup.py              # Safe recorder event log deduplicator
├── cleanup_raw_logs.py                   # Aggressive raw log cleaner
├── extract_gherkin.py                    # Gherkin step pattern extractor
├── generate_API_features.py              # OpenAPI spec to BDD feature generator
├── llm_config_validate.py                # LLM configuration validator
├── validate_azure_config.py              # Azure OpenAI configuration validator
├── run_cucumber.bat / .ps1               # Cucumber execution plan runners
├── run_playwright.bat / .ps1             # Playwright execution plan runners
├── run_execution_plan_generator.bat      # Batch launcher for execution plan builder
├── run_learn.bat                         # Quick launcher for Learn Mode
├── run_pipeline.bat                      # Quick launcher for full pipeline
├── package.json / package-lock.json      # Node.js project manifests & dependencies
├── tsconfig.json                         # TypeScript compiler options
├── webpack.config.js                     # Webpack bundling & obfuscation config
├── requirements.txt                      # Python dependencies manifest
├── qe_error.log                          # Persistent runtime crash/error log
│
├── ai/                                   # AI Memory & Architectural Governance
│   ├── AI_LOG.md                         # Change log with rationale
│   ├── CURRENT_TASK.md                   # Active task status & roadmap
│   ├── KNOWN_ISSUES.md                   # Technical debt & bug tracker
│   └── REPO_MAP.md                       # High-level module mapping
│
├── config/                               # Central System Configurations
│   ├── llm_config.json                   # LLM providers, models & retry policies
│   ├── runtime_config.json               # Tunable operational parameters
│   └── embeddings_config.json            # Vector embedding model settings
│
├── docs/                                 # Platform Technical Documentation
│   ├── README_Learn.md                   # Learn Mode guide
│   ├── README_Inspect.md                 # Inspect Mode guide
│   ├── README_Model.md                   # Model Mode guide
│   ├── README_Assert.md                  # Assert Mode guide
│   ├── README_Generate.md                # Generate Mode guide
│   ├── README_Evolve.md                  # Evolve Mode guide
│   ├── e2e_architecture_final.md         # Final architecture & benefits guide
│   ├── ExecutionPlanDesign.md            # Multi-scenario execution plan spec
│   ├── NUITKA_EXE_PACKAGING.md           # Standalone binary packaging documentation
│   ├── GuidelinesForMakingHITLChanges.md # Human-in-the-loop assertion rules
│   └── programs/                         # 29 Granular Module Manuals
│       ├── README_codegen_to_json.md
│       ├── README_e2e_orchestrator.md
│       ├── README_e2e_workflow_orchestrator.md
│       ├── README_workflow_from_tstc.md
│       └── ... (25 more module manuals)
│
├── engine/                               # TypeScript Test Execution Infrastructure
│   ├── config/
│   │   ├── cucumber.js                   # Cucumber runner configuration
│   │   └── playwright.config.ts          # Playwright runner configuration
│   ├── core/
│   │   ├── BasePage.ts                   # Resilient POM base class (multi-strategy)
│   │   ├── Pages.ts                      # Dynamic Page Object registry
│   │   ├── generic.steps.ts              # Universal Gherkin step definitions
│   │   ├── hooks.ts                      # Cucumber lifecycle hooks (browser/page)
│   │   ├── world.ts                      # Cucumber World context & state
│   │   ├── scenario_loader.ts            # Dynamic workflow scenario runner
│   │   ├── testdata-loader.ts            # External JSON test data loader
│   │   ├── testdata-loader-inline.ts     # Inline Examples test data loader
│   │   └── extraction_engine.ts          # Runtime DOM evaluator
│   └── runner/
│       ├── cucumber_runner_from_plan.js  # Node.js runner for execution plans
│       └── playwright_runner_from_plan.ts# TypeScript runner for execution plans
│
├── playwright-mcp-server/                # Model Context Protocol Live Inspector
│   ├── package.json                      # MCP server dependencies
│   ├── package-lock.json                 # Locked dependencies
│   └── server.js                         # Express HTTP server (/mcp/inspect)
│
├── prompts/                              # Jinja2 AI Prompts by Mode
│   ├── inspect/                          # scenario_doc, business_rules, roles, app_flow
│   ├── model/                            # app_flow_enriched, navigation_locator_enriched
│   ├── ts_tc_initial_prompt.jinja        # Initial test case prompt
│   ├── ts_tc_enriched_prompt.jinja       # Control tagging prompt
│   ├── workflow_from_tstc_prompt.jinja   # Workflow compilation prompt
│   └── ...                               # Other prompt templates
│
├── templates/                            # Deterministic Code Output Templates
│   ├── inspect/                          # Markdown output templates for Inspect
│   ├── model/                            # Flow output templates for Model
│   ├── runtime/                          # Runtime support templates (hooks, steps)
│   ├── pom.page.ts.jinja                 # TypeScript Page Object template
│   ├── pom.page.js.jinja                 # JavaScript Page Object template
│   ├── playwright.spec.ts.jinja          # Playwright specification template
│   ├── steps.cucumber.js.jinja           # Cucumber step definitions template
│   └── ts_tc_initial.md.jinja            # Test case markdown template
│
├── src/                                  # Core Python Transformation Engines
│   ├── e2e_orchestrator.py               # Master CLI dispatcher (6 modes)
│   ├── e2e_workflow_orchestrator.py      # Upgraded Generate-only workflow engine
│   ├── llm_client.py                     # Extensible LLM client facade
│   ├── _llm_client_impl.py               # Full LLM implementation (retries, chunking)
│   ├── llm_telemetry.py                  # Token usage and prompt logging
│   ├── embedding_client.py               # Text embedding API client
│   ├── retrieval.py                      # LanceDB vector search & cosine matching
│   ├── mcp_connector.py                  # HTTP client for MCP DOM inspection
│   ├── mcp_to_json.py                    # Selector validation & synthetic controls
│   ├── platform_setup.py                 # Project directory scaffolder
│   ├── filter_context.py                 # Filters navigation_locator -> slim_locator
│   ├── codegen_to_json.py                # Converts recorder logs to navigation_locator
│   ├── workflow_from_tstc.py             # Compiles enriched TS/TC into workflow.json
│   ├── pom_from_workflow.py              # Generates TypeScript Page Object Models
│   ├── gherkin_from_workflow.py          # Generates Gherkin feature files
│   ├── testdata_binder.py                # Binds data placeholders to testdata JSONs
│   ├── feature_examples_backfill.py      # Injects test data into Examples tables
│   ├── execution_plan_generator.py       # Builds runner-agnostic execution plans
│   ├── gherkin_chain_builder.py          # Assembles composite Gherkin features
│   └── ...                               # 40+ additional specialized programs
│
├── src/chatbot_and_artifact/             # RAG Knowledge Base Subsystem
│   ├── generate_embeddings_hnsw.py       # Indexes documents into LanceDB with HNSW
│   ├── modular_query.py                  # Vector search & token-safe query engine
│   ├── cleaner.py                        # Text cleaning and semantic chunker
│   ├── FlowWithRulesAndRoles.py          # Composite artifact generator from RAG
│   ├── RulesExtractor.py                 # Extracts validation rules from chunks
│   ├── Roles_simplified.py               # Extracts user personas and permissions
│   └── streamlit_ui.py                   # Chatbot user interface
│
├── prompt_logs/                          # Runtime LLM Telemetry (Generated)
│   ├── individual_prompts/               # Exact JSON prompts and responses
│   ├── runs/                             # Session execution logs
│   └── token_usage/                      # Aggregate token metrics
│
├── banking_app/                          # Reference Generated Application Project
│   ├── raw_logs/                         # Recordings, screenshots, OCR data
│   ├── functional/                       # Functional docs, business rules, flows
│   ├── config/                           # alias_mapping.json
│   ├── global/                           # Merged navigation_locator, screens, components
│   ├── locators/                         # slim_locator_<suffix>.json
│   ├── tstc/                             # Initial and enriched TS/TC
│   ├── workflows/                        # <suffix>.workflow.json models
│   ├── pom/                              # pages/*.ts and workflows/*Workflow.ts
│   ├── features/                         # Runnable .feature files
│   ├── specs/                            # Native .spec.ts files
│   ├── testdata/                         # Scenario test data fixtures
│   ├── reports/                          # unresolved_report_<suffix>.json
│   ├── execution_plans/                  # Chained multi-scenario execution plans
│   ├── cucumber.js                       # Cucumber configuration
│   └── playwright.config.ts              # Playwright configuration
│
└── dist/                                 # Compiled Nuitka Standalone Binary
    └── menu.dist/
        ├── QEScriptsGenerator.exe        # Standalone executable
        ├── ms-playwright/                # Bundled offline Firefox browser
        └── ...                           # Bundled assets and shared libraries
```

---

### 3.2 Root Directory Files: Purpose & Functions

| File Name | Functional Purpose & Architectural Responsibility |
| :--- | :--- |
| `menu.py` | **Master Entry Point & Nuitka Dispatcher**. When launched without arguments, renders an interactive, styled terminal menu (Rich + Questionary). When invoked as `menu.py -m src.<module>`, dynamically imports and executes that module's `main()` function in-process, solving Nuitka's subprocess limitation. |
| `run_pipeline.py` | **Sequential Pipeline Orchestrator**. Automates running Inspect &rarr; Model &rarr; Assert &rarr; Generate in a headless sequence. Supports starting/stopping at specific stages and passing MCP URLs. |
| `codegen_with_screenshots.js` | **Playwright Interaction Recorder (Learn Mode)**. Launches a Firefox browser, logs clicks/fills/selects with deep DOM metadata (tags, IDs, ARIA roles, computed styles), captures synchronous full-page screenshots, and supports hotkey intent marking (Shift+Click, context menu). |
| `streamlit_app.py` | **QE AI Chatbot & Knowledge Base**. Web interface allowing testers to query functional documentation, browse RAG context, and monitor LLM token usage and latency. |
| `build.bat` | **Nuitka Compilation Automation**. Compiles Python source code into a standalone C binary (`QEScriptsGenerator.exe`), embedding all Jinja templates, prompts, engine assets, and bundling the offline Firefox browser. |
| `dist_install.bat` | **Client Installation Script**. Installs Node.js dependencies (`npm ci`) and configures the bundled Playwright browser on clean, offline client machines. |
| `create_scenario_notes.py` | **Scenario Notes Creator**. CLI tool that creates `<project>/functional/scenarios/scenario_<suffix>.txt` from command-line arguments or standard input. |
| `create_execution_plan_config.py` | **Execution Plan Config Builder**. Scans project feature files, allows chaining scenarios in sequence, and outputs `config_<name>.json` defining browser settings, base URLs, and data strategies. |
| `move_to_src.py` | **Asset Synchronizer**. Moves newly generated POMs, workflows, and test data into the project `src/` tree used by test runners, creating timestamped backups in `bak/`. |
| `pipeline_safe_cleanup.py` | **Safe Event Log Deduplicator**. Compacts large recorder event logs while strictly preserving DOM metadata, attributes, and messages needed by downstream pipeline stages. |
| `cleanup_raw_logs.py` | **Aggressive Raw Log Sanitizer**. Strips all non-essential network/lifecycle events from recording JSON files to reduce file size. |
| `extract_gherkin.py` | **Step Definition Pattern Extractor**. Scans TypeScript step definition files (`.steps.ts`) and outputs a structured JSON index of reusable Gherkin regex patterns. |
| `generate_API_features.py` | **OpenAPI to BDD Suite Generator**. Parses OpenAPI/Swagger JSON specifications to derive atomic BDD Gherkin feature files and parameter fixtures for API testing. |
| `llm_config_validate.py` | **LLM Config Validator**. Validates `config/llm_config.json` against active network endpoints, checking API keys and model responses. |
| `validate_azure_config.py` | **Azure OpenAI Connectivity Validator**. Checks Azure endpoint URLs, API versions, and deployment model accessibility. |
| `run_cucumber.bat` / `.ps1` | **Cucumber Test Execution Launcher**. Interactive PowerShell launcher executing chained test suites via `engine/runner/cucumber_runner_from_plan.js`. |
| `run_playwright.bat` / `.ps1` | **Playwright Test Execution Launcher**. Interactive PowerShell launcher running Playwright execution plans via `engine/runner/playwright_runner_from_plan.ts`. |
| `run_execution_plan_generator.bat` | Batch script executing `src/execution_plan_generator.py`. |
| `run_learn.bat` | Quick launcher for Learn Mode recording. |
| `run_pipeline.bat` | Quick launcher for the automated 4-stage pipeline. |
| `package.json` / `package-lock.json` | Node.js manifests defining test runner dependencies: `@playwright/test`, `@cucumber/cucumber`, `playwright-bdd`, `typescript`, `ts-node`. |
| `tsconfig.json` | TypeScript configuration for compiling tests and page objects. |
| `webpack.config.js` | Webpack build configuration for bundling and obfuscating engine files. |
| `requirements.txt` | Python dependency manifest: `requests`, `jinja2`, `python-dotenv`, `lancedb`, `pyarrow`, `pytesseract`, `Pillow`, `openai`, `rich`, `questionary`. |
| `.env.sample` / `.env` | Environment configuration declaring provider API keys (`OPENROUTER_API_KEY`, `AZURE_LLM_API_KEY`, etc.). |
| `qe_error.log` | Persistent log file created next to the executable where unhandled exceptions and stack traces are appended. |

---

### 3.3 `src/` Directory: Core Python Programs (Every Module Explained)

| Module in `src/` | Purpose & Operational Function |
| :--- | :--- |
| `e2e_orchestrator.py` | **Master Pipeline Orchestrator**. CLI entry point that coordinates all 6 modes (`Learn`, `Inspect`, `Model`, `Assert`, `Generate`, `Evolve`). Dispatches commands, manages file dependencies, and handles unresolved step reporting. |
| `e2e_workflow_orchestrator.py` | **Modern Generate Engine**. Upgraded standalone generator that runs the intent-first pipeline: `generate_ts_tc_enriched` &rarr; `workflow_from_tstc` &rarr; `pom_from_workflow` &rarr; `specs_from_pom` &rarr; `gherkin_from_workflow` &rarr; `testdata_binder` &rarr; `feature_examples_backfill` &rarr; `reuse_index`. |
| `orchestrator.py` | **Low-Level Pipeline Coordinator**. Modular execution engine called by `e2e_orchestrator` to execute underlying transformation scripts. |
| `llm_client.py` | **Dynamic LLM Facade**. Facade with client-editable override support. Rebinds `LLMClient` to an external file (`overrides/llm_client.py`) if present; otherwise falls back to `_llm_client_impl.py`. |
| `_llm_client_impl.py` | **Unified LLM Client Implementation**. Provider-agnostic client supporting OpenRouter, OpenAI, and Azure OpenAI with exponential backoff, jitter, rate-limit retries, prompt chunking, and JSON budget enforcement. |
| `llm_telemetry.py` | **LLM Telemetry & Metrics Tracker**. Records prompt inputs, model outputs, token usage, latency, and session IDs to `prompt_logs/`. |
| `embedding_client.py` | **Text Embeddings Client**. Communicates with Azure OpenAI or OpenAI embedding endpoints (`text-embedding-3-small`) to vectorize functional text. |
| `retrieval.py` | **Semantic Retrieval Engine**. Queries LanceDB vector tables, extracts domain keywords, and applies cosine similarity scoring to provide context for LLM prompts. |
| `mcp_connector.py` | **Model Context Protocol Client**. HTTP client connecting to `playwright-mcp-server` to execute live browser navigation and control inspection. |
| `mcp_to_json.py` | **Selector Validator & Synthetic Control Promoter**. Uses MCP to validate ambiguous selectors against the live DOM and promotes UI messages/popups into synthetic controls. |
| `platform_setup.py` | **Project Scaffolder**. Idempotently creates the standard directory tree for a new project (`functional/`, `raw_logs/`, `locators/`, `pom/`, `features/`, etc.). |
| `project_config.py` | **Project Resolver**. Normalizes and resolves project root paths across CLI flags and runtime configurations. |
| `runtime_config.py` | **Runtime Settings Accessor**. Python accessor library reading tunable parameters from `config/runtime_config.json`. |
| `pre_check.py` | **Prerequisite Checker**. Verifies system environment: Node.js version, Python dependencies, and Playwright browsers. |
| `preflight_validator.py` | **Input Validator**. Verifies existence and JSON/Markdown validity of input files before a mode begins. |
| `local_inspect.py` | **Local Inspection Runner**. Subprocess and in-memory execution wrapper for local inspection modules. |
| `locator_utils.py` | **Locator Schema Utilities**. Helper library for validating `navigation_locator.json`, calculating merge statistics, and managing timestamped backups. |
| `raw_log_to_steps_flow.py` | **Log-to-Flow Converter**. Converts Playwright event streams (`app_json_<suffix>.json`) into simplified high-level human step flows. |
| `rawlog_data_extractor.py` | **Input Data Extractor**. Extracts typed input values, dropdown selections, and form parameters from raw recording logs. |
| `codegen_to_json.py` | **Recording-to-Locator Compiler**. Parses recorder JSON logs into `navigation_locator.json`, mapping screens to controls and primary selectors. |
| `generate_screens_ocr.py` | **Screenshot OCR Processor**. Runs Tesseract OCR on recorded screenshots to extract visible text and headings into `screens_ocr_<suffix>.json`. |
| `generate_screens_json.py` | **Screen Catalog Generator**. Consumes screenshots, event logs, and OCR data to produce `screens.json` with field types, labels, and verification candidates. |
| `generate_scenario_doc.py` | **Functional Document Generator**. Combines scenario notes and LanceDB RAG embeddings to synthesize `scenario_doc_<suffix>.md`. |
| `generate_business_rules.py` | **Business Rules Extractor**. Analyzes functional context to produce `business_rules_<suffix>.md` with field constraints, error states, and logic rules. |
| `generate_roles.py` | **Role & Permission Extractor**. Analyzes functional requirements to produce `roles_<suffix>.md` defining actor privileges and access matrices. |
| `generate_app_flow.py` | **Application Flow Generator**. Generates a visual Mermaid flowchart (`app_flow_<suffix>.md`) representing the application's page transitions. |
| `enrich_app_flow.py` | **App Flow Enricher**. Injects concrete control aliases from `navigation_locator.json` into the Mermaid application flow. |
| `generate_alias_mapping.py` | **Control Alias Generator**. Generates clean, human-readable aliases for UI controls (e.g., `txt_Username`, `btn_Submit`, `drp_Account`). |
| `generate_navigation_locator.py` | **Navigation Locator Synthesizer**. Builds navigation locators using text matching, OCR text, and screen heuristics. |
| `enrich_navigation_locator.py` | **Locator Enricher**. Enriches locator entries with semantic hints, data types, and DOM metadata. |
| `generate_component_registry.py` | **Component Registry Builder**. Catalogs reusable UI components (custom dropdowns, tables, modals) into `reusable_components.json`. |
| `filter_context.py` | **Context Slicer**. Compares scenario notes and flows against the global locator to extract a minimal, scenario-scoped `slim_locator_<suffix>.json`. |
| `generate_ts_tc_initial.py` | **Initial TS/TC Generator**. Synthesizes initial client-reviewable Test Scenarios & Test Cases (`tstc_initial_<suffix>.md`). |
| `generate_ts_tc_enriched.py` | **Enriched TS/TC Generator**. Maps natural language test steps to concrete UI control tags `[Page | Action | Control | data: <key>]` and adds `<<UNRESOLVED>>` annotations for missing elements. |
| `workflow_from_tstc.py` | **Workflow AST Compiler**. Compiles `tstc_enriched.md` into `workflow.json`—the canonical, executable representation of test scenarios. |
| `pom_from_workflow.py` | **Page Object Model Generator**. Compiles `workflow.json` into strongly typed TypeScript POM classes (`pom/pages/*.ts`) inheriting from `BasePage.ts`. |
| `gherkin_from_workflow.py` | **Canonical Gherkin Generator**. Generates strict, executable Gherkin feature files directly from `workflow.json`. |
| `gherkin_from_tstc.py` | **Legacy Gherkin Generator**. Generates Gherkin feature files directly from enriched TS/TC markdown. |
| `testdata_binder.py` | **Test Data Extractor**. Extracts parameter keys from the workflow and generates external test data JSON fixtures (`testdata/<suffix>_ScenarioN.json`). |
| `feature_examples_backfill.py` | **Examples Table Backfiller**. Injects actual test data values from JSON fixtures into Gherkin Scenario Outline `Examples:` tables. |
| `steps_from_gherkin.py` | **Step Definitions Generator**. Generates Cucumber step definition files matching Gherkin feature steps. |
| `pom_generator.py` | **Alternative POM Generator**. Generates Page Object Models from Gherkin feature files and locator schemas. |
| `pw_spec_from_gherkin.py` | **Playwright Spec Generator**. Generates native Playwright test specifications (`.spec.ts`) from Gherkin feature files. |
| `specs_from_pom.py` | **POM-Based Spec Generator**. Generates Playwright test specs using compiled workflow POM classes. |
| `generate_ui_components.py` | **UI Component Generator**. Generates reusable UI wrapper classes (Button, Input, Dropdown). |
| `generate_utils.py` | **Utility Generator**. Generates automation helper functions (data generators, date formatters). |
| `generate_runtime_support.py` | **Runtime Support Generator**. Generates Cucumber hooks, test data loaders, and world objects. |
| `cucumber_config_from_registry.py` | **Cucumber Config Generator**. Generates `cucumber.js` configuration tailored to project directories. |
| `reuse_index.py` | **Reuse Indexer**. Indexes existing page classes, methods, and utilities into `reuse_index.json`. |
| `reuse_rewriter.py` | **Reuse Rewriter**. Rewrites newly generated code to reuse existing methods and components. |
| `merge_business_rules.py` | **Business Rules Consolidator**. Merges scenario business rules into `global/business_rules_Global.md`. |
| `merge_roles.py` | **Roles Consolidator**. Merges scenario roles into `global/roles_Global.md`. |
| `merge_locators.py` | **Locator Consolidator**. Merges scenario locators into `global/navigation_locator.json`. |
| `execution_plan_generator.py` | **Execution Plan Compiler**. Generates runner-agnostic multi-scenario execution plans from config JSONs. |
| `gherkin_chain_builder.py` | **Composite Feature Assembler**. Combines individual scenario feature blocks into a unified composite feature file for chained execution. |
| `event_parser.py` | **Event Stream Parser**. Parses low-level browser interaction events. |
| `journey_extractor.py` | **Journey Extractor**. Identifies discrete user paths through recorded sessions. |
| `graph_builder.py` | **Graph Builder**. Builds UI state transition graphs. |
| `scenario_matcher.py` | **Scenario Matcher**. Matches recorded browser actions against written scenario descriptions. |

---

### 3.4 `src/chatbot_and_artifact/`: RAG & Knowledge Base Engine

| Module Name | Purpose & Function |
| :--- | :--- |
| `generate_embeddings_hnsw.py` | Embeds requirement documents using Azure OpenAI (`text-embedding-3-small`) and indexes them into LanceDB using HNSW vector graphs. |
| `modular_query.py` | Vector search engine querying LanceDB collections with token-aware context truncation and similarity scoring. |
| `cleaner.py` | Document cleaning, normalization, and semantic chunking for raw requirement files. |
| `AzureEmbeddingModel.py` | Wrapper client for Azure OpenAI embedding endpoints. |
| `AzureLLMModel.py` | Wrapper client for Azure OpenAI chat completions. |
| `FlowWithRulesAndRoles.py` | Composite generator deriving application flows, business rules, and roles directly from LanceDB knowledge base context. |
| `RulesExtractor.py` | Specialized extractor isolating domain rules and constraints from documentation chunks. |
| `Roles_simplified.py` | Specialized extractor isolating user personas and permission matrices. |
| `StopwordRemover.py` | Stopword and noise filtering utility for semantic retrieval. |
| `streamlit_ui.py` | Dedicated web user interface for the chatbot and artifact generation subsystem. |

---

### 3.5 `engine/`: TypeScript Test Execution Framework

| File Path | Purpose & Function |
| :--- | :--- |
| `engine/config/cucumber.js` | Default Cucumber runner configuration declaring step definition paths, formatters, and TypeScript compiler options. |
| `engine/config/playwright.config.ts` | Default Playwright configuration declaring browsers, timeouts, headless modes, and trace/screenshot options. |
| `engine/core/BasePage.ts` | **Master POM Base Class**. Implements the multi-strategy locator retry loop, native action execution, and complex UI handlers (MUI Select, AG-Grid row triggers, tree icons). |
| `engine/core/Pages.ts` | Dynamic Page Object factory and registry mapping page names to instantiated page object classes. |
| `engine/core/generic.steps.ts` | **Universal Step Definitions**. Implements canonical Gherkin step bindings, routing actions through `Pages.ts` to `BasePage.performAction`. |
| `engine/core/hooks.ts` | Cucumber lifecycle hooks managing browser launch, context isolation, tracing, and video recording. |
| `engine/core/world.ts` | Cucumber custom World object holding active page references, execution metadata, and test data fixtures. |
| `engine/core/scenario_loader.ts` | Playwright runner helper executing workflow scenario steps. |
| `engine/core/testdata-loader.ts` | External JSON test data loader supporting key-based lookup. |
| `engine/core/testdata-loader-inline.ts` | Inline test data loader extracting actual values directly from Gherkin Examples tables. |
| `engine/core/extraction_engine.ts` | Runtime DOM evaluation helper for dynamic element inspection. |
| `engine/runner/cucumber_runner_from_plan.js` | Node.js execution engine that parses an execution plan, assembles composite features, and executes Cucumber-JS. |
| `engine/runner/playwright_runner_from_plan.ts` | TypeScript execution engine running multi-scenario workflows natively in Playwright. |

---

### 3.6 `playwright-mcp-server/`: Live DOM Inspection Server

- `server.js`: Minimal Express HTTP server running on port 8000. Implements `/mcp/inspect` and `/mcp/navigate` endpoints. Connects directly to Playwright browser instances to inspect live DOM elements, verify CSS/XPath selector uniqueness, and detect computed styles.
- `package.json` / `package-lock.json`: Node dependencies for Express and Playwright.

---

### 3.7 `prompts/` & `templates/`: AI Prompts & Jinja2 Generators

- **`prompts/`**:
  - `inspect/`: `scenario_doc.prompt`, `business_rules.prompt`, `roles.prompt`, `app_flow.prompt`.
  - `model/`: `app_flow_enriched.prompt`, `navigation_locator_enriched.prompt`.
  - Pipeline root: `ts_tc_initial_prompt.jinja`, `ts_tc_enriched_prompt.jinja`, `workflow_from_tstc_prompt.jinja`, `gherkin_from_tstc_prompt.jinja`, `steps_from_gherkin_prompt.jinja`, `pom_from_workflow_prompt.jinja`, `specs_from_pom_prompt.jinja`.
- **`templates/`**:
  - `pom.page.ts.jinja` & `pom.page.js.jinja`: Generates TypeScript/JavaScript Page Object classes.
  - `steps.cucumber.js.jinja`: Generates Cucumber step definition files.
  - `playwright.spec.ts.jinja`: Generates Playwright test specifications.
  - `ts_tc_initial.md.jinja` & `ts_tc_enriched.md.jinja`: Generates test case specifications.
  - `runtime/`: Templates for `generic.steps.ts`, `hooks.ts`, `world.ts`, and `cucumber.js`.

---

### 3.8 `config/`: Configuration & Settings

- `llm_config.json`: Master provider configuration. Declares default provider (`openrouter`, `azure`, `openai`), base URLs, model identifiers, API key environment variable mappings, and global retry policies.
- `runtime_config.json`: Centralized operational knobs for all modules (LLM temperatures, request timeouts, chunk sizes, matching heuristics, and token safety budgets).
- `embeddings_config.json`: Configuration for embedding models and vector database providers.

---

### 3.9 `ai/` & `docs/`: AI Memory, Architecture & Program Manuals

- **`ai/`**: Working memory and governance for AI agents:
  - `AI_LOG.md`: Change log with rationale.
  - `CURRENT_TASK.md`: Active task status and architecture notes.
  - `KNOWN_ISSUES.md`: Technical debt and bug tracker.
  - `REPO_MAP.md`: Concise repository module map.
- **`docs/`**: Comprehensive documentation suite:
  - Mode guides: `README_Learn.md` through `README_Evolve.md`.
  - Technical manuals: `e2e_architecture_final.md`, `ExecutionPlanDesign.md`, `NUITKA_EXE_PACKAGING.md`, `GuidelinesForMakingHITLChanges-v1.1.md`.
  - `docs/programs/`: 29 individual READMEs documenting inputs, processing logic, outputs, and sample invocations for every script.

---

### 3.10 Sample & Project Folders (`banking_app/`, `danphee/`, etc.)

- `banking_app/`: Complete reference implementation containing raw logs, functional requirements, navigation locators, Page Objects, Gherkin features, specs, and execution plans for a banking application.
- `danphee/`, `doctor/`, `gainwell/`, `demo/`, `demo2/`, `demo3/`, `test_app/`, `testing/`: Sample applications, test targets, and verification test suites.
- `API/`: OpenAPI specs and API test suites.

---

### 3.11 Build & Distribution Folders (`dist/`, `dist_obf/`, etc.)

- `dist/menu.dist/`: Output directory of the Nuitka standalone build containing `QEScriptsGenerator.exe`, bundled offline Firefox (`ms-playwright/`), templates, and runtime dependencies.
- `dist_obf/` & `dist_without_codegen/`: Packaged builds with Webpack code obfuscation for intellectual property protection.

---

## 4. Comprehensive Platform Glossary: Core Terms & Concepts Explained from First Principles

Understanding this platform requires clarity on its specialized terminology, architectural patterns, and file artifacts. Below, every core concept is defined from first principles, accompanied by concrete codebase examples.

---

### 4.1 Locators & Multi-Strategy Cascades

#### First Principles Definition
In web test automation, a **Locator** is an address or query used by a browser automation engine (like Playwright) to find a specific Document Object Model (DOM) node on a webpage so it can be clicked, typed into, or verified.

#### The Core Problem in Traditional Automation
Most automation frameworks bind each UI control to a single hardcoded string (e.g., `#btn-submit` or `//div[@class='actions']/button[1]`). When frontend engineers release an update that changes a class name, modifies the DOM hierarchy, or generates dynamic runtime IDs, tests instantly break ("flaky tests").

#### The Platform's Solution: The Multi-Strategy Cascade
In this platform, a locator is **never a single selector**. It is an ordered list of fallback locator strategies encapsulated inside a `FieldStrategy` object:

```typescript
// Concrete Page Object snippet from banking_app/pom/pages/HomePage.ts
this.fieldStrategies["Login"] = {
  component: "button",
  strategies: [
    { type: "role", value: "Login", role: "button" }, // 1. ARIA Role (most resilient)
    { type: "id", value: "btn-login" },                // 2. Exact ID fallback
    { type: "text", value: "Log In" },                 // 3. Visible text fallback
    { type: "css", value: "button[type='submit']" }    // 4. CSS query fallback
  ]
};
```

#### Strategy Priority Hierarchy:
1. `id`: HTML element ID (fastest and cleanest when static).
2. `data-testid` / `data-test-id`: Dedicated test automation attributes added by frontend developers.
3. `role`: Semantic ARIA role with an accessible name filter (`getByRole('button', { name: 'Log In' })`). Simulates how users and screen readers identify controls.
4. `label`: Form label associated via `<label for="...">`.
5. `placeholder`: Input field placeholder text (`getByPlaceholder('Enter Amount')`).
6. `text` / `exact-text`: Visual innerText rendered on screen.
7. `name`: HTML form `name` attribute.
8. `aria-label` / `title`: Accessibility label or tooltip.
9. `css`: Scoped CSS selector.
10. `xpath` / `xpath-absolute`: Structural XML path fallback.

#### Runtime Execution Loop:
When `BasePage.performAction('click', 'Login')` executes, it attempts Strategy 1. If Strategy 1 fails to find a visible element within a short timeout, it immediately falls through to Strategy 2, Strategy 3, etc. The test only fails if **all strategies in the cascade fail**.

---

### 4.2 Navigation Locator (`navigation_locator.json`) vs. Slim Locator (`slim_locator.json`)

```mermaid
flowchart TD
    Global[navigation_locator.json\nGlobal Application Catalog\n1,000+ elements across 50 pages\n~60,000 tokens] --> Filter[filter_context.py\nExtracts only controls referenced in scenario]
    Filter --> Slim[slim_locator_TransferFunds.json\nScenario-Specific Locator\n15 controls on 3 pages\n~2,000 tokens]
    Slim --> LLM[LLM Prompts & Code Generators\nFast, Accurate, No Hallucinations]
```

- **`navigation_locator.json` (Global Catalog)**:
  - *Location*: `<project>/global/navigation_locator.json`
  - *What it is*: The master encyclopedia of the entire application under test. It maps every discovered Screen (e.g., `HomePage`, `TransferPage`, `ClientManagementPage`) to all its discovered controls, their primary selectors, control types, and fallback strategies. It grows cumulatively across test scenarios.
- **`slim_locator_<suffix>.json` (Per-Scenario Context Filter)**:
  - *Location*: `<project>/locators/slim_locator_<suffix>.json`
  - *What it is*: A scenario-specific slice generated by `filter_context.py`. It inspects the specific scenario notes (`scenario_TransferFunds.txt`) and Mermaid flow, and slices out only the 10–20 controls relevant to this specific test journey.
- **Why It Matters (First Principles)**:
  An enterprise application might have 1,500 elements across 40 pages. Feeding the entire `navigation_locator.json` into an LLM during Assert or Generate mode would consume 60,000+ tokens per request. This causes context window overflow, slows down generation, multiplies API costs by 10x, and causes the LLM to hallucinate or confuse controls from different pages. The slim locator limits context to only the 10-25 controls actually needed.

---

### 4.3 Aliases & Control Taxonomy (`alias_mapping.json`)

#### What is an Alias?
An **Alias** is a stable, standardized, human-meaningful handle assigned to a UI control. It completely decouples test specifications from underlying HTML implementation details.

#### Standard Prefix Taxonomy:
The platform enforces a strict prefix taxonomy generated by `generate_alias_mapping.py`:

| Prefix | Control Type | Description | Example Alias | Raw Selector It Abstracts |
| :--- | :--- | :--- | :--- | :--- |
| `txt_` | Text Box / Input | Single-line or multi-line text input | `txt_Username` | `input[name='user_email']` |
| `btn_` | Button | Clickable button | `btn_Login` | `button.MuiButton-containedPrimary` |
| `lnk_` | Link / Anchor | Navigation hyperlink | `lnk_GoToTransfer` | `a[href='/transfers/new']` |
| `drp_` / `opt_` | Dropdown / Select | Dropdown selection list | `drp_AccountType` | `div.MuiSelect-select` |
| `chk_` | Checkbox | Binary toggle checkbox | `chk_AcceptTerms` | `input[type='checkbox']#agree` |
| `rdo_` | Radio Button | Mutually exclusive radio choice | `rdo_CheckingAcc` | `input[type='radio'][value='chk']` |
| `tbl_` / `grid_` | Table / Data Grid | Tabular data grid (e.g. AG-Grid) | `grid_Transactions` | `div.ag-root-wrapper` |
| `lbl_` / `msg_` | Label / Message | Text display, toast, error banner | `msg_SuccessBanner` | `div.alert-success` |
| `popup_` / `modal_` | Modal Dialog | Overlay popups and dialog windows | `modal_Confirm` | `div[role='dialog']` |
| `ctrl_` | Generic Control | Complex composite or uncategorized control | `ctrl_SignaturePad` | `div#signature-canvas` |

---

### 4.4 FieldKeys & Semantic Normalization

#### What is a `fieldKey`?
A **`fieldKey`** is the normalized, architecture-native key used in Page Object classes and Gherkin steps to refer to an element (e.g., `username`, `password`, `Login`, `receiver_id`).

#### How `resolveFieldKey` Normalizes Names Dynamically:
When a Gherkin step executes:
```gherkin
When I click "Login" on "HomePage"
```
The test runner calls `BasePage.resolveFieldKey("Login")`. Even if the developer named the control `btn_Login` or `HomePage_btn_Login`, the resolver normalizes and matches it through 4 sequential steps:
1. **Exact Match**: Checks `this.fieldStrategies["Login"]`.
2. **Case-Insensitive Alphanumeric Match**: Strips whitespace and compares lowercase strings (`login` == `Login`).
3. **Prefix Stripping**: Automatically strips page prefixes (`HomePage_btn_Login` &rarr; `btn_Login`) and control prefixes (`btn_Login` &rarr; `Login`).
4. **Strategy Value Match**: Checks if `"Login"` matches any `value` attribute inside the element's strategies array.

This eliminates 99% of naming mismatch errors between business analysts and automation engineers.

---

### 4.5 Screens & Screen Catalog (`screens.json`)

- **What is a "Screen"?**
  In modern Single Page Applications (SPAs), the browser does not perform full-page reloads when navigating between views. A "Screen" in this platform represents a distinct functional state or view (e.g. `LoginPage`, `DashboardPage`, `TransferPage`), identified by a combination of URL path, header text, and prominent visual containers.
- **Screen Catalog (`screens.json`)**:
  Aggregates metadata for each screen: URL paths, discovered form fields, mandatory vs optional flags, readonly/disabled attributes, user-marked verification candidates, and screenshot references.

---

### 4.6 Reusable Components & Component Registry (`reusable_components.json`)

#### What is a Reusable Component?
Complex enterprise UI controls (such as Material-UI Select dropdowns, AG-Grid tables, datepickers, modal popups) cannot be reliably interacted with using a simple `.click()` or `.fill()`. They require composite interaction sequences (e.g., click container, wait for overlay portal to attach to DOM, scroll list, click option, wait for portal to detach).

#### Component Registry (`reusable_components.json`):
Maintains definitions of these composite controls across the project.

#### Two Execution Modes:
- **Component Mode**: If `component: "select"` or `component: "button"` is set, `BasePage` invokes dedicated helper methods (`selectMuiOption`, `clickGridRowMenuTrigger`).
- **Native Mode**: Direct Playwright primitives.
- **Self-Healing Fallback**: If the component method encounters an error, `BasePage` seamlessly falls back to the native strategy cascade.

---

### 4.7 Test Scenarios & Test Cases (Initial vs. Enriched TS/TC)

- **Initial TS/TC (`tstc_initial_<suffix>.md`)**:
  The business-level test specification written in plain markdown. Outlines test scenario titles, objectives, prerequisites, step-by-step actions, and expected outcomes. Designed for human QA review and stakeholder sign-off.
- **Enriched TS/TC (`tstc_enriched_<suffix>.md`)**:
  The intermediate machine-readable specification produced by `generate_ts_tc_enriched.py`. Every natural language step is tagged with control brackets:
  `[Page | Action | Control | data: <key>]`
  Example: `[TransferPage | fill | txt_Amount | data: <amount>]`
  If a step references a control not found in the locator files, it is tagged with `<<UNRESOLVED: reason>>`.

---

### 4.8 Unresolved Steps, Annotations & Reports (`<<UNRESOLVED>>`)

#### The "Never Delete, Never Skip" First Principle:
Traditional AI test generators silently delete test steps they cannot map to selectors, resulting in incomplete tests that pass falsely. This platform **never deletes a step**.

#### The Unresolved Mechanism:
1. The step is tagged with `<<UNRESOLVED: Control 'btn_Confirm' not found in slim_locator>>`.
2. In `workflow.json`, the node is typed as `"type": "UNRESOLVED"`.
3. In generated Gherkin, the step is commented out: `# SKIPPED: click "btn_Confirm" on "TransferPage" - no canonical step`.
4. An unresolved report is generated: `reports/unresolved_report_<suffix>.json` specifying the step index, scenario, and surrounding context.

#### Resolution:
The tester either records the missing element in Learn mode or manually adds the selector to `slim_locator_<suffix>.json`, then re-runs Generate.

---

### 4.9 Workflow AST Model (`workflow.json`)

#### What is the Workflow Model?
An Abstract Syntax Tree (AST) stored as JSON that represents the pure, unambiguous business logic of a test scenario.

#### Why It Exists:
Directly generating code from Markdown or Gherkin leads to syntax errors, mismatched quotes, and fragile imports. `workflow.json` acts as the canonical data model. It defines scenarios, steps, pages, action verbs (`fill`, `click`, `selectMuiOption`), field keys, semantic kinds (`action`, `verification`), and parameter bindings.
All downstream outputs (POM classes, Gherkin files, specs, test data JSONs) are compiled deterministically from this single source of truth.

---

### 4.10 Page Object Models (POMs) & Workflow Page Objects

- **Page Object (`pom/pages/<Page>.ts`)**:
  Encapsulates the UI controls and low-level actions for a single screen. Inherits from `BasePage.ts` and defines `fieldStrategies`.
- **Workflow Page Object (`pom/workflows/<Workflow>.ts`)**:
  A higher-level composite class that chains multiple page objects together into a complete business transaction (e.g. `TransferFundsWorkflow` instantiates `LoginPage`, `DashboardPage`, and `TransferPage`).
- **`Pages.ts`**:
  A dynamic registry mapping string page names to instantiated page objects.

---

### 4.11 Universal / Generic Step Definitions (`generic.steps.ts`)

#### The Anti-Pattern in Traditional Cucumber:
Writing custom regex step definition code for every single sentence (e.g. `When(/^I enter username into the username field$/)`), leading to thousands of lines of maintenance debt.

#### The Generic Step Solution:
`engine/core/generic.steps.ts` provides a universal parameter-driven step vocabulary:
- `When I click {string} on {string}`
- `When I fill {string} into {string} on {string}`
- `When I select {string} in {string} on {string}`
- `Then I verify text {string} on {string}`

Every step receives the control name and page name, automatically resolving them through `Pages.ts` and `BasePage.performAction`.

---

### 4.12 Test Data Fixtures, Placeholders & Distribution Strategies

- **Placeholders**: Text placeholders inside scenarios like `<username>`, `<receiver_id>`, `<amount>`.
- **Test Data Binder (`testdata_binder.py`)**: Extracts placeholders into standalone JSON fixtures (`testdata/<suffix>_ScenarioN.json`).
- **Feature Examples Backfill (`feature_examples_backfill.py`)**: Automatically populates Gherkin `Examples:` tables with recorded or configured values.
- **Data Strategies**:
  - `driver_round_robin`: The driver scenario determines total iterations; data rows are cycled across scenarios.
  - `per_scenario`: Each scenario has its own independent dataset.
  - `global_dataset`: A single shared dataset.
- **Inline Mode vs. Split-Testdata Mode**:
  - *Inline Mode*: Actual values are hardcoded in the Gherkin `Examples:` table (easy to read, zero external dependencies).
  - *Split-Testdata Mode*: The `Examples:` table contains variable keys; the runner dynamically resolves values from external JSON files (ideal for multi-environment or secure credential runs).

---

### 4.13 Execution Plans, Scenario Chaining & Composite Features

- **Execution Plan (`execution_plan_<name>.json`)**:
  A declarative JSON specification chaining multiple scenarios in a defined order with specified browsers, base URLs, and data iteration strategies.
- **Scenario Chaining**:
  Executing `Login` &rarr; `Navigate` &rarr; `Transfer` &rarr; `Logout` in sequence.
- **`newBrowser` Flag**:
  - `true`: Closes previous browser and opens a fresh context (used for the initial login).
  - `false`: Reuses the existing browser page, session cookies, and local storage (allowing subsequent scenarios to continue without re-authenticating).
- **Composite Feature**:
  A dynamically stitched Gherkin file created by `gherkin_chain_builder.py` that merges individual scenario feature blocks into a unified test feature for Cucumber-JS.

---

### 4.14 Human-in-the-Loop (HITL) & Business Outcome Assertions

- **What is HITL?**
  Deliberate human verification checkpoints where QA engineers validate semantic intent that cannot be fully automated by AI.
- **The Non-Negotiable Assertion Rule**:
  > *"UI layout is volatile. Messages and business outcomes are stable."*
- **Application**:
  Assertions must validate backend outcomes: success toasts, confirmation messages, error alerts, or URL changes (e.g. `Then I verify message "Transfer Successful" on "TransferPage"`).
  Assertions must **never** validate visual UI layout, CSS colors, or DOM presence of intermediate layout containers (`<div>`).

---

### 4.15 Model Context Protocol (MCP) Live DOM Validation

- **What is MCP?**
  An open standard enabling AI models to interact with local development tools and runtimes.
- **In this Platform**:
  `playwright-mcp-server/server.js` exposes `/mcp/inspect`. During Assert mode, the AI can query the live DOM of the running application to verify whether a proposed selector is unique, attached, and visible, eliminating locator guesswork before code generation.

---

### 4.16 Retrieval-Augmented Generation (RAG) & Vector Embeddings

- **What is RAG?**
  Technique that retrieves factual reference documents from an external database to ground an LLM's responses, eliminating hallucination.
- **In this Platform**:
  Functional specifications and business requirements are chunked and embedded via Azure OpenAI (`text-embedding-3-small`) into **LanceDB** vector tables. When Inspect mode analyzes a scenario, LanceDB performs cosine similarity search to retrieve the exact domain rules governing that feature.

---

### 4.17 LLM Telemetry, Token Budgets & Prompt Chunking

- **Telemetry (`prompt_logs/`)**:
  Every single prompt, response, model name, token count, and latency is recorded in JSON files (`individual_prompts/`, `runs/`, `token_usage/`) for auditing, debugging, and cost management.
- **Token Budgets & Chunking (`runtime_config.json`)**:
  Enforces maximum chunk sizes (e.g., 12,000 characters) and JSON safe budgets to prevent context window truncation and model rate limits (HTTP 429).

---

### 4.18 Direct Module Dispatch Pattern (Nuitka C Binary Execution)

- **The Technical Problem**:
  Nuitka compiles Python into a C binary (`QEScriptsGenerator.exe`). When the orchestrator executes `subprocess.run([sys.executable, "-m", "src.module", ...])`, it fails because `sys.executable` points to the compiled binary, not a general-purpose Python interpreter.
- **The Platform Solution**:
  `menu.py` intercepts `exe -m src.module`, rewrites `sys.argv`, and dynamically imports the module via `importlib.import_module()` to call `mod.main()` directly in-process. This enables multi-process orchestration to execute smoothly inside a standalone executable with zero external Python dependencies.

---

## 5. The Six-Mode Pipeline: Deep Dive

```mermaid
flowchart LR
    L[Mode 1: Learn] --> I[Mode 2: Inspect]
    I --> M[Mode 3: Model]
    M --> A[Mode 4: Assert]
    A --> G[Mode 5: Generate]
    G --> E[Mode 6: Evolve]
```

### 5.1 Mode 1: Learn (Interaction & Metadata Capture)
- **Objective**: Capture real user journeys through a web application with rich DOM metadata, visual evidence, and semantic intent.
- **Inputs**: Target URL (e.g., `http://localhost:3000`).
- **Processing**:
  - `codegen_with_screenshots.js` launches a Playwright browser.
  - Intercepts clicks, text entries, and navigation.
  - Records DOM metadata: element tags, attributes (`id`, `name`, `data-testid`, `aria-label`), visible text, bounding boxes, readonly/disabled flags, and parent forms.
  - Captures full-page screenshots synchronized to every event.
  - Supports hotkey intent marking (Shift+Click to flag verification targets or modal popups).
  - Optionally executes Tesseract OCR (`generate_screens_ocr.py`) on screenshots.
- **Outputs**:
  - `<project>/raw_logs/app_json_<suffix>.json`
  - `<project>/raw_logs/app_json_<suffix>_screens/step_XXX_*.png`
  - `<project>/raw_logs/screens_ocr_<suffix>.json`

---

### 5.2 Mode 2: Inspect (Functional Knowledge Synthesis)
- **Objective**: Transform plain-language scenario notes into structured functional requirements and visual workflow models.
- **Inputs**: `<project>/functional/scenarios/scenario_<suffix>.txt` + LanceDB RAG embeddings.
- **Processing**:
  - Queries LanceDB using semantic vector search (`retrieval.py` + `embedding_client.py`) to retrieve relevant functional specifications.
  - Dispatches targeted prompts to the LLM via four modules:
    1. `generate_scenario_doc.py` &rarr; Normalized scenario description, preconditions, and postconditions.
    2. `generate_business_rules.py` &rarr; Validation rules, field constraints, and error conditions.
    3. `generate_roles.py` &rarr; Access permissions, personas, and security boundaries.
    4. `generate_app_flow.py` &rarr; Mermaid state diagram mapping user transitions across screens.
- **Outputs**:
  - `<project>/functional/scenarios/scenario_doc_<suffix>.md`
  - `<project>/functional/business_rules/business_rules_<suffix>.md`
  - `<project>/functional/roles/roles_<suffix>.md`
  - `<project>/functional/app_flows/app_flow_<suffix>.md`

---

### 5.3 Mode 3: Model (Navigation & UI Structural Modeling)
- **Objective**: Synthesize a formal UI model from raw interaction logs, establishing stable control aliases, component definitions, and scenario-scoped locator slices.
- **Inputs**: Raw logs + App flow.
- **Processing**:
  - `generate_alias_mapping.py` creates standardized control aliases (`txt_Username`, `btn_Login`).
  - `codegen_to_json.py` converts raw events into `navigation_locator.json`.
  - `enrich_app_flow.py` maps the Mermaid flow to concrete control aliases.
  - `generate_component_registry.py` catalogs reusable UI components into `reusable_components.json`.
  - `filter_context.py` slices global locators down to `slim_locator_<suffix>.json` (reducing prompt tokens by 80%).
- **Outputs**:
  - `<project>/config/alias_mapping.json`
  - `<project>/global/navigation_locator.json`
  - `<project>/global/reusable_components.json`
  - `<project>/locators/slim_locator_<suffix>.json`
  - `<project>/functional/app_flows/app_flow_enriched_<suffix>.md`

---

### 5.4 Mode 4: Assert (Test Scenario & Case Formulation)
- **Objective**: Formulate client-reviewable Test Scenarios and Test Cases (TS/TC) with explicit positive, negative, and boundary assertions.
- **Human-in-the-Loop (HITL) Assertion Rules**:
  - Assertions are allowed **only** for business-level outcomes: success/failure messages, state changes, or redirected URLs.
  - Assertions are **strictly forbidden** on volatile UI layout elements (e.g., checking if a dropdown container `<div>` is visible).
- **Processing**:
  - `generate_ts_tc_initial.py` combines functional docs, business rules, actor roles, and the slim locator to draft initial test cases in structured Markdown.
  - Optional MCP Probing (`mcp_to_json.py`): Connects to `playwright-mcp-server` to validate selector uniqueness against the live DOM.
- **Outputs**:
  - `<project>/tstc/tstc_initial_<suffix>.md`

---

### 5.5 Mode 5: Generate (Code & Test Asset Compilation)
- **Objective**: Transform reviewed test cases into production-grade TypeScript POMs, canonical Gherkin features, Playwright specs, and test data fixtures.
- **Processing**:
  1. `generate_ts_tc_enriched.py`: Tags actions with explicit control syntax `[Page | Action | Control | data: <key>]`. Unmatched elements receive `<<UNRESOLVED: reason>>` tags without deleting steps.
  2. `workflow_from_tstc.py`: Compiles enriched markdown into `workflow.json` (canonical AST).
  3. `_generate_unresolved_report`: Generates `reports/unresolved_report_<suffix>.json` detailing missing controls.
  4. `pom_from_workflow.py`: Generates TypeScript POM classes (`pom/pages/*.ts`) inheriting `BasePage.ts`.
  5. `specs_from_pom.py`: Generates Playwright test specifications (`.spec.ts`).
  6. `gherkin_from_workflow.py`: Generates canonical Gherkin feature files (`.feature`).
  7. `testdata_binder.py`: Extracts parameter keys into external test data JSON fixtures.
  8. `feature_examples_backfill.py`: Populates Gherkin `Examples:` tables with actual test data.
  9. `reuse_index.py`: Indexes new page classes and methods into the project-wide registry.
- **Outputs**:
  - `<project>/tstc/tstc_enriched_<suffix>.md`
  - `<project>/workflows/<suffix>.workflow.json`
  - `<project>/pom/pages/<Page>.ts` & `<project>/pom/workflows/<Workflow>.ts`
  - `<project>/features/tstc_enriched_<suffix>.feature`
  - `<project>/specs/<suffix>.spec.ts`
  - `<project>/testdata/<suffix>_ScenarioN.json`
  - `<project>/reports/unresolved_report_<suffix>.json`

---

### 5.6 Mode 6: Evolve (Global Knowledge Consolidation)
- **Objective**: Consolidate scenario-specific discoveries into global project knowledge bases, ensuring the platform grows smarter with every recorded scenario.
- **Processing**:
  - `merge_locators.py` merges scenario locators into `global/navigation_locator.json`.
  - `merge_roles.py` & `merge_business_rules.py` append new roles and rules into centralized markdown files.
  - `generate_screens_json.py` merges screenshot metadata and OCR labels into `global/screens.json`.
- **Outputs**:
  - Updated `<project>/global/navigation_locator.json`
  - Updated `<project>/global/screens.json`
  - Updated `<project>/global/roles_Global.md`
  - Updated `<project>/global/business_rules_Global.md`

---

## 6. End-to-End Execution Sequence, Mid-Steps & Command Reference

### 6.1 Chronological Execution Flowchart

```mermaid
flowchart TD
    Step0["STEP 0: Prerequisites & Environment Setup\n(Node.js, Python, .env, Playwright Browser)"] --> Step1
    Step1["STEP 1: Bootstrap Project Directory Layout\n(src.platform_setup --project <name>)"] --> Step2
    Step2["STEP 2: Define Scenario Notes\n(create_scenario_notes.py -> scenario_<suffix>.txt)"] --> Step3
    Step3["STEP 3: Record User Journey (Learn Mode)\n(src.e2e_orchestrator --mode Learn)"] --> Mid3A
    
    subgraph MidStepsLearn["Mid-Steps: Learn Post-Processing"]
        Mid3A["Mid-Step 3A: Optional OCR Extraction\n(src.generate_screens_ocr)"]
        Mid3B["Mid-Step 3B: Optional Safe Log Cleanup\n(pipeline_safe_cleanup.py)"]
        Mid3A --> Mid3B
    end
    
    Mid3B --> Step4["STEP 4: Generate Functional Documentation (Inspect Mode)\n(src.e2e_orchestrator --mode Inspect)"]
    Step4 --> Mid4["Mid-Step 4A: QA Review of Functional Docs\n(scenario_doc.md, business_rules.md, roles.md)"]
    Mid4 --> Step5["STEP 5: Build Navigation & Component Model (Model Mode)\n(src.e2e_orchestrator --mode Model)"]
    Step5 --> Mid5["Mid-Step 5A: Review Navigation Locators & Aliases\n(alias_mapping.json, slim_locator.json)"]
    Mid5 --> Step6["STEP 6: Formulate Test Cases & Scenarios (Assert Mode)\n(src.e2e_orchestrator --mode Assert)"]
    
    subgraph MidStepsAssert["Mid-Steps: Assert Review & MCP"]
        Mid6A["Mid-Step 6A: Optional Live DOM Validation via MCP\n(playwright-mcp-server + --mcp-url)"]
        Mid6B["Mid-Step 6B: HITL Review of Test Assertions\n(Confirm assertions target business outcomes)"]
        Mid6A --> Mid6B
    end
    
    Step6 --> Mid6A
    Mid6B --> Step7["STEP 7: Generate Automation Assets (Generate Mode)\n(src.e2e_workflow_orchestrator)"]
    
    subgraph MidStepsGenerate["Mid-Steps: Generation Quality Gates"]
        Mid7A{"Mid-Step 7A: Check Unresolved Report\n(reports/unresolved_report.json)"}
        FixUI["Fix Missing Locators in slim_locator.json\nor Re-run Learn Mode"]
        Mid7B["Mid-Step 7B: Sync Generated Files to src/\n(move_to_src.py)"]
        Mid7A -- ">0 Unresolved Steps" --> FixUI --> Step7
        Mid7A -- "0 Unresolved Steps" --> Mid7B
    end
    
    Step7 --> Mid7A
    Mid7B --> Step8["STEP 8: Consolidate Knowledge Base (Evolve Mode)\n(src.e2e_orchestrator --mode Evolve)"]
    Step8 --> Step9["STEP 9: Configure & Build Execution Plan\n(create_execution_plan_config.py + execution_plan_generator)"]
    Step9 --> Step10["STEP 10: Run Automated Test Suites\n(Cucumber-JS / Playwright Runner)"]
```

---

### 6.2 Complete Step-by-Step Execution Sequence (Start to End)

#### STEP 0: Prerequisites & Environment Setup
Before executing any generation step, verify environment dependencies:
1. **Node.js (LTS v18+)** installed and in `PATH`.
2. **Python (3.8+)** installed and virtual environment activated.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   npm install
   npx playwright install firefox
   ```
4. Verify `.env` contains valid API keys for the chosen LLM provider (e.g., `OPENROUTER_API_KEY`).
5. Validate configuration:
   ```bash
   python llm_config_validate.py
   ```

#### STEP 1: Bootstrap Project Directory Layout
Creates the canonical directory tree for the application under test:
```bash
python -m src.platform_setup --project banking_app
```

#### STEP 2: Define Scenario Notes
Describe what the user does in the scenario in plain English. This provides essential context for the LLM during Inspect mode:
```bash
python create_scenario_notes.py --project banking_app --scenario-suffix TransferFunds --notes "User logs in with valid credentials, navigates to transfer funds screen, transfers $100 to receiver account '3', verifies success message, and logs out."
```

#### STEP 3: Record User Journey (Learn Mode)
Opens a browser window to capture user clicks, typing, navigation, screenshots, and DOM metadata:
```bash
python -m src.e2e_orchestrator --mode Learn --project banking_app --scenario-suffix TransferFunds --url http://localhost:3000 --run-ocr
```
*Interaction*: Manually perform the test journey in the launched browser. Close the browser window when complete.

#### STEP 4: Generate Functional Documentation (Inspect Mode)
Synthesizes functional scenario docs, business rules, actor roles, and Mermaid flowcharts using LanceDB RAG and LLM reasoning:
```bash
python -m src.e2e_orchestrator --mode Inspect --project banking_app --scenario-suffix TransferFunds --llm openrouter
```

#### STEP 5: Build Navigation & Component Model (Model Mode)
Generates stable control aliases, compiles raw events into `navigation_locator.json`, registers reusable components, and filters a token-optimized `slim_locator_TransferFunds.json`:
```bash
python -m src.e2e_orchestrator --mode Model --project banking_app --scenario-suffix TransferFunds --llm openrouter
```

#### STEP 6: Formulate Test Cases & Scenarios (Assert Mode)
Produces human-reviewable Test Scenarios and Test Cases (`tstc_initial_TransferFunds.md`) with explicit business outcome verifications:
```bash
python -m src.e2e_orchestrator --mode Assert --project banking_app --scenario-suffix TransferFunds --llm openrouter
```
*(Optional with MCP live DOM validation)*:
```bash
python -m src.e2e_orchestrator --mode Assert --project banking_app --scenario-suffix TransferFunds --llm openrouter --mcp-url http://localhost:8000
```

#### STEP 7: Generate Automation Assets (Generate Mode)
Runs the upgraded workflow orchestrator to compile Page Objects (`pom/pages/*.ts`), workflow classes, Gherkin features (`features/*.feature`), Playwright specs (`specs/*.spec.ts`), and test data fixtures (`testdata/*.json`):
```bash
python -m src.e2e_workflow_orchestrator --project banking_app --scenario-suffix TransferFunds --llm openrouter --ts
```

#### STEP 8: Consolidate Knowledge Base (Evolve Mode)
Merges scenario locators, screens, roles, and business rules back into project-wide global repositories:
```bash
python -m src.e2e_orchestrator --mode Evolve --project banking_app --scenario-suffix TransferFunds
```

#### STEP 9: Configure & Build Execution Plan
Chains atomic scenarios into a runnable end-to-end execution flow:
```bash
# 9a. Create execution plan configuration
python create_execution_plan_config.py --project banking_app --config transfer_flow --scenario TransferFunds_Scenario1 --driver-scenario TransferFunds_Scenario1 --base-url http://localhost:3000 --browser chromium

# 9b. Compile execution plan JSON
python -m src.execution_plan_generator --project banking_app --config config_transfer_flow.json
```

#### STEP 10: Run Automated Test Suites
Execute the generated tests using Cucumber-JS or native Playwright:
```bash
# Option A: Run via Cucumber-JS
node engine/runner/cucumber_runner_from_plan.js banking_app/execution_plans/execution_plan_transfer_flow.json

# Option B: Run via Native Playwright
npx ts-node engine/runner/playwright_runner_from_plan.ts banking_app/execution_plans/execution_plan_transfer_flow.json
```

---

### 6.3 Mid-Steps, Quality Gates & Decision Protocols

Between the major modes, specific mid-steps ensure quality and resilience:

#### Mid-Step 3A: Optical Character Recognition (OCR)
If the application uses graphical buttons, canvas, or complex SVG icons, run OCR extraction to enrich element labeling:
```bash
python -m src.generate_screens_ocr --project banking_app --scenario-suffix TransferFunds
```

#### Mid-Step 3B: Pipeline-Safe Log Cleanup
If recording large enterprise workflows produces raw JSON logs >10 MB, deduplicate events while preserving all DOM attributes:
```bash
python pipeline_safe_cleanup.py banking_app/raw_logs/app_json_TransferFunds.json
```

#### Mid-Step 4A: Functional Documentation Quality Gate
Inspect the generated files under `<project>/functional/`:
- `scenario_doc_<suffix>.md`: Verify preconditions and business happy paths.
- `business_rules_<suffix>.md`: Verify validation constraints.
- `app_flow_<suffix>.md`: Preview the Mermaid flowchart to confirm state transitions match reality.

#### Mid-Step 6A: MCP Live DOM Inspection
If testing complex single-page apps with dynamic IDs, launch the MCP server in a separate terminal:
```bash
cd playwright-mcp-server
node server.js
```
Then pass `--mcp-url http://localhost:8000` to Assert mode.

#### Mid-Step 6B: Human-in-the-Loop (HITL) Assertion Audit
Open `<project>/tstc/tstc_initial_<suffix>.md`. Verify that assertions adhere to HITL rules:
- **Allowed**: `Then I verify message "Transfer Successful" on "TransferPage"`.
- **Forbidden**: `Then I verify dropdown container is visible`.

#### Mid-Step 7A: Unresolved Steps Quality Gate
Open `<project>/reports/unresolved_report_<suffix>.json`.
- If `unresolved_count: 0`: Proceed directly to Step 8.
- If `unresolved_count > 0`: Examine the report to see which controls could not be mapped.
  - **Quick Fix**: Add the missing selector directly to `<project>/locators/slim_locator_<suffix>.json`:
    ```json
    "btn_Confirm": {
      "type": "Button",
      "locator": "button#confirm-btn"
    }
    ```
  - Re-run Generate Mode.

#### Mid-Step 7B: Sync Generated Files to Runner Tree
Copy newly generated POMs, workflows, and test data into the project's runner directories:
```bash
python move_to_src.py --scenario TransferFunds --project banking_app
```

---

### 6.4 Master Command Cheat Sheet (CLI vs TUI Interactive Menu)

| Workflow Stage | Headless CLI Command | Interactive TUI Menu Path (`menu.py`) |
| :--- | :--- | :--- |
| **Setup Project** | `python -m src.platform_setup --project <proj>` | Option `1  New Project Setup` |
| **Write Notes** | `python create_scenario_notes.py --project <proj> --scenario-suffix <suf> --notes "..."` | Option `2  Create Scenario Notes` |
| **Learn (Record)** | `python -m src.e2e_orchestrator --mode Learn --project <proj> --scenario-suffix <suf> --url <url> --run-ocr` | Option `3  Learn Mode (Record user interactions)` |
| **Inspect** | `python -m src.e2e_orchestrator --mode Inspect --project <proj> --scenario-suffix <suf> --llm openrouter` | Option `5  Run Individual Mode` &rarr; `Inspect` |
| **Model** | `python -m src.e2e_orchestrator --mode Model --project <proj> --scenario-suffix <suf> --llm openrouter` | Option `5  Run Individual Mode` &rarr; `Model` |
| **Assert** | `python -m src.e2e_orchestrator --mode Assert --project <proj> --scenario-suffix <suf> --llm openrouter` | Option `5  Run Individual Mode` &rarr; `Assert` |
| **Generate** | `python -m src.e2e_workflow_orchestrator --project <proj> --scenario-suffix <suf> --llm openrouter --ts` | Option `5  Run Individual Mode` &rarr; `Generate` |
| **Full Pipeline** | `python run_pipeline.py --project <proj> --scenario <suf> --llm openrouter --start 1 --end 4 --ts` | Option `4  Run Full Pipeline (Inspect → Generate)` |
| **Evolve** | `python -m src.e2e_orchestrator --mode Evolve --project <proj> --scenario-suffix <suf>` | Option `5  Run Individual Mode` &rarr; `Evolve` |
| **Create Plan Config** | `python create_execution_plan_config.py --project <proj> --config <name> ...` | Option `6  Generate Execution Plans` &rarr; `Create Config File` |
| **Build Plan** | `python -m src.execution_plan_generator --project <proj> --config config_<name>.json` | Option `6  Generate Execution Plans` &rarr; `Generate Execution Plan` |
| **Run Cucumber** | `node engine/runner/cucumber_runner_from_plan.js <plan_path>` | Option `8  Run Tests` &rarr; `Cucumber-JS` |
| **Run Playwright** | `npx ts-node engine/runner/playwright_runner_from_plan.ts <plan_path>` | Option `8  Run Tests` &rarr; `Playwright` |
| **Clean Logs** | `python pipeline_safe_cleanup.py <raw_log_path>` | Option `7  Utilities` &rarr; `Pipeline Safe Clean` |
| **Move to Src** | `python move_to_src.py --scenario <suf> --project <proj>` | Option `7  Utilities` &rarr; `Move to Src` |
| **Validate Config** | `python llm_config_validate.py` | Option `10 Configuration & Validation` &rarr; `Validate LLM Config` |

---

## 7. Master Artifact Lifecycle: Complete Directory of Inputs, Outputs & Intermediate Files

To understand how data flows through the MSS QE Scripts Generator from first principles, it is essential to map every input, intermediate file, generated asset, and diagnostic report.

The platform does not operate as an opaque black box; every stage materializes its knowledge into inspectable, version-controlled markdown, JSON, TypeScript, or Gherkin files. If any downstream stage fails or produces an unexpected result, engineers can inspect the corresponding intermediate file to determine exactly what the platform deduced and where remediation is needed.

---

### 7.1 Visual Artifact Lineage Flowchart

The following flowchart maps the exact lineage of all inputs, intermediate artifacts, and final outputs across the lifecycle:

```mermaid
flowchart TD
    classDef inputStyle fill:#e1f5fe,stroke:#0288d1,stroke-width:2px,color:#01579b;
    classDef interStyle fill:#fff3e0,stroke:#f57c00,stroke-width:2px,color:#e65100;
    classDef finalStyle fill:#e8f5e9,stroke:#388e3c,stroke-width:2px,color:#1b5e20;
    classDef globalStyle fill:#ede7f6,stroke:#512da8,stroke-width:2px,color:#311b92;
    classDef diagStyle fill:#fbe9e7,stroke:#d84315,stroke-width:2px,color:#bf360c;

    subgraph Inputs["1. Human & Environment Inputs"]
        IN_NOTES["scenario_<suffix>.txt\n(Human Scenario Intent)"]:::inputStyle
        IN_APP["Live Web Application\n(Target System)"]:::inputStyle
        IN_LLMCFG["config/llm_config.json\n(Provider & Key Config)"]:::inputStyle
        IN_RUNCFG["config/runtime_config.json\n(Timeouts & Paths)"]:::inputStyle
    end

    subgraph LearnOutputs["2. Learn Mode Intermediates"]
        INT_RAWJS["raw_logs/app_json_<suffix>.js\n(Playwright Action Stream)"]:::interStyle
        INT_SHOTS["raw_logs/screenshots/*.png\n(Sequential Screen Captures)"]:::interStyle
        INT_OCR["raw_logs/ocr_<suffix>.json\n(Visual Text Extraction)"]:::interStyle
    end

    subgraph InspectOutputs["3. Inspect Mode Intermediates"]
        INT_DOC["functional/scenarios/scenario_doc_<suffix>.md\n(Formal Scenario Spec)"]:::interStyle
        INT_RULES["functional/business_rules/business_rules_<suffix>.md\n(Domain Validations)"]:::interStyle
        INT_ROLES["functional/roles/roles_<suffix>.md\n(User Personas & Access)"]:::interStyle
        INT_FLOW["functional/app_flows/app_flow_<suffix>.md\n(Mermaid Navigation Diagram)"]:::interStyle
    end

    subgraph ModelOutputs["4. Model Mode Intermediates"]
        INT_EXTR["screens_extracted.json\n(Raw DOM Elements)"]:::interStyle
        INT_SCREENS["screens.json\n(Filtered Screen Catalog)"]:::interStyle
        INT_NAVLOC["locators/navigation_locator_<suffix>.json\n(Multi-Strategy Cascades)"]:::interStyle
        INT_SLIM["locators/slim_locator_<suffix>.json\n(Scenario-Scoped Locators)"]:::interStyle
        INT_REUSE["global/reusable_components.json\n(Shared Navigation & Modals)"]:::globalStyle
        INT_ALIAS["config/alias_mapping.json\n(Semantic Field Aliases)"]:::interStyle
        INT_DATAEXT["locators/test_data_extracted_<suffix>.json\n(Recorded Form Seed Values)"]:::interStyle
    end

    subgraph AssertOutputs["5. Assert Mode Intermediates (HITL Quality Gate)"]
        INT_TSINIT["tstc/tstc_initial_<suffix>.md\n(Draft Scenarios & Cases)"]:::interStyle
        INT_TSENR["tstc/tstc_enriched_<suffix>.md\n(Enriched Given/When/Then Steps)"]:::interStyle
        INT_UNRES["reports/unresolved_steps_<suffix>.json\n([UNRESOLVED] Blockers)"]:::diagStyle
        INT_MCPVAL["mcp_inspect/<suffix>/validation_report.json\n(Live DOM Verification)"]:::interStyle
    end

    subgraph GenerateOutputs["6. Generate Mode Artifacts (Code Compilation)"]
        INT_AST["workflows/<suffix>.workflow.json\n(Workflow Abstract Syntax Tree)"]:::interStyle
        OUT_POM["pom/pages/<Page>Page.ts\n(Resilient TypeScript POMs)"]:::finalStyle
        OUT_COMP["pom/components/<Component>.ts\n(Reusable Component Classes)"]:::finalStyle
        OUT_FEAT["features/tstc_enriched_<suffix>.feature\n(Canonical Gherkin BDD Feature)"]:::finalStyle
        OUT_SPEC["tests/<suffix>.spec.ts\n(Playwright Native Spec)"]:::finalStyle
        OUT_DATA["data/test_data_<suffix>.json\n(Parameterized Test Fixtures)"]:::finalStyle
    end

    subgraph EvolveOutputs["7. Evolve Mode Master Assets"]
        GLOB_ROLES["global/roles_Global.md\n(Master Union of Roles)"]:::globalStyle
        GLOB_RULES["global/business_rules_Global.md\n(Master Business Rules)"]:::globalStyle
        GLOB_NAVLOC["global/navigation_locator.json\n(Master Reconciled Locators)"]:::globalStyle
        GLOB_SUMM["global/merge_summary_<suffix>.md\n(Scenario Conflict Audit Log)"]:::globalStyle
    end

    subgraph ExecuteOutputs["8. Execution & Reporting Deliverables"]
        PLAN_CFG["execution_plans/config/config_<plan>.json\n(Chaining Configuration)"]:::interStyle
        PLAN_JSON["execution_plans/execution_plan_<plan>.json\n(Executable Plan AST)"]:::interStyle
        COMP_FEAT["features/composite_<plan>.feature\n(Chained Multi-Scenario BDD)"]:::finalStyle
        OUT_REP["playwright-report/ & test-results/\n(HTML Reports, Videos, Traces)"]:::finalStyle
        OUT_CUKEREP["cucumber-report.html / .json\n(Step Pass/Fail BDD Metrics)"]:::finalStyle
        LOG_ERR["logs/prompt_logs/ & qe_error.log\n(LLM Telemetry & Runtime Errors)"]:::diagStyle
    end

    %% Flow relationships
    IN_APP --> INT_RAWJS
    IN_APP --> INT_SHOTS
    INT_SHOTS --> INT_OCR
    IN_NOTES --> INT_DOC
    INT_RAWJS --> INT_DOC
    INT_RAWJS --> INT_EXTR
    INT_DOC --> INT_RULES
    INT_DOC --> INT_ROLES
    INT_DOC --> INT_FLOW
    INT_EXTR --> INT_SCREENS
    INT_SCREENS --> INT_NAVLOC
    INT_NAVLOC --> INT_SLIM
    INT_NAVLOC --> INT_REUSE
    INT_NAVLOC --> INT_ALIAS
    INT_RAWJS --> INT_DATAEXT
    INT_DOC --> INT_TSINIT
    INT_SLIM --> INT_TSENR
    INT_TSINIT --> INT_TSENR
    INT_TSENR -.-> INT_UNRES
    INT_TSENR --> INT_MCPVAL
    INT_TSENR --> INT_AST
    INT_SLIM --> INT_AST
    INT_AST --> OUT_POM
    INT_AST --> OUT_COMP
    INT_AST --> OUT_FEAT
    INT_AST --> OUT_SPEC
    INT_AST --> OUT_DATA
    INT_ROLES --> GLOB_ROLES
    INT_RULES --> GLOB_RULES
    INT_NAVLOC --> GLOB_NAVLOC
    GLOB_NAVLOC --> GLOB_SUMM
    PLAN_CFG --> PLAN_JSON
    PLAN_JSON --> COMP_FEAT
    COMP_FEAT --> OUT_REP
    COMP_FEAT --> OUT_CUKEREP
    OUT_SPEC --> OUT_REP
    INT_AST -.-> LOG_ERR
```

---

### 7.2 Prerequisite & Human Inputs

These are the primary starting points supplied by the test engineer, business analyst, or project configuration:

1. **`<project>/functional/scenarios/scenario_<suffix>.txt`**:
   - **Type**: Plain Text.
   - **Origin**: Written by QA Engineers, Product Owners, or Manual Testers.
   - **Purpose**: Defines the high-level human testing intent in plain English (e.g. *"User logs into application with username 'john', navigates to transfer funds, transfers $500, verifies success message, logs out"*).
   - **Role in Pipeline**: Feeds directly into Mode 2 (Inspect) and Mode 4 (Assert) to anchor LLM synthesis to business objectives.

2. **Live Target Web Application**:
   - **Type**: Running Web Application (local dev server, staging environment, or production URL).
   - **Purpose**: Provides the real, living Document Object Model (DOM), CSS styles, network traffic, and visual render tree.
   - **Role in Pipeline**: Driven during Mode 1 (Learn) and Mode 2 (Inspect) via Playwright to extract real element locators.

3. **`config/llm_config.json`**:
   - **Type**: JSON Configuration.
   - **Purpose**: Specifies available AI model providers (OpenRouter, Azure OpenAI, Anthropic, OpenAI), default models, API keys, fallback endpoints, and retry policies.
   - **Role in Pipeline**: Read by `src/llm_client.py` across all AI-driven modes.

4. **`config/runtime_config.json`**:
   - **Type**: JSON Configuration.
   - **Purpose**: Establishes execution timeouts, headless browser flags, chunking size limits for LLM token management, and DOM locator matching scoring weights.
   - **Role in Pipeline**: Dictates low-level runtime behavior across both Python generators and TypeScript runners.

5. **`config/embeddings_config.json`**:
   - **Type**: JSON Configuration.
   - **Purpose**: Governs vector retrieval parameters (embedding model name, dimension, batch size, distance metrics) for LanceDB and ChromaDB vector search.
   - **Role in Pipeline**: Powers contextual RAG lookups in Mode 2 (Inspect) and Mode 3 (Model).

6. **`.env`**:
   - **Type**: Key-Value Environment File.
   - **Purpose**: Holds secret API keys (`OPENROUTER_API_KEY`, `AZURE_LLM_API_KEY`, `OPENAI_API_KEY`) and custom path overrides (`QE_LLM_CLIENT_PATH`).
   - **Role in Pipeline**: Loaded at startup by `dotenv` in `menu.py` and `src/e2e_orchestrator.py`.

---

### 7.3 Learn Mode Intermediate Artifacts

Produced when recording manual interactions against the target web application:

1. **`<project>/raw_logs/app_json_<suffix>.js` / `.json`**:
   - **Producer**: `codegen_with_screenshots.js` (Playwright Recorder).
   - **Format**: Structured JSON array of browser event objects.
   - **Contents**: Every user action (click, fill, press, selectOption, navigate), element selectors, bounding box coordinates, and microsecond timestamps.
   - **Purpose**: Serves as the ground-truth chronological action log of what the user actually did in the browser.

2. **`<project>/raw_logs/screenshots/*.png`**:
   - **Producer**: `codegen_with_screenshots.js`.
   - **Format**: PNG images (e.g., `step_001_click.png`, `step_002_fill.png`).
   - **Contents**: High-resolution browser viewport snapshots taken before and after each UI interaction.
   - **Purpose**: Provides visual evidence for human review and feeds into OCR engines to extract visible labels from canvas or non-standard HTML widgets.

3. **`<project>/raw_logs/ocr_<suffix>.json` & `<project>/raw_logs/ocr_results/`**:
   - **Producer**: `src/generate_screens_ocr.py` (via Tesseract OCR).
   - **Format**: JSON.
   - **Contents**: Extracted textual content, word bounding boxes, and label positions recognized from screenshot images.
   - **Purpose**: Supplements the DOM tree when applications render custom canvas elements, SVG buttons, or icon-only controls lacking ARIA text.

4. **`<project>/raw_logs/trace_<suffix>.zip`**:
   - **Producer**: Playwright Browser Context Tracing.
   - **Format**: Zip archive containing network HAR logs, DOM snapshots, and console logs.
   - **Purpose**: Post-recording forensic debugging if the recorder crashes or elements fail to register.

---

### 7.4 Inspect Mode Intermediate Artifacts

Produced by AI reasoning agents analyzing the recorded interactions and human scenario notes:

1. **`<project>/functional/scenarios/scenario_doc_<suffix>.md`**:
   - **Producer**: `src/generate_scenario_doc.py`.
   - **Format**: Structured Markdown.
   - **Contents**: Formalized functional specification including Actor/Persona, Prerequisites, Step-by-Step User Journey, System State Transformations, and Expected Business Outcomes.
   - **Purpose**: Creates an auditable, human-readable specification of the test scenario for business analysts and QA leads.

2. **`<project>/functional/business_rules/business_rules_<suffix>.md`**:
   - **Producer**: `src/generate_business_rules.py`.
   - **Format**: Markdown with categorical rule sections.
   - **Contents**: Inferred domain rules, input validation constraints (e.g. *"Transfer amount must be greater than 0 and less than available balance"*), error conditions, and mandatory workflows.
   - **Purpose**: Guides Mode 4 (Assert) to generate negative and boundary test conditions in addition to the happy path.

3. **`<project>/functional/roles/roles_<suffix>.md`**:
   - **Producer**: `src/generate_roles.py`.
   - **Format**: Markdown.
   - **Contents**: User personas, permission levels, security roles, and authorization requirements associated with the scenario (e.g., Customer, Bank Teller, Administrator).
   - **Purpose**: Informs test suite authentication setup and role-based test execution tagging.

4. **`<project>/functional/app_flows/app_flow_<suffix>.md`**:
   - **Producer**: `src/generate_app_flow.py`.
   - **Format**: Markdown with embedded Mermaid flowchart.
   - **Contents**: Visual diagram representing page-to-page navigation paths, user branch points, and screen transitions.
   - **Purpose**: Provides immediate visual validation of the navigation graph traversed by the test scenario.

---

### 7.5 Model Mode Intermediate Artifacts

Produced when modeling the application's structural UI hierarchy and resilient locators:

1. **`<project>/screens_extracted.json`**:
   - **Producer**: `src/codegen_to_json.py` / `src/mcp_to_json.py`.
   - **Format**: Large JSON dictionary of all detected DOM elements across all visited pages.
   - **Contents**: Raw IDs, tags, classes, ARIA roles, computed text, placeholders, and candidate locators for every interactive control.
   - **Purpose**: Acts as the unrefined DOM pool from which formal screens and Page Objects are synthesized.

2. **`<project>/screens.json`**:
   - **Producer**: `src/generate_screens_json.py`.
   - **Format**: Curated JSON catalog.
   - **Contents**: Deduplicated list of logical application screens, their URL patterns, title tags, and associated interactive controls.
   - **Purpose**: Establishes the boundary definitions for which TypeScript Page Object classes must be generated.

3. **`<project>/locators/navigation_locator_<suffix>.json` & `<project>/global/navigation_locator.json`**:
   - **Producer**: `src/generate_navigation_locator.py` & `src/merge_locators.py`.
   - **Format**: Hierarchical JSON: `Page -> Control -> Strategy Cascade`.
   - **Contents**: Every control mapped to its multi-strategy locator dictionary (`id`, `data-testid`, `role`, `label`, `placeholder`, `text`, `css`, `xpath`).
   - **Purpose**: The primary resilient locator repository consumed by code generators and the `BasePage.ts` runtime engine.

4. **`<project>/locators/slim_locator_<suffix>.json`**:
   - **Producer**: `src/generate_slim_locators.py`.
   - **Format**: Minified JSON slice containing only the locators active in this specific scenario.
   - **Contents**: Maps `fieldKey` and `alias` directly to their strategy cascade without carrying the entire global application DOM catalog.
   - **Purpose**: Reduces token count during LLM prompt enrichment and simplifies downstream code generation.

5. **`<project>/global/reusable_components.json`**:
   - **Producer**: `src/generate_component_registry.py`.
   - **Format**: JSON Component Dictionary.
   - **Contents**: Controls identified as appearing identically across multiple screens (e.g. `AppHeader`, `NavigationSidebar`, `UserMenuDropdown`, `SessionTimeoutModal`).
   - **Purpose**: Extracts shared widgets into standalone reusable component classes (`pom/components/*.ts`), preventing duplicate locators in individual page objects.

6. **`<project>/config/alias_mapping.json`**:
   - **Producer**: `src/generate_alias_mapping.py`.
   - **Format**: Key-Value JSON map.
   - **Contents**: Maps colloquial user terminology (e.g., *"Transfer Funds button"*, *"Account selector"*) to standardized architectural fieldKeys (`btn_TransferFunds`, `sel_FromAccount`).
   - **Purpose**: Enables natural language Gherkin feature files to resolve seamlessly to precise programmatic locators.

7. **`<project>/locators/test_data_extracted_<suffix>.json`**:
   - **Producer**: `src/codegen_to_json.py`.
   - **Format**: JSON.
   - **Contents**: The raw values typed into input fields during the recorded session (e.g., usernames, transfer amounts, search queries).
   - **Purpose**: Seeds initial test data fixtures with realistic production-like values.

---

### 7.6 Assert Mode Intermediate Artifacts (HITL Quality Gate)

Produced when transforming test intent into formal BDD test cases:

1. **`<project>/tstc/tstc_initial_<suffix>.md`**:
   - **Producer**: `src/generate_ts_tc_initial.py`.
   - **Format**: Markdown.
   - **Contents**: Preliminary draft of Test Scenarios (TS) and Test Cases (TC) with draft Given/When/Then steps.
   - **Purpose**: Provides a first-pass BDD draft before strict alignment with the inspected DOM catalog.

2. **`<project>/tstc/tstc_enriched_<suffix>.md` (THE CORE HITL ARTIFACT)**:
   - **Producer**: `src/generate_ts_tc_enriched.py`.
   - **Format**: Markdown with structured step annotations.
   - **Contents**: Every single step is enriched with canonical step signatures, verified `screenId`, normalized `fieldKey`, action type (`click`, `fill`, `expect_text`), and parameter tokens.
   - **Purpose**: **The central Quality Gate of the entire platform.** Any step that cannot be matched to the inspected DOM is marked `[UNRESOLVED]`. Human engineers review and approve this file before any code is generated.

3. **`<project>/reports/unresolved_steps_<suffix>.json`**:
   - **Producer**: `src/generate_ts_tc_enriched.py` / `src/e2e_workflow_orchestrator.py`.
   - **Format**: JSON diagnostic report.
   - **Contents**: Details of all steps that failed DOM matching, including the problematic sentence, expected screen, candidate controls, and why matching failed.
   - **Purpose**: Alerts engineers to missing screens, unrecorded steps, or misspelled field aliases that must be resolved.

4. **`<project>/mcp_inspect/<suffix>/validation_report.json`**:
   - **Producer**: `src/mcp_to_json.py` via `playwright-mcp-server`.
   - **Format**: JSON validation log.
   - **Contents**: Results of live browser selector validation verifying that every locator proposed in `tstc_enriched.md` actually attaches to a visible element in the real DOM.
   - **Purpose**: Guarantees zero selector rot before code compilation.

---

### 7.7 Generate Mode Intermediate & Code Compilation Artifacts

Produced by deterministic Python compilers and Jinja2 templates:

1. **`<project>/workflows/<suffix>.workflow.json` (THE WORKFLOW AST)**:
   - **Producer**: `src/workflow_from_tstc.py`.
   - **Format**: Strongly typed Abstract Syntax Tree (AST) JSON file.
   - **Contents**: Complete structural specification of the test: Pages, Components, Actions, Parameters, Fallback Locators, Assertions, and Data Strategy.
   - **Purpose**: The single source of truth for all downstream code generators. Completely decouples the test logic from LLM text generation.

2. **`<project>/pom/pages/<PageName>Page.ts` (FINAL CODE DELIVERABLE)**:
   - **Producer**: `src/pom_from_workflow.py`.
   - **Format**: TypeScript Class extending `BasePage.ts`.
   - **Contents**: Typed action methods (`fillUsername`, `clickTransferFunds`) and embedded `fieldStrategies` dictionaries containing all fallback locator cascades.
   - **Purpose**: Encapsulates page interactions, completely isolating test scripts from DOM changes.

3. **`<project>/pom/components/<ComponentName>.ts` (FINAL CODE DELIVERABLE)**:
   - **Producer**: `src/pom_from_workflow.py`.
   - **Format**: TypeScript Class extending `BasePage.ts`.
   - **Contents**: Encapsulates reusable widgets (navbars, modals, data grids) that appear across multiple pages.
   - **Purpose**: Eliminates duplicate selector code across Page Objects.

4. **`<project>/features/tstc_enriched_<suffix>.feature` (FINAL CODE DELIVERABLE)**:
   - **Producer**: `src/gherkin_from_workflow.py`.
   - **Format**: Canonical Cucumber Gherkin `.feature` file.
   - **Contents**: BDD Scenarios with `Given`, `When`, and `Then` steps mapped to universal parameterized steps with `Examples:` data tables.
   - **Purpose**: Provides living, business-readable documentation that executes directly against the application.

5. **`<project>/tests/<suffix>.spec.ts` (FINAL CODE DELIVERABLE)**:
   - **Producer**: `src/e2e_workflow_orchestrator.py` via Jinja2 templates.
   - **Format**: Playwright Native TypeScript Spec file (`test.describe(...)`, `test(...)`).
   - **Contents**: Standalone Playwright test script executing directly against the POMs without requiring Cucumber-JS.
   - **Purpose**: For teams preferring native Playwright test runners over Cucumber BDD.

6. **`<project>/data/test_data_<suffix>.json` / `<project>/testdata/<suffix>_Scenario<N>.json` (FINAL DATA FIXTURES)**:
   - **Producer**: `src/testdata_binder.py`.
   - **Format**: Parameterized JSON Fixtures.
   - **Contents**: Data values for form fields, separated by scenario iteration (e.g., Happy Path, Negative Path, Boundary Path).
   - **Purpose**: Decouples data from test logic, allowing the same test scenario to execute across multiple data permutations.

7. **`<project>/ui_components/*.ts` & `<project>/utils/*.ts`**:
   - **Producer**: Copied during project setup from `engine/ui_components/` and `engine/utils/`.
   - **Format**: TypeScript helper libraries.
   - **Contents**: Typed control wrappers (`Button.ts`, `TextBox.ts`, `Dropdown.ts`) and helper utilities (`actions.ts`, `waits.ts`, `random.ts`).
   - **Purpose**: Supplies runtime utility methods for complex component interactions.

---

### 7.8 Evolve Mode Global Consolidation Artifacts

Produced when merging scenario-specific discoveries into enterprise-wide master knowledge:

1. **`<project>/global/roles_Global.md`**:
   - **Producer**: `src/merge_roles.py`.
   - **Contents**: Union of all user roles, personas, and permission boundaries discovered across all scenarios in the project.
   - **Purpose**: Centralized authorization matrix for the entire application.

2. **`<project>/global/business_rules_Global.md`**:
   - **Producer**: `src/merge_business_rules.py`.
   - **Contents**: Consolidated, deduplicated repository of all business rules, data formats, and domain constraints across the system.
   - **Purpose**: Enables future test scenarios to leverage existing rule understanding without re-analyzing screens.

3. **`<project>/global/navigation_locator.json` (Master Reconciled)**:
   - **Producer**: `src/merge_locators.py`.
   - **Contents**: Master application-wide locator dictionary containing every page, component, and control discovered to date.
   - **Purpose**: Reconciles locator differences between scenarios. If Scenario 2 discovers a more reliable selector for a button than Scenario 1, the master catalog is updated.

4. **`<project>/global/merge_summary_<suffix>.md`**:
   - **Producer**: `src/e2e_orchestrator.py --mode Evolve`.
   - **Format**: Markdown audit log.
   - **Contents**: Summary of added controls, merged business rules, and flagged selector conflicts for human QA review.
   - **Purpose**: Provides auditability for automated knowledge merges.

---

### 7.9 Execution Planning & Chaining Artifacts

Produced when assembling multiple atomic scenarios into chained end-to-end workflows:

1. **`<project>/execution_plans/config/config_<plan_name>.json`**:
   - **Producer**: `create_execution_plan_config.py` or interactive TUI Menu.
   - **Format**: JSON configuration.
   - **Contents**: Defines the sequence of scenarios to execute (e.g. `Login` &rarr; `Transfer` &rarr; `Logout`), browser engine, base URL, session persistence flags (`newBrowser: false`), and driver scenario for data round-robin.
   - **Purpose**: Blueprint for multi-scenario chaining.

2. **`<project>/execution_plans/execution_plan_<plan_name>.json`**:
   - **Producer**: `src/execution_plan_generator.py`.
   - **Format**: Executable Plan AST JSON.
   - **Contents**: Fully resolved execution model linking every scenario in the chain to its feature files, POM classes, and bound test data slices.
   - **Purpose**: The primary artifact ingested by `cucumber_runner_from_plan.js` and `playwright_runner_from_plan.ts`.

3. **`<project>/features/composite_<plan_name>.feature`**:
   - **Producer**: `src/gherkin_chain_builder.py`.
   - **Format**: Dynamically merged Gherkin feature file.
   - **Contents**: Concatenates multiple scenario feature files into a single sequential feature outline with shared context hooks.
   - **Purpose**: Enables Cucumber-JS to run multi-scenario flows in a single browser session.

---

### 7.10 Runtime Test Execution & Reporting Artifacts

Produced when executing tests against the target application:

1. **`playwright-report/index.html` & `test-results/`**:
   - **Producer**: Playwright HTML Reporter.
   - **Format**: Interactive HTML Web Application.
   - **Contents**: Test pass/fail results, execution time per step, visual screenshots on failure, and video recordings.
   - **Purpose**: Primary visual test report for engineers and stakeholders.

2. **`test-results/trace.zip`**:
   - **Producer**: Playwright Tracing.
   - **Format**: Zip archive viewable in Playwright Trace Viewer (`npx playwright show-trace`).
   - **Contents**: DOM action timeline, network requests, console logs, and visual filmstrip for every single step.
   - **Purpose**: Deep-dive post-mortem debugging of failed assertions.

3. **`cucumber-report.html` & `cucumber-report.json`**:
   - **Producer**: Cucumber-JS HTML/JSON Formatters.
   - **Format**: HTML & JSON.
   - **Contents**: BDD step-level execution metrics, Given/When/Then pass/fail rates, and failure exception traces.
   - **Purpose**: Ingestion into enterprise test management tools (Jira, Xray, Zephyr).

4. **`logs/prompt_logs/*.json`**:
   - **Producer**: `src/llm_telemetry.py`.
   - **Format**: JSON telemetry records.
   - **Contents**: Every single prompt dispatched to LLM providers, complete response payloads, token counts, model latency, and cost estimates.
   - **Purpose**: Auditability, cost tracking, and prompt optimization.

5. **`qe_error.log`**:
   - **Producer**: Platform Exception Handlers in `menu.py` and `src/e2e_orchestrator.py`.
   - **Format**: Plain text log.
   - **Contents**: Python and Node.js stack traces for unhandled exceptions or crashes.
   - **Purpose**: Immediate diagnostic triage when operations fail.

---

### 7.11 Master Artifact Inventory Matrix

The following matrix provides an exhaustive, single-source reference of every artifact in the platform:

| Artifact Path / Pattern | Producer (Who Creates It) | Consumer (Who Uses It) | Format | Classification | Detailed Purpose & Function |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `functional/scenarios/scenario_<suffix>.txt` | Human QA Tester | Mode 2 (Inspect), Mode 4 (Assert) | Plain Text | **Primary Input** | Human-written test intent notes describing the user journey in natural language. |
| `config/llm_config.json` | Platform Admin / User | `src/llm_client.py` | JSON | **Primary Input** | Configuration of LLM providers, model mappings, endpoints, and retry policies. |
| `config/runtime_config.json` | Platform Admin / User | Orchestrators & Runners | JSON | **Primary Input** | Runtime execution timeouts, chunking thresholds, and DOM locator matching weights. |
| `config/embeddings_config.json` | Platform Admin / User | Vector DB / `retrieval.py` | JSON | **Primary Input** | Vector search parameters for LanceDB embeddings and semantic similarity. |
| `.env` | User / CI Environment | Platform startup (`dotenv`) | Key-Value | **Primary Input** | Environment credentials, secret API keys, and custom module override paths. |
| `raw_logs/app_json_<suffix>.js` / `.json` | `codegen_with_screenshots.js` | Mode 2 & Mode 3 | JSON Stream | **Intermediate** | Chronological record of raw browser clicks, text fills, and element selectors. |
| `raw_logs/screenshots/*.png` | `codegen_with_screenshots.js` | Mode 1 (OCR) & Human QA | Image (PNG) | **Intermediate** | Visual viewport snapshots captured at each user interaction step. |
| `raw_logs/ocr_<suffix>.json` | `src/generate_screens_ocr.py` | Mode 3 (Model) | JSON | **Intermediate** | Text labels and bounding boxes extracted from screenshots via Tesseract OCR. |
| `functional/scenarios/scenario_doc_<suffix>.md` | `src/generate_scenario_doc.py` | Mode 4 (Assert) & QA Lead | Markdown | **Intermediate** | Formalized functional test specification with personas, preconditions, and steps. |
| `functional/business_rules/business_rules_<suffix>.md` | `src/generate_business_rules.py` | Mode 4 & Mode 6 (Evolve) | Markdown | **Intermediate** | Domain rules, data validation constraints, and business logic extracted from notes. |
| `functional/roles/roles_<suffix>.md` | `src/generate_roles.py` | Mode 4 & Mode 6 (Evolve) | Markdown | **Intermediate** | User personas, permission levels, and access controls identified in the journey. |
| `functional/app_flows/app_flow_<suffix>.md` | `src/generate_app_flow.py` | Human Review & Mode 3 | Markdown / Mermaid | **Intermediate** | Visual diagram representing page-to-page navigation flow and branch points. |
| `screens_extracted.json` | `src/codegen_to_json.py` / MCP | `src/generate_screens_json.py` | JSON | **Intermediate** | Raw DOM element catalog discovered across all visited application pages. |
| `screens.json` | `src/generate_screens_json.py` | Mode 3 (Model) & Mode 5 | JSON | **Intermediate** | Refined, deduplicated screen catalog with canonical screen names and URL paths. |
| `locators/navigation_locator_<suffix>.json` | `src/generate_navigation_locator.py` | Mode 5 & Mode 6 (Evolve) | JSON | **Intermediate** | Scenario-specific hierarchical locator dictionary with multi-strategy fallback cascades. |
| `global/navigation_locator.json` | `src/merge_locators.py` | Mode 3, 5 & Future Scenarios | JSON | **Persistent Master** | Master application-wide locator repository reconciled across all scenarios. |
| `locators/slim_locator_<suffix>.json` | `src/generate_slim_locators.py` | Mode 4, Mode 5 (Workflow) | JSON | **Intermediate** | Lightweight, token-optimized locator slice containing only scenario-active controls. |
| `global/reusable_components.json` | `src/generate_component_registry.py` | Mode 5 (POM Generator) | JSON | **Persistent Master** | Multi-screen widgets (navbars, footers, modals) decoupled from individual pages. |
| `config/alias_mapping.json` | `src/generate_alias_mapping.py` | Mode 4 & Mode 5 | JSON | **Intermediate** | Semantic mapping between human language aliases and architectural fieldKeys. |
| `locators/test_data_extracted_<suffix>.json` | `src/codegen_to_json.py` | `src/testdata_binder.py` | JSON | **Intermediate** | Values entered into form fields during recording, extracted as seed test data. |
| `tstc/tstc_initial_<suffix>.md` | `src/generate_ts_tc_initial.py` | `src/generate_ts_tc_enriched.py` | Markdown | **Intermediate** | Initial draft of Test Scenarios and Test Cases with preliminary Given/When/Then. |
| `tstc/tstc_enriched_<suffix>.md` | `src/generate_ts_tc_enriched.py` | Human QA & Mode 5 Engine | Markdown | **HITL Quality Gate** | **Strictly enriched BDD steps bound to screenId and fieldKey. Zero unresolved required.** |
| `reports/unresolved_steps_<suffix>.json` | `src/generate_ts_tc_enriched.py` | Human QA | JSON | **Diagnostic** | List of steps failing DOM matching that require human clarification or re-inspection. |
| `mcp_inspect/<suffix>/validation_report.json` | `src/mcp_to_json.py` | Mode 5 Engine & Human QA | JSON | **Intermediate** | Live DOM verification report proving selectors attach to visible elements. |
| `workflows/<suffix>.workflow.json` | `src/workflow_from_tstc.py` | `pom_from_workflow.py`, `gherkin_from_workflow.py` | JSON | **Workflow AST** | **The central compiler AST model defining pages, actions, locators, and assertions.** |
| `pom/pages/<PageName>Page.ts` | `src/pom_from_workflow.py` | Test Runners (Playwright/Cuke) | TypeScript | **Final Deliverable** | Strongly typed Page Object Model class extending `BasePage.ts` with fallback cascades. |
| `pom/components/<ComponentName>.ts` | `src/pom_from_workflow.py` | Page Objects & Test Runners | TypeScript | **Final Deliverable** | Reusable UI component class encapsulating shared widgets (headers, dialogs). |
| `features/tstc_enriched_<suffix>.feature` | `src/gherkin_from_workflow.py` | Cucumber-JS Runner | Gherkin | **Final Deliverable** | Canonical BDD feature file with parameterized steps and data scenario outlines. |
| `tests/<suffix>.spec.ts` | `src/e2e_workflow_orchestrator.py` | Native Playwright Runner | TypeScript | **Final Deliverable** | Standalone Playwright test spec bypassing Cucumber for teams using native test runner. |
| `data/test_data_<suffix>.json` | `src/testdata_binder.py` | Test Runners & Features | JSON | **Final Deliverable** | Parameterized test data fixture supplying data rows to test execution. |
| `global/roles_Global.md` | `src/merge_roles.py` | QA Lead & Compliance | Markdown | **Persistent Master** | Master enterprise role and access control registry consolidated across all scenarios. |
| `global/business_rules_Global.md` | `src/merge_business_rules.py` | Business Analysts & QA | Markdown | **Persistent Master** | Master enterprise business rule catalog accumulated across all application flows. |
| `global/merge_summary_<suffix>.md` | `src/e2e_orchestrator.py` (Evolve) | QA Engineer | Markdown | **Diagnostic** | Audit report documenting merged controls, added rules, and selector conflicts. |
| `execution_plans/config/config_<plan>.json` | `create_execution_plan_config.py` | `execution_plan_generator.py` | JSON | **Intermediate** | Configuration for scenario chaining, browser selection, and data passing. |
| `execution_plans/execution_plan_<plan>.json` | `src/execution_plan_generator.py` | `cucumber_runner_from_plan.js` | JSON | **Execution AST** | Compiled execution plan ingested by runners to drive multi-scenario test suites. |
| `features/composite_<plan>.feature` | `src/gherkin_chain_builder.py` | Cucumber-JS Runner | Gherkin | **Intermediate** | Dynamically concatenated multi-scenario feature file sharing browser session state. |
| `playwright-report/index.html` | Playwright Runner | QA Engineers & CI/CD | HTML | **Final Report** | Interactive execution report with step timings, failure screenshots, and video traces. |
| `test-results/trace.zip` | Playwright Runner | SDETs & Developers | Zip Archive | **Diagnostic** | Detailed execution trace recording DOM snapshots, network HAR, and console logs. |
| `cucumber-report.html` / `.json` | Cucumber-JS Runner | CI/CD & Test Portals | HTML / JSON | **Final Report** | BDD step pass/fail metrics for integration with Jira, Xray, and enterprise dashboards. |
| `logs/prompt_logs/*.json` | `src/llm_telemetry.py` | FinOps & AI Engineers | JSON | **Diagnostic** | Telemetry logs tracking LLM prompts, model responses, token counts, and API costs. |
| `qe_error.log` | Platform Exception Handlers | System Developers | Plain Text | **Diagnostic** | Critical crash and unhandled exception stack traces for troubleshooting. |

---

## 8. Test Execution & Multi-Scenario Chaining Architecture

### 8.1 Execution Plans & Chaining Mechanics
Enterprise user journeys span multiple discrete scenarios (e.g., `Login` &rarr; `NavigateToClient` &rarr; `CreateTransfer` &rarr; `Logout`). The platform models this using **Execution Plans** (`execution_plans/execution_plan_<name>.json`):

```json
{
  "chains": [
    {
      "name": "login_transfer_logout",
      "browser": "chromium",
      "baseUrl": "http://localhost:3000",
      "driver_scenario": "login_Scenario1",
      "data_strategy": "driver_round_robin",
      "scenarios": [
        {
          "name": "login_Scenario1",
          "tag": "@login_Scenario1",
          "newBrowser": true,
          "role": "Default"
        },
        {
          "name": "transfer_fund_Scenario1",
          "tag": "@transfer_fund_Scenario1",
          "newBrowser": false,
          "role": "Default"
        },
        {
          "name": "logout_Scenario1",
          "tag": "@logout_Scenario1",
          "newBrowser": false,
          "role": "Default"
        }
      ]
    }
  ]
}
```

- **Session Retention (`newBrowser: false`)**: The browser context, cookies, and active session are preserved between `login_Scenario1` and `transfer_fund_Scenario1`, preventing redundant logins.
- **Data Strategy (`driver_round_robin`)**: The `driver_scenario` dictates how many test iterations run, distributing parameter rows across scenarios.

---

### 8.2 Composite Gherkin Assembly
When running Cucumber, `src/gherkin_chain_builder.py` dynamically scans feature files and synthesizes a temporary composite feature:

```gherkin
@login_transfer_logout
Feature: Composite Chain — login_transfer_logout

  @login_Scenario1
  Scenario Outline: Successful login from home
    When I fill "<username>" into "username" on "HomePage"
    And I fill "<password>" into "password" on "HomePage"
    And I click "Login" on "HomePage"
    Examples:
      | username | password |
      | testuser | pass123  |

  @transfer_fund_Scenario1
  Scenario Outline: Transfer funds to receiver
    When I fill "<receiver_id>" into "receiver_id" on "TransferPage"
    And I fill "<amount>" into "amount" on "TransferPage"
    And I click "Transfer" on "TransferPage"
    Examples:
      | receiver_id | amount |
      | 3           | 100    |
```

---

### 8.3 Cucumber-JS Execution Path
The execution flow for Cucumber runs via `engine/runner/cucumber_runner_from_plan.js`:

```mermaid
flowchart TD
    Plan[execution_plan.json] --> ChainBuilder[gherkin_chain_builder.py]
    ChainBuilder --> CompositeFeature[composite_<name>.feature]
    CompositeFeature --> CukeRunner[engine/runner/cucumber_runner_from_plan.js]
    CukeRunner --> Hooks[engine/core/hooks.ts]
    Hooks --> World[engine/core/world.ts]
    World --> GenSteps[engine/core/generic.steps.ts]
    GenSteps --> BasePage[engine/core/BasePage.ts]
    BasePage --> Browser[Playwright Browser Engine]
```

---

### 8.4 Playwright Native Execution Path
For teams running without Cucumber, tests execute via `engine/runner/playwright_runner_from_plan.ts`:
1. Reads `execution_plan.json`.
2. For each scenario in the chain, loads the workflow model via `engine/core/scenario_loader.ts`.
3. Test data is loaded via `engine/core/testdata-loader.ts`.
4. Steps are dispatched directly to the compiled POM instances (`pom/pages/*.ts`), executing native Playwright actions with automatic retry loops.

---

## 9. Runtime Engine & Resilient Page Object Model (POM)

### 9.1 Unified BasePage Architecture
All generated page objects extend `engine/core/BasePage.ts`. This class provides a resilient action execution engine that completely isolates tests from DOM selector fragility.

```typescript
// Example Generated Page Object
export class HomePage extends BasePage {
  constructor(page: Page) {
    super(page);
    this.fieldStrategies = {
      "username": {
        component: "input",
        strategies: [
          { type: "id", value: "username" },
          { type: "placeholder", value: "Enter your username" },
          { type: "css", value: "input[name='user']" }
        ]
      },
      "Login": {
        component: "button",
        strategies: [
          { type: "role", value: "Login", role: "button" },
          { type: "text", value: "Log In" },
          { type: "id", value: "btn-login" }
        ]
      }
    };
  }
}
```

---

### 9.2 Multi-Strategy Locator Cascade
When `BasePage.performAction(action, fieldKey, components, ...args)` is invoked, it evaluates locators through a multi-tier fallback cascade:

```mermaid
flowchart TD
    Start([performAction]) --> ResolveField[Resolve fieldKey in fieldStrategies]
    ResolveField --> CheckComp{Has Component Declared?}
    CompLoop -- Success --> Done([Action Succeeded])
    CompLoop -- Fails / No Comp --> NatLoop[Enter Native Strategy Loop]
    CheckComp -- No --> NatLoop
    CheckComp -- Yes --> CompLoop[Attempt Component Method]
    
    NatLoop --> S1[Strategy 1: ID]
    S1 -- Found & Attached --> Act[performNativeAction]
    S1 -- Fails --> S2[Strategy 2: Role / ARIA]
    S2 -- Fails --> S3[Strategy 3: Placeholder / Label]
    S3 -- Fails --> S4[Strategy 4: Text]
    S4 -- Fails --> S5[Strategy 5: CSS]
    S5 -- Fails --> S6[Strategy 6: XPath]
    S6 -- All Exhausted --> Throw[Throw Detailed Diagnostic Error]
    Act --> Done
```

If an element's `id` changes during an application update, `BasePage` automatically falls back to its `role`, `placeholder`, `text`, or `css` without requiring test maintenance.

---

### 9.3 Complex UI Control Handlers (MUI, AG-Grid, Dialogs)
Standard Playwright scripts struggle with complex component libraries. `BasePage.ts` provides native, production-tested primitives:
- **Material-UI (MUI) Dropdowns (`selectMuiOption`)**: Clicks dropdown triggers, waits for the detached `.MuiMenu-paper` portal in the DOM, selects the target option by role/text, and ensures the menu closes.
- **AG-Grid & MUI DataGrid (`clickGridRowMenuTrigger`)**: Locates table rows by specific column value pairs (e.g., `ClientName = "Acme Corp"`), scrolls to the pinned actions container, and triggers contextual row menus.
- **Tree Grid Expansion (`clickAgIcon`)**: Expands and collapses hierarchical tree grid nodes.
- **Overlay Handlers**: Automatically waits for `.loading`, `.spinner`, and `"Please Wait..."` overlays to detach before attempting interaction.

---

### 9.4 Generic Step Definitions Routing
Rather than generating thousands of lines of redundant step definition glue code, the framework routes all Gherkin sentences through universal step definitions in `engine/core/generic.steps.ts`:

| Gherkin Step Pattern | Method Executed | BasePage Action |
| :--- | :--- | :--- |
| `Given I navigate on {string}` | `page.navigate(pageName)` | Page navigation |
| `When I click {string} on {string}` | `page.performAction('click', control)` | Native/Component Click |
| `When I fill {string} into {string} on {string}` | `page.performAction('fill', control, {}, value)` | Text Entry |
| `When I select {string} in {string} on {string}` | `page.selectMuiOption(control, option)` | Dropdown Selection |
| `When I check {string} on {string}` | `page.performAction('check', control)` | Checkbox toggle |
| `Then I verify text {string} on {string}` | `page.performAction('expect_text', control, {}, text)` | Text Assertion |
| `Then I verify message {string} on {string}` | `page.performAction('expect_text', messageControl, {}, msg)` | Message Assertion |

---

## 10. AI Agents Catalog

### 10.1 Agent Persona Matrix

```mermaid
flowchart TD
    subgraph Agents["AI Agent Network"]
        A1["1. Functional Analyst Agent\n(Inspect Phase)"]
        A2["2. UI Modeling Architect Agent\n(Model Phase)"]
        A3["3. Test Case Architect Agent\n(Assert Phase)"]
        A4["4. Automation Engineer Agent\n(Generate Phase)"]
        A5["5. Knowledge Curator Agent\n(Evolve Phase)"]
        A6["6. Interactive QE Chatbot Agent\n(Continuous Support)"]
    end

    A1 -->|Requirements & Flows| A2
    A2 -->|Locator Slices| A3
    A3 -->|Verified Test Steps| A4
    A4 -->|Learnings & Metadata| A5
    A5 -->|Consolidated Memory| A1
    A6 <-->|Queries Knowledge Base| A1
```

---

### 10.2 Detailed Agent Descriptions, Prompts & Collaboration

#### 1. Functional Analyst Agent
- **Purpose**: Translates rough user notes into structured functional specifications, business rules, actor roles, and visual Mermaid flows.
- **Invoked By**: `src/e2e_orchestrator.py --mode Inspect`
- **Underlying Modules**: `generate_scenario_doc.py`, `generate_business_rules.py`, `generate_roles.py`, `generate_app_flow.py`.
- **Prompts**: `prompts/inspect/scenario_doc.prompt`, `business_rules.prompt`, `roles.prompt`, `app_flow.prompt`.
- **Knowledge Sources**: Scenario notes + LanceDB RAG embeddings of functional docs.
- **Model**: Default `openrouter` (Claude 3.5 Sonnet / Gemini 2.0 Flash) or `azure` (GPT-4o).

#### 2. UI Modeling Architect Agent
- **Purpose**: Structures raw browser event streams into clean, semantic Page Object models, creating human-readable aliases and extracting reusable components.
- **Invoked By**: `src/e2e_orchestrator.py --mode Model`
- **Underlying Modules**: `generate_alias_mapping.py`, `codegen_to_json.py`, `enrich_app_flow.py`, `generate_component_registry.py`.
- **Prompts**: `prompts/model/app_flow_enriched.prompt`, `navigation_locator_enriched.prompt`.
- **Outputs**: `alias_mapping.json`, `navigation_locator.json`, `reusable_components.json`.

#### 3. Test Case Architect Agent
- **Purpose**: Formulates exhaustive test scenarios (positive, negative, boundary) with strictly scoped business-level outcome assertions.
- **Invoked By**: `src/e2e_orchestrator.py --mode Assert`
- **Underlying Modules**: `generate_ts_tc_initial.py`, `mcp_to_json.py`.
- **Prompts**: `prompts/ts_tc_initial_prompt.jinja`.
- **Collaborator**: Interacts with the `playwright-mcp-server` to inspect the live application DOM and verify selector health.

#### 4. Automation Engineer Agent
- **Purpose**: Compiles enriched test specifications into production-grade TypeScript POMs, canonical Gherkin features, Playwright specs, and test data fixtures.
- **Invoked By**: `src/e2e_workflow_orchestrator.py`
- **Underlying Modules**: `generate_ts_tc_enriched.py`, `workflow_from_tstc.py`, `pom_from_workflow.py`, `gherkin_from_workflow.py`, `testdata_binder.py`.
- **Prompts**: `prompts/ts_tc_enriched_prompt.jinja`, `workflow_from_tstc_prompt.jinja`, `pom_from_workflow_prompt.jinja`.
- **Code Templates**: `templates/pom.page.ts.jinja`, `playwright.spec.ts.jinja`.

#### 5. Knowledge Curator Agent
- **Purpose**: Maintains cross-scenario memory. Merges locators, screens, roles, and business rules discovered during single runs into global enterprise test repositories.
- **Invoked By**: `src/e2e_orchestrator.py --mode Evolve`
- **Underlying Modules**: `merge_locators.py`, `merge_roles.py`, `merge_business_rules.py`, `generate_screens_json.py`, `reuse_index.py`.

#### 6. Interactive QE Chatbot Agent
- **Purpose**: Real-time conversational assistant helping QA teams explore application requirements, analyze test coverage, and inspect generated artifacts.
- **Invoked By**: `streamlit run streamlit_app.py`
- **Underlying Modules**: `src/chatbot_and_artifact/modular_query.py`, `AzureLLMModel.py`.
- **Interface**: Web-based conversational chat with session memory and SQLite history.

---

## 11. Tools & Technology Infrastructure

### 11.1 Core Tool Catalog

| Tool / Technology | Type | Primary Consumer | Purpose & Architectural Justification |
| :--- | :--- | :--- | :--- |
| **Playwright Engine** | Browser Automation | `codegen_with_screenshots.js`, `engine/` | Headless/headed browser automation across Chromium, Firefox, and WebKit. Provides event interception, screenshot capture, and resilient execution. |
| **Model Context Protocol (MCP)** | Live DOM Inspection | `mcp_connector.py`, `mcp_to_json.py` | Connects AI agents to the live browser runtime to inspect elements, validate selectors, and detect computed styles before code generation. |
| **LanceDB** | Vector Database | `retrieval.py`, `generate_embeddings_hnsw.py` | Embedded serverless vector database providing fast HNSW vector indexing and cosine similarity search for requirement document retrieval. |
| **Tesseract OCR** | Optical Character Recognition | `generate_screens_ocr.py` | Extracts visual text and labels from screenshots, enabling locator synthesis for custom graphical elements and canvas-based controls. |
| **Jinja2** | Template Engine | All code generators in `src/` | Guarantees deterministic, valid TypeScript and Gherkin code emission, preventing LLM hallucination and syntax degradation. |
| **Nuitka** | Python C-Compiler | `build.bat` | Compiles Python into native C machine code, creating a standalone Windows binary (`QEScriptsGenerator.exe`) that runs without Python installed. |
| **Cucumber-JS** | BDD Test Runner | `engine/runner/cucumber_runner_from_plan.js` | Executes Gherkin feature files with support for data tables, lifecycle hooks, tags, and human-readable HTML reporting. |
| **Rich & Questionary** | Terminal UI (TUI) | `menu.py` | Powers the interactive console UI with arrow-key menus, multi-select checkboxes, input validation, and colored terminal logs. |
| **Tiktoken** | Tokenization Engine | `llm_client.py`, `modular_query.py` | Provides exact BPE token counting for GPT models to manage prompt budgets and prevent context-window overflow. |
| **Streamlit** | Web Framework | `streamlit_app.py` | Delivers an intuitive browser interface for conversational document search, prompt telemetry viewing, and on-demand artifact exploration. |

---

## 12. Real-World Sample Walkthrough (Banking App Fund Transfer)

### 12.1 Scenario Definition
- **Scenario Suffix**: `TransferFunds`
- **Application URL**: `http://localhost:3000`
- **Goal**: User logs into banking portal &rarr; navigates to transfer screen &rarr; fills recipient account `3` and amount `$100` &rarr; clicks transfer &rarr; verifies message `"Transfer Successful"` &rarr; logs out.

---

### 12.2 Interactive TUI Step-by-Step
1. Launch `QEScriptsGenerator.exe` (or `python menu.py`).
2. **Option 1 (New Project Setup)**: Enter `banking_app`.
3. **Option 2 (Create Scenario Notes)**: Suffix `TransferFunds`. Input notes:
   ```text
   User logs into the banking app, navigates to Transfer Funds page,
   enters receiver account 3 and amount 100, clicks Transfer,
   verifies success confirmation message, and logs out.
   ```
4. **Option 3 (Learn Mode)**: Target URL `http://localhost:3000`. Run OCR: `Yes`. Complete the workflow manually in the launched browser, then close it.
5. **Option 4 (Run Full Pipeline)**: Select provider `openrouter`, Generate TypeScript: `Yes`. Starts at Step 1 (Inspect) and completes Step 4 (Generate).
6. **Option 6 (Generate Execution Plans)**: Create config `transfer_flow`, chain `TransferFunds_Scenario1`, and generate plan.
7. **Option 8 (Run Tests)**: Select `Cucumber-JS` and pick `execution_plan_transfer_flow.json`. Watch tests execute live.

---

### 12.3 Headless CLI Automation Script
To run the entire workflow headlessly from standard terminal / CI pipeline:

```bash
# 1. Platform Setup
python -m src.platform_setup --project banking_app

# 2. Scenario Notes
python create_scenario_notes.py --project banking_app --scenario-suffix TransferFunds --notes "User logs in, transfers 100 to account 3, verifies Transfer Successful message, logs out."

# 3. Learn Mode Recording
python -m src.e2e_orchestrator --mode Learn --project banking_app --scenario-suffix TransferFunds --url http://localhost:3000 --run-ocr

# 4. Inspect Mode
python -m src.e2e_orchestrator --mode Inspect --project banking_app --scenario-suffix TransferFunds --llm openrouter

# 5. Model Mode
python -m src.e2e_orchestrator --mode Model --project banking_app --scenario-suffix TransferFunds --llm openrouter

# 6. Assert Mode
python -m src.e2e_orchestrator --mode Assert --project banking_app --scenario-suffix TransferFunds --llm openrouter

# 7. Generate Mode (Workflow Engine)
python -m src.e2e_workflow_orchestrator --project banking_app --scenario-suffix TransferFunds --llm openrouter --ts

# 8. Evolve Mode
python -m src.e2e_orchestrator --mode Evolve --project banking_app --scenario-suffix TransferFunds

# 9. Create Config & Generate Execution Plan
python create_execution_plan_config.py --project banking_app --config transfer_flow --scenario TransferFunds_Scenario1 --driver-scenario TransferFunds_Scenario1 --base-url http://localhost:3000 --browser chromium
python -m src.execution_plan_generator --project banking_app --config config_transfer_flow.json

# 10. Execute Tests
node engine/runner/cucumber_runner_from_plan.js banking_app/execution_plans/execution_plan_transfer_flow.json
```

---

## 13. Configuration, Tuning & Environment Variables

### 13.1 `llm_config.json` Specification
Located at `config/llm_config.json`:

```json
{
  "default_provider": "openrouter",
  "providers": {
    "openrouter": {
      "base_url": "https://openrouter.ai/api/v1",
      "endpoint": "https://openrouter.ai/api/v1/chat/completions",
      "api_key_env": "OPENROUTER_API_KEY",
      "default_model": "anthropic/claude-3.5-sonnet",
      "headers": {
        "HTTP-Referer": "http://localhost",
        "X-Title": "MSS QE Pipeline"
      }
    },
    "openai": {
      "base_url": "https://api.openai.com/v1",
      "endpoint": "https://api.openai.com/v1/chat/completions",
      "api_key_env": "OPENAI_API_KEY",
      "default_model": "gpt-4o"
    },
    "azure": {
      "base_url_env": "AZURE_LLM_ENDPOINT",
      "api_key_env": "AZURE_LLM_API_KEY",
      "deployment_name": "gpt-4o",
      "api_version": "2025-01-01-preview"
    }
  },
  "retry_policy": {
    "max_retries": 5,
    "backoff_seconds": 2,
    "timeout_seconds": 120
  }
}
```

---

### 13.2 `runtime_config.json` Parameters
Located at `config/runtime_config.json`:

```json
{
  "llm_client": {
    "default_temperature": 0.2,
    "json_mode_temperature": 0.0,
    "retry": {
      "max_retries": 3,
      "initial_delay_ms": 500,
      "max_delay_ms": 10000,
      "backoff_multiplier": 2.0
    },
    "timeout": {
      "connect_timeout": 30,
      "read_timeout": 120
    },
    "chunking": {
      "enabled": true,
      "max_chunk_chars": 12000,
      "overlap_chars": 200,
      "hard_limit_chars": 48000
    }
  },
  "retrieval": {
    "default_top_k": 10,
    "keyword_extraction_top_k": 20,
    "embedding_timeout": 60
  },
  "generate_navigation_locator": {
    "matching": {
      "header_weight": 0.6,
      "body_weight": 0.25,
      "button_weight": 0.15,
      "min_match_score": 0.6
    }
  }
}
```

---

### 13.3 Environment Variables (`.env`)
Store your secret keys in `.env` in the repository root:

```ini
# LLM Providers
OPENROUTER_API_KEY=sk-or-v1-xxxxxxxxxxxxxxxxxxxx
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxx

# Azure OpenAI
AZURE_LLM_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
AZURE_LLM_ENDPOINT=https://your-resource.openai.azure.com/

# Embeddings
AZURE_EMBEDDINGS_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
AZURE_EMBEDDINGS_ENDPOINT=https://your-resource.openai.azure.com/

# Optional Overrides
QE_LLM_CLIENT_PATH=overrides/llm_client.py
```

---

## 14. Standalone Binary Packaging (Nuitka Engine)

### 14.1 The Module Dispatch Problem
When Python scripts execute `subprocess.run([sys.executable, "-m", "src.module", ...])`, they expect `sys.executable` to point to a standard Python interpreter.

Inside a compiled Nuitka standalone executable (`QEScriptsGenerator.exe`), `sys.executable` points to `QEScriptsGenerator.exe` itself. Standard subprocessing fails because a compiled binary lacks a standard Python command-line interpreter.

---

### 14.2 Direct Importlib Dispatch Pattern
`menu.py` and `_run()` in `e2e_orchestrator.py` implement the **Direct Module Dispatch Pattern**:

```mermaid
flowchart TD
    Cmd["Subprocess Call: [sys.executable, -m, src.generate_roles, ...]"] --> Detect{"Is sys.executable && argv[1] == -m?"}
    Detect -- Yes (Inside Exe) --> Intercept[Intercept in menu.py _try_module_dispatch]
    Intercept --> RewriteArgs["Rewrite sys.argv = ['src.generate_roles', ...]"]
    RewriteArgs --> DynamicImport["mod = importlib.import_module('src.generate_roles')"]
    DynamicImport --> CallMain["mod.main() invoked directly in-process"]
    Detect -- No (External Command) --> Subproc["Standard subprocess.run(node / npx / etc.)"]
```

---

### 14.3 Offline Air-Gapped Distribution
1. `build.bat` compiles the source into `dist/menu.dist/QEScriptsGenerator.exe`.
2. Static assets (`engine/`, `templates/`, `prompts/`, `codegen_with_screenshots.js`) are bundled into the distribution directory.
3. The Playwright Firefox browser is bundled into `ms-playwright/`.
4. At startup, `menu.py` sets `PLAYWRIGHT_BROWSERS_PATH` to the local folder, allowing Playwright to record and execute tests completely offline.
5. The `overrides/llm_client.py` hook allows clients to customize prompt formatting or authentication headers without rebuilding the C executable.

---

## 15. Troubleshooting & Diagnostics

### 15.1 Diagnostic Logs (`qe_error.log`, `prompt_logs/`)
- **`qe_error.log`**: Appends stack traces whenever an unhandled exception or crash occurs. Check this file first if the console window closes unexpectedly.
- **`prompt_logs/`**: Every LLM call, prompt text, response token count, and latency is recorded under:
  - `prompt_logs/individual_prompts/`: Raw JSON prompts and model replies.
  - `prompt_logs/runs/`: High-level session runs with timestamps.
  - `prompt_logs/token_usage/`: Aggregate token usage summaries.

---

### 15.2 Unresolved Steps Analysis & Remediation
When Generate Mode produces `reports/unresolved_report_<suffix>.json`:

```json
{
  "summary": {
    "total_steps": 14,
    "unresolved_count": 1,
    "unresolved_percentage": 7.1
  },
  "unresolved_steps": [
    {
      "step_position": "Step 8 of 14",
      "step_details": {
        "page": "TransferPage",
        "action": "click",
        "control": "btn_ConfirmTransfer"
      },
      "reason": "Control 'btn_ConfirmTransfer' not found in slim_locator"
    }
  ]
}
```

#### Remediation Protocol:
1. **Never delete the scenario**: The framework tags unresolved steps with `<<UNRESOLVED>>` and `# SKIPPED` comments so tests remain syntactically valid and runnable.
2. **If UI changed**: Run Mode 1 (`Learn`) focusing on the missing control, then run Mode 6 (`Evolve`) to update `navigation_locator.json`.
3. **If Selector is custom**: Manually add the locator strategy to `<project>/locators/slim_locator_<suffix>.json` or `<project>/global/navigation_locator.json`:
   ```json
   "btn_ConfirmTransfer": {
     "type": "Button",
     "locator": "button#confirm-transfer"
   }
   ```
4. Re-run Generate Mode:
   ```bash
   python -m src.e2e_workflow_orchestrator --project banking_app --scenario-suffix TransferFunds --llm openrouter --ts
   ```

---

### 15.3 Common Failure Modes & Solutions

| Symptom | Root Cause | Solution |
| :--- | :--- | :--- |
| **"Node.js is not installed"** | Node.js LTS is not in the system `PATH`. | Install Node.js LTS (v18+) from [nodejs.org](https://nodejs.org) and re-run `dist_install.bat`. |
| **Browser launch failure / CDN block** | Playwright attempted to download Firefox from CDN on an offline machine. | Verify `ms-playwright/` exists next to `QEScriptsGenerator.exe`. Set `PLAYWRIGHT_BROWSERS_PATH` to the absolute path of `ms-playwright`. |
| **LLM 401 Unauthorized** | Missing or incorrect API key in `.env`. | Verify that `.env` defines the key specified in `config/llm_config.json` (e.g. `OPENROUTER_API_KEY`). Test via Option 10 &rarr; Validate LLM Config. |
| **Module has no callable `main()`** | A newly created script in `src/` lacks a `def main():` function. | Wrap the script execution logic in `def main():` and call `main()` under `if __name__ == '__main__':`. |
| **Missing required inputs in Assert/Generate** | Pipeline modes were run out of order. | Follow the strict pipeline sequence: Learn &rarr; Inspect &rarr; Model &rarr; Assert &rarr; Generate. |
| **MUI dropdown selection timeout** | Detached DOM portal failed to render in time. | Ensure `BasePage.selectMuiOption` is used. Check if a loading spinner is blocking the page; increase timeout in `runtime_config.json`. |

---

## Conclusion
The **MSS QE Scripts Generator** eliminates the friction of building enterprise test automation. By fusing manual recording, vector-based RAG knowledge extraction, intelligent Page Object modeling, and a resilient multi-strategy locator engine, teams can generate robust, production-grade test suites in minutes while ensuring long-term test stability.
