const path = require('path');

module.exports = {
  default: {
    require: [
      path.resolve(__dirname, "src/steps/support/world.ts").replace(/\\/g, '/'),
      path.resolve(__dirname, "src/steps/support/hooks.ts").replace(/\\/g, '/'),
      path.resolve(__dirname, "src/steps/generic.steps.ts").replace(/\\/g, '/'),
      path.resolve(__dirname, "src/steps/**/*.ts").replace(/\\/g, '/')
    ],
    paths: [],
    // Execute scenarios in the order they appear in the feature file
    order: "defined",
    format: [
      "progress",
      `json:${path.resolve(__dirname, "reports/report.json").replace(/\\/g, '/')}`
    ],
    requireModule: ["ts-node/register"]
  }
};
