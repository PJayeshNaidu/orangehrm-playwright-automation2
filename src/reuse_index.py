import json
import re
from pathlib import Path
from typing import Dict, List, Any, Optional

# Compact reuse index builder
# Reads the (potentially large) registry.json and an optional locator json
# Produces a small artifacts/reuse_index.json with just names, signatures, and source refs


def _safe_read_json(p: Path) -> Any:
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


def _extract_pom_classes_and_methods(code: str) -> Dict[str, List[str]]:
    # Very light heuristic: find class X ... { \n  methodName( ... ) { ... }
    result: Dict[str, List[str]] = {}
    if not isinstance(code, str):
        return result
    # Find class declarations
    for m in re.finditer(r"class\s+([A-Za-z0-9_]+)\s*", code):
        cls = m.group(1)
        result.setdefault(cls, [])
    # Extract methods (public instance methods)
    # Skip constructors and private (#) methods
    for m in re.finditer(r"\n\s*([A-Za-z0-9_]+)\s*\([^)]*\)\s*\{", code):
        name = m.group(1)
        if name not in ("constructor",):
            # We cannot reliably map to a class without full AST; store globally and let rewriter match by naming
            result.setdefault("__global__", []).append(name)
    return result


def _extract_exported_functions(code: str) -> List[str]:
    if not isinstance(code, str):
        return []
    names: List[str] = []
    # ESM exports
    for m in re.finditer(r"export\s+function\s+([A-Za-z0-9_]+)\s*\(", code):
        names.append(m.group(1))
    for m in re.finditer(r"export\s+const\s+([A-Za-z0-9_]+)\s*=\s*\(", code):
        names.append(m.group(1))
    # CommonJS: module.exports = { foo: ..., bar: ... }
    for m in re.finditer(r"module\.exports\s*=\s*\{([\s\S]*?)\}", code):
        body = m.group(1)
        for n in re.finditer(r"([A-Za-z0-9_]+)\s*:", body):
            names.append(n.group(1))
    return sorted(list({*names}))


def _extract_ui_component_class_and_methods(code: str) -> Dict[str, List[str]]:
    # Similar to POMs; many UI components are classes
    return _extract_pom_classes_and_methods(code)


def _extract_locators(locator_json_path: Optional[str]) -> Dict[str, str]:
    if not locator_json_path:
        return {}
    p = Path(locator_json_path)
    obj = _safe_read_json(p)
    mapping: Dict[str, str] = {}
    if isinstance(obj, dict):
        # Shape A: alias->selector directly
        locs = obj.get("locators")
        if isinstance(locs, dict):
            for alias, sel in locs.items():
                if isinstance(sel, str):
                    mapping[str(alias)] = sel
        # Shape B: pages -> { PageName: { controls: { aliasKey: { locator|selector: ... } } } }
        pages = obj.get("pages")
        if isinstance(pages, dict):
            for _pname, pdata in pages.items():
                ctrls = (pdata or {}).get("controls")
                if isinstance(ctrls, dict):
                    for alias, cobj in ctrls.items():
                        if isinstance(cobj, dict):
                            sel = cobj.get("selector") or cobj.get("locator")
                            if isinstance(alias, str) and isinstance(sel, str):
                                mapping[alias] = sel
        # Shape C: slim_context style: locator -> pages -> controls -> alias -> { locator }
        loc_root = obj.get("locator")
        if isinstance(loc_root, dict):
            pages2 = loc_root.get("pages")
            if isinstance(pages2, dict):
                for _pname, pdata in pages2.items():
                    ctrls = (pdata or {}).get("controls")
                    if isinstance(ctrls, dict):
                        for alias, cobj in ctrls.items():
                            if isinstance(cobj, dict):
                                sel = cobj.get("selector") or cobj.get("locator")
                                if isinstance(alias, str) and isinstance(sel, str):
                                    mapping[alias] = sel
        # Fallback: scan nested structures for alias/selector keys
        def walk(x: Any):
            if isinstance(x, dict):
                alias = x.get("alias") or x.get("name")
                sel = x.get("selector") or x.get("locator")
                if isinstance(alias, str) and isinstance(sel, str):
                    mapping[alias] = sel
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for it in x:
                    walk(it)
        walk(obj)
    return mapping


def build_reuse_index(registry_path: str, locator_json_path: Optional[str], out_path: Optional[str] = None) -> str:
    reg_p = Path(registry_path)
    robj = _safe_read_json(reg_p)
    libraries = (robj.get("libraries") or {}) if isinstance(robj, dict) else {}

    # Steps
    steps_idx: List[Dict[str, Any]] = []
    for ent in (libraries.get("steps") or []):
        pat = ent.get("pattern")
        ptype = ent.get("patternType")
        src = ent.get("source")
        if isinstance(pat, str):
            steps_idx.append({"pattern": pat, "type": ptype or "string", "source": src})

    # POMs: classes and method names
    poms_idx: List[Dict[str, Any]] = []
    for ent in (libraries.get("poms") or []):
        code = ent.get("code")
        src = ent.get("source")
        classes = _extract_pom_classes_and_methods(code or "")
        # Flatten class specific and global methods
        for cls, methods in classes.items():
            if cls == "__global__":
                continue
            poms_idx.append({"class": cls, "methods": methods or [], "source": src})
        if classes.get("__global__"):
            poms_idx.append({"class": "__global__", "methods": classes["__global__"], "source": src})

    # UI components
    ui_idx: List[Dict[str, Any]] = []
    for ent in (libraries.get("ui_components") or []):
        code = ent.get("code")
        src = ent.get("source")
        classes = _extract_ui_component_class_and_methods(code or "")
        for cls, methods in classes.items():
            if cls == "__global__":
                continue
            ui_idx.append({"component": cls, "methods": methods or [], "source": src})

    # Utils + helpers (exported functions)
    utils_idx: List[Dict[str, Any]] = []
    for ent in ((libraries.get("utils") or []) + (libraries.get("helpers") or [])):
        code = ent.get("code")
        src = ent.get("source")
        exports = _extract_exported_functions(code or "")
        if exports:
            utils_idx.append({"module": Path(src).stem if src else ent.get("module"), "exports": exports, "source": src})

    # Locators
    locators = _extract_locators(locator_json_path)

    # Reverse tokens (very small; alias and verbs)
    reverse: Dict[str, List[str]] = {}
    for alias in locators.keys():
        token = re.sub(r"[^A-Za-z0-9]", "", alias).lower()
        if token:
            reverse.setdefault(token, []).append(f"alias:{alias}")
    for comp in ui_idx:
        token = re.sub(r"[^A-Za-z0-9]", "", comp.get("component", "")).lower()
        if token:
            reverse.setdefault(token, []).append(f"ui:{comp['component']}")
    for pom in poms_idx:
        token = re.sub(r"[^A-Za-z0-9]", "", pom.get("class", "")).lower()
        if token:
            reverse.setdefault(token, []).append(f"pom:{pom['class']}")

    # Enrich reverse with alias_mapping.json synonyms if present alongside registry
    try:
        alias_map_path = reg_p.parent / "alias_mapping.json"
        amap = _safe_read_json(alias_map_path)
        if isinstance(amap, dict):
            for human, alias in amap.items():
                if not isinstance(human, str) or not isinstance(alias, str):
                    continue
                token = re.sub(r"[^A-Za-z0-9]", "", human).lower()
                if token and alias in locators:
                    reverse.setdefault(token, []).append(f"alias:{alias}")
    except Exception:
        pass

    idx = {
        "steps": steps_idx,
        "poms": poms_idx,
        "ui_components": ui_idx,
        "utils": utils_idx,
        "locators": locators,
        "reverse": reverse,
    }

    out_p = Path(out_path) if out_path else (reg_p.parent / "reuse_index.json")
    out_p.write_text(json.dumps(idx, indent=2), encoding="utf-8")
    return str(out_p)


def main():
    import argparse
    ap = argparse.ArgumentParser(description="Build a compact reuse index from registry + locator")
    ap.add_argument("--workflow-dir", required=False, help="Workflow directory (accepted for pipeline consistency)")
    ap.add_argument("--ts", action="store_true", help="Generate TypeScript artifacts (accepted for pipeline consistency)")
    ap.add_argument("--debug", action="store_true", help="Enable debug logging")
    ap.add_argument("--registry", required=True)
    ap.add_argument("--locator-json", required=False)
    ap.add_argument("--out", required=False, help="Output path for reuse index (default: alongside registry)")
    args = ap.parse_args()
    p = build_reuse_index(args.registry, args.locator_json, args.out)
    print(f"✅ Reuse index written to {p}")


if __name__ == "__main__":
    main()
