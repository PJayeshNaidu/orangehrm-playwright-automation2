# README_execution_plan_generator.md

# 📘 Execution Plan Generator & Unified Execution Layer  
### (Playwright + Cucumber + Scenario Loader + Extraction Engine)

This document explains:

- ✔ Folder structure  
- ✔ How execution configs work  
- ✔ How to generate execution plans  
- ✔ How Playwright & Cucumber runners execute existing files  
- ✔ How the new `scenario_loader.ts` enables compatibility with your current specs & workflows  
- ✔ How the extraction engine works  
- ✔ Example commands  

This README reflects the **updated runners** that now work **WITHOUT modifying any of your existing files** (specs, workflows, stepdefs, POMs).

---

# 1️⃣ Folder Structure

```
<project>/
  execution_plans/
    config/
      config_<flow>.json
    execution_plan_<flow>.json
    test_data/
      <Scenario1>.json
      <Scenario2>.json
    extracted/
      <Scenario1>.json
      <Scenario2>.json

  execution_layer/
    playwright_runner_from_plan.ts
    cucumber_runner_from_plan.js
    scenario_loader.ts
    extraction_engine.ts

  src/
    specs/
      TransferFunds.spec.ts
      Login.spec.ts
    pom/
      pages/
        Pages.ts
        TransferPage.ts
      workflows/
        TransferfundsWorkflow.ts
        LoginWorkflow.ts
```

This structure lets the runners operate without modifying your existing test artifacts.

---

# 2️⃣ Example Config File  
`<project>/execution_plans/config/config_subscription_lifecycle.json`

```json
{
  "plan_name": "SubscriptionLifecycleFlow",
  "execution_type": "playwright",
  "browser": "chromium",
  "driver_scenario": "SubscriptionSubmit",
  "test_data_strategy": "driver_round_robin",
  "auto_role_detection": true,
  "new_browser_scenarios": ["SubscriptionSubmit"],
  "scenario_chain": [
    "InvestorLogin",
    "SubscriptionSubmit",
    "InvestorLogout",
    "OpsLogin",
    "SubscriptionReviewReject",
    "OpsLogout",
    "InvestorLogin",
    "SubscriptionResubmit",
    "InvestorLogout",
    "OpsLogin",
    "SubscriptionReviewApprove",
    "OpsLogout"
  ],
  "script_type": "short"
}
```

---

# 3️⃣ Generated Output File Example  
`execution_plans/execution_plan_subscription_lifecycle.json`

```json
{
  "chains": [
    {
      "name": "SubscriptionLifecycleFlow",
      "runner": "playwright",
      "browser": "chromium",
      "driver_scenario": "SubscriptionSubmit",
      "data_strategy": "driver_round_robin",
      "mode": "short",
      "scenarios": [
        { "name": "InvestorLogin", "newBrowser": true, "role": "Investor" },
        { "name": "SubscriptionSubmit", "newBrowser": false, "role": "Investor" },
        { "name": "InvestorLogout", "newBrowser": false, "role": "Investor" },
        { "name": "OpsLogin", "newBrowser": true, "role": "Ops" },
        { "name": "SubscriptionReviewReject", "newBrowser": false, "role": "Ops" },
        { "name": "OpsLogout", "newBrowser": false, "role": "Ops" },
        { "name": "InvestorLogin", "newBrowser": true, "role": "Investor" },
        { "name": "SubscriptionResubmit", "newBrowser": false, "role": "Investor" },
        { "name": "InvestorLogout", "newBrowser": false, "role": "Investor" },
        { "name": "OpsLogin", "newBrowser": true, "role": "Ops" },
        { "name": "SubscriptionReviewApprove", "newBrowser": false, "role": "Ops" },
        { "name": "OpsLogout", "newBrowser": false, "role": "Ops" }
      ]
    }
  ]
}
```

---

# 4️⃣ Generating Execution Plans

## ✔ Command

```
python execution_plan_generator.py --project <project_dir> --config <config_name>
```

### Example

```
python execution_plan_generator.py --project banking_app --config config_subscription_lifecycle
```

### What this does:

1. Reads config from:
   ```
   <project>/execution_plans/config/config_subscription_lifecycle.json
   ```
2. Writes:
   ```
   <project>/execution_plans/execution_plan_subscription_lifecycle.json
   ```
3. Creates test data templates:
   ```
   <project>/execution_plans/test_data/<Scenario>.json
   ```
4. No merging needed  
5. Auto-detects roles & browser boundaries  

---

# 5️⃣ How Playwright Runner Works (Using Existing Files)

The runner now supports **your existing test files unchanged**, such as:  
`TransferFunds.spec.ts`, which uses `test.describe()` + `test(...)`.

### ✔ NEW BEHAVIOR  
The runner **executes your spec tests using grep**:

```
grep: "^<ScenarioName>"
```

So if execution plan says "TransferFunds":

- It runs only the matching test inside your spec file.

### Run command:

```
node execution_layer/playwright_runner_from_plan.js execution_plans/execution_plan_subscription_lifecycle.json
```

### What happens:

- Runner loads plan  
- For each scenario:
  - Starts new browser if flagged
  - Loads test data from test_data/<scenario>.json
  - Runs Playwright using grep to filter matching test
  - Calls extraction engine → writes extracted/<scenario>.json  

No changes needed in your existing specs.

---

# 6️⃣ How Workflow Mode Works (Existing Workflow Classes)

Your current workflow class (example `TransferfundsWorkflow.ts`) already works:

- Runner dynamically imports workflow file  
- Locates class by name  
- Locates method whose name *fuzzy matches* scenarioName  
- Calls method with test data

No need to modify workflow classes.

---

# 7️⃣ Cucumber Runner Usage

```
node execution_layer/cucumber_runner_from_plan.js execution_plans/execution_plan_subscription_lifecycle.json
```

### What happens:

- Runner loads execution plan  
- Converts scenarioName → tag  
  (e.g., `TransferFunds` → `@TransferFunds`)
- Cucumber executes only that scenario  
- Extraction engine runs after each scenario  

No need to modify stepdefs or feature files.

---

# 8️⃣ scenario_loader.ts — The Compatibility Layer

This module allows runners to use existing Playwright specs & workflows **without modification**.

### Responsibilities:

- **Short mode:** calls Playwright CLI with grep filter  
- **Long mode:** loads workflow classes dynamically  
- Maps scenarioName → workflow method based on fuzzy matching  

### Short mode call:

```ts
await runSpecScenario({
  scenarioName: scen.name,
  projectRoot,
});
```

### Long mode call:

```ts
await runWorkflowScenario({
  scenarioName: scen.name,
  projectRoot,
  page,
  testData,
});
```

---

# 9️⃣ Extraction Engine

Activated automatically by both runners.

Writes results into:

```
execution_plans/extracted/<scenario>.json
```

Includes:

- URL
- Page title
- Visible text
- Test data used
- Extracted identifiers
- Timestamp
- Role

Data can be reused for chaining scenarios.

---

# 🔟 Test Data Files

Auto-generated under:

```
execution_plans/test_data/<Scenario>.json
```

### Example:

```json
{
  "plan": "SubscriptionLifecycleFlow",
  "scenario": "SubscriptionSubmit",
  "inputs": {},
  "expected": {},
  "runtime": {}
}
```

You may edit them to drive dynamic values.

---

# 🔟.5 Execution Flow Diagram

```mermaid
flowchart TD
    A[config_*.json] --> B(execution_plan_generator.py)
    B --> C[execution_plan_*.json]
    C --> D(playwright_runner_from_plan.ts)
    C --> E(cucumber_runner_from_plan.js)
    D --> F(scenario_loader.ts)
    E --> F
    F --> G(extraction_engine.ts)
    G --> H[/extracted data/]
```

---

# 1️⃣1️⃣ Key Benefits of Updated Runners

- Zero changes to existing:
  - specs
  - workflows
  - stepdefs
  - POMs  
- Dynamic discovery & execution  
- Grep-based Playwright execution  
- Workflow auto-binding  
- Unified data/extraction architecture  
- Full compatibility with Cucumber & Playwright  
- CI/CD ready  

---

# 1️⃣2️⃣ Support

For enhancements, multi-plan runners, batch execution, or CI pipeline integration, contact your MSS Automation Platform team.

---

**End of README**  
