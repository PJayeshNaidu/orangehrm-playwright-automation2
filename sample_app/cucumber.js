module.exports = {
  default: {
    require: [
      "steps/support/world.ts",
      "steps/support/hooks.ts",
      "steps/generic.steps.ts",
      "steps/**/*.ts"
    ],
    paths: ["features/**/*.feature"],
    publishQuiet: true,
    format: ["progress", "json:reports/report.json"],
  },
};