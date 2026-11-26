# README_cucumber_runner_from_plan.md

# 🥒 Cucumber Runner From Plan — Documentation  
This document explains how the **Cucumber execution runner** works, how it consumes an **execution plan**, how it maps scenarios to feature tags, and how it integrates with the **extraction engine**.

Runner file reference:  
**execution_layer/cucumber_runner_from_plan.js**

---

# 1️⃣ Purpose

The **Cucumber Runner From Plan** enables orchestrated, ordered execution of Cucumber scenarios using a *single execution plan JSON*.  
It does **not** require any changes to:

- Existing Feature files  
- Existing Step Definition files  
- Page Objects  

The runner adds:

- Scenario ordering  
- Role context  
- Extraction of runtime data  
- Integration with multi-scenario execution chains  

---

# 2️⃣ Where the Runner Lives

```
<project>/
  execution_layer/
    cucumber_runner_from_plan.js
    extraction_engine.ts
```

---

# 3️⃣ Execution Plan Input

The runner expects a generated file:

```
<project>/execution_plans/execution_plan_<flow>.json
```

Example snippet:

```json
{
  "chains": [
    {
      "name": "TransferFundsFlow",
      "runner": "cucumber",
      "scenarios": [
        { "name": "InvestorLogin", "role": "Investor" },
        { "name": "TransferFunds", "role": "Investor" },
        { "name": "OpsApprove",   "role": "Ops" }
      ]
    }
  ]
}
```

---

# 4️⃣ How the Runner Works

## Step-by-step behavior

### **1. Load Execution Plan**

```js
const plan = JSON.parse(fs.readFileSync(planPath, "utf8"));
const chain = plan.chains[0];
```

### **2. Prepare extraction folder**

All runtime outputs are written into:

```
execution_plans/extracted/<Scenario>.json
```

### **3. For each scenario:**

#### ✔ Compute Cucumber Tag  
The runner automatically converts scenario names into tags:

```
Scenario Name: "TransferFunds"
Tag used: "@TransferFunds"
```

Tag generation function:

```js
function toTag(s) {
  return "@" + s.replace(/[^A-Za-z0-9]/g, "");
}
```

#### ✔ Execute matching Cucumber scenario

```bash
npx cucumber-js --tags "@TransferFunds"
```

This works even if scenarios are spread across multiple `.feature` files.

#### ✔ Inject runtime context

The runner provides scenario **role** to the step definitions via environment variables:

```
ROLE=Investor
```

Your step files can access this using:

```ts
process.env.ROLE
```

#### ✔ Perform runtime extraction  
After the scenario completes:

```ts
const extracted = await extractScenarioData({
  cucumber: true,
  scenarioName: scen.name,
  role: scen.role
});
```

This extraction is written into:

```
execution_plans/extracted/<ScenarioName>.json
```

---

# 5️⃣ Running the Cucumber Runner

## CLI Usage

```
node execution_layer/cucumber_runner_from_plan.js <path_to_execution_plan.json>
```

### Example

```
node execution_layer/cucumber_runner_from_plan.js   execution_plans/execution_plan_TransferFundsFlow.json
```

---

# 6️⃣ Passing Context Between Scenarios

The Cucumber runner supports **chained execution**, meaning:

- Scenario B receives the extracted output of Scenario A  
- Scenario C receives output of Scenario B  
- …and so on

Flow Example:

```
InvestorLogin → TransferFunds → OpsApprove
```

Produces:

```
extracted/InvestorLogin.json
extracted/TransferFunds.json
extracted/OpsApprove.json
```

This enables:

- Multi-user approval flows  
- Role switching  
- Carrying business keys between steps  
- Replaying identifiers for downstream scenarios  

---

# 7️⃣ Requirements for Feature Files

### ✔ Scenarios must contain tags  
Example:

```
@TransferFunds
Scenario: Transfer funds between accounts
```

### ✔ Names should match execution plan scenario names  
The runner will filter using the tag version of names.

---

# 8️⃣ Integration With Extraction Engine

Extraction engine captures:

- URL  
- Page content  
- Titles  
- Business identifiers  
- DOM attributes  
- Custom extraction rules  

Extraction outputs become:

```
execution_plans/extracted/<Scenario>.json
```

These are automatically read by the next scenario.

---

# 9️⃣ Error Handling

The runner stops if:

- Execution plan path is missing  
- No tag matches the scenario  
- Extraction engine fails  

But continues through scenarios unless explicitly configured to stop.

---

# 🔟 Benefits of This Architecture

- No changes needed to existing Feature/Step files  
- Run ordered flows instead of independent Cucumber scenarios  
- Supports multi-role, multi-browser workflows  
- Centralized extraction and context passing  
- Perfect for enterprise applications requiring stage-based flows  

---

# 1️⃣1️⃣ Example End-to-End Flow

Given execution plan:

```
InvestorLogin → StartSubscription → OpsReview → RMApproval
```

The runner executes:

```
npx cucumber-js --tags "@InvestorLogin"
npx cucumber-js --tags "@StartSubscription"
npx cucumber-js --tags "@OpsReview"
npx cucumber-js --tags "@RMApproval"
```

Each step produces:

```
extracted/InvestorLogin.json
extracted/StartSubscription.json
...
```

These files then feed into subsequent scenarios.

---

# **End of File**
