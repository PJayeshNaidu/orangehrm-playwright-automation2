/**
 * webpack.config.js
 * Bundles and obfuscates the engine/ TypeScript runner files.
 *
 * Prerequisites:
 *   npm install --save-dev webpack webpack-cli ts-loader javascript-obfuscator webpack-obfuscator
 *
 * Usage:
 *   npx webpack --config webpack.config.js
 *
 * Output:
 *   dist/engine_bundle/runner.js   — minified + obfuscated Cucumber/Playwright runner
 */

const path = require("path");
const WebpackObfuscator = require("webpack-obfuscator");

module.exports = {
  mode: "production",

  entry: {
    runner: "./engine/runner/cucumber_runner_from_plan.js",
  },

  output: {
    path: path.resolve(__dirname, "dist", "engine_bundle"),
    filename: "[name].js",
  },

  resolve: {
    extensions: [".ts", ".js"],
  },

  module: {
    rules: [
      {
        test: /\.ts$/,
        use: "ts-loader",
        exclude: /node_modules/,
      },
    ],
  },

  target: "node",

  plugins: [
    new WebpackObfuscator(
      {
        // Obfuscation settings — balance between protection and performance
        compact: true,
        controlFlowFlattening: false,   // Keep false — causes issues with async/await
        deadCodeInjection: false,        // Keep false — increases file size significantly
        debugProtection: false,
        disableConsoleOutput: false,     // Keep console.log for runtime diagnostics
        identifierNamesGenerator: "hexadecimal",
        rotateStringArray: true,
        selfDefending: false,            // Keep false — can break Node.js modules
        stringArray: true,
        stringArrayEncoding: ["base64"],
        stringArrayThreshold: 0.75,
        unicodeEscapeSequence: false,
      },
      // Files to exclude from obfuscation (none)
      []
    ),
  ],

  optimization: {
    minimize: true,
  },
};
