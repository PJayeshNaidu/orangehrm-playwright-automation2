"""
Generate or reuse utility/helper modules.

Modes:
- generate (default): emit a standard set of app-agnostic utils to <out>/utils
- materialize: copy code captured in registry.libraries.utils and libraries.helpers to <out>/utils
- import-only: create index that re-exports from original absolute paths captured in registry
"""
from __future__ import annotations

import argparse, json, os
from pathlib import Path
from typing import Optional, Iterable

DEFAULT_UTILS = ["actions", "assertions", "waits", "random", "format", "strings"]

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



def _rel_spec(from_dir: Path, src: str, drop_ext: bool = True) -> str:
    rel = Path(os.path.relpath(Path(src), start=from_dir)).as_posix()
    if drop_ext:
        rel = str(Path(rel).with_suffix(""))
    if not rel.startswith("."):
        rel = "./" + rel
    return rel


def _ts_module(name: str) -> str:
    if name == "actions":
        return (
            "import { Page } from '@playwright/test';\n"
            "import { getControlSelector } from '../pages';\n"
            "\n"
            "function locatorFromSelector(page: Page, selector: string) {\n"
            "  const trimmed = selector.trim();\n"
            "  if (trimmed.startsWith(\"getByRole(\")) {\n"
            "    const m = trimmed.match(/getByRole\\('([^']+)'\\s*,\\s*\\{\\s*name:\\s*'([^']+)'/);\n"
            "    if (m) {\n"
            "      const role = m[1];\n"
            "      const name = m[2];\n"
            "      return (page as any).getByRole(role, { name });\n"
            "    }\n"
            "  }\n"
            "  return page.locator(selector);\n"
            "}\n"
            "\n"
            "function resolveSelector(aliasOrSelector: string): string {\n"
            "  const trimmed = aliasOrSelector.trim();\n"
            "  if (!trimmed) {\n"
            "    throw new Error('Empty alias/selector');\n"
            "  }\n"
            "  try {\n"
            "    return getControlSelector(trimmed);\n"
            "  } catch {\n"
            "    return trimmed;\n"
            "  }\n"
            "}\n"
            "\n"
            "export async function fillInput(page: Page, aliasOrSelector: string, value: string): Promise<void> {\n"
            "  const selector = resolveSelector(aliasOrSelector);\n"
            "  const loc = locatorFromSelector(page, selector);\n"
            "  await loc.fill(value);\n"
            "}\n"
            "\n"
            "export async function clickButton(page: Page, aliasOrSelector: string): Promise<void> {\n"
            "  const selector = resolveSelector(aliasOrSelector);\n"
            "  const loc = locatorFromSelector(page, selector);\n"
            "  await loc.click();\n"
            "}\n"
            "\n"
            "export async function selectOption(page: Page, aliasOrSelector: string, option?: string): Promise<void> {\n"
            "  const selector = resolveSelector(aliasOrSelector);\n"
            "  const loc = locatorFromSelector(page, selector);\n"
            "  if (option !== undefined) {\n"
            "    await loc.selectOption(String(option));\n"
            "  } else {\n"
            "    await loc.click();\n"
            "  }\n"
            "}\n"
            "\n"
            "export async function expectVisible(page: Page, aliasOrSelector: string): Promise<void> {\n"
            "  const raw = aliasOrSelector.trim();\n"
            "  if (!raw) {\n"
            "    throw new Error('Cannot expectVisible for empty alias/selector');\n"
            "  }\n"
            "  try {\n"
            "    const selector = getControlSelector(raw);\n"
            "    const loc = locatorFromSelector(page, selector);\n"
            "    await loc.waitFor({ state: 'visible' });\n"
            "    return;\n"
            "  } catch {\n"
            "    // fall through to page-level heuristic\n"
            "  }\n"
            "  const label = raw\n"
            "    .replace(/Page$/, '')\n"
            "    .replace(/_/g, ' ')\n"
            "    .replace(/([a-z])([A-Z])/g, '$1 $2')\n"
            "    .trim();\n"
            "  const heading = (page as any).getByRole('heading', { name: label });\n"
            "  await heading.waitFor({ state: 'visible' });\n"
            "}\n"
            "\n"
            "export default { fillInput, clickButton, selectOption, expectVisible };\n"
        )
    if name == "assertions":
        return (
            "import { expect, Locator } from '@playwright/test';\n"
            "export async function expectVisible(loc: Locator){ await expect(loc).toBeVisible(); }\n"
            "export async function expectEnabled(loc: Locator){ await expect(loc).toBeEnabled(); }\n"
        )
    if name == "waits":
        return (
            "import { Locator } from '@playwright/test';\n"
            "export async function waitEnabled(loc: Locator){ await loc.waitFor({ state: 'visible' }); }\n"
            "export async function waitHidden(loc: Locator){ await loc.waitFor({ state: 'hidden' }); }\n"
        )
    if name == "random":
        return (
            "export function randomString(len: number = 8){ const chars = 'abcdefghijklmnopqrstuvwxyz0123456789'; let s=''; for(let i=0;i<len;i++) s+=chars[Math.floor(Math.random()*chars.length)]; return s; }\n"
            "export function randomInt(min: number, max: number){ return Math.floor(Math.random()*(max-min+1))+min; }\n"
        )
    if name == "format":
        return (
            "export function formatCurrency(n: number, c: string = 'USD'){ return new Intl.NumberFormat('en-US',{style:'currency',currency:c}).format(n); }\n"
        )
    # strings
    return (
        "export function toTitleCase(s: string){ return s.replace(/\b\w/g, ch => ch.toUpperCase()); }\n"
        "export function trimAll(s: string){ return s.replace(/\s+/g,' ').trim(); }\n"
    )


def _js_module(name: str) -> str:
    if name == "actions":
        return (
            "const { getControlSelector } = require('../pages');\n"
            "\n"
            "function locatorFromSelector(page, selector) {\n"
            "  const trimmed = String(selector || '').trim();\n"
            "  if (trimmed.startsWith(\"getByRole(\")) {\n"
            "    const m = trimmed.match(/getByRole\\('([^']+)'\\s*,\\s*\\{\\s*name:\\s*'([^']+)'/);\n"
            "    if (m) {\n"
            "      const role = m[1];\n"
            "      const name = m[2];\n"
            "      return page.getByRole(role, { name });\n"
            "    }\n"
            "  }\n"
            "  return page.locator(selector);\n"
            "}\n"
            "\n"
            "function resolveSelector(aliasOrSelector) {\n"
            "  const trimmed = String(aliasOrSelector || '').trim();\n"
            "  if (!trimmed) {\n"
            "    throw new Error('Empty alias/selector');\n"
            "  }\n"
            "  try {\n"
            "    return getControlSelector(trimmed);\n"
            "  } catch (e) {\n"
            "    return trimmed;\n"
            "  }\n"
            "}\n"
            "\n"
            "async function fillInput(page, aliasOrSelector, value) {\n"
            "  const selector = resolveSelector(aliasOrSelector);\n"
            "  const loc = locatorFromSelector(page, selector);\n"
            "  await loc.fill(value);\n"
            "}\n"
            "\n"
            "async function clickButton(page, aliasOrSelector) {\n"
            "  const selector = resolveSelector(aliasOrSelector);\n"
            "  const loc = locatorFromSelector(page, selector);\n"
            "  await loc.click();\n"
            "}\n"
            "\n"
            "async function selectOption(page, aliasOrSelector, option) {\n"
            "  const selector = resolveSelector(aliasOrSelector);\n"
            "  const loc = locatorFromSelector(page, selector);\n"
            "  if (option !== undefined) {\n"
            "    await loc.selectOption(String(option));\n"
            "  } else {\n"
            "    await loc.click();\n"
            "  }\n"
            "}\n"
            "\n"
            "async function expectVisible(page, aliasOrSelector) {\n"
            "  const raw = String(aliasOrSelector || '').trim();\n"
            "  if (!raw) {\n"
            "    throw new Error('Cannot expectVisible for empty alias/selector');\n"
            "  }\n"
            "  try {\n"
            "    const selector = getControlSelector(raw);\n"
            "    const loc = locatorFromSelector(page, selector);\n"
            "    await loc.waitFor({ state: 'visible' });\n"
            "    return;\n"
            "  } catch (e) {\n"
            "    // fall through to page-level heuristic\n"
            "  }\n"
            "  const label = raw\n"
            "    .replace(/Page$/, '')\n"
            "    .replace(/_/g, ' ')\n"
            "    .replace(/([a-z])([A-Z])/g, '$1 $2')\n"
            "    .trim();\n"
            "  const heading = page.getByRole('heading', { name: label });\n"
            "  await heading.waitFor({ state: 'visible' });\n"
            "}\n"
            "\n"
            "module.exports = { fillInput, clickButton, selectOption, expectVisible };\n"
        )
    if name == "assertions":
        return (
            "async function expectVisible(loc){ await expect(loc).toBeVisible(); }\n"
            "async function expectEnabled(loc){ await expect(loc).toBeEnabled(); }\n"
            "module.exports = { expectVisible, expectEnabled };\n"
        )
    if name == "waits":
        return (
            "async function waitEnabled(loc){ await loc.waitFor({ state: 'visible' }); }\n"
            "async function waitHidden(loc){ await loc.waitFor({ state: 'hidden' }); }\n"
            "module.exports = { waitEnabled, waitHidden };\n"
        )
    if name == "random":
        return (
            "function randomString(len=8){ const chars='abcdefghijklmnopqrstuvwxyz0123456789'; let s=''; for(let i=0;i<len;i++) s+=chars[Math.floor(Math.random()*chars.length)]; return s; }\n"
            "function randomInt(min,max){ return Math.floor(Math.random()*(max-min+1))+min; }\n"
            "module.exports = { randomString, randomInt };\n"
        )
    if name == "format":
        return (
            "function formatCurrency(n,c='USD'){ return new Intl.NumberFormat('en-US',{style:'currency',currency:c}).format(n); }\n"
            "module.exports = { formatCurrency };\n"
        )
    return (
        "function toTitleCase(s){ return s.replace(/\\b\\w/g, ch => ch.toUpperCase()); }\n"
        "function trimAll(s){ return s.replace(/\\s+/g,' ').trim(); }\n"
        "module.exports = { toTitleCase, trimAll };\n"
    )


def _generate_utils(out_dir: Path, names: Iterable[str], ts: bool) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    for n in names:
        code = _ts_module(n) if ts else _js_module(n)
        filename = f"{n}.{'ts' if ts else 'js'}"
        (out_dir / filename).write_text(code, encoding="utf-8")
    # index
    if ts:
        idx = ["// Utils index (generated)\n"]
        for n in names:
            idx.append(f"export * as {n} from './{n}';\n")
        # Export actions as default for backward compatibility
        if "actions" in names:
            idx.append("export { default } from './actions';\n")
        (out_dir / "index.ts").write_text("".join(idx), encoding="utf-8")
    else:
        idx = ["// Utils index (generated)\n", "module.exports = {\n"]
        for n in names:
            idx.append(f"  {n}: require('./{n}'),\n")
        idx.append("};\n")
        (out_dir / "index.js").write_text("".join(idx), encoding="utf-8")


def _rewrite_imports_to_pom_index(code: str, pom_dir: str, ts: bool) -> str:
    try:
        p = Path(pom_dir).as_posix()
        # ESM: from '.../pom/...'
        import re
        def repl_from(m):
            path = m.group(2)
            if p in path.replace("\\", "/"):
                return m.group(1) + "../pages" + m.group(3)
            return m.group(0)
        code = re.sub(r"(from\s+['\"])([^'\"]+)(['\"];?)", repl_from, code)
        # CJS: require('.../pom/...')
        def repl_req(m):
            path = m.group(2)
            if p in path.replace("\\", "/"):
                return m.group(1) + "../pages" + m.group(3)
            return m.group(0)
        code = re.sub(r"(require\(\s*['\"])([^'\"]+)(['\"]\s*\))", repl_req, code)
        return code
    except Exception:
        return code


def _materialize_from_registry(registry_path: str, out_dir: Path, ts: bool) -> None:
    robj = json.loads(Path(registry_path).read_text(encoding="utf-8"))
    libs = (robj.get("libraries") or {}) if isinstance(robj, dict) else {}
    utils = (libs.get("utils") or []) + (libs.get("helpers") or [])
    meta = ((robj.get("metadata") or {}).get("lastScan") or {}) if isinstance(robj, dict) else {}
    pom_dir = meta.get("pomDir")
    out_dir.mkdir(parents=True, exist_ok=True)
    for ent in utils:
        code = ent.get("code")
        if isinstance(code, str) and pom_dir:
            code = _rewrite_imports_to_pom_index(code, pom_dir, ts)
        src = ent.get("source") or ""
        base = Path(src).name if src else (ent.get("module") or "module") + (".ts" if ts else ".js")
        (out_dir / base).write_text(code, encoding="utf-8")
    # index
    if ts:
        idx = ["// Utils index (materialized)\n"]
        for ent in utils:
            src = ent.get("source") or ""
            stem = Path(src).stem if src else (ent.get("module") or None)
            if stem:
                idx.append(f"export * as {stem} from './{stem}';\n")
        (out_dir / "index.ts").write_text("".join(idx), encoding="utf-8")
    else:
        idx = ["// Utils index (materialized)\n", "module.exports = {\n"]
        for ent in utils:
            src = ent.get("source") or ""
            stem = Path(src).stem if src else (ent.get("module") or None)
            if stem:
                idx.append(f"  {stem}: require('./{stem}'),\n")
        idx.append("};\n")
        (out_dir / "index.js").write_text("".join(idx), encoding="utf-8")


def _import_only_index(registry_path: str, out_dir: Path, ts: bool) -> None:
    robj = json.loads(Path(registry_path).read_text(encoding="utf-8"))
    libs = (robj.get("libraries") or {}) if isinstance(robj, dict) else {}
    utils = (libs.get("utils") or []) + (libs.get("helpers") or [])
    out_dir.mkdir(parents=True, exist_ok=True)
    if ts:
        lines = ["// Utils index (import-only)\n"]
        for ent in utils:
            src = ent.get("source")
            if not src:
                continue
            p = _rel_spec(out_dir, src, drop_ext=True)
            mod = ent.get("module") or Path(src).stem
            lines.append(f"export * as {mod} from '{p}';\n")
        (out_dir / "index.ts").write_text("".join(lines), encoding="utf-8")
    else:
        lines = ["// Utils index (import-only)\n", "module.exports = {\n"]
        for ent in utils:
            src = ent.get("source")
            mod = ent.get("module") or (Path(src).stem if src else None)
            if not src or not mod:
                continue
            p = _rel_spec(out_dir, src, drop_ext=True)
            lines.append(f"  {mod}: require('{p}'),\n")
        lines.append("};\n")
        (out_dir / "index.js").write_text("".join(lines), encoding="utf-8")


def generate(registry_path: Optional[str], out_dir: str, *, mode: str = "generate", utils: Optional[str] = None, ts: bool = False) -> str:
    out_root = Path(out_dir) / "utils"
    names = [n.strip() for n in (utils.split(",") if utils else DEFAULT_UTILS) if n.strip()]
    mode_l = (mode or "generate").lower()
    if mode_l == "generate":
        _generate_utils(out_root, names, ts)
        print(f"\u2705 Generated utils in {out_root}")
        return str(out_root)
    if mode_l == "smart":
        if not registry_path:
            _generate_utils(out_root, names, ts)
            print(f"\u2705 Smart utils fallback: generated in {out_root}")
            return str(out_root)
        robj = json.loads(Path(registry_path).read_text(encoding="utf-8"))
        libs = (robj.get("libraries") or {}) if isinstance(robj, dict) else {}
        existing = (libs.get("utils") or []) + (libs.get("helpers") or [])
        known = { (ent.get("module") or (Path(ent.get("source") or "").stem)) for ent in existing }
        out_root.mkdir(parents=True, exist_ok=True)
        # Write index combining import-only and generated
        if ts:
            idx = ["// Utils index (smart)\n"]
            for ent in existing:
                src = ent.get("source")
                mod = ent.get("module") or (Path(src).stem if src else None)
                if not src or not mod or mod not in names:
                    continue
                p = _rel_spec(out_root, src, drop_ext=True)
                idx.append(f"export * as {mod} from '{p}';\n")
            missing = [m for m in names if m not in known]
            if missing:
                _generate_utils(out_root, missing, ts)
                for m in missing:
                    idx.append(f"export * as {m} from './{m}';\n")
            (out_root / "index.ts").write_text("".join(idx), encoding="utf-8")
        else:
            idx = ["// Utils index (smart)\n", "module.exports = {\n"]
            for ent in existing:
                src = ent.get("source")
                mod = ent.get("module") or (Path(src).stem if src else None)
                if not src or not mod or mod not in names:
                    continue
                p = Path(src).as_posix()
                idx.append(f"  {mod}: require('{p}'),\n")
            missing = [m for m in names if m not in known]
            if missing:
                _generate_utils(out_root, missing, ts)
                for m in missing:
                    idx.append(f"  {m}: require('./{m}'),\n")
            idx.append("};\n")
            (out_root / "index.js").write_text("".join(idx), encoding="utf-8")
        print(f"\u2705 Smart utils ready in {out_root}")
        return str(out_root)
    if not registry_path:
        raise ValueError("--registry is required for materialize/import-only modes")
    if mode_l == "materialize":
        _materialize_from_registry(registry_path, out_root, ts)
        print(f"\u2705 Materialized utils in {out_root}")
        return str(out_root)
    if mode_l == "import-only":
        _import_only_index(registry_path, out_root, ts)
        print(f"\u2705 Created utils import-only index in {out_root}")
        return str(out_root)
    raise ValueError(f"Unknown mode: {mode}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workflow-dir", required=False, help="Workflow directory (accepted for pipeline consistency)")
    ap.add_argument("--debug", action="store_true", help="Enable debug logging")
    ap.add_argument("--registry", required=False, help="Registry JSON with libraries.utils/helpers (required for materialize/import-only)")
    ap.add_argument("--out-dir", required=True, help="Root output directory; utils under <out-dir>/utils")
    ap.add_argument("--mode", choices=["generate","materialize","import-only","smart"], default="generate")
    ap.add_argument("--utils", required=False, help="Comma-separated util module names to generate; defaults to a standard set")
    ap.add_argument("--ts", action="store_true", help="Emit TypeScript utils and index.ts")
    ap.add_argument("--project", required=False, help="Project root; resolve relative input/artifacts/out paths under this directory")
    args = ap.parse_args()

    project = getattr(args, "project", None)
    registry_p = _resolve_project_path(project, args.registry)
    out_dir_p = _resolve_project_path(project, args.out_dir)

    return generate(
        registry_p,
        out_dir_p,
        mode=args.mode,
        utils=getattr(args, "utils", None),
        ts=args.ts,
    )


if __name__ == "__main__":
    main()
