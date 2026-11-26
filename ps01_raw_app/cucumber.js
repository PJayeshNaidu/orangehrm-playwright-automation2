module.exports = {
  default: {
    require: [
      "src/steps/support/world.ts",
      "src/steps/support/hooks.ts",
      "src/steps/generic.steps.ts",
      "src/steps/**/*.ts"
    ],
    paths: [],
    // Execute scenarios in the order they appear in the feature file
    order: "defined",
    publishQuiet: true,
    format: [
      "progress",
      "json:reports/report.json"
    ],
    requireModule: ["ts-node/register"]
  }
};
