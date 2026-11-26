const path = require("path");
const reports = (process.env.RJ_REPORT_DIR || path.join(__dirname, "reports")).replace(/\\/g, "/");
module.exports = {
  default: {
    paths: ["features/**/*.feature"],
    require: ["support/**/*.ts"],
    requireModule: ["ts-node/register"],
    format: ["progress", ["json", `${reports}/cucumber.json`], ["html", `${reports}/cucumber.html`]],
    order: "defined",
    parallel: 0,
    retry: 0
  }
};
