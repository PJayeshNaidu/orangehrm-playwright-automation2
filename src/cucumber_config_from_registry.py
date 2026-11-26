"""
Generate a cucumber.js config based on the registry and current out directory structure.
- Includes new project's steps/support paths under <out>/steps/**
- Optionally includes original stepdefs/support paths from registry.metadata.lastScan
- Adds ts-node/register/transpile-only and tsconfig-paths/register when --ts is set
"""
from __future__ import annotations

import argparse, json
from pathlib import Path
from typing import Optional


def _resolve_project_path(project: Optional[str], p: Optional[str]) -> Optional[str]:
    if not project or not p:
        return p
    try:
        pp = Path(p)
        if pp.is_absolute():
            return p
    except Exception:
        return p
    ps = str(p).replace("\\", "/").lstrip("./")
    if ps in ("input", "artifacts", "out") or ps.startswith(("input/", "artifacts/", "out/")):
        return str(Path(project) / p)
    return p



def _write_playwright_configs(base_dir: Path) -> None:
    """Write Playwright config JS and TS under <base_dir>/tests.

    The base URL is controlled via the BASE_URL environment variable, defaulting
    to http://localhost:3000 so that specs can use page.goto('/') consistently.
    """
    conf_dir = base_dir
    conf_dir.mkdir(parents=True, exist_ok=True)
    # JS config (CommonJS)
    js = (
        "const { defineConfig, devices } = require('@playwright/test');\n"  # using require for CJS
        "const baseURL = process.env.BASE_URL || 'http://localhost:3000';\n\n"
        "module.exports = defineConfig({\n"
        "  testDir: process.env.TEST_DIR || '.',\n"
        "  reporter: [ ['html', { outputFolder: 'playwright-report' }], ['list'], ['json', { outputFile: 'test-results.json' }] ],\n"
        "  use: { baseURL, headless: false, trace: 'on-first-retry', screenshot: 'only-on-failure', video: 'retain-on-failure' },\n"
        "  projects: [\n"
        "    { name: 'firefox', use: { ...devices['Desktop firefox'] } },\n"
        "    { name: 'webkit',   use: { ...devices['Desktop Safari'] } },\n"
        "  ],\n"
        "});\n"
    )
    (conf_dir / "playwright.config.js").write_text(js, encoding="utf-8")
    # TS config (ESM)
    ts = (
        "import { defineConfig, devices } from '@playwright/test';\n\n"
        "const baseURL = process.env.BASE_URL || 'http://localhost:3000';\n\n"
        "export default defineConfig({\n"
        "  testDir: process.env.TEST_DIR || '.',\n"
        "  reporter: [ ['html', { outputFolder: 'playwright-report' }], ['list'], ['json', { outputFile: 'test-results.json' }] ],\n"
        "  use: { baseURL, headless: false, trace: 'on-first-retry', screenshot: 'only-on-failure', video: 'retain-on-failure' },\n"
        "  projects: [\n"
        "    { name: 'firefox', use: { ...devices['Desktop firefox'] } },\n"
        "    { name: 'webkit',   use: { ...devices['Desktop Safari'] } },\n"
        "  ],\n"
        "});\n"
    )
    (conf_dir / "playwright.config.ts").write_text(ts, encoding="utf-8")


def generate(registry_path: Optional[str], out_dir: str, *, ts: bool = False, include_original: bool = True) -> str:
    out_root = Path(out_dir)
    tests_dir = out_root / 'tests'
    tests_dir.mkdir(parents=True, exist_ok=True)

    require_modules = []
    if ts:
        require_modules.append("--require-module ts-node/register/transpile-only")
        require_modules.append("--require-module tsconfig-paths/register")

    requires = []
    requires.extend(require_modules)

    # Check for reuse_index.json to detect reused steps from other output directories
    reuse_index_path = out_root / 'global' / 'reuse_index.json'
    if not reuse_index_path.exists():
        reuse_index_path = out_root / 'reuse_index.json'
    reused_step_dirs = set()

    if reuse_index_path.exists():
        try:
            reuse_data = json.loads(reuse_index_path.read_text(encoding='utf-8'))
            # Extract unique source directories from reused steps
            for step in reuse_data.get('steps', []):
                source = step.get('source', '')
                if source:
                    # Convert backslashes to forward slashes and extract directory
                    source_path = Path(source.replace('\\', '/'))
                    # Get the steps directory (parent of the file)
                    steps_dir = source_path.parent
                    # Get the output root (parent of steps directory)
                    reused_out_dir = steps_dir.parent
                    reused_step_dirs.add(reused_out_dir)

            # Add reused step directories BEFORE current directory (use absolute globs for robustness)
            for reused_dir in sorted(reused_step_dirs):
                abs_path = Path(reused_dir).resolve()
                requires.append(f"--require '{(abs_path / 'steps' / '**' / '*.ts').as_posix()}'")
                requires.append(f"--require '{(abs_path / 'steps' / '**' / '*.js').as_posix()}'")
                requires.append(f"--require '{(abs_path / 'steps' / 'support' / '**' / '*.ts').as_posix()}'")
                requires.append(f"--require '{(abs_path / 'steps' / 'support' / '**' / '*.js').as_posix()}'")
                print(f"ℹ️  Including reused steps from: {abs_path}")
        except Exception as e:
            print(f"⚠️  Could not parse reuse_index.json: {e}")

    # Add current directory steps AFTER reused steps
    steps_globs = [
        f"--require '{(out_root / 'steps' / '**' / '*.ts').as_posix()}'",
        f"--require '{(out_root / 'steps' / '**' / '*.js').as_posix()}'",
    ]
    support_globs = [
        f"--require '{(out_root / 'steps' / 'support' / '**' / '*.ts').as_posix()}'",
        f"--require '{(out_root / 'steps' / 'support' / '**' / '*.js').as_posix()}'",
    ]

    requires.extend(steps_globs)
    requires.extend(support_globs)

    if include_original and registry_path and Path(registry_path).exists():
        robj = json.loads(Path(registry_path).read_text(encoding='utf-8'))
        last = ((robj.get('metadata') or {}).get('lastScan') or {}) if isinstance(robj, dict) else {}
        stepdefs_dir = last.get('stepdefsDir')
        fixtures_code_dir = last.get('fixturesCodeDir')
        if stepdefs_dir:
            sdir = Path(stepdefs_dir).resolve()
            requires.append(f"--require '{(sdir / '**' / '*.ts').as_posix()}'")
            requires.append(f"--require '{(sdir / '**' / '*.js').as_posix()}'")
        if fixtures_code_dir:
            fdir = Path(fixtures_code_dir).resolve()
            requires.append(f"--require '{(fdir / '**' / '*.ts').as_posix()}'")
            requires.append(f"--require '{(fdir / '**' / '*.js').as_posix()}'")

    # Compose config
    content = ["module.exports = {\n  default: [\n"]
    for r in requires:
        content.append(f"    \"{r}\",\n")
    content.append("  ].join(' ')\n};\n")

    cfg_path = tests_dir / 'cucumber.js'
    cfg_path.write_text("".join(content), encoding='utf-8')
    print(f"✅ Wrote cucumber.js to {cfg_path}")

    # Also write Playwright configs to <project>/.tests (both JS and TS)
    try:
        _write_playwright_configs(out_root)
    except Exception as e:
        print(f"⚠️  Could not write Playwright configs: {e}")

    return str(cfg_path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workflow-dir", required=False, help="Workflow directory (accepted for pipeline consistency)")
    ap.add_argument("--debug", action="store_true", help="Enable debug logging")
    ap.add_argument("--registry", required=False, help="Registry JSON used to include original stepdefs/support paths")
    ap.add_argument("--out-dir", required=True, help="Root output directory (cucumber.js will be placed here)")
    ap.add_argument("--ts", action="store_true", help="Include ts-node/register")
    ap.add_argument("--no-include-original", action="store_true", help="Do not include original stepdefs/support from registry")
    ap.add_argument("--project", required=False, help="Project root; resolve relative input/artifacts/out paths under this directory")
    args = ap.parse_args()

    project = getattr(args, 'project', None)
    registry_p = _resolve_project_path(project, args.registry)
    out_dir_p = _resolve_project_path(project, args.out_dir)

    return generate(registry_p, out_dir_p, ts=args.ts, include_original=(not args.no_include_original))


if __name__ == '__main__':
    main()
