import {
  Before,
  BeforeAll,
  AfterAll,
  setDefaultTimeout,
  setWorldConstructor,
  ITestCaseHookParameter
} from "@cucumber/cucumber";

import {
  firefox,
  chromium,
  Browser,
  BrowserContext,
  Page
} from "@playwright/test";

import { TestWorld } from "./world";
import { Pages } from "../../pages/Pages";

declare global {
  var rootDir: string | undefined;
  var testDataDir: string | undefined;
}


/*
// ✅ Testdata loaders
import { loadScenarioTestData } from "../../../../engine/core/testdata-loader";
import { 
  populateInlineTestData, 
  extractExampleParameters,
  TestDataWorld 
} from "../../../../engine/core/testdata-loader-inline";

setDefaultTimeout(60 * 1000);
*/


// --------------------------------------------------
// Chain-scoped shared objects
// --------------------------------------------------
let sharedBrowser: Browser | null = null;
let sharedContext: BrowserContext | null = null;
let sharedPage: Page | null = null;
let sharedPages: Pages | null = null;

let chainTags: string[] = [];
let chainIndex = 0;


/*
if (process.env.CHAIN_TAGS) {
  try {
    chainTags = JSON.parse(process.env.CHAIN_TAGS);
    console.log("Scenario chain: ", chainTags.join(" -> "));
  } catch {
    chainTags = [];
  }
}
*/



// --------------------------------------------------
// BEFORE EACH SCENARIO
// --------------------------------------------------
/*
Before(async function (this: TestWorld, scenario: ITestCaseHookParameter) {

  if (!global.rootDir) {
    global.rootDir = process.cwd();
  }
  if (!global.testDataDir) {
    global.testDataDir = process.cwd();
  }

  const scenarioTags = scenario.pickle.tags.map(t => t.name);

  if (chainTags.length > 0) {
    const expectedTag = chainTags[chainIndex];

    if (!scenarioTags.includes(expectedTag)) {
      return "skipped";
    }

    console.log("Running chain step: ", expectedTag);

    chainIndex++;
  }

  //const baseUrl = process.env.BASE_URL;
  const baseUrl = "localhost:3000";
  if (!baseUrl) {
    throw new Error("❌ BASE_URL environment variable is not set");
  }

  // ------------------------------------------------
  // OPTION A: Browser is created ONCE per chain
  // ------------------------------------------------
  if (!sharedBrowser) {
    sharedBrowser = await firefox.launch({ headless: false });
    sharedContext = await sharedBrowser.newContext();
    sharedPage = await sharedContext.newPage();

    console.log("🆕 Browser launched for execution chain");

    // Navigate ONLY ONCE (chain start)
    await sharedPage.goto(baseUrl, {
      waitUntil: "domcontentloaded",
      timeout: 30000
    });

    // Brief wait for initial render (faster than networkidle)
    await sharedPage.waitForTimeout(1500);
    console.log("✅ Page loaded and ready");
  }

  // ------------------------------------------------
  // Initialize Pages ONCE per chain (not per scenario)
  // ------------------------------------------------
  if (!sharedPages) {
    sharedPages = new Pages(sharedPage!);
  }

  // ------------------------------------------------
  // Attach shared objects to World
  // ------------------------------------------------
  this.setPage(sharedPage!);
  this.setPages(sharedPages);

  // ------------------------------------------------
  // ✅ Derive execution-plan scenario ID from tag
  // We want the logical scenario tag like @LoginToApp_Scenario1,
  // not feature-level tags such as @CHAIN_... or @DRIVER_...
  // ------------------------------------------------
  const scenarioTag = scenario.pickle.tags
    .map(t => t.name)
    .find(t => /_Scenario\d+$/.test(t));

  if (!scenarioTag) {
    const allTags = scenario.pickle.tags.map(t => t.name).join(", ");
    throw new Error(
      `❌ No execution scenario tag (e.g. @LoginToApp_Scenario1) found for: ${scenario.pickle.name}. Tags: [${allTags}]`
    );
  }

  const executionScenarioId = scenarioTag.substring(1); // remove '@'
this.setScenarioName(executionScenarioId);

// ------------------------------------------------
// ✅ Load test data with INLINE mode support
// 
// Priority:
// 1. INLINE MODE: Extract values from Examples table directly
// 2. CHAIN DATA: Accumulated data from runner (split-testdata mode)
// 3. PER-SCENARIO: Load from individual JSON files
//
// Detection: If header name === cell value, it's split mode (key names)
//            If header name !== cell value, it's inline mode (actual values)
// ------------------------------------------------
let testData: Record<string, any> = {};
let isInlineMode = false;

// Check if running in inline mode (Examples have actual values, not key names)
// In inline mode, we extract parameters from the Gherkin pickle
const exampleParams = extractExampleParameters(
  scenario.pickle,
  (scenario as any).gherkinDocument
);

// Detect mode by comparing header names with cell values
// If they're the same (e.g., header="devuser", value="devuser"), it's split mode
// If they're different (e.g., header="devuser", value="sesha"), it's inline mode
if (Object.keys(exampleParams).length > 0) {
  // Count how many values match their header names
  let matchCount = 0;
  let totalCount = 0;
  
  for (const [header, value] of Object.entries(exampleParams)) {
    totalCount++;
    // Check if value equals header (split mode indicator)
    // Also check for <header> pattern which indicates unresolved placeholder
    if (value === header || value === `<${header}>`) {
      matchCount++;
    }
  }
  
  // If more than half the values match their headers, it's split mode
  // (allows for some inline values mixed with keys)
  isInlineMode = matchCount < totalCount / 2;
  
  if (isInlineMode) {
    // Inline mode: use the example params as actual values
    testData = { ...exampleParams };
    
    // Also merge any chain data as base
    if (process.env.CHAIN_TEST_DATA) {
      const chainData = JSON.parse(process.env.CHAIN_TEST_DATA);
      testData = { ...chainData, ...testData };
    }
    
    console.log(
      `🧪 [Cucumber] INLINE mode detected - Examples contain actual values:`,
      Object.keys(exampleParams)
    );
  } else {
    // Split mode: values are key names, load from JSON
    console.log(
      `🧪 [Cucumber] SPLIT mode detected - Examples contain key names:`,
      Object.keys(exampleParams)
    );
    
    if (process.env.CHAIN_TEST_DATA) {
      testData = JSON.parse(process.env.CHAIN_TEST_DATA);
    } else {
      testData = loadScenarioTestData(executionScenarioId);
    }
    
    console.log(
      `🧪 [Cucumber] Loaded test data keys:`,
      Object.keys(testData || {})
    );
  }
} else if (process.env.CHAIN_TEST_DATA) {
  // Use accumulated chain data (set by cucumber runner) for split-testdata mode
  testData = JSON.parse(process.env.CHAIN_TEST_DATA);
  console.log(
    `🧪 [Cucumber] Using accumulated chain test data:`,
    Object.keys(testData)
  );
} else {
  // Fallback: load per-scenario (for standalone execution)
  testData = loadScenarioTestData(executionScenarioId);
  console.log(
    `🧪 [Cucumber] Loaded test data for ${executionScenarioId}:`,
    Object.keys(testData || {})
  );
}

// Mark inline mode on world if applicable
(this as any).inlineMode = isInlineMode;

this.setTestData(testData);



});

*/

// --------------------------------------------------
// AFTER ALL SCENARIOS (CHAIN END)
// --------------------------------------------------
AfterAll(async function () {
  if (sharedContext) {
    await sharedContext.close();
    sharedContext = null;
  }

  if (sharedBrowser) {
    await sharedBrowser.close();
    sharedBrowser = null;
  }


  sharedPage = null;
  sharedPages = null;

  console.log("🏁 Browser closed after execution chain");
});