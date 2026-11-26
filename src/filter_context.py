"""
filter_context.py
Extract a slim subset of navigation_locator.json based on scenarios and flow notes.
- Analyzes scenarios (.txt/.md) and flow (.txt/.md) to identify relevant pages and controls
- Extracts only those pages and controls from navigation_locator.json
- Keeps only component types referenced by selected controls (from reusable components JSON)
- Reduces LLM prompt size and improves accuracy
"""
import re, json, argparse, sys, os
from pathlib import Path
from typing import Dict, Set, Any, List, Optional
from urllib.parse import urlparse
from .locator_utils import validate_locator


# Project-relative path resolution: only prefix paths under input/, artifacts/, or out/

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

# ---------------- Heuristics for better matching ----------------

def _normalize_text(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def _camel_to_words(name: str) -> List[str]:
    # Split CamelCase/PascalCase into tokens; also split on underscores
    base = re.sub(r"^[a-z]+_", "", name)  # drop prefixes like txt_, btn_
    parts = re.split(r"[_\s]+", base)
    tokens: List[str] = []
    for p in parts:
        tokens += re.findall(r"[A-Z]+(?=[A-Z][a-z]|[0-9]|$)|[A-Z]?[a-z]+|[0-9]+", p) or [p]
    return [t.lower() for t in tokens if t]


def _page_name_variants(page_name: str) -> List[str]:
    # Remove trailing 'Page'
    base = re.sub(r"page$", "", page_name, flags=re.IGNORECASE)
    tokens = _camel_to_words(base)
    phrase = " ".join(tokens)
    variants = {phrase}
    if len(tokens) > 1:
        variants.add(" ".join(reversed(tokens)))  # also consider reversed phrasing
    variants.add("".join(tokens))                 # also consider joined tokens
    return list(variants)


def _alias_variants(alias: str) -> List[str]:
    base_tokens = _camel_to_words(alias)
    if not base_tokens:
        return []
    phrase = " ".join(base_tokens)
    variants = {phrase, "".join(base_tokens)}
    if len(base_tokens) > 1:
        variants.add(" ".join(reversed(base_tokens)))
    return list(variants)


def extract_page_names(scenarios_text: str, flow_text: str, locator: Dict[str, Any]) -> Set[str]:
    """Extract page names mentioned in scenarios/flow using fuzzy heuristics."""
    text_norm = _normalize_text(scenarios_text + "\n" + flow_text)
    pages: Set[str] = set()

    for page_name in locator.get("pages", {}).keys():
        for v in _page_name_variants(page_name):
            if v and v in text_norm:
                pages.add(page_name)
                break

    return pages


def extract_control_aliases(scenarios_text: str, flow_text: str, locator: Dict[str, Any]) -> Set[str]:
    """Extract control aliases mentioned in scenarios/flow using fuzzy heuristics."""
    text_norm = _normalize_text(scenarios_text + "\n" + flow_text)
    candidates: Set[str] = set()

    for _, page_data in locator.get("pages", {}).items():
        for alias in page_data.get("controls", {}).keys():
            for v in _alias_variants(alias):
                if v and v in text_norm:
                    candidates.add(alias)
                    break

    return candidates


# ---------------- Raw-log–based extraction ----------------

def _normalize_selector(sel: str) -> str:
    """Normalize a CSS selector for fuzzy comparison (lowercase, collapse whitespace)."""
    return re.sub(r"\s+", " ", (sel or "").strip().lower())


def _extract_raw_log_signals(raw_log_path: str) -> Dict[str, Any]:
    """Parse a raw-log JSON and extract interaction signals.

    Returns a dict with:
      - selectors:   set of CSS selectors used in click / form_submit events
      - texts:       set of visible-text strings from click / form_submit events
      - field_names: set of fieldName values from input / checkbox events
      - urls:        set of URLs visited during navigation events
    """
    from .rawlog_reader import resolve_raw_log_path
    resolved_path = resolve_raw_log_path(raw_log_path)
    data = json.loads(Path(resolved_path).read_text(encoding="utf-8"))
    events = data.get("events", [])
    # Also pull from the top-level "actions" array if present (pre-filtered)
    actions = data.get("actions", [])
    all_events = events + [a for a in actions if a not in events]

    selectors: Set[str] = set()
    texts: Set[str] = set()
    field_names: Set[str] = set()
    urls: Set[str] = set()

    for ev in all_events:
        ev_type = ev.get("type", "")
        # Collect URLs from every event (useful for page identification)
        url = ev.get("url", "")
        if url:
            urls.add(url)

        if ev_type in ("click", "checkbox"):
            sel = ev.get("selector", "")
            if sel:
                selectors.add(sel)
            txt = (ev.get("text") or "").strip()
            if txt:
                texts.add(txt)
            fn = (ev.get("fieldName") or "").strip()
            if fn:
                field_names.add(fn)
        elif ev_type in ("input", "radio"):
            fn = (ev.get("fieldName") or "").strip()
            if fn:
                field_names.add(fn)
            sel = ev.get("selector", "")
            if sel:
                selectors.add(sel)
        elif ev_type == "select_change":
            fn = (ev.get("fieldName") or "").strip()
            if fn:
                field_names.add(fn)
            sel = ev.get("selector", "")
            if sel:
                selectors.add(sel)
        elif ev_type == "hover":
            sel = ev.get("selector", "")
            if sel:
                selectors.add(sel)
            txt = (ev.get("text") or "").strip()
            if txt:
                texts.add(txt)
        elif ev_type == "form_submit":
            sb = ev.get("submitButton") or {}
            sel = sb.get("selector", "")
            if sel:
                selectors.add(sel)
            txt = (sb.get("text") or "").strip()
            if txt:
                texts.add(txt)

    return {
        "selectors": selectors,
        "texts": texts,
        "field_names": field_names,
        "urls": urls,
    }


def _match_control_by_selector(control_locator: str, raw_selectors: Set[str]) -> bool:
    """Check if a control's locator matches any selector from the raw log.

    Handles both CSS selectors (exact or substring) and Playwright-style
    getByRole / getByText locators (match the quoted name against raw text).
    """
    loc = (control_locator or "").strip()
    if not loc:
        return False

    norm_loc = _normalize_selector(loc)
    for raw_sel in raw_selectors:
        norm_raw = _normalize_selector(raw_sel)
        # Exact match or one is a suffix/sub-selector of the other
        if norm_loc == norm_raw or norm_loc in norm_raw or norm_raw in norm_loc:
            return True
    return False


def _match_control_by_text(control_meta: Dict[str, Any], raw_texts: Set[str]) -> bool:
    """Check if a control's text property matches any text from raw log events."""
    ctrl_text = (control_meta.get("text") or "").strip()
    if not ctrl_text:
        return False
    ctrl_text_lower = ctrl_text.lower()
    for rt in raw_texts:
        if rt.lower() == ctrl_text_lower:
            return True
    return False


def _match_control_by_field_name(alias: str, control_meta: Dict[str, Any], raw_field_names: Set[str]) -> bool:
    """Check if a control alias or locator id matches a raw-log fieldName."""
    norm_fields = {fn.lower().replace("_", "").replace("-", "") for fn in raw_field_names}
    # Check alias tokens
    alias_tokens = _camel_to_words(alias)
    alias_joined = "".join(alias_tokens)
    if alias_joined and alias_joined in norm_fields:
        return True
    # Check locator for id-based selectors (e.g. input#devUser)
    loc = control_meta.get("locator", "")
    id_match = re.search(r"#([\w-]+)", loc)
    if id_match:
        loc_id = id_match.group(1).lower().replace("_", "").replace("-", "")
        if loc_id in norm_fields:
            return True
    return False


def extract_from_raw_log(
    raw_log_path: str, locator: Dict[str, Any]
) -> tuple:
    """Use raw-log interaction data to identify relevant pages and controls.

    Returns (pages: Set[str], aliases: Set[str]).
    """
    signals = _extract_raw_log_signals(raw_log_path)
    raw_selectors = signals["selectors"]
    raw_texts = signals["texts"]
    raw_fields = signals["field_names"]
    raw_urls = signals["urls"]

    matched_pages: Set[str] = set()
    matched_aliases: Set[str] = set()

    for page_name, page_data in locator.get("pages", {}).items():
        # URL-based page matching: if the page has a "path" and any raw URL contains it
        page_path = page_data.get("path", "")
        if page_path:
            for url in raw_urls:
                if page_path in url:
                    matched_pages.add(page_name)
                    break

        for alias, meta in page_data.get("controls", {}).items():
            ctrl_locator = meta.get("locator", "")
            if (
                _match_control_by_selector(ctrl_locator, raw_selectors)
                or _match_control_by_text(meta, raw_texts)
                or _match_control_by_field_name(alias, meta, raw_fields)
            ):
                matched_aliases.add(alias)
                matched_pages.add(page_name)

    return matched_pages, matched_aliases


# ---------------- Raw-log → fieldStrategies extraction (NEW) ----------------
#
# Turns the exhaustive, pre-ranked `strategies[]` arrays now emitted by
# codegen_with_screenshots.js into per-page control entries, so the slim
# locator can carry architecture-style `fieldStrategies` data. Pages are
# split deterministically by URL pathname.

# Priority tiers — mirror STRATEGY_TIERS in codegen_with_screenshots.js so a
# merged strategy list stays in the same priority order BasePage expects.
_STRATEGY_TIERS: Dict[str, int] = {
    "data-testid": 100, "data-test-id": 100, "data-test": 100, "data-qa": 100, "data-cy": 100,
    "id": 90, "role": 70,
    "aria-label": 65, "aria-labelledby": 65, "label": 65, "for": 65,
    "name": 60, "placeholder": 60, "title": 60, "alt": 60,
    "exact-text": 52, "text": 50, "xpath": 40, "css": 30, "xpath-absolute": 10,
}


def _strategy_tier(stype: str) -> int:
    if stype in _STRATEGY_TIERS:
        return _STRATEGY_TIERS[stype]
    if stype.startswith("data-"):
        return 80
    if stype.startswith("aria-"):
        return 45
    return 20


# Max strategies kept per type. An element has exactly one id / role / label /
# name etc., so 1 is right for those; css and xpath legitimately have a few
# distinct useful forms. This is what stops a field merged across several
# captures from accumulating two `id`s, three `label`s, etc.
_STRATEGY_TYPE_CAPS: Dict[str, int] = {"css": 3, "xpath": 2}
_DEFAULT_TYPE_CAP = 1


def _norm_strategy_value(v: Any) -> str:
    """Case/whitespace-insensitive value key for de-duplication."""
    return re.sub(r"\s+", " ", str(v or "")).strip().lower()


def _rank_strategies(raw: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """De-dupe, sort into priority order (best first), and cap per type.

    De-dup is case/whitespace-insensitive on the value, so `label "Last Name"`
    and `label "last name"` collapse. After ranking, each type is capped (see
    `_STRATEGY_TYPE_CAPS`) keeping the best-ranked entries — this is what keeps
    a field that was interacted with several times from carrying duplicate
    `id` / `label` strategies.
    """
    seen: Set[tuple] = set()
    deduped: List[Dict[str, Any]] = []
    for s in raw or []:
        key = (str(s.get("type", "")), _norm_strategy_value(s.get("value", "")))
        if key in seen:
            continue
        seen.add(key)
        deduped.append(s)

    indexed = list(enumerate(deduped))
    indexed.sort(
        key=lambda pair: (
            -(_strategy_tier(str(pair[1].get("type", ""))) - (35 if pair[1].get("unstable") else 0)),
            pair[0],
        )
    )

    counts: Dict[str, int] = {}
    capped: List[Dict[str, Any]] = []
    for _, s in indexed:
        stype = str(s.get("type", ""))
        cap = _STRATEGY_TYPE_CAPS.get(stype, _DEFAULT_TYPE_CAP)
        if counts.get(stype, 0) >= cap:
            continue
        counts[stype] = counts.get(stype, 0) + 1
        capped.append(s)
    return capped


def _merge_strategies(a: List[Dict[str, Any]], b: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Merge two strategy lists — de-dupe, re-rank, and cap per type."""
    return _rank_strategies(list(a or []) + list(b or []))


# Shell/router tokens that carry no page meaning — dropped from page names.
_GENERIC_ROUTE_TOKENS = {"home", "index", "app", "main", "default", "root", "pages", "page"}


def _route_from_url(url: str) -> str:
    """Return the meaningful route for a URL.

    Single-page apps route via the URL *fragment* (`.../Home/Index#/Patient/
    RegisterPatient/BasicInfo`), so the fragment — when present and non-trivial
    — is the real route. Otherwise fall back to the path.
    """
    parsed = urlparse(url or "")
    frag = (parsed.fragment or "").strip()
    if frag and frag.strip("/"):
        return frag
    return parsed.path or "/"


def _tokenize_route(route: str) -> List[str]:
    """Split a route into lowercase word tokens (camelCase- and slash-aware)."""
    tokens: List[str] = []
    for seg in re.split(r"[/\\]", route or ""):
        seg = seg.split("?")[0]
        seg = re.sub(r"\.[a-zA-Z0-9]+$", "", seg)  # strip extension
        # split CamelCase / digit boundaries, then non-alnum
        for part in re.split(r"[^a-zA-Z0-9]+", seg):
            tokens += re.findall(r"[A-Z]+(?=[A-Z][a-z]|[0-9]|$)|[A-Z]?[a-z]+|[0-9]+", part) or ([part] if part else [])
    return [t.lower() for t in tokens if t]


def _page_name_from_route(route: str) -> str:
    """`#/Patient/RegisterPatient/BasicInfo` -> `PatientRegisterBasicInfoPage`.

    Drops shell/router noise tokens and de-duplicates repeated tokens so an
    SPA route reads as a concise PascalCase page name. Empty route -> `HomePage`.
    """
    tokens = [t for t in _tokenize_route(route) if t not in _GENERIC_ROUTE_TOKENS]
    deduped: List[str] = []
    seen: Set[str] = set()
    for t in tokens:
        if t not in seen:
            seen.add(t)
            deduped.append(t)
    base = "".join(t.capitalize() for t in deduped) or "Home"
    return base + "Page"


# When a route has at least this many child routes that are ALL leaves, those
# children are treated as tabs/sections of one screen rather than separate pages.
# Default is 3 (restores intelligent grouping for wizards/tabs). Configurable via QE_TAB_SIBLING_THRESHOLD env var.
_TAB_SIBLING_THRESHOLD = int(os.getenv("QE_TAB_SIBLING_THRESHOLD", "3"))


def _build_route_page_map(routes: Set[str]) -> Dict[str, str]:
    """Map each observed route to a page name, collapsing tab-like siblings.

    Builds the route tree from all observed routes. When a parent route has at
    least `_TAB_SIBLING_THRESHOLD` children that are *all* leaves (no deeper
    routes), those children are collapsed into the parent's page — they look
    like tabs / wizard steps of a single screen. The tree root is never
    collapsed (that would merge unrelated top-level pages).

    App-agnostic: it relies only on route-tree shape, no app-specific names.
    e.g. `Patient/RegisterPatient/{BasicInfo,Address,Guarantor,Insurance,
    KinEmergencyContact}` -> one `PatientRegisterPage`, while
    `Patient/{SearchPatient,RegisterPatient}` stays split because
    `RegisterPatient` is itself a parent, not a leaf.
    """
    from collections import defaultdict

    seg_map: Dict[str, tuple] = {
        r: tuple(s for s in re.split(r"[/\\]", (r or "").split("?")[0]) if s)
        for r in routes
    }
    children: Dict[tuple, Set[tuple]] = defaultdict(set)
    for segs in seg_map.values():
        for i in range(len(segs)):
            children[segs[:i]].add(segs[: i + 1])

    def _is_leaf(node: tuple) -> bool:
        return len(children.get(node, ())) == 0

    collapsed_parents: Set[tuple] = {
        parent
        for parent, kids in children.items()
        if parent  # never collapse the tree root
        and len(kids) >= _TAB_SIBLING_THRESHOLD
        and all(_is_leaf(k) for k in kids)
    }

    route_page: Dict[str, str] = {}
    for route, segs in seg_map.items():
        parent = segs[:-1]
        page_segs = parent if parent in collapsed_parents else segs
        route_page[route] = _page_name_from_route("/".join(page_segs))
    return route_page


# Strategy types that carry a human-readable label, in preference order.
_HUMAN_KEY_TYPES = ("label", "aria-label", "aria-labelledby", "placeholder", "role", "title", "exact-text", "text")


def _human_key_from_strategies(strategies: List[Dict[str, Any]], fallback: str = "") -> str:
    """Pick the most human-readable field key from a strategy list.

    Prefers an associated label / aria-label / placeholder / accessible name
    over raw attribute identifiers, falling back to `fallback` (typically the
    element's `name`/`id`).
    """
    by_type: Dict[str, str] = {}
    for s in strategies or []:
        t = str(s.get("type", ""))
        if t not in by_type:
            by_type[t] = str(s.get("value", "")).strip()
    for t in _HUMAN_KEY_TYPES:
        v = by_type.get(t, "")
        if v:
            return v
    return fallback


def _alias_from_field_key(field_key: str, action: str) -> str:
    """Derive a control alias from a human field key + action hint."""
    tokens = [t for t in re.split(r"[^a-zA-Z0-9]+", field_key or "") if t]
    camel = "".join(t[:1].upper() + t[1:] for t in tokens) or "Field"
    prefix = {"fill": "txt", "select": "ddl", "hover": "mnu"}.get(action, "ctrl")
    return f"{prefix}_{camel}"[:60]


def _raw_element_records(raw_log_path: str) -> List[Dict[str, Any]]:
    """Parse a raw log into per-interaction element records.

    Each record: {fieldKey, route, selector, text, fieldName, action, strategies}.
    `route` is SPA-fragment-aware (see `_route_from_url`). `fieldKey` prefers a
    human-readable label (from the captured strategies) over raw attribute ids.
    `strategies` is taken straight from the (already ranked) event payload; when
    a log predates strategy capture it falls back to a single css strategy.
    """
    from .rawlog_reader import resolve_raw_log_path
    resolved_path = resolve_raw_log_path(raw_log_path)
    data = json.loads(Path(resolved_path).read_text(encoding="utf-8"))
    events = data.get("events", []) or []
    actions = data.get("actions", []) or []
    all_events = events + [a for a in actions if a not in events]

    records: List[Dict[str, Any]] = []
    for ev in all_events:
        et = ev.get("type", "")
        strategies = ev.get("strategies") or []
        route = _route_from_url(ev.get("url", "") or "")

        if et == "click":
            field_key = (ev.get("text") or "").strip() or (ev.get("buttonId") or "").strip()
            records.append({
                "fieldKey": field_key, "route": route,
                "selector": ev.get("selector", "") or "", "text": ev.get("text", "") or "",
                "fieldName": "", "action": "click", "strategies": strategies,
            })
        elif et in ("input", "checkbox", "radio"):
            attr_name = (ev.get("fieldName") or ev.get("selectedLabel") or "").strip()
            field_key = _human_key_from_strategies(strategies, fallback=attr_name)
            records.append({
                "fieldKey": field_key, "route": route,
                "selector": ev.get("selector", "") or "", "text": "",
                "fieldName": ev.get("fieldName", "") or "", "action": "fill",
                "strategies": strategies,
            })
        elif et == "select_change":
            # A <select> has no real <label for>, so codegen's label/text/role
            # name all fall back to the element's innerText — which is the
            # concatenation of every <option> ("--select--MaleFemaleOther").
            # That is useless both as a field key and as a locator strategy.
            # Prefer the name/id attribute for the key, and drop any strategy
            # that merely echoes the option-concatenation.
            attr_name = (ev.get("fieldName") or "").strip()
            field_key = attr_name or _human_key_from_strategies(strategies)
            text_vals = {
                str(s.get("value", ""))
                for s in strategies
                if s.get("type") in ("text", "exact-text")
            }
            select_strategies = [
                s for s in strategies
                if s.get("type") not in ("text", "exact-text")
                and not (s.get("type") in ("label", "role") and str(s.get("value", "")) in text_vals)
            ]
            records.append({
                "fieldKey": field_key, "route": route,
                "selector": ev.get("selector", "") or "", "text": "",
                "fieldName": ev.get("fieldName", "") or "", "action": "select",
                "strategies": select_strategies,
            })
        elif et == "hover":
            field_key = (ev.get("text") or "").strip()
            records.append({
                "fieldKey": field_key, "route": route,
                "selector": ev.get("selector", "") or "", "text": ev.get("text", "") or "",
                "fieldName": "", "action": "hover", "strategies": strategies,
            })
        elif et == "form_submit":
            sb = ev.get("submitButton") or {}
            sb_strategies = sb.get("strategies") or []
            field_key = (sb.get("text") or "").strip() or _human_key_from_strategies(sb_strategies)
            if field_key or sb_strategies:
                records.append({
                    "fieldKey": field_key, "route": route,
                    "selector": sb.get("selector", "") or "", "text": sb.get("text", "") or "",
                    "fieldName": "", "action": "click", "strategies": sb_strategies,
                })

    for r in records:
        # Drop `value`-type strategies: element value is mutable state, not a
        # locator. (Newer codegen no longer emits them; this also cleans logs
        # captured before that change.)
        r["strategies"] = [s for s in r["strategies"] if s.get("type") != "value"]
        # Fallback for pre-enhancement logs: synthesize a css strategy.
        if not r["strategies"] and r["selector"]:
            r["strategies"] = [{"type": "css", "value": r["selector"]}]

    return [r for r in records if r["fieldKey"] or r["strategies"]]


def _pages_from_raw_log(records: List[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    """Group element records into pages keyed by URL-route-derived page name.

    Routes are SPA-fragment-aware. Tab-like sibling routes are collapsed into a
    single page (see `_build_route_page_map`) so the page count stays sensible.
    Returns {PageName: {normalized_field_key: {fieldKey, alias, action,
    selector, text, fieldName, strategies}}}. Duplicate field keys within a
    page have their strategy lists merged and re-ranked.
    """
    route_page_map = _build_route_page_map({r["route"] for r in records})

    pages: Dict[str, Dict[str, Any]] = {}
    for r in records:
        page_name = route_page_map.get(r["route"]) or _page_name_from_route(r["route"])
        page = pages.setdefault(page_name, {})

        field_key = r["fieldKey"]
        if not field_key and r["strategies"]:
            field_key = str(r["strategies"][0].get("value", "")).strip()
        if not field_key:
            continue

        norm = _normalize_text(field_key)
        ranked = _rank_strategies(r["strategies"])
        if norm in page:
            page[norm]["strategies"] = _merge_strategies(page[norm]["strategies"], ranked)
        else:
            page[norm] = {
                "fieldKey": field_key,
                "alias": _alias_from_field_key(field_key, r["action"]),
                "action": r["action"],
                "selector": r["selector"],
                "text": r["text"],
                "fieldName": r["fieldName"],
                "strategies": ranked,
            }
    return pages


def _attach_raw_strategies(slim_loc: Dict[str, Any], raw_pages: Dict[str, Dict[str, Any]]) -> None:
    """Merge raw-log fieldStrategies into the slim locator (in place).

    For each raw control: if it matches an existing slim-locator control
    (by selector / text / fieldName), enrich that control with `fieldKey`
    + `strategies`. Otherwise add it as a new control under its
    URL-pathname-derived page.
    """
    slim_pages = slim_loc.setdefault("pages", {})

    for page_name, raw_controls in raw_pages.items():
        for _norm, rc in raw_controls.items():
            raw_sel = {rc["selector"]} if rc["selector"] else set()
            raw_txt = {rc["text"]} if rc["text"] else set()
            raw_fld = {rc["fieldName"]} if rc["fieldName"] else set()

            matched = False
            for _pn, pdata in slim_pages.items():
                for alias, meta in pdata.get("controls", {}).items():
                    if not isinstance(meta, dict):
                        continue
                    if (
                        (raw_sel and _match_control_by_selector(meta.get("locator", ""), raw_sel))
                        or (raw_txt and _match_control_by_text({"text": meta.get("label") or meta.get("text", "")}, raw_txt))
                        or (raw_fld and _match_control_by_field_name(alias, meta, raw_fld))
                    ):
                        meta["fieldKey"] = rc["fieldKey"]
                        meta["strategies"] = (
                            _merge_strategies(meta["strategies"], rc["strategies"])
                            if isinstance(meta.get("strategies"), list)
                            else rc["strategies"]
                        )
                        matched = True
                        break
                if matched:
                    break

            if matched:
                continue

            # No match — add as a raw-log-only control under its URL-derived page.
            page = slim_pages.setdefault(page_name, {"controls": {}, "nextPage": None, "transitions": []})
            controls = page.setdefault("controls", {})
            alias = rc["alias"]
            suffix = 2
            while alias in controls and controls[alias].get("fieldKey") != rc["fieldKey"]:
                alias = f"{rc['alias']}_{suffix}"
                suffix += 1
            if alias in controls and isinstance(controls[alias].get("strategies"), list):
                controls[alias]["strategies"] = _merge_strategies(
                    controls[alias]["strategies"], rc["strategies"]
                )
            else:
                controls[alias] = {
                    "type": "Control",
                    "locator": rc["selector"] or (rc["strategies"][0]["value"] if rc["strategies"] else ""),
                    "status": "raw_log",
                    "fieldKey": rc["fieldKey"],
                    "strategies": rc["strategies"],
                    "errorMessageCandidates": [],
                    "popupMessage": None,
                    "dataType": rc["action"],
                }


def filter_context(scenarios_file: str, flow_file: str, locator_file: str, components_file: str, out_file: Optional[str], out_locator_file: Optional[str] = None, raw_log_file: Optional[str] = None) -> Dict[str, Any]:
    """Filter navigation_locator.json to extract only relevant controls for scenarios/flow.

    Writes one or both outputs when paths are provided:
    - out_file: bundle JSON {"locator": {...}, "components": {...}}
    - out_locator_file: plain locator-only JSON with root {"pages": ...}
    """
    scenarios = Path(scenarios_file).read_text(encoding="utf-8")
    flow = Path(flow_file).read_text(encoding="utf-8")
    loc = json.loads(Path(locator_file).read_text(encoding="utf-8"))
    ok, errors = validate_locator(loc)
    if not ok:
        print("\u274c navigation_locator.json failed schema validation:")
        for e in errors:
            print(f"   - {e}")
        sys.exit(1)
    comp = json.loads(Path(components_file).read_text(encoding="utf-8"))

    # Extract relevant pages and controls
    pages_by_name = extract_page_names(scenarios, flow, loc)
    relevant_pages = set(pages_by_name)
    relevant_aliases = extract_control_aliases(scenarios, flow, loc)

    # --- Raw-log cross-reference (new) ---
    raw_log_pages: Set[str] = set()
    raw_log_aliases: Set[str] = set()
    if raw_log_file and Path(raw_log_file).exists():
        try:
            raw_log_pages, raw_log_aliases = extract_from_raw_log(raw_log_file, loc)
            print(f"📋 Raw-log signals: {len(raw_log_pages)} pages, {len(raw_log_aliases)} controls matched")
            relevant_pages.update(raw_log_pages)
            relevant_aliases.update(raw_log_aliases)
        except Exception as e:
            print(f"⚠️  Raw-log parsing failed (non-fatal): {e}")

    # Also include pages that contain any matched aliases
    if relevant_aliases:
        for p_name, p_data in loc.get("pages", {}).items():
            if any(a in p_data.get("controls", {}) for a in relevant_aliases):
                relevant_pages.add(p_name)

    # Optional: graph-based closure to include intermediate pages between
    # start pages and target pages, based purely on the navigation graph.
    pages_graph = loc.get("pages", {})
    if pages_graph:
        # Build adjacency list from transitions/nextPage
        adjacency: Dict[str, Set[str]] = {}
        incoming: Dict[str, int] = {}
        for p_name, p_data in pages_graph.items():
            adjacency.setdefault(p_name, set())
            incoming.setdefault(p_name, 0)

        for p_name, p_data in pages_graph.items():
            # Page-level nextPage
            next_page = p_data.get("nextPage")
            if isinstance(next_page, str) and next_page:
                adjacency[p_name].add(next_page)
                incoming[next_page] = incoming.get(next_page, 0) + 1

            # Page-level transitions list
            for t in p_data.get("transitions", []) or []:
                to_p = t.get("to")
                if isinstance(to_p, str) and to_p:
                    adjacency[p_name].add(to_p)
                    incoming[to_p] = incoming.get(to_p, 0) + 1

        # Start pages: pages that are explicitly mentioned by name in the
        # scenarios/flow OR pages with no incoming edges (graph roots).
        start_pages: Set[str] = set(pages_by_name)
        for p_name in pages_graph.keys():
            if incoming.get(p_name, 0) == 0:
                start_pages.add(p_name)

        # Target pages: any page already deemed relevant by name/alias
        target_pages: Set[str] = set(relevant_pages)

        # For each start→target pair, run a BFS and mark all pages on the path
        # as relevant (graph-based closure).
        from collections import deque

        def bfs_paths(src: str, dst: str) -> Set[str]:
            if src not in adjacency or dst not in adjacency:
                return set()
            visited: Set[str] = set()
            parent: Dict[str, Optional[str]] = {}
            q: "deque[str]" = deque()
            q.append(src)
            visited.add(src)
            parent[src] = None
            while q:
                cur = q.popleft()
                if cur == dst:
                    # Reconstruct path from src to dst
                    path_nodes: Set[str] = set()
                    node: Optional[str] = dst
                    while node is not None:
                        path_nodes.add(node)
                        node = parent.get(node)
                    return path_nodes
                for nb in adjacency.get(cur, set()):
                    if nb not in visited:
                        visited.add(nb)
                        parent[nb] = cur
                        q.append(nb)
            return set()

        for src in start_pages:
            for dst in target_pages:
                if src == dst:
                    continue
                path_nodes = bfs_paths(src, dst)
                if path_nodes:
                    relevant_pages.update(path_nodes)

    # Build slim locator with only relevant pages and controls
    slim_loc = {"pages": {}}
    used_types = set()

    for page_name in relevant_pages:
        if page_name in loc.get("pages", {}):
            pdata = loc["pages"][page_name]
            selected_controls = {}

            for alias, meta in pdata.get("controls", {}).items():
                # Include control if:
                #  - page was matched by name (include all controls on that page)
                #  - alias was matched by text heuristics or raw-log signals
                #  - no aliases were matched at all (fallback: include everything)
                if page_name in pages_by_name or (relevant_aliases and alias in relevant_aliases) or not relevant_aliases:
                    selected_controls[alias] = meta
                    used_types.add(meta.get("type", "Control"))

            # 3.1: Always keep relevant pages even if they have no controls.
            # Preserve nextPage and transitions from the global locator.
            if selected_controls or page_name in relevant_pages:
                slim_loc["pages"][page_name] = {
                    "controls": selected_controls,
                    "nextPage": pdata.get("nextPage"),
                    "transitions": pdata.get("transitions", []),
                }

    # --- Raw-log fieldStrategies enrichment (new) ---
    # Attach exhaustive, priority-ranked `strategies[]` (and the architecture's
    # `fieldKey`) to slim-locator controls, splitting raw-log-only controls into
    # pages by URL pathname.
    if raw_log_file and Path(raw_log_file).exists():
        try:
            raw_records = _raw_element_records(raw_log_file)
            raw_pages = _pages_from_raw_log(raw_records)
            _attach_raw_strategies(slim_loc, raw_pages)
            enriched = sum(
                1
                for p in slim_loc.get("pages", {}).values()
                for c in p.get("controls", {}).values()
                if isinstance(c, dict) and c.get("strategies")
            )
            print(f"🎯 Raw-log fieldStrategies: {enriched} controls carry strategies")
        except Exception as e:
            print(f"⚠️  Raw-log fieldStrategies extraction failed (non-fatal): {e}")

    # Keep only component types used in selected controls
    slim_comp = {t: comp[t] for t in comp if t in used_types}

    bundle = {"locator": slim_loc, "components": slim_comp}
    if out_file:
        Path(out_file).write_text(json.dumps(bundle, indent=2), encoding="utf-8")
    if out_locator_file:
        Path(out_locator_file).write_text(json.dumps(slim_loc, indent=2), encoding="utf-8")

    total_controls = sum(len(p.get("controls", {})) for p in slim_loc.get("pages", {}).values())
    targets = []
    if out_file:
        targets.append(f"bundle → {out_file}")
    if out_locator_file:
        targets.append(f"locator-only → {out_locator_file}")
    if targets:
        print(f"✅ Filtered context written: {', '.join(targets)}")
    else:
        print("✅ Filtered context computed (no files written)")
    print(f"   - Pages: {len(slim_loc.get('pages', {}))}")
    print(f"   - Controls: {total_controls}")
    print(f"   - Component types: {len(slim_comp)}")

    return bundle

def main():
    ap = argparse.ArgumentParser(description="Create slim_context.json (bundle) and/or a locator-only JSON from navigation locator + components using scenarios and flow")
    ap.add_argument("--scenarios", required=True, help="Path to scenarios notes file (e.g., uc_001_scenarios.txt)")
    ap.add_argument("--flow", required=True, help="Path to flow outline file (e.g., uc_001_flow.txt)")
    ap.add_argument("--locator", required=True, help="Path to navigation_locator.json")
    ap.add_argument("--components", required=True, help="Path to reusable components JSON (type→actions or registry subset)")
    ap.add_argument("--out", required=False, help="Output path for slim_context.json (bundle of locator+components)")
    ap.add_argument("--locator-out", required=False, help="Optional output path for locator-only JSON (root {pages: ...})")
    ap.add_argument("--raw-log", required=False, help="Optional path to raw_logs/app_json_<suffix>.json for precise control matching")
    ap.add_argument("--project", required=False, help="Project root; resolve relative input/artifacts/out paths under this directory")
    args = ap.parse_args()
    if not args.out and not args.locator_out:
        ap.error("Provide --out and/or --locator-out")
    project = getattr(args, "project", None)
    scenarios_p = _resolve_project_path(project, args.scenarios)
    flow_p = _resolve_project_path(project, args.flow)
    locator_p = _resolve_project_path(project, args.locator)
    components_p = _resolve_project_path(project, args.components)
    out_p = _resolve_project_path(project, args.out)
    locator_out_p = _resolve_project_path(project, args.locator_out)
    raw_log_p = _resolve_project_path(project, args.raw_log)
    return filter_context(scenarios_p, flow_p, locator_p, components_p, out_p, locator_out_p, raw_log_p)

if __name__ == "__main__":
    main()
