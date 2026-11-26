# Execution_Plan_design.md

# **Execution Plan Architecture — Design Specification**
### Unified Orchestration for Playwright + Cucumber + Multi‑Scenario Flows

---

## **1. Overview**

The Execution Plan Architecture defines **how complex multi-step business flows** are executed using:

- Playwright (spec mode + workflow mode)
- Cucumber (feature + stepdefs)
- Dynamic test data loading
- Extraction-based context passing
- Browser + role lifecycle management

The execution plan is the **single orchestration artifact** that describes:

- What scenarios to run  
- In which order  
- Under what roles  
- Whether to open a new browser  
- How test data and extracted data flow between them  

This enables **consistent, repeatable, multi-scenario automation** WITHOUT modifying your existing:

- Playwright spec files  
- Workflow classes  
- Cucumber features  
- Cucumber step definitions  

---

## **2. Folder Structure**

```
<project>/
  execution_plans/
    config/
      config_<flow>.json
    execution_plan_<flow>.json
    test_data/
      <Scenario>.json
    extracted/
      <Scenario>.json

  execution_layer/
    playwright_runner_from_plan.ts
    cucumber_runner_from_plan.js
    scenario_loader.ts
    extraction_engine.ts

  src/
    specs/
      *.spec.ts
    pom/
      pages/
      workflows/
```

---

## **3. Execution Plan JSON**

Generated using:

```
python execution_plan_generator.py --project <project> --config config_<flow>
```

### Example

```json
{
  "chains": [
    {
      "name": "SubscriptionLifecycleFlow",
      "runner": "playwright",
      "browser": "chromium",
      "mode": "short",
      "driver_scenario": "SubscriptionSubmit",
      "data_strategy": "driver_round_robin",
      "scenarios": [
        { "name": "InvestorLogin", "newBrowser": true,  "role": "Investor" },
        { "name": "SubscriptionSubmit", "newBrowser": false, "role": "Investor" },
        { "name": "OpsLogin", "newBrowser": true, "role": "Ops" }
      ]
    }
  ]
}
```

### Key Fields

| Field | Meaning |
|-------|---------|
| `name` | Logical name of execution chain |
| `runner` | `playwright` or `cucumber` |
| `browser` | chromium / firefox / webkit |
| `mode` | short → spec files, long → workflow classes |
| `driver_scenario` | used by data strategy |
| `scenarios[]` | execution list |

---

## **4. Execution Lifecycle**

```
Load execution plan
↓
For each scenario:
    ↓
  Load test data
    ↓
  Load extraction from previous scenario
    ↓
  Create browser context (if newBrowser)
    ↓
  Run scenario (spec/workflow/cucumber)
    ↓
  Extract runtime data
    ↓
  Save extracted/<scenario>.json
    ↓
  Pass extracted data to next scenario
```

This creates **chained, stateful automation** with zero changes to existing code.

---

## **5. Context Flow Across Scenarios**

### Context = Test Data + Extracted Data + Metadata

| Type | Source | Used By |
|------|--------|---------|
| Test Data | test_data/<scenario>.json | Scenario execution |
| Extracted Data | extracted/<prev>.json | Next scenario |
| Role | execution plan | Browser/session handling |
| Browser State | runner | Multi-login flows |
| Metadata | execution plan | Spec/workflow selection |

### Flow Diagram

```
Scenario A
  inputs: test_data/A.json
  outputs: extracted/A.json
       ↓
Scenario B
  inputs: test_data/B.json + extracted/A.json
  outputs: extracted/B.json
       ↓
Scenario C
  ...
```

---

## **6. How Playwright Runner Works**

### Command

```
node execution_layer/playwright_runner_from_plan.js execution_plans/execution_plan_<flow>.json
```

### Behavior

- Reads execution plan  
- For each scenario:
  - Loads test data  
  - Loads previous extracted data  
  - Opens browser if `newBrowser=true`  
  - Executes:
    - **spec mode** → runs `*.spec.ts` using `grep` match on scenario name  
    - **workflow mode** → dynamically loads workflow class + method  
  - Calls extraction engine  
  - Saves extracted/<scenario>.json  

### Zero changes required to:

- existing `.spec.ts` files  
- existing workflow classes  

---

## **7. How Cucumber Runner Works**

### Command

```
node execution_layer/cucumber_runner_from_plan.js execution_plans/execution_plan_<flow>.json
```

### Behavior

- Converts scenario name → tag  
  e.g., `TransferFunds` → `@TransferFunds`
- Executes:
```
npx cucumber-js --tags "@TransferFunds"
```
- Passes context via environment variables:
  - `ROLE`
  - `TESTDATA_JSON`
  - `PREV_EXTRACTED_JSON`
- Extraction engine runs after each scenario  

### No changes required to:

- `.feature` files  
- `*.steps.ts` files  

---

## **8. scenario_loader.ts — Core Compatibility Layer**

This module is what makes the **existing codebase compatible** with the execution plan.

### Responsibilities:

| Function | Purpose |
|---------|----------|
| **runSpecScenario()** | Uses Playwright CLI with `grep` to execute only matching tests |
| **runWorkflowScenario()** | Dynamically loads workflow class and resolves correct method |
| **Fuzzy matching** | Maps scenario names → workflow methods |
| **Dynamic imports** | Works with any folder structure |

### Why Needed?

Because your existing files:

- Use `test()` blocks (not callable from code)
- Workflow classes are not exported as scenario functions
- Workflow method names differ per project

**scenario_loader bridges all of this.**

---

## **9. Extraction Engine**

Runs after every scenario.

### Extracts:

- URL  
- Title  
- Body text  
- Selected DOM attributes  
- Business identifiers (subscriptionId, requestId…)  
- Custom extraction if configured  

### Saved To:

```
execution_plans/extracted/<scenario>.json
```

### Used For:

- Chaining flows  
- Data-driven branching  
- Debugging  
- Reporting  

---

## **10. Test Data Strategy**

Execution plan identifies the driver scenario.

```
driver_scenario = "SubscriptionSubmit"
strategy = "driver_round_robin"
```

Possible strategies:

| Strategy | Meaning |
|----------|---------|
| driver_round_robin | Driver scenario controls data iteration |
| per_scenario | Each scenario uses its own dataset |
| global_dataset | Whole chain uses one data record |

---

## **11. Role & Browser Lifecycle**

### Role

- Automatically assigned based on config or auto-detection  
- Passed to runners & extraction engine  
- Useful for multi-login workflows (Investor → Ops → RM)

### Browser Handling

| Field | Meaning |
|-------|---------|
| `newBrowser: true` | Start new browser context |
| `newBrowser: false` | Continue same session |

Used to simulate:

- Logout → Login transitions  
- Privileged role switching  
- Multi-user workflows  

---

## **12. End-to-End Diagram**

```
              +-----------------------------+
              |   execution_plan.json       |
              +-----------------------------+
                          |
                          v
                 +-------------------+
                 |   Runner (PW/Cuke)|
                 +-------------------+
                     |  test_data
                     |  extracted(prev)
                     v
           +------------------------+
           | Scenario Execution     |
           |  spec / workflow / BDD |
           +------------------------+
                     |
                     | extracted(next)
                     v
           +------------------------+
           | extraction_engine.ts   |
           +------------------------+
                     |
                     v
       execution_plans/extracted/<scenario>.json
```

---

## **13. Key Benefits**

- Zero refactoring of existing test assets  
- Fully declarative plan-driven execution  
- Unified cross-tech execution for Playwright + Cucumber  
- Easy batching & CI orchestration  
- Role-aware & browser-aware chain execution  
- Clean test data + extraction separation  
- Enterprise-ready design  

---

# **End of Document**
