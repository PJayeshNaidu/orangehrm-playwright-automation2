import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


def _safe_json_load(p: Path) -> Any:
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


def _ensure_imports(text: str, ts: bool, *, add_utils: bool = True, add_pom: bool = True, add_ui: bool = True) -> str:
    has_utils = ("/utils'" in text) or ('/utils"' in text) or ("require('../utils')" in text)
    has_pom = ("/pages'" in text) or ('/pages"' in text) or ("require('../pages')" in text)
    has_ui = ("/ui_components'" in text) or ('/ui_components"' in text) or ("require('../ui_components')" in text)
    prelude: List[str] = []
    if ts:
        if add_utils and not has_utils:
            prelude.append("import * as Utils from '../utils';\n")
        if add_pom and not has_pom:
            prelude.append("import * as POM from '../pages';\n")
        if add_ui and not has_ui:
            prelude.append("import * as UI from '../ui_components';\n")
    else:
        if add_utils and not has_utils:
            prelude.append("const Utils = require('../utils');\n")
        if add_pom and not has_pom:
            prelude.append("const POM = require('../pages');\n")
        if add_ui and not has_ui:
            prelude.append("const UI = require('../ui_components');\n")
    if prelude:
        return "".join(prelude) + "\n" + text
    return text


def _alias_from_selector(selector: str, locators: Dict[str, str]) -> Optional[str]:
    # Exact match first
    for alias, sel in locators.items():
        if sel == selector:
            return alias
    # Contains heuristic (avoid too many false positives; only for longer selectors)
    if len(selector) >= 6:
        for alias, sel in locators.items():
            if sel and selector in sel:
                return alias
    return None


def _norm_token(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9]", "", s or "").lower()


def _camel(s: str) -> str:
    parts = re.split(r"[^A-Za-z0-9]+", s)
    return "".join(p[:1].upper() + p[1:] for p in parts if p)


def _find_pom_method(alias: str, action: str, poms: List[Dict[str, Any]]) -> Optional[Tuple[str, str, Optional[str]]]:
    # Return (class, method, source)
    atok = _norm_token(alias)
    actok = _norm_token(action)
    for ent in poms:
        cls = ent.get("class") or ""
        methods = ent.get("methods") or []
        for m in methods:
            mtok = _norm_token(m)
            if atok and atok in mtok and actok and actok in mtok:
                return cls, m, ent.get("source")
    # Weak fallback: allow alias match only
    for ent in poms:
        cls = ent.get("class") or ""
        methods = ent.get("methods") or []
        for m in methods:
            if _norm_token(alias) in _norm_token(m):
                return cls, m, ent.get("source")
    return None


def _find_utils_fn(alias: str, action: str, utils: List[Dict[str, Any]]) -> Optional[Tuple[str, str, Optional[str]]]:
    # Return (moduleName, exportName, source)
    actok = _camel(action)
    alias_c = _camel(alias)
    candidates = [f"{action}{alias_c}", f"{actok}{alias_c}", f"{action}_{alias_c}", f"{actok}_{alias_c}"]
    for ent in utils:
        mod = ent.get("module") or "utils"
        exports = ent.get("exports") or []
        for ex in exports:
            if ex in candidates or _norm_token(alias) in _norm_token(ex):
                return mod, ex, ent.get("source")
    return None

# Match static POM calls like: await POM.LoginPage.fillSomething(args)
_POM_STATIC_CALL_RX = re.compile(r"\bPOM\.([A-Za-z_][A-Za-z0-9_]*)\.([A-Za-z_][A-Za-z0-9_]*)\(([^)]*)\)")

def _split_action_alias_from_method(method: str) -> tuple[Optional[str], Optional[str]]:
    # Heuristics: prefixes 'fill', 'click', 'select' optionally separated by '_' then alias
    m = re.match(r"^(fill|click|select)_?(.+)$", method)
    if not m:
        return None, None
    action = m.group(1)
    alias = m.group(2)
    return action, alias

def _find_pom_method_in_class(class_name: str, alias: str, action: str, poms: list[dict]) -> Optional[tuple[str, Optional[str]]]:
    # Look through registry POMs for a method matching action/alias in the given class
    target = None
    src_path = None
    alias_l = alias.lower()
    for ent in poms or []:
        classes = ent.get("classes") or []
        if class_name not in classes:
            continue
        src_path = ent.get("source") or src_path
        methods = ent.get("methods") or []
        for m in methods:
            name = m.get("name") or ""
            n_l = name.lower()
            if n_l == f"{action}_{alias_l}" or (n_l.startswith(action) and alias_l in n_l):
                target = name
                break
        if target:
            break
    if target:
        return target, src_path
    return None


_CLICK_RX = re.compile(r"await\s+this\.page\.locator\((['\"])(.+?)\1\)\.click\(\)\s*;?")
_FILL_RX = re.compile(r"await\s+this\.page\.locator\((['\"])(.+?)\1\)\.fill\((.+?)\)\s*;?")
_SELECT_RX = re.compile(r"await\s+this\.page\.locator\((['\"])(.+?)\1\)\.selectOption\((.+?)\)\s*;?")
_POM_FILL_FIELD_RX = re.compile(r"POM\.fillField\(\s*this\.page\s*,\s*([^,]+)\s*,\s*([^)]+)\)")
_POM_CLICK_CONTROL_RX = re.compile(r"POM\.clickControl\(\s*this\.page\s*,\s*([^)]+)\)")
_POM_SELECT_OPTION_RX = re.compile(r"POM\.selectOption\(\s*this\.page\s*,\s*([^,]+)\s*,\s*([^)]+)\)")
_POM_EXPECT_VISIBLE_RX = re.compile(r"POM\.expectVisible\(\s*this\.page\s*,\s*([^)]+)\)")




def rewrite_stepdefs(stepdefs_path: str, reuse_index_path: str, ts: bool = True) -> tuple[int, Dict[str, Any]]:
    f = Path(stepdefs_path)
    if not f.exists():
        return 0, {"file": stepdefs_path, "type": "stepdefs", "replacements": 0, "unresolved": 0}
    idx = _safe_json_load(Path(reuse_index_path)) or {}
    locators: Dict[str, str] = idx.get("locators", {}) or {}
    poms: List[Dict[str, Any]] = idx.get("poms", []) or []
    utils: List[Dict[str, Any]] = idx.get("utils", []) or []

    src = f.read_text(encoding="utf-8")
    original = src
    src = _ensure_imports(src, ts, add_utils=True, add_pom=True, add_ui=False)

    replacements = 0
    stats = {
        "file": stepdefs_path,
        "type": "stepdefs",
        "total_click": 0,
        "total_fill": 0,
        "total_select": 0,
        "replaced_click_pom": 0,
        "replaced_click_utils": 0,
        "replaced_fill_pom": 0,
        "replaced_fill_utils": 0,
        "replaced_select_pom": 0,
        "replaced_select_utils": 0,
    }

    lines = src.splitlines()
    new_lines: List[str] = []
    for line in lines:
        # First, map simple POM facade helpers onto alias-aware Utils.actions helpers
        m_fill_facade = _POM_FILL_FIELD_RX.search(line)
        if m_fill_facade:
            field_arg = m_fill_facade.group(1).strip()
            value_arg = m_fill_facade.group(2).strip()
            new_lines.append(f"await Utils.actions.fillInput(this.page, {field_arg}, {value_arg});")
            replacements += 1
            continue

        m_click_facade = _POM_CLICK_CONTROL_RX.search(line)
        if m_click_facade:
            ctrl_arg = m_click_facade.group(1).strip()
            new_lines.append(f"await Utils.actions.clickButton(this.page, {ctrl_arg});")
            replacements += 1
            continue

        m_select_facade = _POM_SELECT_OPTION_RX.search(line)
        if m_select_facade:
            field_arg = m_select_facade.group(1).strip()
            value_arg = m_select_facade.group(2).strip()
            new_lines.append(f"await Utils.actions.selectOption(this.page, {field_arg}, {value_arg});")
            replacements += 1
            continue

        m_expect_facade = _POM_EXPECT_VISIBLE_RX.search(line)
        if m_expect_facade:
            page_arg = m_expect_facade.group(1).strip()
            new_lines.append(f"await Utils.actions.expectVisible(this.page, {page_arg});")
            replacements += 1
            continue


        m = _CLICK_RX.search(line)
        # Convert static POM calls to instance calls and align method names if possible
        m_static = _POM_STATIC_CALL_RX.search(line)
        if m_static:
            cls, method, args = m_static.group(1), m_static.group(2), m_static.group(3)
            new_method = method
            src_path = None
            action, alias = _split_action_alias_from_method(method)
            if action and alias:
                pm2 = _find_pom_method_in_class(cls, alias, action, poms)
                if pm2:
                    new_method, src_path = pm2
            new_lines.append(f"await (new POM.{cls}(this.page)).{new_method}({args});")
            if src_path:
                new_lines.append(f"// reuse: POM {cls}.{new_method} (registry:{src_path})")
            else:
                new_lines.append(f"// reuse: POM {cls}.{new_method}")
            replacements += 1
            continue

        if m:
            stats["total_click"] += 1
            selector = m.group(2)
            alias = _alias_from_selector(selector, locators) or selector
            pm = _find_pom_method(alias, "click", poms)
            if pm:
                cls, method, src_path = pm
                new_lines.append(f"await (new POM.{cls}(this.page)).{method}();")
                new_lines.append(f"// reuse: POM {cls}.{method} (registry:{src_path})")
                replacements += 1
                stats["replaced_click_pom"] += 1
                continue
            uf = _find_utils_fn(alias, "click", utils)
            if uf:
                mod, ex, src_path = uf
                call = f"await Utils.{mod}.{ex}();"
                new_lines.append(call)
                new_lines.append(f"// reuse: Utils {mod}.{ex} (registry:{src_path})")
                replacements += 1
                stats["replaced_click_utils"] += 1
                continue
            # no safe replacement
            new_lines.append(line)
            continue

        m = _FILL_RX.search(line)
        if m:
            stats["total_fill"] += 1
            selector = m.group(2)
            arg = m.group(3)
            alias = _alias_from_selector(selector, locators) or selector
            pm = _find_pom_method(alias, "fill", poms)
            if pm:
                cls, method, src_path = pm
                new_lines.append(f"await (new POM.{cls}(this.page)).{method}({arg});")
                new_lines.append(f"// reuse: POM {cls}.{method} (registry:{src_path})")
                replacements += 1
                stats["replaced_fill_pom"] += 1
                continue
            uf = _find_utils_fn(alias, "fill", utils)
            if uf:
                mod, ex, src_path = uf
                new_lines.append(f"await Utils.{mod}.{ex}({arg});")
                new_lines.append(f"// reuse: Utils {mod}.{ex} (registry:{src_path})")
                replacements += 1
                stats["replaced_fill_utils"] += 1
                continue
            new_lines.append(line)
            continue

        m = _SELECT_RX.search(line)
        if m:
            stats["total_select"] += 1
            selector = m.group(2)
            arg = m.group(3)
            alias = _alias_from_selector(selector, locators) or selector
            pm = _find_pom_method(alias, "select", poms)
            if pm:
                cls, method, src_path = pm
                new_lines.append(f"await (new POM.{cls}(this.page)).{method}({arg});")
                new_lines.append(f"// reuse: POM {cls}.{method} (registry:{src_path})")
                replacements += 1
                stats["replaced_select_pom"] += 1
                continue
            uf = _find_utils_fn(alias, "select", utils)
            if uf:
                mod, ex, src_path = uf
                new_lines.append(f"await Utils.{mod}.{ex}({arg});")
                new_lines.append(f"// reuse: Utils {mod}.{ex} (registry:{src_path})")
                replacements += 1
                stats["replaced_select_utils"] += 1
                continue
            new_lines.append(line)
            continue

        new_lines.append(line)

    total_opportunities = stats["total_click"] + stats["total_fill"] + stats["total_select"]
    stats["replacements"] = replacements
    stats["unresolved"] = max(0, total_opportunities - replacements)

    if replacements:
        header = f"// reuse-summary: {replacements} replacements from registry index\n"
        out_text = header + "\n".join(new_lines)
    else:
        out_text = "\n".join(new_lines)

    if out_text != original:
        f.write_text(out_text, encoding="utf-8")
    return replacements, stats


# --- POM rewriter: wrap raw locators with UI components ---
_POM_LOC_CLICK_RX = re.compile(r"await\s+this\.page\.locator\((['\"])(.+?)\1\)\.click\(\)\s*;\s*(\})?")
_POM_LOC_FILL_RX = re.compile(r"await\s+this\.page\.locator\((['\"])(.+?)\1\)\.fill\((.+?)\)\s*;\s*(\})?")
_POM_LOC_SELECT_RX = re.compile(r"await\s+this\.page\.locator\((['\"])(.+?)\1\)\.selectOption\((.+?)\)\s*;\s*(\})?")
_POM_ALIAS_CLICK_RX = re.compile(r"await\s+this\.([A-Za-z0-9_]+)\.click\(\)\s*;\s*(\})?")
_POM_ALIAS_FILL_RX = re.compile(r"await\s+this\.([A-Za-z0-9_]+)\.fill\((.+?)\)\s*;\s*(\})?")
_POM_ALIAS_SELECT_RX = re.compile(r"await\s+this\.([A-Za-z0-9_]+)\.selectOption\((.+?)\)\s*;\s*(\})?")


def _ensure_ui_import(text: str, ts: bool) -> str:
    has_ui = ("/ui_components'" in text) or ('/ui_components"' in text) or ("require('../ui_components')" in text)
    if has_ui:
        return text
    if ts:
        return "import * as UI from '../ui_components';\n\n" + text
    return "const UI = require('../ui_components');\n\n" + text


def rewrite_poms(pom_dir: str, ts: bool = True) -> tuple[int, Dict[str, Any]]:
    d = Path(pom_dir)
    if not d.exists():
        return 0, {"type": "poms", "files_changed": 0, "replacements": 0}
    files_changed = 0
    stats: Dict[str, Any] = {
        "type": "poms",
        "files_changed": 0,
        "sel_click": 0,
        "sel_fill": 0,
        "sel_select": 0,
        "alias_click": 0,
        "alias_fill": 0,
        "alias_select": 0,
    }
    for fp in d.glob("*.ts" if ts else "*.js"):
        if fp.name in ("index.ts", "index.js"):
            continue
        src = fp.read_text(encoding="utf-8")
        original = src
        # Replace direct locator actions with UI wrappers (by selector)
        src, c1 = _POM_LOC_CLICK_RX.subn(lambda m: f"await (new UI.Button(this.page.locator({m.group(1)}{m.group(2)}{m.group(1)}))).click();\n// reuse: UI Button.click" + ("\n" + m.group(3) if m.group(3) else ""), src)
        stats["sel_click"] += c1
        src, c2 = _POM_LOC_FILL_RX.subn(lambda m: f"await (new UI.TextBox(this.page.locator({m.group(1)}{m.group(2)}{m.group(1)}))).fill({m.group(3)});\n// reuse: UI TextBox.fill" + ("\n" + m.group(4) if m.group(4) else ""), src)
        stats["sel_fill"] += c2
        src, c3 = _POM_LOC_SELECT_RX.subn(lambda m: f"await (new UI.Dropdown(this.page.locator({m.group(1)}{m.group(2)}{m.group(1)}))).selectByLabel({m.group(3)});\n// reuse: UI Dropdown.selectByLabel" + ("\n" + m.group(4) if m.group(4) else ""), src)
        stats["sel_select"] += c3
        # Replace getter-based actions with UI wrappers (by alias getter)
        src, a1 = _POM_ALIAS_CLICK_RX.subn(lambda m: f"await (new UI.Button(this.{m.group(1)})).click();\n// reuse: UI Button.click" + ("\n" + m.group(2) if m.group(2) else ""), src)
        stats["alias_click"] += a1
        src, a2 = _POM_ALIAS_FILL_RX.subn(lambda m: f"await (new UI.TextBox(this.{m.group(1)})).fill({m.group(2)});\n// reuse: UI TextBox.fill" + ("\n" + m.group(3) if m.group(3) else ""), src)
        stats["alias_fill"] += a2
        src, a3 = _POM_ALIAS_SELECT_RX.subn(lambda m: f"await (new UI.Dropdown(this.{m.group(1)})).selectByLabel({m.group(2)});\n// reuse: UI Dropdown.selectByLabel" + ("\n" + m.group(3) if m.group(3) else ""), src)
        stats["alias_select"] += a3
        if src != original:
            # Inject UI import only if we've added UI.* wrappers and no import exists yet
            needs_UI = ("new UI." in src) and ("/ui_components'" not in src) and ('/ui_components"' not in src) and ("require('../ui_components')" not in src)
            if needs_UI:
                if ts:
                    src = "import * as UI from '../ui_components';\n\n" + src
                else:
                    src = "const UI = require('../ui_components');\n\n" + src
            fp.write_text(src, encoding="utf-8")
            files_changed += 1
    stats["files_changed"] = files_changed
    stats["replacements"] = stats["sel_click"] + stats["sel_fill"] + stats["sel_select"] + stats["alias_click"] + stats["alias_fill"] + stats["alias_select"]
    return files_changed, stats


# --- Utils rewriter: replace raw locator actions with UI wrappers ---
_UTIL_LOC_CLICK_RX = re.compile(r"await\s+(?:this\.)?page\.locator\((['\"])(.+?)\1\)\.click\(\)\s*;?")
_UTIL_LOC_FILL_RX = re.compile(r"await\s+(?:this\.)?page\.locator\((['\"])(.+?)\1\)\.fill\((.+?)\)\s*;?")
_UTIL_LOC_SELECT_RX = re.compile(r"await\s+(?:this\.)?page\.locator\((['\"])(.+?)\1\)\.selectOption\((.+?)\)\s*;?")


def rewrite_utils(utils_dir: str, reuse_index_path: Optional[str] = None, ts: bool = True) -> tuple[int, Dict[str, Any]]:
    d = Path(utils_dir)
    if not d.exists():
        return 0, {"type": "utils", "files_changed": 0, "replacements": 0}
    # Load compact index if provided (to prefer POM methods where possible)
    idx = _safe_json_load(Path(reuse_index_path)) if reuse_index_path else None
    locators: Dict[str, str] = (idx.get("locators") if isinstance(idx, dict) else {}) or {}
    poms: List[Dict[str, Any]] = (idx.get("poms") if isinstance(idx, dict) else []) or []

    files_changed = 0
    stats: Dict[str, Any] = {
        "type": "utils",
        "files_changed": 0,
        "pom_click": 0,
        "pom_fill": 0,
        "pom_select": 0,
        "ui_click": 0,
        "ui_fill": 0,
        "ui_select": 0,
    }
    for fp in d.glob("*.ts" if ts else "*.js"):
        src = fp.read_text(encoding="utf-8")
        original = src
        src = _ensure_ui_import(src, ts)
        # Prefer POM method calls if we can map selector->alias and alias/action->POM method
        def wrap_click(m):
            quote, sel = m.group(1), m.group(2)
            prefix = "this.page" if "this.page" in src else "page"
            alias = _alias_from_selector(sel, locators) or sel
            pm = _find_pom_method(alias, "click", poms) if poms else None
            if pm:
                cls, method, src_path = pm
                stats["pom_click"] += 1
                return f"await (new POM.{cls}({prefix})).{method}();\n// reuse: POM {cls}.{method} (registry:{src_path})"
            # Fallback to UI wrapper
            stats["ui_click"] += 1
            return f"await (new UI.Button({prefix}.locator({quote}{sel}{quote}))).click();\n// reuse: UI Button.click"

        def wrap_fill(m):
            quote, sel, arg = m.group(1), m.group(2), m.group(3)
            prefix = "this.page" if "this.page" in src else "page"
            alias = _alias_from_selector(sel, locators) or sel
            pm = _find_pom_method(alias, "fill", poms) if poms else None
            if pm:
                cls, method, src_path = pm
                stats["pom_fill"] += 1
                return f"await (new POM.{cls}({prefix})).{method}({arg});\n// reuse: POM {cls}.{method} (registry:{src_path})"
            stats["ui_fill"] += 1
            return f"await (new UI.TextBox({prefix}.locator({quote}{sel}{quote}))).fill({arg});\n// reuse: UI TextBox.fill"

        def wrap_select(m):
            quote, sel, arg = m.group(1), m.group(2), m.group(3)
            prefix = "this.page" if "this.page" in src else "page"
            alias = _alias_from_selector(sel, locators) or sel
            pm = _find_pom_method(alias, "select", poms) if poms else None
            if pm:
                cls, method, src_path = pm
                stats["pom_select"] += 1
                return f"await (new POM.{cls}({prefix})).{method}({arg});\n// reuse: POM {cls}.{method} (registry:{src_path})"
            stats["ui_select"] += 1
            return f"await (new UI.Dropdown({prefix}.locator({quote}{sel}{quote}))).selectByLabel({arg});\n// reuse: UI Dropdown.selectByLabel"

        new_src = _UTIL_LOC_CLICK_RX.sub(wrap_click, src)
        new_src = _UTIL_LOC_FILL_RX.sub(wrap_fill, new_src)
        new_src = _UTIL_LOC_SELECT_RX.sub(wrap_select, new_src)
        if new_src != original:
            # Inject imports only if we actually wrapped something
            needs_pOM = ("new POM." in new_src) and ("/pages'" not in new_src) and ('/pages"' not in new_src) and ("require('../pages')" not in new_src)
            needs_UI = ("new UI." in new_src) and ("/ui_components'" not in new_src) and ('/ui_components"' not in new_src) and ("require('../ui_components')" not in new_src)
            prelude = ""
            if needs_pOM:
                prelude += ("import * as POM from '../pages';\n" if ts else "const POM = require('../pages');\n")
            if needs_UI:
                prelude += ("import * as UI from '../ui_components';\n" if ts else "const UI = require('../ui_components');\n")
            if prelude:
                new_src = prelude + "\n" + new_src
            fp.write_text(new_src, encoding="utf-8")
            files_changed += 1
    stats["files_changed"] = files_changed
    stats["replacements"] = stats["pom_click"] + stats["pom_fill"] + stats["pom_select"] + stats["ui_click"] + stats["ui_fill"] + stats["ui_select"]
    return files_changed, stats


def main():
    import argparse
    ap = argparse.ArgumentParser(description="Rewrite stepdefs to reuse POM/Utils/UI components where possible")
    ap.add_argument("--workflow-dir", required=False, help="Workflow directory (accepted for pipeline consistency)")
    ap.add_argument("--debug", action="store_true", help="Enable debug logging")
    ap.add_argument("--stepdefs", required=False)
    ap.add_argument("--poms", required=False)
    ap.add_argument("--utils", required=False)
    ap.add_argument("--reuse-index", required=False)
    ap.add_argument("--ts", action="store_true")
    args = ap.parse_args()
    total_changed = 0
    if args.reuse_index and args.stepdefs:
        n, s = rewrite_stepdefs(args.stepdefs, args.reuse_index, ts=args.ts)
        total_changed += int(n)
        print(f"stepdefs: replacements={s.get('replacements', 0)}, unresolved={s.get('unresolved', 0)}")
    if args.poms:
        n, s = rewrite_poms(args.poms, ts=args.ts)
        total_changed += int(n)
        print(f"poms: files_changed={s.get('files_changed', 0)}, replacements={s.get('replacements', 0)}")
    if args.utils:
        n, s = rewrite_utils(args.utils, args.reuse_index, ts=args.ts)
        total_changed += int(n)
        print(f"utils: files_changed={s.get('files_changed', 0)}, pom_pref={s.get('pom_click',0)+s.get('pom_fill',0)+s.get('pom_select',0)}, ui_wrapped={s.get('ui_click',0)+s.get('ui_fill',0)+s.get('ui_select',0)}")
    print(f"\u2705 Rewriter applied changes to {total_changed} file(s)")


if __name__ == "__main__":
    main()
