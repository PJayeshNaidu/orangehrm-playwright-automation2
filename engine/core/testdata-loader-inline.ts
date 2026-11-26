import fs from "fs";
import path from "path";

/**
 * Testdata loader for INLINE Examples mode (Cucumber/Gherkin).
 * 
 * In inline mode, the Examples table contains actual values directly:
 * 
 *   Examples:
 *     | username | email |
 *     | testuser | test@example.com |
 * 
 * Cucumber passes these values directly to step definitions via parameters.
 * This loader intercepts those values and populates this.testData so that
 * existing step definitions continue to work unchanged.
 * 
 * USAGE IN WORLD:
 *   import { populateInlineTestData } from '../engine/core/testdata-loader-inline';
 *   
 *   // In Before hook or step definition:
 *   populateInlineTestData(this, scenarioParameters);
 * 
 * USAGE IN STEP DEFINITIONS:
 *   When('I fill {string} into {string} on {string}', async function(value, control, page) {
 *     // value is directly passed from Examples table
 *     // Also available via this.testData[key] for compatibility
 *   });
 */

/**
 * World interface extension for testData
 */
export interface TestDataWorld {
  testData: Record<string, any>;
  scenarioName?: string;
  inlineMode?: boolean;
}

/**
 * Populate testData from inline Examples parameters.
 * 
 * This function should be called at the start of each scenario to populate
 * this.testData with the values from the Examples table. This allows existing
 * step definitions that use this.testData[key] to continue working.
 * 
 * @param world - The Cucumber World object (this)
 * @param exampleRow - The current Examples row as key-value pairs
 */
export function populateInlineTestData(
  world: TestDataWorld,
  exampleRow: Record<string, string>
): void {
  // Initialize testData if not present
  if (!world.testData) {
    world.testData = {};
  }

  // Mark this as inline mode
  world.inlineMode = true;

  // Populate testData from example row
  for (const [key, value] of Object.entries(exampleRow)) {
    world.testData[key] = value;
  }

  console.log(`📋 Inline testData populated: [${Object.keys(exampleRow).join(", ")}]`);
}

/**
 * Load test data with fallback chain.
 * 
 * Priority:
 * 1. Inline Examples values (from populateInlineTestData)
 * 2. External JSON file (if split-testdata mode)
 * 3. Chain accumulated data (from previous scenarios)
 * 
 * @param world - The Cucumber World object
 * @param scenarioId - The scenario identifier (e.g., "DevLogintoApp_Scenario1")
 * @param projectRoot - Project root directory
 */
export function loadTestDataWithFallback(
  world: TestDataWorld,
  scenarioId: string,
  projectRoot: string
): Record<string, any> {
  // Initialize testData if not present
  if (!world.testData) {
    world.testData = {};
  }

  // If inline mode is active, testData is already populated from Examples
  if (world.inlineMode) {
    console.log(`📋 Using inline testData for ${scenarioId}`);
    return world.testData;
  }

  // Fall back to external JSON file (split-testdata mode)
  const testdataDir = path.join(projectRoot, "src", "testdata");
  const testdataFile = path.join(testdataDir, `${scenarioId}.json`);

  if (fs.existsSync(testdataFile)) {
    try {
      const raw = fs.readFileSync(testdataFile, "utf-8");
      const fileData = JSON.parse(raw);
      
      // Merge with existing (chain accumulated) data
      world.testData = {
        ...world.testData,
        ...fileData,
      };
      
      console.log(`📋 Loaded external testData: ${testdataFile}`);
    } catch (err) {
      console.warn(`⚠ Failed to load testdata file: ${testdataFile}`);
    }
  }

  return world.testData;
}

/**
 * Extract Examples parameters from Cucumber scenario.
 * 
 * In Cucumber-js, the Scenario Outline parameters are available in the
 * pickle.astNodeIds which can be mapped to the Examples table.
 * 
 * This is a helper to extract the current row's values.
 * 
 * @param pickle - The Cucumber pickle object from the scenario
 * @param gherkinDocument - The parsed Gherkin document
 */
export function extractExampleParameters(
  pickle: any,
  gherkinDocument: any
): Record<string, string> {
  const parameters: Record<string, string> = {};

  try {
    // Find the Examples table in the Gherkin document
    const feature = gherkinDocument?.feature;
    if (!feature) return parameters;

    for (const child of feature.children || []) {
      const scenario = child.scenario;
      if (!scenario || scenario.keyword !== "Scenario Outline") continue;

      for (const example of scenario.examples || []) {
        const headers = example.tableHeader?.cells?.map((c: any) => c.value) || [];
        
        for (const row of example.tableBody || []) {
          // Check if this row corresponds to the current pickle
          const rowId = row.id;
          if (pickle.astNodeIds?.includes(rowId)) {
            const values = row.cells?.map((c: any) => c.value) || [];
            
            headers.forEach((header: string, idx: number) => {
              parameters[header] = values[idx] || "";
            });
            
            return parameters;
          }
        }
      }
    }
  } catch (err) {
    console.warn("⚠ Could not extract example parameters:", err);
  }

  return parameters;
}

/**
 * Resolve a testdata value from multiple sources.
 * 
 * This is the main function step definitions should use to get a value.
 * It handles both inline mode (value passed directly) and split-testdata
 * mode (value looked up from testData).
 * 
 * @param world - The Cucumber World object
 * @param key - The data key (e.g., "username", "email")
 * @param directValue - The value passed directly from step parameter (may be a key name in split mode)
 */
export function resolveTestDataValue(
  world: TestDataWorld,
  key: string,
  directValue?: string
): string {
  // In inline mode, the direct value IS the actual value
  if (world.inlineMode && directValue) {
    return directValue;
  }

  // In split-testdata mode, the direct value is a key name
  // Look it up in testData
  if (directValue && world.testData?.[directValue]) {
    return world.testData[directValue];
  }

  // Look up by key name
  if (world.testData?.[key]) {
    return world.testData[key];
  }

  // Return direct value as fallback
  return directValue || "";
}

/**
 * Check if running in inline testdata mode.
 * 
 * @param world - The Cucumber World object
 */
export function isInlineMode(world: TestDataWorld): boolean {
  return world.inlineMode === true;
}

/**
 * Merge chain data from previous scenarios.
 * 
 * When running a chain of scenarios, data from earlier scenarios should
 * be available to later scenarios.
 * 
 * @param world - The Cucumber World object
 * @param chainData - Accumulated data from the chain
 */
export function mergeChainData(
  world: TestDataWorld,
  chainData: Record<string, any>
): void {
  if (!world.testData) {
    world.testData = {};
  }

  // Chain data provides base, scenario-specific data overrides
  world.testData = {
    ...chainData,
    ...world.testData,
  };
}

// Default export for convenient importing
export default {
  populateInlineTestData,
  loadTestDataWithFallback,
  extractExampleParameters,
  resolveTestDataValue,
  isInlineMode,
  mergeChainData,
};
