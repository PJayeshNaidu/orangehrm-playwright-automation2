module.exports = {
  default: {
    paths: ["features/**/*.feature"],
    require: ["support/**/*.ts"],
    requireModule: ["ts-node/register"],
    format: ["progress", "json:reports/cucumber.json"],
    order: "defined"
  }
};
