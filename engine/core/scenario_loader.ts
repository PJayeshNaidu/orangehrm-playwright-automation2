// <repo-root>/engine/core/scenario_loader.ts

import path from "path";
import fs from "fs";
import { spawnSync } from "child_process";
import type { Page } from "playwright";

/* ----------------------------------------------------
 * CommonJS require declaration (IMPORTANT)
 * ---------------------------------------------------- */
/* eslint-disable @typescript-eslint/no-var-requires */
declare const require: NodeRequire;

/* ----------------------------------------------------
 * PROJECT ROOT DETECTION
 * ---------------------------------------------------- */
function isValidProjectRoot(dir: string): boolean {
  return (
    fs.existsSync(path.join(dir, "src", "pom", "pages")) &&
    (
      fs.existsSync(path.join(dir, "execution_plans")) ||
      fs.existsSync(path.join(dir, "testdata")) ||
      fs.existsSync(path.join(dir, "src", "pom", "workflows"))
    )
  );
}

export function resolveProjectRoot(startPath: string): string {
  let current = startPath;

  while (true) {
    if (isValidProjectRoot(current)) return current;

    const parent = path.dirname(current);
    if (parent === current) break;
    current = parent;
  }

  throw new Error(
    `❌ Unable to resolve <project-root> from: ${startPath}\n` +
      `Expected folders: src/pom/pages, src/features, src/steps`
  );
}

function logBanner(msg: string) {
  console.log("\n" + "─".repeat(70));
  console.log("▶ " + msg);
  console.log("─".repeat(70));
}

/* ----------------------------------------------------
 * MODE 1 — SPEC MODE
 * ---------------------------------------------------- */
export async function runSpecScenario({
  scenarioName,
  projectRoot,
}: {
  scenarioName: string;
  projectRoot: string;
}) {
  logBanner(`Spec Execution | ${scenarioName}`);

  const result = spawnSync(
    "npx",
    ["playwright", "test", "--grep", `^${scenarioName}`],
    {
      cwd: projectRoot,
      stdio: "inherit",
      shell: true, // REQUIRED for Windows
    }
  );

  if (result.status !== 0) {
    throw new Error(`❌ Spec execution failed for scenario ${scenarioName}`);
  }

  console.log(`✅ Spec mode scenario completed: ${scenarioName}`);
}

/* ----------------------------------------------------
 * MODE 2 — WORKFLOW MODE (POM → Workflows)
 * ---------------------------------------------------- */
export async function runWorkflowScenario({
  scenarioName,
  projectRoot,
  page,
  testData,
}: {
  scenarioName: string;
  projectRoot: string;
  page: Page;
  testData: any;
}) {
  logBanner(`Workflow Execution | ${scenarioName}`);

  const workflowsDir = path.resolve(projectRoot, "src", "pom", "workflows");
  if (!fs.existsSync(workflowsDir)) {
    throw new Error(`❌ Workflows folder missing: ${workflowsDir}`);
  }

  // LoginToApp_Scenario1 → LoginToApp
  const logicalScenario = scenarioName.replace(/_Scenario\d+$/, "");
  const wfFile = path.resolve(
    workflowsDir,
    `${logicalScenario}Workflow.ts`
  );

  if (!fs.existsSync(wfFile)) {
    throw new Error(`❌ Workflow file missing: ${wfFile}`);
  }

  console.log(`📄 Loading workflow: ${wfFile}`);

  // Load workflow via CommonJS require (ts-node compatible)
  const workflowModule = require(wfFile);
  const WorkflowClass =
    workflowModule.default ??
    workflowModule[Object.keys(workflowModule)[0]];

  if (!WorkflowClass) {
    throw new Error(`❌ Workflow class not found in ${wfFile}`);
  }

  /* --------------------------------------------------
   * Load Pages dynamically (ABSOLUTE PATH — FIX)
   * -------------------------------------------------- */
  const pagesFile = path.resolve(
    projectRoot,
    "src",
    "pom",
    "pages",
    "Pages.ts"
  );

  if (!fs.existsSync(pagesFile)) {
    throw new Error(`❌ Pages.ts not found at: ${pagesFile}`);
  }

  const pagesModule = require(pagesFile);
  const PagesClass =
    pagesModule.Pages ??
    pagesModule.default ??
    pagesModule[Object.keys(pagesModule)[0]];

  if (!PagesClass) {
    throw new Error(`❌ Pages class not found in ${pagesFile}`);
  }

  const pages = new PagesClass(page, projectRoot);
  const workflow = new WorkflowClass(pages);

  /* --------------------------------------------------
   * Execute workflow
   * -------------------------------------------------- */
  if (typeof workflow.executeScenario === "function") {
    console.log(
      `🚀 Executing workflow: ${WorkflowClass.name}.executeScenario(${scenarioName})`
    );
    await workflow.executeScenario(scenarioName, testData);
  } else if (typeof workflow.execute === "function") {
    console.log(`🚀 Executing workflow: ${WorkflowClass.name}.execute()`);
    await workflow.execute(testData);
  } else {
    throw new Error(
      `❌ Workflow class ${WorkflowClass.name} must implement execute() or executeScenario()`
    );
  }

  console.log(`✅ Workflow scenario completed`);
}
