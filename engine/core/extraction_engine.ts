// <repo-root>/engine/core/extraction_engine.ts

import { Page } from "playwright";

/**
 * extractScenarioData()
 * Fully generic extraction engine used in both
 * - Playwright workflow execution
 * - Cucumber step execution
 */
export async function extractScenarioData({
  scenarioName,
  role,
  testData,
  page,
  cucumber = false
}: {
  scenarioName: string;
  role?: string;
  testData?: any;
  page?: Page;
  cucumber?: boolean;
}) {
  const output: any = {
    scenario: scenarioName,
    role: role || null,
    timestamp: new Date().toISOString(),
    inputTestData: testData || {},
  };

  if (!cucumber && page) {
    output.url = page.url();
    try {
      output.title = await page.title();
    } catch {
      output.title = null;
    }

    try {
      output.visibleText = await page.innerText("body");
    } catch {
      output.visibleText = null;
    }

    // Support for identifiers (optional)
    try {
      const idHandle = await page.$("[data-testid='business-id']");
      if (idHandle) output.businessId = await idHandle.innerText();
    } catch {}
  }

  return output;
}
