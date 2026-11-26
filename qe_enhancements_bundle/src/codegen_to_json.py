"""
codegen_to_json.py
Convert Playwright Codegen script to navigation_locator.json format.
Supports merging with existing navigation_locator.json for incremental updates.
Runtime config: config/runtime_config.json (for tunable parameters)
"""
import re, json, argparse, sys, os
from pathlib import Path
from typing import Dict, Any, Optional
from urllib.parse import urlparse
from .locator_utils import validate_locator, merge_with_stats, update_changelog, backup_previous

# Import runtime configuration
try:
    from .runtime_config import get_codegen_step_gap
    _HAS_RUNTIME_CONFIG = True
except ImportError:
    _HAS_RUNTIME_CONFIG = False

def load_mapping(mapping_file):
    if mapping_file and Path(mapping_file).exists():
        return json.loads(Path(mapping_file).read_text(encoding="utf-8"))
    return {}

def infer_alias(selector, mapping):
    # Auto-normalize href links
    m = re.search(r"a\[href='(/[^']*)'\]", selector)
    if m:
        path = m.group(1).strip('/')
        clean = _titleize(path)
        return f"lnk_{clean}"

    # Try mapping based on keywords in selector
    for key, alias in mapping.items():
        if key.lower() in selector.lower():
            return alias
    # Fallback: derive alias name from selector
    base = selector.strip("#.").replace("-", "_").capitalize()
    return f"ctrl_{base}"

def action_type(action, selector=None):
    """Infer control type from action and optionally selector pattern."""
    if action in ["fill"]: return "TextBox"
    if action in ["click"]:
        # Infer Link type from selector pattern
        if selector:
            sel_lower = (selector or "").lower()
            if sel_lower.startswith("a[") or "getbyrole('link'" in sel_lower or "role=link" in sel_lower:
                return "Link"
        return "Button"
    if action in ["selectOption"]: return "Dropdown"
    if action in ["check","uncheck"]: return "Checkbox"
    if action in ["select_radio"]: return "Radio"
    if action in ["goto"]: return "Navigation"
    if action in ["hover"]: return "Hover"
    return "Control"

def _titleize(s: str) -> str:
    clean = re.sub(r"[^A-Za-z0-9]+", " ", s or "").strip()
    return clean.title().replace(" ", "")


# ========== MUI Select Value Detection (Application-Agnostic) ==========
# Month names for detecting dropdown value selections
MONTH_NAMES = {
    "january", "february", "march", "april", "may", "june",
    "july", "august", "september", "october", "november", "december",
    "jan", "feb", "mar", "apr", "jun", "jul", "aug", "sep", "oct", "nov", "dec",
}

# Known action menu items that should NOT be treated as value selections
ACTION_MENU_ITEMS = {
    "log out", "logout", "sign out", "signout", "login", "sign in", "signin",
    "initiate redemption request", "send for signature", "delete", "edit",
    "view", "copy", "settings", "profile", "help", "cancel", "close",
    "submit", "save", "confirm", "continue", "next", "back", "previous",
    "view details", "download", "export", "import", "refresh", "retry",
}


def is_mui_select_value(text: str, selector: str) -> tuple:
    """
    Detect if a menuitem click is a MUI Select dropdown value selection.
    
    MUI Select uses role="menuitem" for options, but we can distinguish them:
    - Menu ID pattern: MUI Select uses "div#menu-" while action menus use specific IDs
    - Text patterns: month names, years, short single words
    
    Returns: (is_value_selection: bool, data_key: str or None, dropdown_label: str or None)
    """
    if not text:
        return False, None, None
    
    text_lower = text.lower().strip()
    
    # Skip known action menu items
    if text_lower in ACTION_MENU_ITEMS:
        return False, None, None
    
    # Check MUI Select menu pattern in selector
    # MUI Select menus typically have id="menu-" pattern
    is_mui_select_menu = selector and ("div#menu-" in selector or "div#menu- " in selector)
    
    # If it's definitely an action menu (has specific menu ID), don't treat as value
    if selector and re.search(r'div#[a-zA-Z]+-menu', selector) and "div#menu-" not in selector:
        # This is an action menu like "actions-menu" or "profile-selector-menu"
        return False, None, None
    
    # Check if it's a month name
    if text_lower in MONTH_NAMES:
        return True, "month", "Month"
    
    # Check if it's a year (4-digit number between 2000-2100)
    if text.isdigit() and len(text) == 4:
        year = int(text)
        if 2000 <= year <= 2100:
            return True, "year", "Year"
    
    # For MUI Select menus, treat short single words as value selections
    if is_mui_select_menu and len(text_lower) <= 30 and " " not in text_lower:
        # Infer dropdown label - use generic "type" for single words
        # Common patterns: Regular, Partial, Full, Pending, Active, etc.
        return True, "reason", "Reason"
    
    return False, None, None


def _is_dynamic_segment(seg: str) -> bool:
    """Check if a URL segment is a dynamic/parameterized value (ID, etc.).
    
    Application-agnostic detection:
    - Pure numeric values (e.g., 123, 456789)
    - Numeric with common separators (e.g., 123-456, 123_456)
    - Short alphanumeric IDs that are mostly numeric (e.g., A123, 123B)
    """
    if not seg:
        return False
    
    # Pure numeric
    if seg.isdigit():
        return True
    
    # Numeric with separators (e.g., 123-456-789)
    if re.match(r'^[\d][\d\-_]*[\d]$', seg) and any(c.isdigit() for c in seg):
        cleaned = re.sub(r'[\-_]', '', seg)
        if cleaned.isdigit():
            return True
    
    # Short alphanumeric that's mostly digits (e.g., "A123", "123B", but not "details")
    if len(seg) <= 10 and re.match(r'^[A-Za-z0-9]+$', seg):
        digit_ratio = sum(c.isdigit() for c in seg) / len(seg)
        if digit_ratio >= 0.6:  # At least 60% digits
            return True
    
    return False


def _extract_route_params(url: str) -> Dict[str, str]:
    """Extract dynamic route parameters from URL in an application-agnostic way.
    
    Strategy: When a dynamic segment is found, use the preceding segment
    as the parameter name base with '_id' suffix.
    
    Examples:
        /client_management/133 → {"client_management_id": "133"}
        /portfolio/456/holdings/789 → {"portfolio_id": "456", "holdings_id": "789"}
        /fund/123/details → {"fund_id": "123"}
        /123/overview → {"entity_id": "123"}  (fallback when no preceding segment)
    """
    try:
        p = urlparse(url)
        segs = [seg for seg in (p.path or "").split("/") if seg]
    except Exception:
        return {}
    
    params: Dict[str, str] = {}
    
    for i, seg in enumerate(segs):
        if _is_dynamic_segment(seg):
            # Use preceding segment as parameter name base
            if i > 0:
                preceding = segs[i - 1]
                # Clean up the preceding segment for use as param name
                param_name = re.sub(r'[^a-z0-9]+', '_', preceding.lower()).strip('_')
                param_name = f"{param_name}_id"
            else:
                # Fallback for root-level IDs (rare)
                param_name = "entity_id"
            
            # Handle duplicate param names by appending index
            base_name = param_name
            counter = 2
            while param_name in params:
                param_name = f"{base_name}_{counter}"
                counter += 1
            
            params[param_name] = seg
    
    return params


# URL segments that represent intermediate/redirect routes and should be skipped
# when generating page names. These are typically React router redirects, auth
# callbacks, or other non-semantic route prefixes.
SKIP_URL_SEGMENTS = {
    # React/framework intermediate routes
    "icn_react",
    "icnreact",
    "icnreactstatic",
    "reactstatic",
    "static",
    # Auth/callback routes
    "callback",
    "oauth",
    "auth",
    "redirect",
    # Other common intermediate routes
    "loading",
    "processing",
    "intermediate",
}


def _is_skip_segment(seg: str) -> bool:
    """Check if a URL segment should be skipped in page name generation.
    
    These are typically intermediate/redirect routes that don't represent
    actual user-facing pages.
    """
    if not seg:
        return False
    return seg.lower() in SKIP_URL_SEGMENTS


def _page_from_url_enhanced(url: str) -> tuple:
    """Enhanced page name extraction that handles dynamic URL segments.
    
    Returns:
        tuple: (page_name: str, route_params: Dict[str, str])
    
    Strategy:
    - Skip intermediate/redirect route segments (e.g., icnreactstatic)
    - Combine all non-dynamic (semantic) segments into the page name
    - Extract dynamic segments as route parameters
    
    Examples:
        /client_management/133 → ("ClientManagementPage", {"client_management_id": "133"})
        /investments/456/details → ("InvestmentsDetailsPage", {"investments_id": "456"})
        /icnreactstatic/subscriptions_dashboard → ("SubscriptionsDashboardPage", {})  # skips icnreactstatic
        /portfolio/123/holdings/789/summary → ("PortfolioHoldingsSummaryPage", {"portfolio_id": "123", "holdings_id": "789"})
    """
    try:
        p = urlparse(url)
        segs = [seg for seg in (p.path or "").split("/") if seg]
    except Exception:
        return ("HomePage", {})
    
    if not segs:
        return ("HomePage", {})
    
    # Separate semantic segments from dynamic segments, skipping intermediate routes
    semantic_segments = [
        seg for seg in segs 
        if not _is_dynamic_segment(seg) and not _is_skip_segment(seg)
    ]
    route_params = _extract_route_params(url)
    
    if not semantic_segments:
        # All segments are dynamic or skipped (rare edge case)
        # Use a generic name
        return ("DynamicPage", route_params)
    
    # Combine semantic segments into page name
    # e.g., ["client_management"] → "ClientManagement"
    # e.g., ["investments", "details"] → "InvestmentsDetails"
    combined = "_".join(semantic_segments)
    page_name = f"{_titleize(combined)}Page"
    
    return (page_name, route_params)


# ========== SPA-fragment-aware page split + tab collapse ==========
# These mirror the logic in src/filter_context.py so navigation_locator pages
# and slim_locator pages agree. Without this, codegen_to_json splits purely by
# URL pathname — meaning a hash-routed SPA (`.../Home/Index#/Patient/.../X`)
# collapses every screen into one HomeIndexPage.

# Generic shell/router tokens carrying no page meaning.
_GENERIC_ROUTE_TOKENS_CG = {"home", "index", "app", "main", "default", "root", "pages", "page"}

# If a parent route has at least this many all-leaf children, those children
# are treated as tabs/sections of one screen and collapsed into the parent.
# Default is 3 (restores intelligent grouping for wizards/tabs). Configurable via QE_TAB_SIBLING_THRESHOLD env var.
_TAB_SIBLING_THRESHOLD_CG = int(os.getenv("QE_TAB_SIBLING_THRESHOLD", "3"))


def _route_key_from_url(url: str) -> str:
    """Return the meaningful route for a URL.

    SPA hash routes (`.../Home/Index#/Patient/RegisterPatient/BasicInfo`) put
    the real route in the URL fragment, so prefer that when present.
    """
    try:
        parsed = urlparse(url or "")
    except Exception:
        return ""
    frag = (parsed.fragment or "").strip()
    if frag and frag.strip("/"):
        return frag
    return parsed.path or "/"


def _semantic_segments(route: str) -> list:
    """Split a route into semantic segments — skip dynamic IDs + skip segments."""
    segs = [s for s in re.split(r"[/\\]", route or "") if s]
    return [s for s in segs if not _is_dynamic_segment(s) and not _is_skip_segment(s)]


def _page_name_from_segments(segments) -> str:
    """Build a PascalCase page name from semantic segments.

    Drops generic shell tokens and de-duplicates repeated tokens so the name
    reads concisely. Empty -> `HomePage`.
    """
    tokens: list = []
    for seg in segments:
        # split CamelCase + non-alnum into word tokens
        for part in re.split(r"[^a-zA-Z0-9]+", seg):
            tokens += re.findall(r"[A-Z]+(?=[A-Z][a-z]|[0-9]|$)|[A-Z]?[a-z]+|[0-9]+", part) or ([part] if part else [])
    lowered = [t.lower() for t in tokens if t]
    deduped: list = []
    seen: set = set()
    for t in lowered:
        if t in _GENERIC_ROUTE_TOKENS_CG:
            continue
        if t in seen:
            continue
        seen.add(t)
        deduped.append(t)
    base = "".join(t.capitalize() for t in deduped) or "Home"
    return base + "Page"


def _build_url_page_map(urls) -> Dict[str, str]:
    """Map each URL to a page name, collapsing tab-like sibling routes.

    Two-stage: (1) extract semantic-segment tuple for each URL (SPA fragment
    aware), (2) build the route tree and collapse any parent with
    `_TAB_SIBLING_THRESHOLD_CG`+ all-leaf children into one page. Mirrors
    `filter_context._build_route_page_map` so the two stages produce matching
    page names.
    """
    from collections import defaultdict

    url_segs: Dict[str, tuple] = {}
    for url in urls:
        if not url:
            continue
        segs = tuple(_semantic_segments(_route_key_from_url(url)))
        url_segs[url] = segs

    children: Dict[tuple, set] = defaultdict(set)
    for segs in url_segs.values():
        for i in range(len(segs)):
            children[segs[:i]].add(segs[: i + 1])

    def _is_leaf(node: tuple) -> bool:
        return len(children.get(node, ())) == 0

    collapsed_parents: set = {
        parent
        for parent, kids in children.items()
        if parent  # never collapse the tree root
        and len(kids) >= _TAB_SIBLING_THRESHOLD_CG
        and all(_is_leaf(k) for k in kids)
    }

    url_page: Dict[str, str] = {}
    for url, segs in url_segs.items():
        parent = segs[:-1]
        page_segs = parent if parent in collapsed_parents else segs
        url_page[url] = _page_name_from_segments(page_segs)
    return url_page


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


def _page_from_url(url: str) -> str:
    """Extract page name from URL, handling dynamic segments intelligently.
    
    This is a backward-compatible wrapper that returns just the page name.
    For access to route parameters, use _page_from_url_enhanced() directly.
    """
    page_name, _ = _page_from_url_enhanced(url)
    return page_name


def _page_from_label(label: str) -> str:
    return f"{_titleize(label)}Page"

def generate_fallback_alias(selector: str) -> str:
    """Generate a simple alias when alias is missing."""
    s = selector.strip()

    if not s:
        return "ctrl_auto"

    # href='/transfer'  ->  transfer
    if "href" in s:
        val = s.split("href=")[-1].strip("[]'\"/")
        return f"lnk_{val.replace('/', '').capitalize()}"

    # input[name='amount'] -> amount
    if "input" in s and "name=" in s:
        val = s.split("name=")[-1].strip("[]'\"/")
        return f"txt_{val}"

    # getByRole('button', { name: 'Transfer' })
    if "name:" in s:
        val = s.split("name:")[1].replace("{","").replace("}","").replace(",","").strip()
        val = val.strip("'\" ")
        return f"btn_{val.replace(' ', '')}"

    # fallback
    return "ctrl_" + re.sub(r"[^a-zA-Z0-9]", "", selector)[0:15] or "ctrl_auto"


def logs_to_locator(logs: list) -> Dict[str, Any]:
    """Convert navigation logs to navigation_locator.json format.

    Also derives nextPage links from explicit nav events (goto, link click).
    """
    pages: Dict[str, Any] = {}

    def ensure_page(name: str):
        if name and name not in pages:
            pages[name] = {"controls": {}, "nextPage": None}

    for action in logs:
        page_name = action.get("page")
        if not page_name:
            continue

        ensure_page(page_name)
        alias = action.get("alias")

        qualified_alias = None   # ensure safety for debug printing

        # Add control if it's a supported control action
        if action.get("action") in [
            "fill", "click", "selectOption", "check", "uncheck",
            "select_radio",
            "goto", "navigate", "press", "tap", "dblclick",
            "submit", "link", "hover", "gridRowMenuAction"
        ]:

            # --- ALWAYS generate an alias ---
            selector = action.get("selector") or ""

            if alias:
                raw_alias = alias
            else:
                raw_alias = generate_fallback_alias(selector)

            qualified_alias = f"{page_name}_{raw_alias}"

            control_entry = {
                "type": action.get("type", "Control"),
                "locator": selector,
                "status": action.get("status", "real")
            }
            # Include text field for better readability
            if action.get("text"):
                control_entry["text"] = action.get("text")
            
            # For MuiSelectOption, include metadata for testdata binding
            if action.get("type") == "MuiSelectOption":
                if action.get("dataKey"):
                    control_entry["dataKey"] = action.get("dataKey")
                if action.get("dropdownLabel"):
                    control_entry["dropdownLabel"] = action.get("dropdownLabel")
                if action.get("defaultValue"):
                    control_entry["defaultValue"] = action.get("defaultValue")
            
            # For gridRowMenuAction, include extra metadata
            if action.get("action") == "gridRowMenuAction":
                control_entry["actionType"] = "gridRowMenuAction"
                if action.get("menuId"):
                    control_entry["menuId"] = action.get("menuId")
                if action.get("data"):
                    control_entry["data"] = action.get("data")
            
            pages[page_name]["controls"][qualified_alias] = control_entry

        # ------------------------------------------------------
        # Derive nextPage and transitions from nav markers
        # (App-agnostic + qualified alias in transitions)
        # ------------------------------------------------------
        nav_from = action.get("nav_from")
        nav_to = action.get("nav_to")

        # Always compute qualified alias for transitions
        qualified_for_transition = (
            f"{page_name}_{alias}" if alias else None
        )

        if nav_from and nav_to:
            ensure_page(nav_from)
            ensure_page(nav_to)

        # Derive nextPage and transitions from nav markers
        nav_from = action.get("nav_from")
        nav_to = action.get("nav_to")

        # determine page-qualified alias for transitions
        qualified_for_transition = None
        if alias:
            qualified_for_transition = f"{page_name}_{alias}"

        # Case 1: explicit nav_from -> nav_to link
        if nav_from and nav_to:
            ensure_page(nav_from)
            ensure_page(nav_to)

            # set nextPage only once
            if pages[nav_from].get("nextPage") is None:
                pages[nav_from]["nextPage"] = nav_to

            transition = {"to": nav_to}
            if qualified_for_transition:
                transition["via"] = qualified_for_transition

            transitions = pages[nav_from].setdefault("transitions", [])
            if transition not in transitions:
                transitions.append(transition)

        # Case 2: implicit navigation (page_name -> nav_to)
        elif nav_to:
            ensure_page(nav_to)

            # set nextPage only once
            if pages[page_name].get("nextPage") is None:
                pages[page_name]["nextPage"] = nav_to

            transition = {"to": nav_to}
            if qualified_for_transition:
                transition["via"] = qualified_for_transition

            transitions = pages[page_name].setdefault("transitions", [])
            if transition not in transitions:
                transitions.append(transition)

    # Auto-generate waitFor for each page based on first meaningful control
    # This ensures pages wait for key elements to be visible before interaction
    for page_name, page_data in pages.items():
        if "waitFor" not in page_data:
            controls = page_data.get("controls", {})
            # Priority: button with ID > any button > first control
            wait_for_control = None
            for ctrl_name, ctrl_info in controls.items():
                locator = ctrl_info.get("locator", "")
                ctrl_type = ctrl_info.get("type", "")
                # Prefer buttons with ID selectors (more stable)
                if ctrl_type == "Button" and locator.startswith("button#"):
                    wait_for_control = ctrl_name
                    break
                # Otherwise use first button
                if ctrl_type == "Button" and not wait_for_control:
                    wait_for_control = ctrl_name
            if wait_for_control:
                page_data["waitFor"] = wait_for_control

    return {"pages": pages}


def _logs_from_json_events(input_file: str, mapping: Dict[str, Any]) -> tuple:
    """Load JSON event log and convert it into the internal logs format.

    The JSON file is expected to be either a list of event dicts or a dict with an
    "events" (or "logs") list. This matches the output of codegen_with_screenshots.js.
    
    Supports multi-page/popup recordings where events have a pageId field to identify
    which browser window/tab the event originated from.
    
    Returns:
        tuple: (logs: list, all_route_params: Dict[str, str])
            - logs: list of action entries
            - all_route_params: aggregated route parameters from all URLs
    """
    from .rawlog_reader import resolve_raw_log_path
    resolved_file = resolve_raw_log_path(input_file)
    raw = Path(resolved_file).read_text(encoding="utf-8")
    try:
        data = json.loads(raw)
    except Exception as exc:  # pragma: no cover - defensive
        print(f"[codegen_to_json] Failed to parse JSON log {input_file}: {exc}")
        return [], {}

    if isinstance(data, dict):
        events = data.get("events") or data.get("logs") or []
    elif isinstance(data, list):
        events = data
    else:
        events = []

    if not isinstance(events, list):
        print(f"[codegen_to_json] JSON log {input_file} does not contain a list of events")
        return [], {}

    # Preserve recording order but prefer explicit step number when present
    events_sorted = sorted(events, key=lambda e: e.get("step", 0))

    # --- Pre-pass: build a global URL -> page name map ----------------------
    # SPA-fragment-aware, with tab-collapse of all-leaf sibling routes. This
    # mirrors filter_context's page split so the two stages agree (otherwise
    # navigation_locator splits by URL path while slim_locator splits by SPA
    # fragment, producing inconsistent page names downstream).
    url_page_map = _build_url_page_map(
        {ev.get("url") or ev.get("requestUrl") or "" for ev in events_sorted if isinstance(ev, dict)}
    )

    logs: list = []
    all_route_params: Dict[str, str] = {}  # Aggregate route params from all URLs
    
    # Multi-page support: track current page per pageId (window/popup)
    # Key: pageId (int or None for legacy events), Value: page name string
    page_by_id: Dict[Optional[int], str] = {}
    current_page: Optional[str] = None  # Fallback for events without pageId

    last_action_type: Optional[str] = None
    last_action_step: Optional[int] = None
    last_input_field_name: Optional[str] = None  # Track last input field for dropdown option naming
    
    # Track used aliases per page to handle duplicates
    used_aliases_by_page: Dict[str, Dict[str, int]] = {}  # {page: {alias_base: count}}
    
    def get_unique_alias(page: str, alias: str) -> str:
        """Return a unique alias by appending numeric suffix if needed."""
        if page not in used_aliases_by_page:
            used_aliases_by_page[page] = {}
        page_aliases = used_aliases_by_page[page]
        
        if alias not in page_aliases:
            page_aliases[alias] = 1
            return alias
        else:
            # Already used, increment and append number
            page_aliases[alias] += 1
            return f"{alias}{page_aliases[alias]}"

    for ev in events_sorted:
        if not isinstance(ev, dict):
            continue
        ev_type = (ev.get("type") or "").lower()
        url = ev.get("url") or ev.get("requestUrl")
        
        # Multi-page support: get pageId from event (None for legacy events)
        page_id = ev.get("pageId")
        
        # Use enhanced URL parsing to get page name and route params
        if url:
            # SPA-fragment-aware page name from the global map (with tab-collapse).
            # `_page_from_url_enhanced` is still used for route_params extraction
            # so that pathname-derived `{...}_id` params continue to work.
            _, route_params = _page_from_url_enhanced(url)
            page_from_url = url_page_map.get(url) or _page_from_url_enhanced(url)[0]
            # Merge route params into aggregate (new values take precedence)
            all_route_params.update(route_params)
        else:
            # Use page-specific current page, or global fallback
            page_from_url = page_by_id.get(page_id) or current_page or "HomePage"
            route_params = {}

        step = ev.get("step")
        
        # Helper to get/set current page for this pageId
        def get_current_page_for_id(pid):
            return page_by_id.get(pid) or current_page
        
        def set_current_page_for_id(pid, page_name):
            nonlocal current_page
            page_by_id[pid] = page_name
            current_page = page_name  # Also update global fallback

        # Handle new_window event (popup/new tab opened)
        if ev_type == "new_window":
            parent_page_id = ev.get("parentPageId")
            prev_page = page_by_id.get(parent_page_id) or current_page
            new_page_name = page_from_url if url else f"PopupPage{page_id or ''}"
            
            # Track this new window's page
            set_current_page_for_id(page_id, new_page_name)
            
            entry: Dict[str, Any] = {
                "page": new_page_name,
                "action": "goto",
                "url": url,
                "step": step,
                "is_popup": True,
                "pageId": page_id
            }
            if route_params:
                entry["route_params"] = route_params
            if prev_page and prev_page != new_page_name:
                entry["nav_from"] = prev_page
                entry["nav_to"] = new_page_name
            logs.append(entry)
            last_action_type = "goto"
            last_action_step = step
            continue

        if ev_type in ("navigation", "initial"):
            prev_page = get_current_page_for_id(page_id)
            set_current_page_for_id(page_id, page_from_url)
            entry: Dict[str, Any] = {"page": page_from_url, "action": "goto", "url": url, "step": step}
            if page_id is not None:
                entry["pageId"] = page_id
            # Include route params in the navigation entry
            if route_params:
                entry["route_params"] = route_params
            if prev_page and prev_page != page_from_url:
                entry["nav_from"] = prev_page
                entry["nav_to"] = page_from_url
                # --- Minimal fix for navigation-only links ---
                # Playwright often emits only a navigation event for <a href> links.
                # To avoid losing these interactive controls, we synthesize a click on the
                # previous page when no explicit click was recorded nearby.
                try:
                    if last_action_type != "click" or (isinstance(step, int) and isinstance(last_action_step, int) and step - last_action_step > 1):
                        path_only = urlparse(url).path if url else ""
                        selector = f"a[href='{path_only}']" if path_only else f"link >> text='{page_from_url.replace('Page','')}'"
                        alias_syn = infer_alias(selector, mapping)
                        logs.append({
                            "page": prev_page,
                            "action": "click",
                            "alias": alias_syn,
                            "selector": selector,
                            "type": "Link",
                            "status": "inferred",
                            "step": step,
                            "nav_to": page_from_url,
                        })
                except Exception:
                    pass
            logs.append(entry)
            last_action_type = "goto"
            last_action_step = step
            continue

        if ev_type == "click":
            # Get current page for this window/tab
            effective_page = get_current_page_for_id(page_id) or page_from_url
            set_current_page_for_id(page_id, effective_page)
            
            role_raw = (ev.get("role") or "").strip()
            role = (role_raw or "").lower()
            text_raw = (ev.get("text") or "").strip()
            tag = (ev.get("tag") or "").lower()
            input_type = (ev.get("inputType") or ev.get("type") or "").strip().lower()
            href = (ev.get("href") or "").strip()
            selector_from_event = ev.get("selector") or ""
            is_dropdown_option = ev.get("isDropdownOption", False)
            button_id = ev.get("buttonId") or ""  # For buttons identified by id/aria-label
            is_menu_item_event = ev.get("isMenuItem", False)  # Explicit menu item flag from recorder
            is_accordion_event = ev.get("isAccordion", False)  # MUI Accordion click
            is_icon_button_event = ev.get("isIconButton", False)  # MUI IconButton click
            is_modal_action_event = ev.get("isModalAction", False)  # Click on interactive element inside modal/popup

            # If buttonId not explicitly provided, try to extract from selector (e.g., "button#profile-selector")
            if not button_id and selector_from_event and tag == "button":
                btn_id_match = re.search(r'button#([a-zA-Z0-9_-]+)', selector_from_event)
                if btn_id_match:
                    button_id = btn_id_match.group(1)
            
            # Determine element types based on role - menuitem takes priority over option
            is_link = input_type == "link" or href or role == "link" or tag == "a"
            is_menuitem = role == "menuitem" or is_menu_item_event
            is_option = (role == "option" or is_dropdown_option) and not is_menuitem  # menuitem takes priority
            is_accordion = is_accordion_event  # MUI Accordion expand/collapse
            is_icon_button = is_icon_button_event and not is_menuitem  # Icon buttons (three-dots, etc.)
            is_button = role == "button" or tag == "button" or (not is_link and not is_option and not is_menuitem and not is_accordion)
            
            # Build selector
            # For buttons with ID (like profile-selector), prefer ID-based selector over text-based
            if is_accordion and text_raw:
                # For MUI accordions, use CSS selector that targets the CardHeader root element
                # MUI accordions are div elements with role="button" inside MuiCardHeader-root
                # getByRole('button', ...) doesn't work because it's a div, not a button element
                escaped_text = text_raw.replace("'", "\\'")
                selector = f"div.MuiCardHeader-root:has-text('{escaped_text}')"
            elif is_accordion and selector_from_event:
                # Fallback to CSS selector for accordions
                selector = selector_from_event
            elif is_icon_button and button_id:
                # For icon buttons with ID (like "more-actions"), use ID-based selector
                selector = f"button#{button_id}" if not button_id.startswith('[') else button_id
            elif is_icon_button and selector_from_event:
                # For icon buttons without ID, use CSS selector
                selector = selector_from_event
            elif is_button and text_raw and len(text_raw) > 2 and button_id and button_id == "primary-button":
                # For modal primary buttons (like Continue/Submit), prefer text-based selector
                # because the same button ID is reused for different actions
                escaped_text = text_raw.replace("'", "\\'")
                selector = f"getByRole('button', {{ name: '{escaped_text}' }})"
            elif is_button and button_id:
                # Use ID-based selector for buttons identified by ID (more stable than text)
                selector = f"button#{button_id}"
            elif is_menuitem and text_raw:
                # For menu items with text, use role-based selector for reliability
                escaped_text = text_raw.replace("'", "\\'")
                selector = f"getByRole('menuitem', {{ name: '{escaped_text}' }})"
            elif is_menuitem and selector_from_event:
                # For menu items without text, use the CSS selector from the event
                if ' > ' in selector_from_event:
                    selector = selector_from_event.split(' > ')[0]
                else:
                    selector = selector_from_event
            elif is_option and text_raw:
                # For dropdown options, ALWAYS prefer text-based selection for stability
                # Index-based selectors like li#devUser-option-0 are fragile because:
                # 1. New items can change the order
                # 2. Different environments may have different data
                # Use getByText for exact text matching (more stable than index)
                escaped_text = text_raw.replace("'", "\\'")
                selector = f"getByText('{escaped_text}')"
            elif is_option and selector_from_event:
                # Fallback: For dropdown options without text, use the CSS selector
                # but try to extract just the li element selector
                if ' > ' in selector_from_event:
                    selector = selector_from_event.split(' > ')[0]
                else:
                    selector = selector_from_event
            elif is_modal_action_event and text_raw:
                # Modal action clicks (counter selections, card clicks inside popups)
                # These are often div elements without role="button", so use text-based selector
                escaped_text = text_raw.replace("'", "\\'")
                if selector_from_event:
                    # Prefer the CSS selector captured from the DOM (most reliable for non-standard elements)
                    selector = selector_from_event
                else:
                    selector = f"getByText('{escaped_text}')"
            elif href:
                # Use href-based selector for links
                selector = f"a[href='{href}']"
            elif selector_from_event and is_link:
                # Use CSS path from event for links
                selector = selector_from_event
            elif text_raw:
                # Prefer explicit role when provided, otherwise assume a button.
                escaped_text = text_raw.replace("'", "\\'")
                eff_role = role if role else ("link" if is_link else "button")
                selector = f"getByRole('{eff_role}', {{ name: '{escaped_text}' }})"
            else:
                # Fallback when no text is available
                selector = "a" if is_link else "button"
            
            # Helper to detect email/PII patterns
            def is_email_or_pii(text: str) -> bool:
                """Check if text looks like an email address or contains PII patterns."""
                if not text:
                    return False
                # Email pattern
                if '@' in text and '.' in text.split('@')[-1]:
                    return True
                # Phone patterns
                if re.search(r'\d{3}[-.\s]?\d{3}[-.\s]?\d{4}', text):
                    return True
                return False
            
            # For dropdown options (role=option), always use generic naming since
            # the value is test data that shouldn't be hardcoded in alias names
            if is_option:
                if last_input_field_name and not last_input_field_name.startswith('mui-') and not last_input_field_name.startswith(':r'):
                    # Use the associated input field name for better naming
                    alias_base = re.sub(r'[^a-zA-Z0-9]+', '', last_input_field_name.title())[:20] + "Option"
                else:
                    alias_base = "SelectedOption"
            # For buttons: prefer text for naming when it's meaningful (like "Continue", "Submit")
            # Use buttonId only when text is too short (user initials) or missing
            elif is_button and text_raw and len(text_raw) >= 4 and not is_email_or_pii(text_raw):
                # Text is meaningful (4+ chars), use it for naming
                alias_base = re.sub(r'[^a-zA-Z0-9]+', '', text_raw.title())[:30]
            elif is_button and button_id:
                # Text is short/missing, fall back to buttonId
                alias_base = re.sub(r'[^a-zA-Z0-9]+', '', button_id.replace('-', ' ').replace('_', ' ').title())[:30]
            # Generate alias based on role/type with proper prefix
            elif text_raw and not is_email_or_pii(text_raw):
                alias_base = re.sub(r'[^a-zA-Z0-9]+', '', text_raw.title())[:30]
            elif text_raw and is_email_or_pii(text_raw):
                # For email/PII content, use generic name based on context
                if is_menuitem:
                    alias_base = "MenuItem"
                else:
                    alias_base = "Item"
            elif href:
                # For links, derive alias from href path (e.g., /orders -> Orders, /client/manage -> ClientManage)
                href_path = href.strip('/').replace('-', ' ').replace('_', ' ')
                if href_path:
                    alias_base = re.sub(r'[^a-zA-Z0-9]+', '', href_path.title())[:30]
                else:
                    alias_base = "Home"  # Root path "/" -> Home
            else:
                alias_base = infer_alias(selector, mapping)
                # Strip any existing prefix for re-prefixing
                for prefix in ['ctrl_', 'btn_', 'lnk_', 'opt_', 'mnu_']:
                    if alias_base.startswith(prefix):
                        alias_base = alias_base[len(prefix):]
                        break
            
            # Assign prefix and type based on role
            if is_option:
                ctrl_type = "DropdownOption"
                base_alias = f"opt_{alias_base}" if alias_base else "opt_auto"
                alias = get_unique_alias(effective_page, base_alias)
            elif is_menuitem:
                # Check if this is a MUI Select dropdown value (not an action menu item)
                is_mui_value, data_key, dropdown_label = is_mui_select_value(text_raw or '', selector_from_event or '')
                if is_mui_value:
                    # This is a MUI Select option value - use generic naming for testdata binding
                    ctrl_type = "MuiSelectOption"
                    base_alias = f"opt_{dropdown_label}Value"
                    alias = get_unique_alias(effective_page, base_alias)
                else:
                    # This is a regular action menu item
                    ctrl_type = "MenuItem"
                    base_alias = f"mnu_{alias_base}" if alias_base else "mnu_auto"
                    alias = get_unique_alias(effective_page, base_alias)
            elif is_accordion:
                ctrl_type = "Accordion"
                base_alias = f"acc_{alias_base}" if alias_base else "acc_Section"
                alias = get_unique_alias(effective_page, base_alias)
            elif is_icon_button:
                ctrl_type = "IconButton"
                base_alias = f"icn_{alias_base}" if alias_base else "icn_Action"
                alias = get_unique_alias(effective_page, base_alias)
            elif is_link:
                ctrl_type = "Link"
                alias = f"lnk_{alias_base}" if alias_base else "lnk_Home"
            else:
                # Buttons and other clickables
                ctrl_type = "Button"
                alias = f"btn_{alias_base}" if alias_base else "btn_auto"
            
            entry: Dict[str, Any] = {
                "page": effective_page,
                "action": "click",
                "alias": alias,
                "selector": selector,
                "type": ctrl_type,
                "step": step,
            }
            if page_id is not None:
                entry["pageId"] = page_id
            if text_raw:
                entry["text"] = text_raw
            
            # For MUI Select options, add metadata for testdata binding
            if ctrl_type == "MuiSelectOption":
                is_mui_value, data_key, dropdown_label = is_mui_select_value(text_raw or '', selector_from_event or '')
                entry["dataKey"] = data_key
                entry["dropdownLabel"] = dropdown_label
                entry["defaultValue"] = text_raw  # The clicked value becomes the default
            
            # For menu items, preserve the original selector for menu ID extraction
            if is_menuitem and selector_from_event:
                entry["originalSelector"] = selector_from_event
            
            # Add href and nav_to for links
            if href:
                entry["href"] = href
                nav_to = _page_from_url(url if url else f"http://localhost{href}")
                if nav_to and nav_to != effective_page:
                    entry["nav_to"] = nav_to
            
            logs.append(entry)
            last_action_type = "click"
            last_action_step = step
            continue

        if ev_type == "input":
            # Get current page for this window/tab
            effective_page = get_current_page_for_id(page_id) or page_from_url
            set_current_page_for_id(page_id, effective_page)

            field_name = (ev.get("fieldName") or ev.get("name") or "").strip()
            value = ev.get("value")
            if not field_name and value is None:
                continue

            # When fieldName is empty, try to recover from strategies (label, placeholder, role name)
            if not field_name:
                strategies = ev.get("strategies") or []
                for strat in strategies:
                    stype = strat.get("type", "")
                    sval = (strat.get("value") or "").strip()
                    if not sval:
                        continue
                    if stype in ("label", "placeholder", "aria-label", "title"):
                        field_name = re.sub(r'[^a-zA-Z0-9]+', '_', sval).strip('_')[:50]
                        break
                    if stype == "role" and strat.get("role") == "textbox" and sval:
                        field_name = re.sub(r'[^a-zA-Z0-9]+', '_', sval).strip('_')[:50]
                        break
                # If still empty after strategy recovery, use selector-derived name
                if not field_name:
                    sel = (ev.get("selector") or "").strip()
                    if sel:
                        # Try to extract a meaningful part from CSS selector
                        m = re.search(r'#([a-zA-Z][a-zA-Z0-9_-]*)', sel)
                        if m:
                            field_name = m.group(1)
                        else:
                            m = re.search(r'\[name=["\']?([^"\'>\]]+)', sel)
                            if m:
                                field_name = m.group(1)
                if not field_name:
                    print(f"      ⚠️  [codegen_to_json] Skipping input event with no recoverable fieldName (step {step})")
                    continue

            selector_from_event = (ev.get("selector") or "").strip()
            is_auto_suggest = ev.get("isAutoSuggest", False)

            # Prefer event selector if available (more accurate), else ID-based
            if selector_from_event:
                selector = selector_from_event
            else:
                selector = f"input#{field_name}"

            # Generate better alias for text fields
            # Clean up MUI auto-generated names like 'mui-11'
            if field_name.startswith('mui-') or field_name.startswith(':r'):
                alias = "txt_SearchInput"  # Generic name for MUI auto-inputs
            else:
                alias_base = re.sub(r'[^a-zA-Z0-9]+', '', field_name.title())[:30]
                alias = f"txt_{alias_base}" if alias_base else "txt_auto"

            entry: Dict[str, Any] = {
                "page": effective_page,
                "action": "fill",
                "alias": alias,
                "selector": selector,
                "value": "" if value is None else str(value),
                "type": action_type("fill"),
                "step": step,
            }
            if is_auto_suggest:
                entry["isAutoSuggest"] = True
            if page_id is not None:
                entry["pageId"] = page_id
            logs.append(entry)
            last_action_type = "fill"
            last_action_step = step
            # Track field name for use in dropdown option naming
            if field_name and not field_name.startswith('mui-') and not field_name.startswith(':r'):
                last_input_field_name = field_name
            continue

        # Handle select/dropdown change events
        if ev_type == "select_change":
            # Get current page for this window/tab
            effective_page = get_current_page_for_id(page_id) or page_from_url
            set_current_page_for_id(page_id, effective_page)

            field_name = (ev.get("fieldName") or ev.get("name") or "").strip()
            value = ev.get("value") or ""
            selected_text = ev.get("selectedText") or ev.get("text") or value
            selector_from_event = ev.get("selector") or ""

            # When fieldName is empty, try to recover from strategies/label
            if not field_name:
                strategies = ev.get("strategies") or []
                for strat in strategies:
                    stype = strat.get("type", "")
                    sval = (strat.get("value") or "").strip()
                    if not sval:
                        continue
                    # For selects, label often concatenates all option texts - skip those
                    # Instead prefer id, name, aria-label strategies
                    if stype == "id" and not strat.get("unstable"):
                        field_name = sval
                        break
                    if stype == "name":
                        field_name = sval
                        break
                    if stype == "aria-label" and len(sval) < 60:
                        field_name = re.sub(r'[^a-zA-Z0-9]+', '_', sval).strip('_')[:50]
                        break
                # If still empty, try to derive from selector
                if not field_name and selector_from_event:
                    m = re.search(r'#([a-zA-Z][a-zA-Z0-9_-]*)', selector_from_event)
                    if m:
                        field_name = m.group(1)
                    else:
                        m = re.search(r'\[name=["\']?([^"\'>\]]+)', selector_from_event)
                        if m:
                            field_name = m.group(1)
                # Last resort: derive from selectedText context
                if not field_name and selected_text:
                    field_name = f"select_{re.sub(r'[^a-zA-Z0-9]+', '_', selected_text)[:30]}"

            label = ev.get("label") or field_name

            if not field_name and not value:
                continue

            # Build selector: prefer CSS path from event, fallback to name-based
            if selector_from_event:
                selector = selector_from_event
            elif field_name:
                selector = f"select[name='{field_name}']"
            else:
                selector = "select"

            alias = infer_alias(selector, mapping)
            # Prefix dropdown aliases distinctly
            if not alias.startswith("ddl_") and not alias.startswith("sel_"):
                alias = f"ddl_{alias.lstrip('ctrl_').lstrip('inp_')}"
            
            entry: Dict[str, Any] = {
                "page": effective_page,
                "action": "selectOption",
                "alias": alias,
                "selector": selector,
                "value": str(value),
                "selectedText": str(selected_text),
                "type": "Dropdown",
                "step": step,
            }
            if label:
                entry["label"] = label
            if page_id is not None:
                entry["pageId"] = page_id
            logs.append(entry)
            last_action_type = "selectOption"
            last_action_step = step
            continue

        # Handle hover events (for dropdown menus)
        if ev_type == "hover":
            # Get current page for this window/tab
            effective_page = get_current_page_for_id(page_id) or page_from_url
            set_current_page_for_id(page_id, effective_page)
            
            text_raw = (ev.get("text") or "").strip()
            selector_from_event = ev.get("selector") or ""
            tag = (ev.get("tag") or "").lower()
            
            # Build selector: prefer CSS path from event, fallback to text-based
            if selector_from_event:
                selector = selector_from_event
            elif text_raw:
                escaped_text = text_raw.replace("'", "\\'")
                # Use appropriate selector based on tag
                if tag in ("a", "button"):
                    selector = f"getByRole('{tag if tag == 'button' else 'link'}', {{ name: '{escaped_text}' }})"
                else:
                    selector = f"getByText('{escaped_text}')"
            else:
                selector = "[aria-haspopup='true']"
            
            # Generate alias from text (not selector) for hover events
            if text_raw:
                # Clean text for alias: remove special chars, titleize
                alias_base = re.sub(r'[^a-zA-Z0-9]+', '', text_raw.title())[:30]
                alias = f"hov_{alias_base}" if alias_base else infer_alias(selector, mapping)
            else:
                alias = infer_alias(selector, mapping)
                
            # Ensure hover alias has proper prefix
            if not alias.startswith("hov_"):
                alias = f"hov_{alias.lstrip('ctrl_').lstrip('lnk_').lstrip('btn_')}"
            
            entry: Dict[str, Any] = {
                "page": effective_page,
                "action": "hover",
                "alias": alias,
                "selector": selector,
                "type": action_type("hover"),
                "step": step,
            }
            if page_id is not None:
                entry["pageId"] = page_id
            if text_raw:
                entry["text"] = text_raw
            
            logs.append(entry)
            last_action_type = "hover"
            last_action_step = step
            continue

        # Handle checkbox events (check/uncheck)
        if ev_type == "checkbox":
            # Get current page for this window/tab
            effective_page = get_current_page_for_id(page_id) or page_from_url
            set_current_page_for_id(page_id, effective_page)
            
            field_name = (ev.get("fieldName") or ev.get("name") or "").strip()
            value = (ev.get("value") or "").strip().lower()  # "checked" or "unchecked"
            selector_from_event = ev.get("selector") or ""
            
            # Determine action based on value
            action = "check" if value == "checked" else "uncheck"
            
            # Build selector - prefer role-based for MUI checkboxes
            if selector_from_event:
                selector = selector_from_event
            elif field_name:
                # For MUI checkboxes, use getByRole with partial text matching
                # This is more robust than input[name=...] which may be truncated
                # Extract first few words for partial matching (handles truncated names)
                label_words = field_name.replace('_', ' ').split()[:5]
                partial_label = ' '.join(label_words)
                selector = f"getByRole('checkbox', {{ name: /{partial_label}/i }})"
            else:
                selector = "input[type='checkbox']"
            
            # Generate alias from field name
            if field_name:
                # Clean up field name for alias (handle long labels)
                alias_base = re.sub(r'[^a-zA-Z0-9]+', '', field_name.title())[:30]
                alias = f"chk_{alias_base}" if alias_base else "chk_Checkbox"
            else:
                alias = "chk_Checkbox"
            
            entry: Dict[str, Any] = {
                "page": effective_page,
                "action": action,
                "alias": alias,
                "selector": selector,
                "type": "Checkbox",
                "step": step,
            }
            if page_id is not None:
                entry["pageId"] = page_id
            if field_name:
                entry["text"] = field_name[:50]  # Truncate long labels
            
            logs.append(entry)
            last_action_type = action
            last_action_step = step
            continue

        # Handle radio button events (select_radio)
        if ev_type == "radio":
            # Get current page for this window/tab
            effective_page = get_current_page_for_id(page_id) or page_from_url
            set_current_page_for_id(page_id, effective_page)
            
            field_name = (ev.get("fieldName") or ev.get("name") or "").strip()
            selected_label = (ev.get("selectedLabel") or ev.get("value") or "").strip()
            group_label = (ev.get("groupLabel") or "").strip()
            selector_from_event = ev.get("selector") or ""
            
            action = "select_radio"
            
            # Build selector - prefer role-based for radio buttons
            if selector_from_event:
                selector = selector_from_event
            elif selected_label:
                escaped_label = selected_label.replace("'", "\\'")
                selector = f"getByRole('radio', {{ name: '{escaped_label}' }})"
            elif field_name:
                selector = f"input[type='radio'][name='{field_name}']"
            else:
                selector = "input[type='radio']"
            
            # Generate alias from group label or field name
            alias_source = group_label or field_name or selected_label or "Radio"
            alias_base = re.sub(r'[^a-zA-Z0-9]+', '', alias_source.title())[:30]
            alias = f"rdo_{alias_base}" if alias_base else "rdo_Radio"
            
            entry: Dict[str, Any] = {
                "page": effective_page,
                "action": action,
                "alias": alias,
                "selector": selector,
                "type": "Radio",
                "step": step,
                "fieldType": "radio",
            }
            if page_id is not None:
                entry["pageId"] = page_id
            if selected_label:
                entry["value"] = selected_label[:80]
                entry["text"] = selected_label[:80]
            if group_label:
                entry["groupLabel"] = group_label[:50]
            
            logs.append(entry)
            last_action_type = action
            last_action_step = step
            continue

        # Handle form submit events - extract button click from submit event
        if ev_type == "form_submit":
            # Get current page for this window/tab
            effective_page = get_current_page_for_id(page_id) or page_from_url
            set_current_page_for_id(page_id, effective_page)
            
            submit_btn = ev.get("submitButton")
            form_name = (ev.get("formName") or "").strip()
            
            # If we have submit button info, create a click entry for it
            if submit_btn:
                btn_text = (submit_btn.get("text") or "").strip()
                btn_selector = submit_btn.get("selector") or ""
                btn_role = (submit_btn.get("role") or "").lower()
                btn_tag = (submit_btn.get("tag") or "").lower()
                
                # Build selector
                if btn_selector:
                    selector = btn_selector
                elif btn_text:
                    escaped_text = btn_text.replace("'", "\\'")
                    selector = f"getByRole('button', {{ name: '{escaped_text}' }})"
                else:
                    selector = "button[type='submit']"
                
                # Generate alias from button text
                if btn_text:
                    alias_base = re.sub(r'[^a-zA-Z0-9]+', '', btn_text.title())[:30]
                    alias = f"btn_{alias_base}" if alias_base else "btn_Submit"
                else:
                    alias = "btn_Submit"
                
                entry: Dict[str, Any] = {
                    "page": effective_page,
                    "action": "click",
                    "alias": alias,
                    "selector": selector,
                    "type": "Button",
                    "step": step,
                    "isSubmit": True,
                }
                if btn_text:
                    entry["text"] = btn_text
                if form_name:
                    entry["formName"] = form_name
                if page_id is not None:
                    entry["pageId"] = page_id
                
                logs.append(entry)
                last_action_type = "click"
                last_action_step = step
            else:
                # No button info - create a generic submit entry
                alias = f"btn_Submit{form_name.title()}" if form_name else "btn_Submit"
                entry: Dict[str, Any] = {
                    "page": effective_page,
                    "action": "click",
                    "alias": alias,
                    "selector": "button[type='submit']",
                    "type": "Button",
                    "step": step,
                    "isSubmit": True,
                }
                if form_name:
                    entry["formName"] = form_name
                if page_id is not None:
                    entry["pageId"] = page_id
                
                logs.append(entry)
                last_action_type = "click"
                last_action_step = step
            continue

        # Other event types (network_request, dom_loaded, load, dialog, toast, modal, etc.)
        # are not currently used to build the navigation locator.

    # Post-process: inject grid row menu actions for accordion → menuitem patterns
    logs = _inject_grid_row_menu_actions(logs)

    return logs, all_route_params


def _extract_menu_id_from_selector(selector: str) -> Optional[str]:
    """
    Extract menu ID from a menuitem selector.
    
    Example: "div#actions-menu > div.MuiPaper-root... > li.MuiMenuItem-root"
             Returns: "actions-menu"
    """
    if not selector:
        return None
    # Match div#<menu-id> at the start of selector
    match = re.search(r'div#([a-zA-Z0-9_-]+)\s*>', selector)
    if match:
        return match.group(1)
    # Also try for just #<menu-id> pattern
    match = re.search(r'#([a-zA-Z0-9_-]+)\s*>', selector)
    if match:
        return match.group(1)
    return None


def _extract_grid_locator_from_accordion(accordion_selector: str) -> Optional[str]:
    """
    Try to infer grid container locator from accordion/card header selector.
    
    For AG Grid, the grid is usually a parent with data-test-id like "accepted-grid-container"
    or a class like "ag-root-wrapper".
    
    Returns a reasonable grid locator or a generic fallback.
    """
    if not accordion_selector:
        return None
    
    # Check for common patterns in the selector
    # MUI Card header in the selector suggests it's a status bucket with grid inside
    if "MuiCardHeader" in accordion_selector or "MuiCard" in accordion_selector:
        # The grid is typically inside the card, use a relative locator
        # We'll use a generic AG Grid selector as fallback
        return ".ag-root-wrapper"
    
    return None


def _inject_grid_row_menu_actions(logs: list) -> list:
    """
    Post-process logs to inject gridRowMenuAction steps when we detect:
    1. An accordion/card header click (type="Accordion" or MuiCardHeader in selector)
    2. Followed by a menuitem click (type="MenuItem" or menuitem in selector)
    
    This pattern indicates: user clicked accordion to expand grid, then clicked
    a row's action menu, then clicked a menu item. We need to inject the
    menu trigger click that wasn't captured.
    """
    if not logs or len(logs) < 2:
        return logs
    
    result = []
    i = 0
    
    while i < len(logs):
        entry = logs[i]
        result.append(entry)
        
        # Check if this is an accordion/card header click
        # Processed logs use: type="Accordion" or MuiCardHeader in selector
        is_accordion_click = (
            entry.get("type") == "Accordion" or
            (entry.get("action") == "click" and "MuiCardHeader" in entry.get("selector", ""))
        )
        
        if is_accordion_click and i + 1 < len(logs):
            next_entry = logs[i + 1]
            
            # Check if next entry is a menuitem click
            # Processed logs use: type="MenuItem" or menuitem in selector
            is_menuitem_click = (
                next_entry.get("type") == "MenuItem" or
                (next_entry.get("action") == "click" and "menuitem" in next_entry.get("selector", "").lower())
            )
            
            if is_menuitem_click:
                # Extract menu ID from the menuitem's ORIGINAL selector (preserved from raw event)
                # The processed selector may be getByRole which doesn't have the menu ID
                original_selector = next_entry.get("originalSelector", next_entry.get("selector", ""))
                menu_id = _extract_menu_id_from_selector(original_selector)
                
                if menu_id:
                    # Infer grid locator
                    grid_locator = _extract_grid_locator_from_accordion(entry.get("selector", ""))
                    if not grid_locator:
                        grid_locator = ".ag-root-wrapper"  # Default fallback
                    
                    # Create the grid row menu action entry
                    # This will be inserted BEFORE the menuitem click
                    grid_action_step = entry.get("step", 0) + 0.5  # Insert between accordion and menuitem
                    
                    grid_row_action = {
                        "page": next_entry.get("page", entry.get("page")),
                        "action": "gridRowMenuAction",
                        "alias": f"gridRowAction_{menu_id.replace('-', '_')}",
                        "selector": grid_locator,
                        "menuId": menu_id,
                        "type": "GridRowAction",
                        "step": grid_action_step,
                        "data": "<targetRow>",  # Placeholder for test data binding
                        "text": f"Open {menu_id.replace('-', ' ').title()}",
                    }
                    
                    if "pageId" in next_entry:
                        grid_row_action["pageId"] = next_entry["pageId"]
                    
                    result.append(grid_row_action)
                    print(f"  [INJECT] Grid row menu action for menu: {menu_id}")
        
        i += 1
    
    return result


def merge_locators_with_stats(new_locator: Dict[str, Any], existing_file: Optional[str] = None):
    """
    Merge new locator with existing navigation_locator.json and compute stats.

    IMPORTANT:
    Older navigation_locator.json may contain UNQUALIFIED aliases (e.g., "lnk_Transfer")
    while the new system uses ONLY qualified names: Page_Control.

    To avoid polluting the merged output and to ensure correctness,
    we REMOVE any unqualified control names from the existing locator
    BEFORE performing the merge.
    """
    existing = {}
    if existing_file and Path(existing_file).exists():
        existing = json.loads(Path(existing_file).read_text(encoding="utf-8"))

        # --- NEW CLEANUP ---------------------------------------------------
        # Remove old-format unqualified aliases from existing controls
        # (anything not containing an underscore is considered old & invalid)
        for page, pdata in list(existing.get("pages", {}).items()):
            ctrls = pdata.get("controls", {})
            cleaned = {
                k: v for k, v in ctrls.items()
                if "_" in k  # keep only qualified aliases
            }
            existing["pages"][page]["controls"] = cleaned
        # --------------------------------------------------------------------

    # Merge new → existing
    merged, stats = merge_with_stats(existing, new_locator)
    return merged, stats


def extract_test_data_from_logs(logs: list, mapping: dict) -> Dict[str, Any]:
    """Extract primitive test data values from recorder logs in an
    application-agnostic way.

    This function works in two phases:

    1. **Per-alias collapse of incremental typing into logical runs**
       JSON event logs record every keystroke, so a single field like
       ``username`` appears as "s", "se", "ses", ... "sesha". We collapse
       these into **stable values per logical run** for each alias. Logical
       runs are separated using a simple, application-agnostic heuristic
       based on recorder step gaps ("far apart" events are treated as
       separate runs, e.g., two different logins).

    2. **Field-level normalization and de-duplication**
       For fields that are entered multiple times within the same scenario
       (e.g., username/password for different roles), we keep *all* distinct
       values by suffixing duplicates with an index:

       - username      -> first observed username
       - username_2    -> second distinct username, etc.
       
    3. **Menu item selections** 
       For dropdown/menu selections (MenuItem clicks), we extract the selected
       value as test data so users can change selections without re-recording.
       Menu items are prefixed with the associated control pattern (e.g., 
       dropdown_month: "March", dropdown_year: "2033").

    This keeps the function scenario-agnostic while allowing downstream
    tools to map multiple credential sets onto TS/TC data keys without
    polluting test_data with every intermediate character.
    """

    # Phase 1: collapse incremental typing per alias into stable values
    # per logical run. A "run" corresponds roughly to one complete field
    # entry (e.g., one login for a given username field). We treat events
    # that are far apart in recorder step numbers as separate runs.
    alias_runs: Dict[str, list[str]] = {}
    alias_last_value: Dict[str, Optional[str]] = {}
    alias_last_step: Dict[str, Optional[int]] = {}

    # Get step gap from runtime config
    if _HAS_RUNTIME_CONFIG:
        STEP_GAP_FOR_NEW_RUN = get_codegen_step_gap()
    else:
        STEP_GAP_FOR_NEW_RUN = 10  # application-agnostic heuristic

    for entry in logs:
        action = entry.get("action", "")
        alias = entry.get("alias", "")
        raw_value = entry.get("value", "")

        if action not in ["fill", "selectOption"] or not alias or raw_value in (None, ""):
            continue

        value_str = str(raw_value).strip().strip("'\"")
        if not value_str:
            continue

        step = entry.get("step")
        prev_val = alias_last_value.get(alias)
        prev_step = alias_last_step.get(alias)

        if prev_val is None:
            # First value for this alias.
            alias_last_value[alias] = value_str
            alias_last_step[alias] = step if isinstance(step, int) else None
            continue

        # Decide whether this should start a new logical run for the alias
        # based on the gap in recorder steps. This is intentionally
        # application-agnostic: a large step gap usually means the user
        # navigated away and came back later (e.g., a second login).
        step_gap = 0
        if isinstance(step, int) and isinstance(prev_step, int) and step >= prev_step:
            step_gap = step - prev_step

        if step_gap > STEP_GAP_FOR_NEW_RUN:
            # Close the previous run and start a new one.
            alias_runs.setdefault(alias, []).append(prev_val)
            alias_last_value[alias] = value_str
            alias_last_step[alias] = step
            continue

        # Same logical run: just keep the latest value for this alias so we
        # collapse keystroke-level changes like "j" -> "ja" -> "jan" -> "jane"
        # into "jane".
        alias_last_value[alias] = value_str
        alias_last_step[alias] = step if isinstance(step, int) else prev_step

    # Flush the final value for each alias into alias_runs.
    for alias, last_val in alias_last_value.items():
        if last_val is None:
            continue
        alias_runs.setdefault(alias, []).append(last_val)

    # Phase 2: map alias + stable values onto generic data keys and keep
    # distinct values per key (username, username_2, etc.).
    test_data: Dict[str, Any] = {}
    seen_counts: Dict[str, int] = {}

    for alias, values in alias_runs.items():
        for clean_value in values:
            if not clean_value:
                continue

            # Generate data key from alias
            # txt_Username -> username
            # txt_Password -> password
            data_key = None

            if alias:
                # Remove prefix (txt_, btn_, ddl_, etc.)
                base = re.sub(r'^(txt_|num_|ddl_|chk_|rad_|rdo_|lnk_|btn_)', '', alias)
                # Convert to snake_case
                data_key = re.sub(r'([A-Z])', r'_\1', base).lower().lstrip('_')

                # Optional normalization for a few generic keys. This stays
                # application-agnostic and only recognizes very common fields.
                if "username" in data_key:
                    data_key = "username"
                elif "password" in data_key:
                    data_key = "password"
                # leave other keys as-is to remain application-agnostic

            if not data_key:
                continue

            # Try to convert to number if it looks like a number
            try:
                if isinstance(clean_value, str) and clean_value.isdigit():
                    value_parsed: Any = int(clean_value)
                elif isinstance(clean_value, str) and re.match(r'^\d+\.\d+$', clean_value):
                    value_parsed = float(clean_value)
                else:
                    value_parsed = clean_value
            except (ValueError, AttributeError):
                value_parsed = clean_value

            # If this key has not been seen, store the first value.
            if data_key not in test_data:
                test_data[data_key] = value_parsed
                seen_counts[data_key] = 1
                continue

            # If the same value is encountered again for this key, ignore it.
            if test_data[data_key] == value_parsed:
                continue

            # Otherwise, keep additional distinct values under suffixed keys
            # like username_2, username_3, etc.
            base_key = data_key
            count = seen_counts.get(base_key, 1) + 1
            seen_counts[base_key] = count
            suffixed_key = f"{base_key}_{count}"
            # Only set if not already present to keep first occurrence of each index
            if suffixed_key not in test_data:
                test_data[suffixed_key] = value_parsed

    # Phase 3: Extract menu item selections as test data
    # This allows dropdown/select values to be configurable without re-recording
    menu_selections: Dict[str, str] = {}
    menu_item_counter: Dict[str, int] = {}
    
    for entry in logs:
        action = entry.get("action", "")
        ctrl_type = entry.get("type", "")
        alias = entry.get("alias", "")
        text = entry.get("text", "")
        
        # Skip non-menu items and common navigation menu items
        if ctrl_type != "MenuItem" or action != "click" or not text:
            continue
        
        # Skip common menu items that are actions, not selections
        skip_items = ["log out", "logout", "login", "sign out", "signout", "sign in", "signin",
                      "initiate redemption request", "send for signature", "delete", "edit", 
                      "view", "copy", "settings", "profile", "help"]
        if text.lower() in skip_items:
            continue
        
        # Generate a data key from the alias
        # e.g., ClientManagementPage_mnu_March -> selection_march
        if alias:
            # Extract the base name from alias (after mnu_)
            if "_mnu_" in alias:
                base_name = alias.split("_mnu_")[-1]
            else:
                base_name = alias.replace("mnu_", "").replace("_", "")
            
            # Convert to snake_case
            data_key = f"selection_{base_name.lower()}"
            
            # Handle multiple selections (e.g., month, year might both be menu items)
            if data_key in menu_selections:
                # If same value, skip
                if menu_selections[data_key] == text:
                    continue
                # Otherwise, create suffixed key
                counter = menu_item_counter.get(data_key, 1) + 1
                menu_item_counter[data_key] = counter
                data_key = f"{data_key}_{counter}"
            
            menu_selections[data_key] = text
    
    # Merge menu selections into test_data
    test_data.update(menu_selections)

    return test_data


def _attach_screens_to_pages(locator: Dict[str, Any], screens_dir: Optional[str]) -> Dict[str, Any]:
    """Attach screenshot file paths to pages based on filename convention.

    Expected convention: <PageName>_*.png (or .jpg/.jpeg) under screens_dir.
    This keeps the logic application-agnostic while still linking pages to
    visual references for review.
    """
    if not screens_dir:
        return locator

    screens_path = Path(screens_dir)
    if not screens_path.exists() or not screens_path.is_dir():
        return locator

    pages = locator.get("pages", {}) or {}
    if not pages:
        return locator

    image_files = []
    for pattern in ("*.png", "*.jpg", "*.jpeg"):
        image_files.extend(screens_path.glob(pattern))

    by_page: Dict[str, Any] = {}
    for img in image_files:
        stem = img.stem  # e.g., 'DashboardPage_001'
        page_name = stem.split("_", 1)[0]
        if page_name in pages:
            by_page.setdefault(page_name, []).append(str(img))

    for page_name, imgs in by_page.items():
        # Sort for stable ordering
        pages[page_name]["screens"] = sorted(imgs)

    return locator



def convert_codegen(input_file, mapping_file, out_file, merge_file=None, dry_run: bool=False, screens_dir: Optional[str] = None):
    """Convert codegen to navigation_locator.json format with optional merge."""
    mapping = load_mapping(mapping_file)
    input_path = Path(input_file)

    logs: list = []
    url_route_params: Dict[str, str] = {}  # Route params extracted from URLs
    current_page = None

    if input_path.suffix.lower() == ".json":
        # New path: unified recorder JSON event log
        logs, url_route_params = _logs_from_json_events(str(input_path), mapping)
    else:
        # Backwards-compatible path: parse Playwright JS codegen output
        content = input_path.read_text(encoding="utf-8").splitlines()

        for line in content:
            if "page.goto(" in line:
                m = re.search(r'goto\([\'"](.*?)[\'"]\)', line)
                if m:
                    url = m.group(1)
                    prev_page = current_page
                    # Use enhanced URL parsing for backward-compatible path too
                    current_page, route_params = _page_from_url_enhanced(url)
                    url_route_params.update(route_params)
                    entry = {"page": current_page, "action": "goto", "url": url}
                    if route_params:
                        entry["route_params"] = route_params
                    if prev_page:
                        entry["nav_from"] = prev_page
                        entry["nav_to"] = current_page
                    logs.append(entry)
            # Support modern Playwright codegen patterns like page.locator(...).action(), page.getByRole(...).action(), etc.
            elif re.search(r"page\.(?:locator|getBy[A-Za-z]+)\(.*?\)\.(?:fill|click|selectOption|check|uncheck)\(", line):
                m = re.search(r"page\.(locator|getBy[A-Za-z]+)\((.*?)\)\.(fill|click|selectOption|check|uncheck)\((.*?)\)\s*;?", line)
                if m:
                    method, sel_expr, act, argstr = m.groups()
                    selector = f"{method}({sel_expr.strip()})"
                    # Default page name if no goto() seen
                    if current_page is None:
                        current_page = "HomePage"
                    alias = infer_alias(selector, mapping)
                    # Navigation heuristics for clickable links/buttons
                    nav_to = None
                    if method == "getByRole":
                        role_match = re.search(r"['\"]([^'\"]+)['\"]", sel_expr)
                        role = role_match.group(1).lower() if role_match else None
                        name_match = re.search(r"name\s*:\s*['\"]([^'\"]+)['\"]", sel_expr)
                        label = name_match.group(1) if name_match else None
                        if act == "click" and role == "link" and label:
                            nav_to = _page_from_label(label)
                        # special-case: Logout button returns to Login page
                        if act == "click" and role == "button" and label and label.strip().lower() == "logout":
                            nav_to = _page_from_label("Login")
                    entry = {
                        "page": current_page,
                        "action": act,
                        "alias": alias,
                        "selector": selector,
                        "value": argstr.strip().strip(" "),
                        "type": action_type(act)
                    }
                    if nav_to:
                        entry["nav_to"] = nav_to
                    logs.append(entry)
                    # If this was a navigation, move context to new page
                    if nav_to:
                        current_page = nav_to
            elif "page.fill(" in line:
                m = re.search(r'fill\((.*?),\s*[\'"](.*?)[\'"]\)', line)
                if m:
                    selector, value = m.groups()
                    if current_page is None:
                        current_page = "AppPage"
                    alias = infer_alias(selector, mapping)
                    logs.append({"page": current_page, "action": "fill", "alias": alias,
                                 "selector": selector.strip(), "value": value,
                                 "type": action_type("fill")})
            elif "page.click(" in line:
                m = re.search(r'click\((.*?)[\),]', line)
                if m:
                    selector = m.group(1)
                    if current_page is None:
                        current_page = "AppPage"
                    alias = infer_alias(selector, mapping)
                    logs.append({"page": current_page, "action": "click", "alias": alias,
                                 "selector": selector.strip(),
                                 "type": action_type("click")})
            elif "page.check(" in line:
                m = re.search(r'check\((.*?)[\),]', line)
                if m:
                    selector = m.group(1)
                    if current_page is None:
                        current_page = "AppPage"
                    alias = infer_alias(selector, mapping)
                    logs.append({"page": current_page, "action": "check", "alias": alias,
                                 "selector": selector.strip(),
                                 "type": action_type("check")})
            elif "page.uncheck(" in line:
                m = re.search(r'uncheck\((.*?)[\),]', line)
                if m:
                    selector = m.group(1)
                    if current_page is None:
                        current_page = "AppPage"
                    alias = infer_alias(selector, mapping)
                    logs.append({"page": current_page, "action": "uncheck", "alias": alias,
                                 "selector": selector.strip(),
                                 "type": action_type("uncheck")})
            elif "page.selectOption(" in line:
                m = re.search(r'selectOption\((.*?),\s*[\'"](.*?)[\'"]\)', line)
                if m:
                    selector, value = m.groups()
                    if current_page is None:
                        current_page = "AppPage"
                    alias = infer_alias(selector, mapping)
                    logs.append({"page": current_page, "action": "selectOption", "alias": alias,
                                 "selector": selector.strip(), "value": value,
                                 "type": action_type("selectOption")})

    # Convert logs to locator format
    locator = logs_to_locator(logs)
    locator = _attach_screens_to_pages(locator, screens_dir)

    # Extract test data from logs
    test_data = extract_test_data_from_logs(logs, mapping)
    
    # Merge URL route parameters into test data (IDs from dynamic URL segments)
    # These come first so explicitly entered values can override if needed
    if url_route_params:
        test_data = {**url_route_params, **test_data}

    # Merge with existing (or start from empty)
    merged, stats = merge_locators_with_stats(locator, merge_file)

    # Validate merged locator
    ok, errors = validate_locator(merged)
    if not ok:
        print("❌ Schema validation failed for navigation_locator.json:")
        for e in errors:
            print(f"   - {e}")
        sys.exit(1)

    total_controls = sum(len(p.get("controls", {})) for p in merged.get("pages", {}).values())

    if dry_run:
        print(f"✅ [DRY-RUN] Would write {out_file}")
        if url_route_params:
            print(f"ℹ️  Extracted route params from URLs: {url_route_params}")
        if test_data:
            print(f"ℹ️  Extracted test data: {test_data}")
    else:
        logs_dir = Path("logs")
        logs_dir.mkdir(parents=True, exist_ok=True)
        backup_path = None
        if Path(out_file).exists():
            backup_path = backup_previous(Path(out_file), logs_dir)
        Path(out_file).write_text(json.dumps(merged, indent=2), encoding="utf-8")
        print(f"✅ Converted {input_file} to {out_file}")

        # Write test data to a separate file if extracted
        if test_data:
            # Derive a scenario suffix from the input file name when possible,
            # e.g. app_json_TransferFunds.json -> test_data_extracted_TransferFunds.json.
            suffix = None
            try:
                # app_json_TransferFunds.json -> suffix = "TransferFunds"
                m = re.search(r"app_json_([^./\\]+)\.(?:json|js)$", input_path.name)
                if m:
                    suffix = m.group(1)
            except Exception:
                suffix = None

            out_path = Path(out_file)
            out_dir = out_path.parent

            # For scenario-specific runs where the merged locator lives under
            # <project>/global/navigation_locator.json, prefer to write
            # test_data_extracted_<suffix>.json into <project>/locators so that
            # downstream tools (gherkin_from_tstc, stepdefs_from_gherkin,
            # pw_spec_from_gherkin) can discover it next to the slim locator.
            test_data_dir = out_dir
            try:
                if out_dir.name == "global":
                    project_root = out_dir.parent
                    locators_dir = project_root / "locators"
                    # Do not fail if the locators directory does not exist yet;
                    # simply fall back to the out_dir in that case.
                    if locators_dir.exists():
                        test_data_dir = locators_dir
            except Exception:
                test_data_dir = out_dir

            if suffix:
                test_data_file = test_data_dir / f"test_data_extracted_{suffix}.json"
            else:
                # Backwards-compatible global file if no suffix can be inferred
                test_data_file = out_dir / "test_data_extracted.json"

            # For scenario-specific files (suffix present), we treat the file as
            # a pure generator output and overwrite it on each run so that
            # stale values from older recordings do not linger. For the
            # backwards-compatible global file (no suffix), we retain the
            # previous merge behaviour.
            if suffix:
                merged_test_data = test_data
            else:
                existing_test_data = {}
                if test_data_file.exists():
                    try:
                        existing_test_data = json.loads(test_data_file.read_text(encoding="utf-8"))
                    except Exception:
                        pass
                # Merge: new data takes precedence
                merged_test_data = {**existing_test_data, **test_data}

            test_data_file.parent.mkdir(parents=True, exist_ok=True)
            test_data_file.write_text(json.dumps(merged_test_data, indent=2), encoding="utf-8")
            print(f"✅ Extracted test data to {test_data_file}")
            if url_route_params:
                print(f"   - Route params (from URLs): {list(url_route_params.keys())}")
            print(f"   - Test data keys: {list(test_data.keys())}")

        # Persist changelog entry
        entry = {
            "tool": "codegen_to_json",
            "source": {"input": str(input_file), "mapping": str(mapping_file) if mapping_file else None},
            "merge_target": str(out_file),
            "merged_from": str(merge_file) if merge_file else None,
            "backup_file": str(backup_path) if backup_path else None,
            "stats": stats,
            "pages": len(merged.get("pages", {})),
            "controls": total_controls,
            "test_data_extracted": len(test_data) if test_data else 0,
        }
        update_changelog(logs_dir, entry)

    print(f"   - Pages: {len(merged.get('pages', {}))}")
    print(f"   - Controls: {total_controls}")
    if merge_file:
        print(f"   - Merged with: {merge_file}")
    print(f"   - Merge stats: pages_added={stats['pages_added']}, pages_updated={stats['pages_updated']}, controls_added={stats['controls_added']}, controls_updated={stats['controls_updated']}, controls_unchanged={stats['controls_unchanged']}")

    return merged

def main():
    ap = argparse.ArgumentParser(description="Convert Playwright Codegen to navigation_locator.json")
    ap.add_argument("--input", required=True, help="Path to Playwright codegen JavaScript or JSON event log file")
    ap.add_argument("--mapping", required=False, help="Path to alias_mapping.json")
    ap.add_argument("--out", required=True, help="Output path for navigation_locator.json")
    ap.add_argument("--screens-dir", required=False, help="Directory containing screenshots for this recording (e.g., <scenario>_screens)")

    ap.add_argument("--merge", required=False, help="Path to existing navigation_locator.json to merge with")
    ap.add_argument("--dry-run", action="store_true", help="Validate and show merge stats without writing")
    ap.add_argument("--project", required=False, help="Project root; resolve relative input/artifacts/out paths under this directory")
    args = ap.parse_args()

    project = getattr(args, "project", None)
    input_p = _resolve_project_path(project, args.input)
    mapping_p = _resolve_project_path(project, args.mapping)
    out_p = _resolve_project_path(project, args.out)
    merge_p = _resolve_project_path(project, args.merge)
    screens_dir = args.screens_dir

    return convert_codegen(input_p, mapping_p, out_p, merge_file=merge_p, dry_run=args.dry_run, screens_dir=screens_dir)

if __name__ == "__main__":
    main()
