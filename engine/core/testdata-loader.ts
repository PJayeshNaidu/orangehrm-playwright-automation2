import fs from "fs";
import path from "path";

/**
 * Load test data for a given execution-plan scenario ID.
 *
 * Expected structure:
 * <PROJECT_ROOT>/testdata/<ScenarioId>.json
 *
 * Example:
 * testdata/LoginToApp_Scenario1.json
 */
export function loadScenarioTestData(scenarioId: string): Record<string, any> {
  // ✅ SINGLE SOURCE OF TRUTH
  // Playwright runner already sets PROJECT_ROOT correctly
  // Cucumber runner now also passes it
  const projectRoot =
    process.env.PROJECT_ROOT || process.cwd();

  // Load from src/testdata/ instead of testdata/
  // This allows SMEs to copy generated testdata and customize it
  // without it being overwritten during regeneration
  const testdataDir = path.join(projectRoot, "src", "testdata");
  const testdataFile = path.join(
    testdataDir,
    `${scenarioId}.json`
  );

  // --------------------------------------------------
  // Guard: testdata directory
  // --------------------------------------------------
  if (!fs.existsSync(testdataDir)) {
    console.warn(
      `⚠ testdata directory not found: ${testdataDir}`
    );
    return {};
  }

  // --------------------------------------------------
  // Guard: scenario-specific testdata file
  // --------------------------------------------------
  if (!fs.existsSync(testdataFile)) {
    console.warn(
      `⚠ testdata file not found: ${testdataFile}`
    );
    return {};
  }

  try {
    const raw = fs.readFileSync(testdataFile, "utf-8");
    return JSON.parse(raw);
  } catch (err) {
    console.error(
      `❌ Failed to read testdata file: ${testdataFile}`,
      err
    );
    throw err;
  }
}
