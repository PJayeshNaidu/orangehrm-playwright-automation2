import fs from "fs";
import path from "path";
import { firefox, chromium, webkit, Browser, Page, BrowserType } from "playwright";

import { runWorkflowScenario } from "../core/scenario_loader";
import { loadScenarioTestData } from "../core/testdata-loader";

/* -----------------------------
   Types (match execution plan)
------------------------------*/

interface PlanScenario {
  name: string;
  tag?: string;
  newBrowser?: boolean;
  role?: string;
}

interface ExecutionChain {
  name: string;
  browser?: string;
  baseUrl?: string;
  driver_scenario?: string;
  data_strategy?: string;
  scenarios: PlanScenario[];
}

interface ExecutionPlan {
  chains: ExecutionChain[];
}

/* -----------------------------
   Runner
------------------------------*/

async function runPlan(planPath: string) {
  if (!fs.existsSync(planPath)) {
    throw new Error(`Execution plan not found: ${planPath}`);
  }

  const plan: ExecutionPlan = JSON.parse(
    fs.readFileSync(planPath, "utf-8")
  );

  if (!plan.chains || plan.chains.length === 0) {
    console.error("❌ Invalid execution plan structure:", plan);
    throw new Error("Invalid execution plan: chains missing");
  }

  // PoC: execute first chain only
  const chain = plan.chains[0];

  if (!Array.isArray(chain.scenarios)) {
    throw new Error("Invalid execution chain: scenarios missing");
  }

  console.log(`🚀 Executing Playwright plan (Option A): ${chain.name}`);
  console.log(`➡ Mode = workflow`);
  console.log(`➡ Scenarios = ${chain.scenarios.length}`);
  console.log(`➡ Browser = ${chain.browser ?? "firefox"}`);

  // ------------------------------------
  // Resolve & EXPORT project root
  // ------------------------------------
  const projectRoot = path.dirname(path.dirname(planPath));
  process.env.PROJECT_ROOT = projectRoot;

  console.log(`📌 PROJECT_ROOT = ${projectRoot}`);

  /* -----------------------------
     Browser lifecycle (chain-wide)
  ------------------------------*/

  // Select browser based on execution plan
  const browserType = chain.browser?.toLowerCase() ?? "firefox";
  let browserLauncher: BrowserType;
  
  switch (browserType) {
    case "firefox":
      browserLauncher = firefox;
      break;
    case "webkit":
    case "safari":
      browserLauncher = webkit;
      break;
    default:
      browserLauncher = firefox;
  }

  const browser: Browser = await browserLauncher.launch({ 
    headless: false,
    slowMo: 100,  // Slight slowdown for visibility
    args: browserType === "firefox" 
      ? ["--start-maximized"] 
      : []  // chromium doesn't support --start-maximized the same way
  });
  console.log(`🆕 Browser created: ${browserType}`);

  // Create context - use null viewport for maximized window
  const context = await browser.newContext({
    viewport: null  // This allows the browser to use full window size
  });
  const page: Page = await context.newPage();

  // Ensure BASE_URL is set for page object navigation
  let baseUrl = chain.baseUrl || process.env.BASE_URL;
  
  // Auto-fix HTTP to HTTPS for staging/production URLs
  if (baseUrl && baseUrl.startsWith("http://") && baseUrl.includes("staging")) {
    baseUrl = baseUrl.replace("http://", "https://");
    console.log(`⚠️ Auto-corrected BASE_URL to HTTPS: ${baseUrl}`);
  }
  
  process.env.BASE_URL = baseUrl;
  
  if (baseUrl) {
    console.log(`🌐 Navigating to base URL: ${baseUrl}`);
    await page.goto(baseUrl, { waitUntil: "domcontentloaded" });
    await page.waitForLoadState("networkidle", { timeout: 8000 }).catch(() => {
      console.log("⚠️ Network idle timeout on initial load, proceeding anyway");
    });
    console.log(`📍 Current URL after navigation: ${page.url()}`);
  }

  /* -----------------------------
     Chain-level data accumulator
  ------------------------------*/

  let chainData: any = {};

  /* -----------------------------
     Execute scenarios sequentially
  ------------------------------*/

  for (const scenario of chain.scenarios) {
    console.log(`\n▶ Running scenario: ${scenario.name}`);
    console.log(`   ↳ data variant: default`);

    // ------------------------------------
    // Load scenario test data (CORRECTLY)
    // ------------------------------------
    const scenarioData = loadScenarioTestData(
      scenario.name
    );

    // Mask secrets in logs
    const safeLog = { ...scenarioData };
    if (safeLog.password) safeLog.password = "***MASKED***";

    console.log("🧪 Loaded test data:", safeLog);

    // Accumulate across chain
    chainData = {
      ...chainData,
      ...scenarioData
    };

    await runWorkflowScenario({
      scenarioName: scenario.name,
      projectRoot,
      page,
      testData: chainData
    });

    // Wait for page to fully load after each scenario (e.g. post sign-in redirect)
    console.log("⏳ Waiting for page to stabilize after scenario...");
    await page.waitForLoadState("domcontentloaded", { timeout: 8000 }).catch(() => {
      console.log("⚠️ domcontentloaded timeout, proceeding anyway");
    });
    await page.waitForLoadState("networkidle", { timeout: 7000 }).catch(() => {
      console.log("⚠️ Network idle timeout (7s), proceeding anyway");
    });
    console.log(`📍 Current URL after scenario: ${page.url()}`);
  }

  /* -----------------------------
     Cleanup
  ------------------------------*/
  await browser.close();
}

/* -----------------------------
   CLI entry
------------------------------*/

async function main() {
  const planPath = process.argv[2];

  if (!planPath) {
    console.error(
      "❌ Usage: npx ts-node playwright_runner_from_plan.ts <execution_plan.json>"
    );
    process.exit(1);
  }

  try {
    await runPlan(planPath);
  } catch (err) {
    console.error("❌ Playwright Runner Failed:", err);
    process.exit(1);
  }
}

main();
