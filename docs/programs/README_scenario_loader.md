# README_scenario_loader.md

# 🎬 Scenario Loader — Design & Usage Guide  
*(For Playwright + Workflow Hybrid Execution)*

This document explains how **`scenario_loader.ts`** works, how it enables **backward compatibility** with all your existing Playwright specs and workflow classes, and how it is used by both:

- **playwright_runner_from_plan.ts**
- **execution_plan.json**

Uploaded file reference:  
📄 `scenario_loader.ts` (provided by user)

---

# 1️⃣ Purpose of the Scenario Loader

`scenario_loader.ts` is the **adapter layer** that allows the execution engine to run **existing test assets with no modifications**, regardless of whether they are:

- Playwright `test()`-style specs  
- Workflow-based POM automation classes  
- Mixed or legacy test structures  

It ensures that the execution engine can trigger *any scenario name* from the execution plan and resolve it to:

- A Playwright spec test, or  
- A workflow method  

This enables **unified orchestration** of complex multi-scenario flows.

---

# 2️⃣ Responsibilities of the Scenario Loader

| Responsibility | Description |
|----------------|-------------|
| **Spec Mode Execution** | Run `.spec.ts` tests using Playwright CLI `grep` filters |
| **Workflow Mode Execution** | Dynamically import workflow classes and call the correct method |
| **Scenario Name Resolution** | Fuzzy-match scenario names → spec titles or workflow method names |
| **Zero-Modifications Compatibility** | Works with existing code exactly as written |
| **Abstraction Layer** | Runners decide *what* to run; loader decides *how* to run it |

---

# 3️⃣ Spec Mode Execution (Short Mode)

Spec mode is triggered when:

```
"mode": "short"
```

in the execution plan.

### ✔ What Spec Mode Does

1. Locates:

```
<project>/src/specs/
```

2. Calls Playwright CLI programmatically.
3. Applies a **grep filter** using the scenario name:

```
grep: "^<ScenarioName>"
```

Example:

```ts
await runCLI({
    testDir: "src/specs",
    grep: new RegExp("^" + scenarioName)
});
```

### 🎉 Benefits

- Existing `.spec.ts` files **remain untouched**  
- Multiple tests may exist, only the matching one is executed  
- Fully compatible with your current TransferFunds, Login, etc. specs  

---

# 4️⃣ Workflow Mode Execution (Long Mode)

Triggered when:

```
"mode": "long"
```

### ✔ Workflow Resolution Steps

1. Determine the workflow file path from the scenario name:

```
<project>/pom/workflows/<ScenarioName>Workflow.ts
```

2. Dynamically import the workflow module:

```ts
const workflowModule = await import(wfFile);
```

3. Identify the workflow class (first exported class):

```ts
const WorkflowClass = workflowModule[className];
```

4. Create workflow instance:

```ts
const wf = new WorkflowClass(pages);
```

5. Fuzzy-match scenario name to workflow method:

```ts
const method = Object.getOwnPropertyNames(WorkflowClass.prototype)
    .find(n => n.toLowerCase().includes(scenarioName.toLowerCase()));
```

6. Invoke the workflow:

```ts
await wf[method](testData);
```

---

# 5️⃣ How Scenario Loader Enables Hybrid Execution

| Scenario Type | How Loader Handles It |
|---------------|------------------------|
| **Existing Playwright Test** | Run via Playwright CLI `grep` |
| **Workflow Automation Step** | Dynamically call method on workflow class |
| **Mixed Flows** | You can mix spec-mode and workflow-mode scenarios in one execution plan |

This makes it possible to run flows like:

```
Login (spec) → CreateOrder (workflow) → ValidateOrder (spec)
```

Automatically, without rewriting tests.

---

# 6️⃣ Data Flow Through the Loader

Inputs:

- `scenarioName`
- `testData`
- `page` (workflow mode)
- `projectRoot`
- `mode` (spec or workflow)

Outputs:

- One executed scenario
- Control returns to runner
- Runner triggers extraction  
- Runner proceeds to next scenario

---

# 7️⃣ Relationship to Runners

### Playwright Runner:

- Determines mode (`short`/`long`)  
- Calls correct loader function  
- Orchestrates browser lifecycle  
- Orchestrates context passing + extraction  

### Cucumber Runner:

- Does *not* use scenario loader  
- Uses tags instead  

---

# 8️⃣ Contextual Execution Model

Scenario Loader does **not** move context itself—  
but it allows the runner to:

- Inject test data  
- Pass previous extracted data  
- Pass role  
- Pass browser state  

Which workflows or underlying page methods may use.

---

# 9️⃣ Benefits of Scenario Loader Architecture

| Benefit | Description |
|---------|-------------|
| **Backward Compatible** | No changes to existing code |
| **Future-Proof** | Easily supports new scenario types later |
| **Flexible** | Works for Playwright specs and workflow automation |
| **Clean Separation** | Loader executes; runner orchestrates |
| **Enterprise Ready** | Supports long scenario chains and multi-role flows |

---

# 🔟 Example Execution

Given execution plan:

```
Login → TransferFunds → Logout
```

Depending on mode:

### Login → spec mode  
Loader executes:

```
grep "^Login"
```

### TransferFunds → workflow mode  
Loader executes:

```
Import TransferFundsWorkflow
Call matching method (e.g., TestScenario_1)
```

### Logout → spec mode  
Loader executes:

```
grep "^Logout"
```

---

# **End of File**
