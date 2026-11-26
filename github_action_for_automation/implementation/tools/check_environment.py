#!/usr/bin/env python3
"""Inspect local prerequisites without installing tools or launching a browser."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


WORKSPACE = Path(__file__).resolve().parents[1]
PACKAGES = ("playwright", "@cucumber/cucumber", "ts-node", "typescript")
NODE_INSPECTION = r"""
const fs = require('fs');
const path = require('path');
const { createRequire } = require('module');
const root = path.resolve(process.argv[1]);
const browsers = JSON.parse(process.argv[2]);
const localRequire = createRequire(path.join(root, 'package.json'));
if (!process.env.PLAYWRIGHT_BROWSERS_PATH && fs.existsSync(path.join(root, 'ms-playwright'))) {
  process.env.PLAYWRIGHT_BROWSERS_PATH = path.join(root, 'ms-playwright');
}
let semver;
try { semver = localRequire('semver'); } catch (_) {}
const packages = ['playwright', '@cucumber/cucumber', 'ts-node', 'typescript'].map(name => {
  const file = path.join(root, 'node_modules', ...name.split('/'), 'package.json');
  if (!fs.existsSync(file)) return { name, installed: false };
  const pkg = JSON.parse(fs.readFileSync(file, 'utf8'));
  const requirement = pkg.engines && pkg.engines.node;
  return {
    name, installed: true, version: pkg.version, nodeRequirement: requirement || null,
    nodeCompatible: !requirement ? true : semver ? semver.satisfies(process.versions.node, requirement) : null
  };
});
let playwright;
let playwrightError;
try { playwright = localRequire('playwright'); } catch (error) { playwrightError = error.message; }
const browserResults = browsers.map(name => {
  if (!playwright) return { name, installed: false, error: 'Playwright could not be loaded' };
  try {
    const executable = playwright[name].executablePath();
    const exists = fs.existsSync(executable);
    const result = { name, installed: exists, executable };
    // Bundled Chromium headless execution uses a separate executable in this Playwright version.
    if (name === 'chromium') {
      const registry = localRequire('playwright-core/lib/server/registry/index');
      const shell = registry.registry.findExecutable('chromium-headless-shell');
      if (shell) {
        result.headlessExecutable = shell.executablePath();
        result.headlessInstalled = !!result.headlessExecutable && fs.existsSync(result.headlessExecutable);
      }
    }
    return result;
  } catch (error) {
    return { name, installed: false, error: error.message };
  }
});
process.stdout.write(JSON.stringify({ nodeVersion: process.versions.node, packages, browsers: browserResults, playwrightError }));
"""


def inspect(dependency_root, browsers):
    result = {
        "workspace": str(WORKSPACE),
        "dependency_root": str(dependency_root),
        "python": {"version": sys.version.split()[0], "supported": sys.version_info >= (3, 9)},
        "node": {"path": shutil.which("node")},
        "npm": {"path": shutil.which("npm.cmd" if os.name == "nt" else "npm")},
        "packages": [],
        "browsers": [],
        "framework": {},
    }
    node = result["node"]["path"]
    if node:
        try:
            process = subprocess.run(
                [node, "-e", NODE_INSPECTION, str(dependency_root), json.dumps(browsers)],
                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30,
                check=False,
            )
            if process.returncode:
                result["node"]["error"] = process.stderr.strip() or "Node inspection failed"
            else:
                node_result = json.loads(process.stdout)
                result["node"]["version"] = node_result["nodeVersion"]
                result["packages"] = node_result["packages"]
                result["browsers"] = node_result["browsers"]
                if node_result.get("playwrightError"):
                    result["node"]["error"] = node_result["playwrightError"]
        except (OSError, subprocess.TimeoutExpired, ValueError, KeyError) as error:
            result["node"]["error"] = str(error)

    for relative in (
        "recorded_journey_pipeline.py", "tools/review/validate_journey.py",
        "tools/review/journey_static_check.js", "docs/FRAMEWORK.md",
    ):
        result["framework"][relative] = (dependency_root / relative).is_file()
    source = dependency_root / "test_files" / "recorded_journey_pipeline.py"
    result["existing_runner_source"] = str(source) if source.is_file() else None

    packages_ready = len(result["packages"]) == len(PACKAGES) and all(
        package.get("installed") and package.get("nodeCompatible") is True
        for package in result["packages"]
    )
    browsers_ready = len(result["browsers"]) == len(browsers) and all(
        browser.get("installed") and browser.get("headlessInstalled", True)
        for browser in result["browsers"]
    )
    result["local_dependencies_ready"] = bool(
        result["python"]["supported"] and node and result["npm"]["path"]
        and not result["node"].get("error") and packages_ready and browsers_ready
    )
    result["documented_framework_present"] = all(result["framework"].values())
    return result


def print_summary(result):
    print("Local automation prerequisite check")
    print("Workspace: " + result["workspace"])
    print("Dependency root: " + result["dependency_root"])
    print("Python: " + result["python"]["version"])
    print("Node: " + result["node"].get("version", "not available"))
    print("npm executable: " + (result["npm"]["path"] or "not available"))
    for package in result["packages"]:
        if not package.get("installed"):
            print("MISSING package: " + package["name"])
            continue
        compatible = package.get("nodeCompatible")
        state = "compatible" if compatible is True else "INCOMPATIBLE" if compatible is False else "not verified"
        print("Package: {} {} (Node compatibility: {})".format(package["name"], package["version"], state))
    for browser in result["browsers"]:
        print("Browser {}: {}".format(browser["name"], "installed" if browser["installed"] else "MISSING matching binary"))
        if browser.get("executable"):
            print("  Expected executable: " + browser["executable"])
        if "headlessInstalled" in browser:
            print("  Headless binary: " + ("installed" if browser["headlessInstalled"] else "MISSING"))
        if browser.get("error"):
            print("  Inspection error: " + browser["error"])
    if result["node"].get("error"):
        print("Node inspection error: " + result["node"]["error"])
    print("Documented framework: " + ("present" if result["documented_framework_present"] else "not complete at this root"))
    if result["existing_runner_source"]:
        print("Existing runner source: " + result["existing_runner_source"])
    print("Local dependencies ready: " + str(result["local_dependencies_ready"]))
    print("This check does not run tests, install dependencies, or verify scenario review readiness.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dependency-root", type=Path, default=WORKSPACE)
    parser.add_argument("--browsers", nargs="+", choices=("firefox", "chromium", "webkit"), default=["firefox"])
    parser.add_argument("--json", action="store_true", help="Print machine-readable results")
    args = parser.parse_args()
    browsers = list(dict.fromkeys(args.browsers))
    result = inspect(args.dependency_root.resolve(), browsers)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print_summary(result)
    return 0 if result["local_dependencies_ready"] else 1


if __name__ == "__main__":
    sys.exit(main())

