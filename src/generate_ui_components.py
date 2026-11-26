"""
Generate or reuse UI components (Button, TextBox, Dropdown, Checkbox, Radio, Link, Hover, GenericComponent).

Modes:
- generate (default): emit generic, app-agnostic components to <out>/ui_components
- materialize: copy code captured in registry.libraries.ui_components to <out>/ui_components
- import-only: create index that re-exports from original absolute paths captured in registry
"""
from __future__ import annotations

import argparse, json, os
from pathlib import Path
from typing import Optional, Iterable


DEFAULT_COMPONENTS = [
    "Button", "TextBox", "Dropdown", "Checkbox", "Radio", "Link", "Hover", "GenericComponent"
]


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


def _ts_class(name: str) -> str:
    if name == "Button":
        return (
            "import { Locator } from '@playwright/test';\n"
            "export class Button {\n"
            "  constructor(private loc: Locator) {}\n"
            "  async click() { await this.loc.click(); }\n"
            "  async expectVisible(expect: any) { await expect(this.loc).toBeVisible(); }\n"
            "}\n"
        )
    if name == "TextBox":
        return (
            "import { Locator } from '@playwright/test';\n"
            "export class TextBox {\n"
            "  constructor(private loc: Locator) {}\n"
            "  async fill(v: string) { await this.loc.fill(v); }\n"
            "  async clear() { await this.loc.fill(''); }\n"
            "  async value() { return this.loc.inputValue(); }\n"
            "}\n"
        )
    if name == "Dropdown":
        return (
            "import { Locator } from '@playwright/test';\n"
            "export class Dropdown {\n"
            "  constructor(private loc: Locator) {}\n"
            "  async selectByLabel(v: string) { await this.loc.selectOption({ label: v }); }\n"
            "  async selectByValue(v: string) { await this.loc.selectOption(v); }\n"
            "}\n"
        )
    if name == "Checkbox":
        return (
            "import { Locator } from '@playwright/test';\n"
            "export class Checkbox {\n"
            "  constructor(private loc: Locator) {}\n"
            "  async check() { await this.loc.check(); }\n"
            "  async uncheck() { await this.loc.uncheck(); }\n"
            "  async isChecked() { return this.loc.isChecked(); }\n"
            "}\n"
        )
    if name == "Radio":
        return (
            "import { Locator } from '@playwright/test';\n"
            "export class Radio {\n"
            "  constructor(private loc: Locator) {}\n"
            "  async check() { await this.loc.check(); }\n"
            "  async isChecked() { return this.loc.isChecked(); }\n"
            "}\n"
        )
    if name == "Link":
        return (
            "import { Locator } from '@playwright/test';\n"
            "export class Link {\n"
            "  constructor(private loc: Locator) {}\n"
            "  async click() { await this.loc.click(); }\n"
            "  async getHref() { return this.loc.getAttribute('href'); }\n"
            "}\n"
        )
    if name == "Hover":
        return (
            "import { Locator } from '@playwright/test';\n"
            "export class Hover {\n"
            "  constructor(private loc: Locator) {}\n"
            "  async hover() { await this.loc.hover(); }\n"
            "  async click() { await this.loc.click(); }\n"
            "}\n"
        )
    # GenericComponent fallback
    return (
        "import { Locator } from '@playwright/test';\n"
        "export class GenericComponent {\n"
        "  constructor(private loc: Locator) {}\n"
        "  locator() { return this.loc; }\n"
        "}\n"
    )


def _js_class(name: str) -> str:
    if name == "Button":
        return (
            "class Button { constructor(loc){ this.loc = loc; } async click(){ await this.loc.click(); } }\n"
            "module.exports = { Button };\n"
        )
    if name == "TextBox":
        return (
            "class TextBox { constructor(loc){ this.loc = loc; } async fill(v){ await this.loc.fill(v); } async clear(){ await this.loc.fill(''); } async value(){ return this.loc.inputValue(); } }\n"
            "module.exports = { TextBox };\n"
        )
    if name == "Dropdown":
        return (
            "class Dropdown { constructor(loc){ this.loc = loc; } async selectByLabel(v){ await this.loc.selectOption({ label: v }); } async selectByValue(v){ await this.loc.selectOption(v); } }\n"
            "module.exports = { Dropdown };\n"
        )
    if name == "Checkbox":
        return (
            "class Checkbox { constructor(loc){ this.loc = loc; } async check(){ await this.loc.check(); } async uncheck(){ await this.loc.uncheck(); } async isChecked(){ return this.loc.isChecked(); } }\n"
            "module.exports = { Checkbox };\n"
        )
    if name == "Radio":
        return (
            "class Radio { constructor(loc){ this.loc = loc; } async check(){ await this.loc.check(); } async isChecked(){ return this.loc.isChecked(); } }\n"
            "module.exports = { Radio };\n"
        )
    if name == "Link":
        return (
            "class Link { constructor(loc){ this.loc = loc; } async click(){ await this.loc.click(); } async getHref(){ return this.loc.getAttribute('href'); } }\n"
            "module.exports = { Link };\n"
        )
    if name == "Hover":
        return (
            "class Hover { constructor(loc){ this.loc = loc; } async hover(){ await this.loc.hover(); } async click(){ await this.loc.click(); } }\n"
            "module.exports = { Hover };\n"
        )
    return (
        "class GenericComponent { constructor(loc){ this.loc = loc; } locator(){ return this.loc; } }\n"
        "module.exports = { GenericComponent };\n"
    )


def _materialize_from_registry(registry_path: str, out_dir: Path, ts: bool) -> None:
    robj = json.loads(Path(registry_path).read_text(encoding="utf-8"))
    libs = ((robj.get("libraries") or {}).get("ui_components") or []) if isinstance(robj, dict) else []
    out_dir.mkdir(parents=True, exist_ok=True)
    for ent in libs:
        code = ent.get("code")
        src = ent.get("source") or ""
        base = Path(src).name if src else (ent.get("component") or "component") + (".ts" if ts else ".js")
        (out_dir / base).write_text(code, encoding="utf-8")
    # index
    if ts:
        idx = ["// UI Components index (materialized)\n"]
        for ent in libs:
            src = ent.get("source") or ""
            stem = Path(src).stem if src else (ent.get("component") or None)
            if stem:
                idx.append(f"export * from './{stem}';\n")
        (out_dir / "index.ts").write_text("".join(idx), encoding="utf-8")
    else:
        idx = ["// UI Components index (materialized)\n", "module.exports = {\n"]
        for ent in libs:
            src = ent.get("source") or ""
            stem = Path(src).stem if src else (ent.get("component") or None)
            if stem:
                idx.append(f"  ...require('./{stem}'),\n")
        idx.append("};\n")
        (out_dir / "index.js").write_text("".join(idx), encoding="utf-8")


def _import_only_index(registry_path: str, out_dir: Path, ts: bool) -> None:
    robj = json.loads(Path(registry_path).read_text(encoding="utf-8"))
    libs = ((robj.get("libraries") or {}).get("ui_components") or []) if isinstance(robj, dict) else []
    out_dir.mkdir(parents=True, exist_ok=True)
    if ts:
        lines = ["// UI Components index (import-only)\n"]
        for ent in libs:
            src = ent.get("source")
            if not src:
                continue
            p = _rel_spec(out_dir, src, drop_ext=True)
            lines.append(f"export * from '{p}';\n")
        (out_dir / "index.ts").write_text("".join(lines), encoding="utf-8")
    else:
        lines = ["// UI Components index (import-only)\n", "module.exports = {\n"]
        for ent in libs:
            src = ent.get("source")
            name = ent.get("component") or (Path(src).stem if src else None)
            if not src or not name:
                continue
            p = _rel_spec(out_dir, src, drop_ext=True)
            lines.append(f"  {name}: require('{p}'),\n")
        lines.append("};\n")
        (out_dir / "index.js").write_text("".join(lines), encoding="utf-8")


def _generate_components(out_dir: Path, names: Iterable[str], ts: bool) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    for n in names:
        code = _ts_class(n) if ts else _js_class(n)
        filename = f"{n}.{'ts' if ts else 'js'}"
        (out_dir / filename).write_text(code, encoding="utf-8")
    # index
    if ts:
        idx = ["// UI Components index (generated)\n"]
        for n in names:
            idx.append(f"export * from './{n}';\n")
        (out_dir / "index.ts").write_text("".join(idx), encoding="utf-8")
    else:
        idx = ["// UI Components index (generated)\n", "module.exports = {\n"]
        for n in names:
            idx.append(f"  ...require('./{n}'),\n")
        idx.append("};\n")
        (out_dir / "index.js").write_text("".join(idx), encoding="utf-8")


def generate(registry_path: Optional[str], out_dir: str, *, mode: str = "generate", components: Optional[str] = None, ts: bool = False) -> str:
    out_root = Path(out_dir) / "ui_components"
    names = [n.strip() for n in (components.split(",") if components else DEFAULT_COMPONENTS) if n.strip()]
    mode_l = (mode or "generate").lower()
    if mode_l == "generate":
        _generate_components(out_root, names, ts)
        print(f"✅ Generated UI components in {out_root}")
        return str(out_root)
    if mode_l == "smart":
        if not registry_path:
            # fall back to generate when no registry
            _generate_components(out_root, names, ts)
            print(f"✅ Smart mode fallback: generated UI components in {out_root}")
            return str(out_root)
        # import-only for known components + generate missing
        robj = json.loads(Path(registry_path).read_text(encoding="utf-8"))
        libs = ((robj.get("libraries") or {}).get("ui_components") or []) if isinstance(robj, dict) else []
        known = {ent.get("component") for ent in libs if ent.get("component")}
        out_root.mkdir(parents=True, exist_ok=True)
        idx_ts: list[str] = ["// UI Components index (smart)\n"] if ts else []
        idx_js: list[str] = ["// UI Components index (smart)\n", "module.exports = {\n"] if not ts else []
        # import-only entries
        for ent in libs:
            comp = ent.get("component")
            src = ent.get("source")
            if not comp or not src or comp not in names:
                continue
            p = _rel_spec(out_root, src, drop_ext=True)
            if ts:
                idx_ts.append(f"export * from '{p}';\n")
            else:
                idx_js.append(f"  {comp}: require('{p}'),\n")
        # generate missing
        missing = [c for c in names if c not in known]
        if missing:
            _generate_components(out_root, missing, ts)
        # complete index
        for comp in missing:
            if ts:
                idx_ts.append(f"export * from './{comp}';\n")
            else:
                idx_js.append(f"  ...require('./{comp}'),\n")
        if ts:
            (out_root / "index.ts").write_text("".join(idx_ts), encoding="utf-8")
        else:
            idx_js.append("};\n")
            (out_root / "index.js").write_text("".join(idx_js), encoding="utf-8")
        print(f"✅ Smart UI components ready in {out_root}")
        return str(out_root)
    if not registry_path:
        raise ValueError("--registry is required for materialize/import-only modes")
    if mode_l == "materialize":
        # Check if registry has UI components
        robj = json.loads(Path(registry_path).read_text(encoding="utf-8"))
        libs = ((robj.get("libraries") or {}).get("ui_components") or []) if isinstance(robj, dict) else []

        if not libs:
            # Fallback to generate when registry is empty
            print(f"⚠️  No UI components in registry, falling back to generate mode")
            _generate_components(out_root, names, ts)
            print(f"✅ Generated UI components in {out_root}")
            return str(out_root)

        _materialize_from_registry(registry_path, out_root, ts)
        print(f"✅ Materialized UI components in {out_root}")
        return str(out_root)
    if mode_l == "import-only":
        _import_only_index(registry_path, out_root, ts)
        print(f"✅ Created UI components import-only index in {out_root}")
        return str(out_root)
    raise ValueError(f"Unknown mode: {mode}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workflow-dir", required=False, help="Workflow directory (accepted for pipeline consistency)")
    ap.add_argument("--debug", action="store_true", help="Enable debug logging")
    ap.add_argument("--registry", required=False, help="Registry JSON with libraries.ui_components (required for materialize/import-only)")
    ap.add_argument("--out-dir", required=True, help="Root output directory; UI components under <out-dir>/ui_components")
    ap.add_argument("--mode", choices=["generate","materialize","import-only","smart"], default="generate")
    ap.add_argument("--components", required=False, help="Comma-separated component names to generate; defaults to a standard set")
    ap.add_argument("--ts", action="store_true", help="Emit TypeScript components and index.ts")
    ap.add_argument("--project", required=False, help="Project root; resolve relative input/artifacts/out paths under this directory")
    args = ap.parse_args()

    project = getattr(args, "project", None)
    registry_p = _resolve_project_path(project, args.registry)
    out_dir_p = _resolve_project_path(project, args.out_dir)

    return generate(
        registry_p,
        out_dir_p,
        mode=args.mode,
        components=getattr(args, "components", None),
        ts=args.ts,
    )


if __name__ == "__main__":
    main()
