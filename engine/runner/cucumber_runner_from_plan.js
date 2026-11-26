/********************************************************************
 * CUCUMBER RUNNER — OPTION A (CHAIN-BASED SINGLE EXECUTION)
 ********************************************************************/
const fs = require("fs");
const path = require("path");
const { spawnSync } = require("child_process");

function log(...args) {
  console.log(...args);
}

/**
 * Normalize tag names.
 */
function normalizeTag(name, incomingTag) {
  if (incomingTag && incomingTag.trim().startsWith("@")) return incomingTag.trim();
  if (incomingTag) return "@" + incomingTag.trim();
  return "@" + name;
}

/**
 * Scan feature files in a directory and return a map of tag -> feature file path (relative).
 * Only scans top-level .feature files (not subdirectories).
 */
function buildTagToFeatureMap(featuresDir) {
  const tagMap = {};
  if (!fs.existsSync(featuresDir)) return tagMap;

  const featureFiles = fs.readdirSync(featuresDir).filter(f => f.endsWith(".feature"));
  for (const file of featureFiles) {
    const fullPath = path.join(featuresDir, file);
    const content = fs.readFileSync(fullPath, "utf8");
    // Match all @Tag lines
    const tags = content.match(/^\s*@\S+/gm);
    if (tags) {
      for (const rawTag of tags) {
        const tag = rawTag.trim();
        tagMap[tag] = `src/features/${file}`;
      }
    }
  }
  return tagMap;
}

/**
 * Given a list of scenario tags and the features directory, return the
 * deduplicated list of feature file paths (relative to project root)
 * that contain those tags.
 */
function resolveFeatureFiles(tags, featuresDir) {
  const tagMap = buildTagToFeatureMap(featuresDir);
  const matched = new Set();

  for (const tag of tags) {
    if (tagMap[tag]) {
      matched.add(tagMap[tag]);
    }
  }
  return [...matched];
}

/**
 * Find the composite feature file for a chain.
 * Strategy 1: Exact filename match — <chainName>.feature
 * Strategy 2: Search for a feature file tagged @CHAIN_<chainName> (case-insensitive)
 *             This also matches prefix patterns like @CHAIN_<chainName>_suffix
 */
function findCompositeFeature(featuresDir, chainName) {
  if (!fs.existsSync(featuresDir)) return null;

  const chainNameLower = chainName.toLowerCase();

  // Strategy 1: exact filename match
  const exactPath = path.join(featuresDir, `${chainNameLower}.feature`);
  if (fs.existsSync(exactPath)) {
    log(`   🔍 Composite match (filename): ${exactPath}`);
    return exactPath;
  }

  // Strategy 2: scan feature files for @CHAIN_ tags
  const featureFiles = fs.readdirSync(featuresDir).filter(f => f.endsWith(".feature"));
  let exactTagMatch = null;
  let prefixTagMatch = null;

  for (const file of featureFiles) {
    const fullPath = path.join(featuresDir, file);
    const content = fs.readFileSync(fullPath, "utf8");
    const chainTags = content.match(/^\s*@CHAIN_\S+/gm);

    if (chainTags) {
      for (const rawTag of chainTags) {
        const tagSuffix = rawTag.trim().substring("@CHAIN_".length).toLowerCase();

        // Exact tag match: @CHAIN_<chainName>
        if (tagSuffix === chainNameLower) {
          exactTagMatch = fullPath;
          log(`   🔍 Composite match (@CHAIN_ exact): ${fullPath}`);
          break;
        }

        // Prefix match: @CHAIN_<chainName>_<extra>
        if (!prefixTagMatch && tagSuffix.startsWith(chainNameLower + "_")) {
          prefixTagMatch = fullPath;
          log(`   🔍 Composite match (@CHAIN_ prefix): ${fullPath}`);
        }
      }
    }
    if (exactTagMatch) break;
  }

  return exactTagMatch || prefixTagMatch || null;
}

/**
 * Run an entire scenario chain in ONE cucumber execution
 */
function runChain(projectRoot, chain, testDataDir) {
  log("-------------------------------------------------");
  log(`🧩 Executing chain: ${chain.name}`);
  log(`➡ Scenarios: ${chain.scenarios.length}`);
  log("-------------------------------------------------");

  // ------------------------------------------------
  // Resolve features directory
  // ------------------------------------------------
  const featuresDir = path.join(projectRoot, "src", "features");

  // ------------------------------------------------
  // Find composite feature for this chain
  // Strategy 1: Exact filename match (chainName.feature)
  // Strategy 2: Search for feature with @CHAIN_<chainName> tag
  // ------------------------------------------------
  const compositeFeature = findCompositeFeature(featuresDir, chain.name);

  if (compositeFeature) {
    log(`✅ Found composite feature: ${compositeFeature}`);
    log(`📌 Running composite feature (all scenarios in sequence)`);
  } else {
    log(`⚠ No composite feature found for chain: ${chain.name}`);
    log(`📌 Falling back to tag-based execution`);
  }

  // ------------------------------------------------
  // Build OR tag expression (for fallback mode)
  // ------------------------------------------------
  const tags = chain.scenarios.map(s =>
    normalizeTag(s.name, s.tag)
  );

  const tagExpression = tags.join(" or ");

  // Resolve which feature files actually contain these tags (only when no composite)
  let resolvedFeatureFiles = [];
  if (!compositeFeature) {
    resolvedFeatureFiles = resolveFeatureFiles(tags, featuresDir);
    log(`🏷 Tag expression: ${tagExpression}`);
    if (resolvedFeatureFiles.length > 0) {
      log(`📎 Resolved feature files: ${resolvedFeatureFiles.join(", ")}`);
    } else {
      throw new Error(
        `❌ No composite feature and no feature files found for tags: ${tags.join(", ")}. ` +
        `Chain: ${chain.name}. Ensure a composite feature exists or individual features have the correct tags.`
      );
    }
  }

  // ------------------------------------------------
  // Load and accumulate test data for ALL scenarios
  // (matches Playwright runner behavior)
  // ------------------------------------------------
  log(`📋 Loading test data for all scenarios in chain...`);
  log(`📂 Test data directory: ${testDataDir}`);

  let chainData = {};

  for (const scenario of chain.scenarios) {
    const scenarioId = scenario.name;
    const tdFile = path.join(testDataDir, `${scenarioId}.json`);

    if (fs.existsSync(tdFile)) {
      try {
        const scenarioData = JSON.parse(fs.readFileSync(tdFile, "utf8"));

        // Accumulate data across chain (like Playwright runner)
        chainData = {
          ...chainData,
          ...scenarioData
        };

        log(`   ✅ Loaded: ${scenarioId}.json`);
      } catch (err) {
        log(`   ⚠ Failed to parse: ${scenarioId}.json`);
      }
    } else {
      log(`   ⚠ Not found: ${scenarioId}.json`);
    }
  }

  // Export accumulated chain data for hooks to use
  process.env.CHAIN_TEST_DATA = JSON.stringify(chainData);
  log(`📄 Accumulated test data keys: [${Object.keys(chainData).join(", ")}]`);

  // ------------------------------------------------
  // Browser lifecycle is CHAIN-scoped
  // ------------------------------------------------
  process.env.NEW_BROWSER = "true";

  // ------------------------------------------------
  // Build cucumber command
  // ------------------------------------------------
  // Use cucumber.js config file (avoids module redeclaration issues)
  const cucumberArgs = [
    "cucumber-js"
  ];

  // Specify ONLY the exact feature file(s) — never pass a whole directory
  if (compositeFeature) {
    // Single composite feature contains all scenarios in the correct sequence
    const relPath = path.relative(projectRoot, compositeFeature).replace(/\\/g, "/");
    cucumberArgs.push(relPath);
  } else {
    // Tag-based: pass only the specific resolved feature files + tag filter
    for (const featureFile of resolvedFeatureFiles) {
      cucumberArgs.push(featureFile);
    }
    cucumberArgs.push("--tags", `"${tagExpression}"`);
  }

  log("🧪 Running cucumber-js ONCE for entire chain");
  if (compositeFeature) {
    const relPath = path.relative(projectRoot, compositeFeature).replace(/\\/g, "/");
    log("📂 Feature file:", relPath);
  } else {
    log("📂 Feature files:", resolvedFeatureFiles);
  }
  log("⚙️ Spawn command:", "npx " + cucumberArgs.join(" "));
  log("📋 Using cucumber.js config from project root");

  const result = spawnSync("npx", cucumberArgs, {
    cwd: projectRoot,
    stdio: "inherit",
    shell: true
  });

  if (result.status !== 0) {
    throw new Error(`❌ Chain failed: ${chain.name}`);
  }

  log(`✨ Chain '${chain.name}' completed successfully`);
}

/**
 * Run the execution plan
 */
function runPlan(planPath) {
  const absolute = path.resolve(planPath);
  const planDir = path.dirname(absolute);

  // planDir = bank_app/execution_plans
  const projectRoot = path.resolve(planDir, "..");

  // 🔥 SINGLE SOURCE OF TRUTH FOR PROJECT ROOT
  process.env.PROJECT_ROOT = projectRoot;

  // Load the execution plan so we can respect chain-level baseUrl
  const plan = JSON.parse(fs.readFileSync(absolute, "utf8"));
  const chain = plan.chains[0];

  // Prefer baseUrl from the execution plan, then existing BASE_URL env, then default
  const effectiveBaseUrl =
    (chain && chain.baseUrl) || process.env.BASE_URL || "http://localhost:3000";
  process.env.BASE_URL = effectiveBaseUrl;

  log("🔥 RUNNER PROJECT_ROOT =", process.env.PROJECT_ROOT);
  log("🔥 RUNNER BASE_URL =", process.env.BASE_URL);

  const pomDir = path.join(projectRoot, "src", "pom", "pages");
  const pomFiles = fs.existsSync(pomDir)
    ? fs.readdirSync(pomDir).filter(f => f.endsWith(".ts"))
    : [];

  log(`📄 Found POM page classes: ${pomFiles.length}`);
  pomFiles.forEach(f => log(" - " + f));

  // Load test data from src/testdata/ (where SME-curated data lives)
  const testDataDir = path.join(projectRoot, "src", "testdata");

  runChain(projectRoot, chain, testDataDir);
  log("✅ All chains completed successfully");

}


// CLI entry
if (require.main === module) {
  if (!process.argv[2]) {
    console.error("Usage: node cucumber_runner_from_plan.js <execution_plan.json>");
    process.exit(1);
  }
  runPlan(process.argv[2]);
}

module.exports = { runPlan };
