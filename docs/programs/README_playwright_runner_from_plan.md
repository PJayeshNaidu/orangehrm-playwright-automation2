# README_playwright_runner_from_plan.md

# 🎭 Playwright Runner From Plan — Documentation

This document explains how the **Playwright execution runner** works, how it consumes an **execution plan**, how it executes scenarios in order, and how it integrates with the **scenario loader** and **extraction engine**.

Runner source file reference:  
**execution_layer/playwright_runner_from_plan.ts**

---

# 1️⃣ Purpose

The Playwright runner allows execution of **multi-scenario business flows** driven entirely by an execution plan.

It supports:

- **Spec Mode** → running existing Playwright `.spec.ts` tests (via grep filtering)
- **Workflow Mode** → running workflow classes programmatically
- **Test data loading** per scenario
- **Extraction-based context passing** to next scenarios
- **Role-based execution context**
- **Browser lifecycle management** (`newBrowser = true`)

And requires **zero changes** to your existing:

- Spec files  
- Workflow classes  
- Page objects  

---

# 2️⃣ Expected Folder Structure

```
<project>/
  execution_plans/
    config/
    execution_plan_<flow>.json
    test_data/
    extracted/

  execution_layer/
    playwright_runner_from_plan.ts
    scenario_loader.ts
    extraction_engine.ts

  src/
    specs/
    pom/
      pages/
      workflows/
```

---

# 3️⃣ Execution Plan Input

Example:

```json
{
  "chains": [
    {
      "name": "TransferFundsFlow",
      "runner": "playwright",
      "browser": "chromium",
      "mode": "short",
      "scenarios": [
        { "name": "Login", "newBrowser": true, "role": "Investor" },
        { "name": "TransferFunds", "newBrowser": false, "role": "Investor" }
      ]
    }
  ]
}
```

The runner reads and executes these scenarios in order.

---

# 4️⃣ How the Runner Works

## Step 1 — Load Execution Plan

```ts
const plan = JSON.parse(fs.readFileSync(planPath, "utf8"));
const chain = plan.chains[0];
```

## Step 2 — Setup Paths

- Root project directory  
- test_data folder  
- extracted folder  

## Step 3 — Sequential Scenario Execution

For each scenario:

---

## 🔹 A. Browser Lifecycle Management

```ts
if (!browser || scen.newBrowser) {
  browser = await getBrowserEngine(chain.browser);
  const ctx = await browser.newContext();
  page = await ctx.newPage();
}
```

Used to support:

- Role switching  
- Clearing session  
- Fresh browser context for isolated steps  

---

## 🔹 B. Load Test Data

```ts
const testData = loadTestData(planDir, scenarioName);
```

From:

```
execution_plans/test_data/<Scenario>.json
```

---

## 🔹 C. Execute Scenario (Spec or Workflow Mode)

### **Spec Mode (`mode = "short"`)**

```ts
await runSpecScenario({
  scenarioName,
  projectRoot,
});
```

This internally runs:

```
npx playwright test --grep "^<ScenarioName>"
```

Your existing `.spec.ts` files require **no modification**.

---

### **Workflow Mode (`mode = "long"`)**

```ts
await runWorkflowScenario({
  scenarioName,
  projectRoot,
  page,
  testData,
});
```

The scenario loader:

- Dynamically loads workflow file  
- Instantiates workflow class  
- Locates matching method  
- Calls it with `await workflow.method(testData)`  

No change required to existing workflow class methods.

---

## 🔹 D. Extract Runtime Data

```ts
const extracted = await extractScenarioData({
  page,
  scenarioName,
  role: scen.role,
  testData,
});
```

Output file:

```
execution_plans/extracted/<Scenario>.json
```

Extraction includes:

- URL  
- Titles  
- Business identifiers  
- DOM-based data  
- Contextual debug data  

This becomes input for the next scenario.

---

# 5️⃣ Context Flow Across Scenarios

Context = **Test Data + Extracted Data + Role + Browser State**

```
Scenario A →
    test_data/A.json
    extracted/A.json
Scenario B →
    test_data/B.json + extracted/A.json
Scenario C →
    test_data/C.json + extracted/B.json
```

This enables:

- Multi-step chained automation  
- Multi-role workflows  
- Approvals & verification flows  
- State-aware logic  

---

# 6️⃣ Runner CLI Usage

Run using Node:

```
node execution_layer/playwright_runner_from_plan.js execution_plans/execution_plan_<flow>.json
```

Example:

```
node execution_layer/playwright_runner_from_plan.js   execution_plans/execution_plan_TransferFundsFlow.json
```

---

# 7️⃣ Requirements for Test Assets

### ✔ Spec files  
No changes needed; they are called via grep match.

### ✔ Workflow classes  
No changes needed; scenario_loader resolves methods automatically.

### ✔ Page Objects  
Work normally with Playwright’s Page object.

---

# 8️⃣ Integration With scenario_loader.ts

The runner delegates execution to:

- **runSpecScenario()**  
- **runWorkflowScenario()**

This helper identifies:

- Correct spec file  
- Correct workflow class  
- Correct workflow method  

---

# 9️⃣ Integration With extraction_engine.ts

After each scenario, extraction provides:

- Business IDs  
- Navigation/location/state info  
- Debug context  
- Runtime data for downstream scenarios  

---

# 🔟 Benefits

- Full backward compatibility  
- Centralized orchestration logic  
- Multi-scenario chaining  
- Data-driven & extraction-driven automation  
- Role-aware execution  
- Consistent browser lifecycle control  
- Perfect for enterprise workflows  

---

# **End of File**
