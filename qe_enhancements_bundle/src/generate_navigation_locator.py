from __future__ import annotations

import argparse
import json
import logging
import os
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Set

from .locator_utils import validate_locator, backup_previous, update_changelog
from .llm_client import LLMClient
from .llm_telemetry import (
    start_run as llm_start_run,
    log_individual_prompt as llm_log_prompt,
    update_run_with_prompt as llm_update_run,
)

# Import runtime configuration
try:
    from .runtime_config import get_generate_navigation_locator_temperature
    _HAS_RUNTIME_CONFIG = True
except ImportError:
    _HAS_RUNTIME_CONFIG = False


STOPWORDS: Set[str] = {
    "the",
    "and",
    "or",
    "a",
    "an",
    "to",
    "of",
    "in",
    "on",
    "for",
    "with",
    "at",
    "by",
    "from",
    "is",
    "are",
    "be",
    "this",
    "that",
    "these",
    "those",
    "it",
    "as",
    "into",
    "about",
    "over",
    "under",
    "between",
    "your",
    "you",
    "we",
    "our",
}


@dataclass
class LocatorModel:
    alias: Optional[str]
    selector: str
    type: Optional[str]
    source: str
    sample_values: Set[str] = field(default_factory=set)


@dataclass
class PageModel:
    page_id: str
    title: str
    header_text: str
    urls: Set[str] = field(default_factory=set)
    screenshot_samples: Set[str] = field(default_factory=set)
    required_fields: Set[str] = field(default_factory=set)
    optional_fields: Set[str] = field(default_factory=set)
    page_type: str = "normal"
    visited_in_scenarios: Set[str] = field(default_factory=set)
    locators: Dict[str, LocatorModel] = field(default_factory=dict)


@dataclass
class FlowModel:
    from_page_id: str
    to_page_id: str
    via_locator: str
    via_event_type: str
    via_text: str
    step_start: int
    step_end: int
    count: int = 0
    visited_in_scenarios: Set[str] = field(default_factory=set)


@dataclass
class FieldStats:
    key: str
    sample_values: Set[str] = field(default_factory=set)
    required_evidence: int = 0
    total_occurrences: int = 0


@dataclass
class CatalogScreen:
    id: str
    title: str
    header_contains: str
    body_keywords: Set[str] = field(default_factory=set)
    buttons: Set[str] = field(default_factory=set)
    locators: Dict[str, Any] = field(default_factory=dict)
    screenshot_samples: Set[str] = field(default_factory=set)


@dataclass
class OcrScreen:
    file: str
    header: str
    body_text: List[str]
    raw_text: str
    is_modal: bool
    error_text: str


@dataclass
class ConditionModel:
    from_page_id: str
    to_page_ids: List[str]
    based_on: str
    sample_values: Dict[str, str]
    evidence_steps: List[int]


@dataclass
class ErrorModel:
    page_id: str
    scenario: str
    step: int
    message: str
    screenshot: Optional[str]


@dataclass
class ModalModel:
    page_id: str
    parent_page_id: Optional[str]
    scenario: str
    step: int
    screenshot: Optional[str]


def _normalize_text(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def _tokenize(s: str) -> List[str]:
    return [t for t in re.split(r"[^a-z0-9]+", _normalize_text(s)) if t]


def _body_keywords(lines: List[str]) -> Set[str]:
    tokens: List[str] = []
    for line in lines:
        tokens.extend(_tokenize(line))
    return {t for t in tokens if t and t not in STOPWORDS}

def _selector_priority(selector: str) -> int:
    s = (selector or "").strip()
    if not s:
        return 0
    if "data-testid" in s or "getByTestId" in s:
        return 6
    if re.search(r"id=['\"]", s) or s.startswith("#"):
        return 5
    if "aria-label" in s:
        return 4
    if s.startswith("text=") or "getByRole" in s:
        return 3
    if s.startswith("//"):
        return 1
    return 2


def _normalize_selector(selector: str) -> str:
    return re.sub(r"\s+", " ", (selector or "").strip()).lower()


def _load_navigation_prompt(project: Optional[Path], override_path: Optional[str]) -> tuple[str, Optional[Path]]:
    """Load prompt for LLM-based navigation enrichment.

    Search order (if override_path is not provided):
      1) <project>/prompts/model/navigation_locator_enriched.prompt
      2) <repo_root>/prompts/model/navigation_locator_enriched.prompt
    """
    if override_path:
        p = Path(override_path)
        if p.exists():
            return p.read_text(encoding="utf-8"), p
    candidates = []
    if project is not None:
        candidates.append(project / "prompts" / "model" / "navigation_locator_enriched.prompt")
    repo_root = Path(__file__).resolve().parent.parent
    candidates.append(repo_root / "prompts" / "model" / "navigation_locator_enriched.prompt")
    for c in candidates:
        if c.exists():
            return c.read_text(encoding="utf-8"), c
    return "", None


def _load_json(path: Path, logger: logging.Logger) -> Any:
    if not path.exists():
        return None
    try:
        raw = path.read_text(encoding="utf-8")
        return json.loads(raw)
    except Exception as exc:
        logger.error("Failed to read JSON %s: %s", path, exc)
        return None


def _load_navigation(path: Path, logger: logging.Logger) -> Dict[str, Any]:
    data = _load_json(path, logger)
    if not isinstance(data, dict):
        return {"pages": {}}
    pages = data.get("pages")
    if not isinstance(pages, dict):
        data["pages"] = {}
    return data


def _load_screens(path: Path, logger: logging.Logger) -> List[CatalogScreen]:
    data = _load_json(path, logger)
    if not isinstance(data, dict):
        return []
    screens = data.get("screens")
    if not isinstance(screens, list):
        return []
    result: List[CatalogScreen] = []
    for s in screens:
        if not isinstance(s, dict):
            continue
        sid = str(s.get("id") or "").strip()
        if not sid:
            continue
        title = str(s.get("title") or sid)
        header_contains = str(s.get("header_contains") or title)
        body_kw = {str(x).lower() for x in s.get("body_keywords", []) if isinstance(x, str)}
        buttons = {str(x) for x in s.get("buttons", []) if isinstance(x, str)}
        locs = s.get("locators") or {}
        if not isinstance(locs, dict):
            locs = {}
        shots = {str(x) for x in s.get("screenshot_samples", []) if isinstance(x, str)}
        result.append(CatalogScreen(id=sid, title=title, header_contains=header_contains, body_keywords=body_kw, buttons=buttons, locators=locs, screenshot_samples=shots))
    return result


def _load_app_events(path: Path, logger: logging.Logger) -> List[Dict[str, Any]]:
    data = _load_json(path, logger)
    events: List[Any]
    if isinstance(data, dict):
        events = data.get("events") or data.get("logs") or []
    elif isinstance(data, list):
        events = data
    else:
        events = []
    if not isinstance(events, list):
        return []
    clean: List[Dict[str, Any]] = []
    for ev in events:
        if isinstance(ev, dict):
            clean.append(ev)
    clean.sort(key=lambda e: e.get("step", 0))
    return clean


def _load_ocr_screens(path: Path, logger: logging.Logger) -> Dict[str, OcrScreen]:
    data = _load_json(path, logger)
    if isinstance(data, dict):
        screens = data.get("screens") or []
    elif isinstance(data, list):
        screens = data
    else:
        screens = []
    result: Dict[str, OcrScreen] = {}
    for entry in screens:
        if not isinstance(entry, dict):
            continue
        file_val = entry.get("file") or entry.get("screenshot")
        if not isinstance(file_val, str) or not file_val.strip():
            continue
        primary = entry.get("header")
        if not isinstance(primary, str):
            pheads = entry.get("primaryHeadings") or []
            if isinstance(pheads, list) and pheads:
                primary = str(pheads[0])
            else:
                cands = entry.get("pageNameCandidates") or []
                if isinstance(cands, list) and cands:
                    primary = str(cands[0])
                else:
                    primary = ""
        body_text: List[str] = []
        body_field = entry.get("body_text")
        if isinstance(body_field, list):
            body_text = [str(x) for x in body_field if isinstance(x, (str, int, float))]
        raw_text = entry.get("rawText") or entry.get("text") or ""
        if not body_text and raw_text:
            body_text = [str(raw_text)]
        is_modal = bool(entry.get("isModal"))
        error_banners = entry.get("errorBanners") or []
        if isinstance(error_banners, list):
            err_text = " ".join(str(x) for x in error_banners if isinstance(x, (str, int, float)))
        else:
            err_text = ""
        result[str(file_val)] = OcrScreen(file=str(file_val), header=str(primary), body_text=body_text, raw_text=str(raw_text or ""), is_modal=is_modal, error_text=err_text)
    return result


def _match_screen(ocr: OcrScreen, catalog: List[CatalogScreen]) -> Optional[CatalogScreen]:
    if not catalog:
        return None
    hdr_tokens = set(_tokenize(ocr.header))
    body_kw = _body_keywords(ocr.body_text or [ocr.raw_text])
    best: Optional[CatalogScreen] = None
    best_score = 0.0
    best_hdr = 0.0
    for sc in catalog:
        cat_hdr_tokens = set(_tokenize(sc.header_contains or sc.title))
        j_hdr = _jaccard(hdr_tokens, cat_hdr_tokens)
        l_hdr = _levenshtein_sim(ocr.header, sc.title)
        hdr_sim = max(j_hdr, l_hdr)
        cat_body = sc.body_keywords or set()
        body_sim = _jaccard(body_kw, cat_body)
        sc_buttons = { _normalize_text(b) for b in sc.buttons }
        ocr_buttons: Set[str] = set()
        btn_sim = _jaccard(ocr_buttons, sc_buttons)
        score = 0.6 * hdr_sim + 0.25 * body_sim + 0.15 * btn_sim
        if ocr.file in sc.screenshot_samples:
            score = max(score, 0.95)
            hdr_sim = max(hdr_sim, 0.95)
        if hdr_sim >= 0.9 and score < hdr_sim:
            score = hdr_sim
        if score > best_score:
            best_score = score
            best_hdr = hdr_sim
            best = sc
    if best and (best_score >= 0.6 or best_hdr >= 0.8):
        return best
    return None


def _assign_page_id(ocr: OcrScreen, matched: Optional[CatalogScreen], used: Set[str]) -> str:
    if matched:
        pid = matched.id
        if pid not in used:
            used.add(pid)
            return pid
    base = _pascal_from_header(ocr.header)
    if base in used or not base:
        fallback = _hash_page_id("", ocr.raw_text or ocr.header)
        base = fallback
    candidate = base
    suffix = 2
    while candidate in used:
        candidate = f"{base}{suffix}"
        suffix += 1
    used.add(candidate)
    return candidate


def _jaccard(a: Set[str], b: Set[str]) -> float:
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    inter = len(a & b)
    union = len(a | b)
    return inter / union if union else 0.0


def _levenshtein(a: str, b: str) -> int:
    if a == b:
        return 0
    if not a:
        return len(b)
    if not b:
        return len(a)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        curr = [i]
        for j, cb in enumerate(b, 1):
            ins = curr[j - 1] + 1
            dele = prev[j] + 1
            sub = prev[j - 1] + (ca != cb)
            curr.append(min(ins, dele, sub))
        prev = curr
    return prev[-1]


def _levenshtein_sim(a: str, b: str) -> float:
    na = _normalize_text(a)
    nb = _normalize_text(b)
    if not na and not nb:
        return 1.0
    dist = _levenshtein(na, nb)
    m = max(len(na), len(nb))
    return 1.0 - dist / m if m else 0.0


def _camel_tokens(name: str) -> List[str]:
    base = re.sub(r"^[a-z]+_", "", name)
    parts = re.split(r"[_\s]+", base)
    tokens: List[str] = []
    for p in parts:
        tokens.extend(re.findall(r"[A-Z]+(?=[A-Z][a-z]|[0-9]|$)|[A-Z]?[a-z]+|[0-9]+", p) or [p])
    return [t.lower() for t in tokens if t]


def _title_from_page_id(page_id: str) -> str:
    base = re.sub(r"page$", "", page_id, flags=re.IGNORECASE)
    tokens = _camel_tokens(base)
    return " ".join(t.capitalize() for t in tokens) if tokens else page_id


def _pascal_from_header(header: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9]+", " ", header or "").strip()
    if not cleaned:
        return "Page"
    parts = [p.capitalize() for p in cleaned.split()]
    return "".join(parts)


def _hash_page_id(url: str, signature: str) -> str:
    data = (url or "") + "\n" + (signature or "")
    h = 0
    for ch in data:
        h = (h * 31 + ord(ch)) & 0xFFFFFFFF
    return f"Page{h:08x}"



def _llm_enrich_navigation(
    nav: Dict[str, Any],
    *,
    project: Optional[Path],
    scenario_suffix: Optional[str],
    screens_ocr_raw: Optional[str],
    prompt_override: Optional[str],
    llm_provider: Optional[str],
    logger: logging.Logger,
) -> Optional[Dict[str, Any]]:
    """Optionally refine navigation locator using an LLM.

    The LLM sees the current navigation model and OCR summaries (if available)
    via a configurable prompt template. If anything fails, the original
    locator is returned unchanged.
    """
    if not llm_provider:
        return None

    prompt_text, prompt_path = _load_navigation_prompt(project, prompt_override)
    if not prompt_text.strip():
        logger.info("No navigation enrichment prompt found; skipping LLM-based enrichment.")
        return None

    try:
        nav_json = json.dumps(nav, indent=2)
    except TypeError:
        nav_json = json.dumps(nav, default=str, indent=2)

    screens_payload = screens_ocr_raw if screens_ocr_raw is not None else "[]"

    try:
        filled = prompt_text.format(
            scenario_suffix=scenario_suffix or "",
            navigation_model=nav_json,
            screens_ocr=screens_payload,
        )
    except Exception as exc:
        logger.error("Failed to format navigation enrichment prompt: %s", exc)
        return None

    messages = [{"role": "user", "content": filled}]

    client = LLMClient(provider_override=llm_provider)

    ctx: Optional[Dict[str, Any]] = None
    resp: Optional[Dict[str, Any]] = None
    content: Optional[str] = None
    try:
        ctx = llm_start_run(
            agent_name="navigation_locator_enriched",
            document_type="navigation_model_enriched",
            llm_profile=f"{getattr(client, 'provider', 'provider')}_{getattr(client, 'model', 'model')}",
            run_configuration={
                "folder": os.getcwd(),
                "prompt_path": str(prompt_path.resolve()) if prompt_path else None,
                "scenario_suffix": scenario_suffix,
            },
        )
    except Exception:
        ctx = None

    try:
        # Use runtime config for temperature if available
        temperature = get_generate_navigation_locator_temperature() if _HAS_RUNTIME_CONFIG else 0.2
        resp = client.chat(messages=messages, temperature=temperature)
        content = (resp.get("choices") or [{}])[0].get("message", {}).get("content")  # type: ignore[assignment]
    except Exception as exc:
        logger.error("LLM navigation enrichment failed: %s", exc)
        return None

    content_str = (content or "").strip()
    if content_str.startswith("```"):
        first_newline = content_str.find("\n")
        if first_newline != -1 and first_newline < 10:
            content_str = content_str[first_newline + 1 :]
        if content_str.endswith("```"):
            content_str = content_str[: content_str.rfind("```")].strip()

    if ctx is not None and isinstance(resp, dict):
        try:
            usage = resp.get("usage")
            ppath = llm_log_prompt(
                ctx,
                llm_provider=getattr(client, "provider", "") or "",
                model_name=getattr(client, "model", None),
                messages=messages,
                response_text=content or "",
                usage=usage,
                extra_meta={
                    "program": "enrich_navigation_locator",
                    "scenario_suffix": scenario_suffix,
                },
            )
            llm_update_run(
                ctx,
                prompt_file_path=ppath,
                usage=usage,
            )
        except Exception:
            pass

    try:
        enriched = json.loads(content_str)
    except Exception as exc:
        logger.error("Failed to parse LLM navigation JSON; leaving locator unchanged: %s", exc)
        return None

    if not isinstance(enriched, dict):
        logger.error("LLM navigation enrichment did not return a JSON object; skipping.")
        return None

    return enriched


# ---------------------------------------------------------------------
# Synthetic message control preservation & enrichment (ADDED)
# ---------------------------------------------------------------------

def _normalize_label(label: str) -> str:
    return " ".join((label or "").split()).strip()


def _stable_fallback_selector(message_text: str, alias: str) -> str:
    txt = (message_text or "").strip()
    if not txt:
        # fall back to alias text if message is empty
        txt = alias.replace("_", " ").strip()
    # prefer Playwright text locator for shorter messages
    if len(txt) <= 80:
        esc = txt.replace('"', '\\"')
        # popups often have dialog roles; rely on text as a stable fallback
        if alias.lower().startswith("popup_"):
            return f'role=dialog >> text="{esc}"'
        return f'text="{esc}"'
    # longer text → XPath contains fallback
    esc = txt[:60].replace('"', '\\"')
    return f'xpath=//*[contains(normalize-space(.), "{esc}")]'


def _is_synthetic_control(alias: str, ctrl: Dict[str, Any]) -> bool:
    a = (alias or "").lower()
    ft = (ctrl.get("fieldType") or "").lower()
    if a.startswith("msg_") or a.startswith("err_") or a.startswith("popup_"):
        return True
    if ft in ("message", "error", "popup"):
        return True
    return False


def _preserve_and_enrich_synthetic_controls(nav: Dict[str, Any], logger: logging.Logger) -> None:
    """
    Preserve and enrich synthetic message/error/popup controls produced upstream.
    - Do not delete anything.
    - Only fill missing fields (idempotent).
    - Assign stable fallback selectors when missing.
    - Normalize labels; retain severity and messageText.
    """
    pages = nav.get("pages") or {}
    if not isinstance(pages, dict):
        return

    for page_id, page in pages.items():
        if not isinstance(page, dict):
            continue
        ctrls = page.get("controls") or {}
        if not isinstance(ctrls, dict):
            continue
        page["controls"] = ctrls  # ensure dict

        for alias, ctrl in ctrls.items():
            if not isinstance(ctrl, dict):
                continue
            if not _is_synthetic_control(alias, ctrl):
                continue

            # label/messageText normalization
            label = ctrl.get("label") or ctrl.get("messageText") or alias
            norm_label = _normalize_label(str(label))
            if not ctrl.get("label"):
                ctrl["label"] = norm_label
            if not ctrl.get("messageText"):
                ctrl["messageText"] = norm_label

            # fieldType retention/inference
            ftype = (ctrl.get("fieldType") or "").lower()
            if not ftype:
                if alias.lower().startswith("popup_"):
                    ftype = "popup"
                elif alias.lower().startswith("err_"):
                    ftype = "error"
                else:
                    ftype = "message"
                ctrl["fieldType"] = ftype

            # severity: preserve if present, otherwise set reasonable default
            if "severity" not in ctrl:
                if ftype == "error":
                    ctrl["severity"] = "error"
                elif ftype == "popup":
                    ctrl["severity"] = "confirmation"
                else:
                    ctrl["severity"] = "info"

            # verification candidate
            if "verificationCandidate" not in ctrl:
                ctrl["verificationCandidate"] = True

            # selector fallback (idempotent; only when missing/blank)
            selector = (ctrl.get("selector") or "").strip()
            if not selector:
                msg_text = ctrl.get("messageText") or ctrl.get("label") or alias
                ctrl["selector"] = _stable_fallback_selector(str(msg_text), alias)

            # write back
            ctrls[alias] = ctrl

    logger.info("Preserved & enriched synthetic message controls (idempotent).")


def enrich(
    locator_path: Path,
    out_path: Path,
    *,
    project: Optional[Path] = None,
    scenario_suffix: Optional[str] = None,
    screens_ocr_path: Optional[Path] = None,
    events_path: Optional[Path] = None,
    llm_provider: Optional[str] = None,
    prompt_path: Optional[str] = None,
) -> None:
    """Enrich navigation locator with lightweight OCR-based metadata.

    This is intentionally conservative: it does *not* rename pages or modify
    transitions. It only annotates pages with a small "meta" block derived
    from per-screenshot OCR, when available.
    """
    logger = logging.getLogger("enrich_navigation_locator")

    nav = _load_navigation(locator_path, logger)
    pages = nav.get("pages") or {}
    if not isinstance(pages, dict) or not pages:
        logger.info("No pages found in locator %s; nothing to enrich.", locator_path)
        out_path.write_text(json.dumps(nav, indent=2), encoding="utf-8")
        return

    # Load OCR summaries if provided
    ocr_map: Dict[str, OcrScreen] = {}
    screens_ocr_raw: Optional[str] = None
    if screens_ocr_path and screens_ocr_path.exists():
        logger.info("Loading OCR summaries from %s", screens_ocr_path)
        ocr_map = _load_ocr_screens(screens_ocr_path, logger)
        try:
            screens_ocr_raw = screens_ocr_path.read_text(encoding="utf-8")
        except Exception:
            screens_ocr_raw = None
    else:
        if screens_ocr_path is not None:
            logger.info("OCR summary not found at %s; proceeding without OCR", screens_ocr_path)

    # Events: load Learn-mode logs when available (backwards compatible)
    learn_dom_metadata: List[Dict[str, Any]] = []
    if events_path and events_path.exists():
        events_data = _load_json(events_path, logger)
        if isinstance(events_data, dict):
            learn_block = events_data.get("learn_enriched") or {}
            dom_meta = learn_block.get("dom_metadata") or []
            if isinstance(dom_meta, list):
                for entry in dom_meta:
                    if isinstance(entry, dict):
                        learn_dom_metadata.append(entry)
            # Fallback to keyframes if dom_metadata was not present (Risk 1 fix)
            if not learn_dom_metadata and events_data.get("keyframes"):
                for kf in events_data.get("keyframes") or []:
                    if isinstance(kf, dict):
                        learn_dom_metadata.append({
                            "locationPathname": kf.get("pathname"),
                            "url": kf.get("url"),
                            "documentTitle": kf.get("document_title"),
                            "dom_metadata": kf.get("catalog") or {},
                            "display_fields": kf.get("display_fields") or []
                        })
        elif isinstance(events_data, list):
            # raw list of events is supported but not used for now
            pass

    def _iter_page_snapshots(page_id: str) -> List[Dict[str, Any]]:
        """Return Learn snapshots that likely map to the given page.

        This is intentionally simple and conservative: we currently only
        match based on URL pathname suffixes that mention the page_id
        (e.g. '/transfer' -> 'TransferPage'). This keeps behaviour
        predictable and cheap.
        """
        key = _normalize_text(page_id.replace("Page", ""))
        if not key:
            return []
        out: List[Dict[str, Any]] = []
        for snap in learn_dom_metadata:
            if not isinstance(snap, dict):
                continue
            pathname = _normalize_text(str(snap.get("locationPathname") or ""))
            if not pathname:
                continue
            if key in pathname:
                out.append(snap)
        return out

    updated_pages = 0
    for page_name, page in pages.items():
        if not isinstance(page, dict):
            continue
        screens = page.get("screens") or []

        header: Optional[str] = None
        error_example: Optional[str] = None
        is_modal = False

        # 1) OCR-derived metadata (if any screenshots are configured for this page)
        if screens and ocr_map:
            for scr in screens:
                scr_str = str(scr)
                # Try both full path and basename keys
                ocr = ocr_map.get(scr_str) or ocr_map.get(Path(scr_str).name)
                if not ocr:
                    continue
                if not header and ocr.header:
                    header = ocr.header.strip()
                if not error_example and ocr.error_text:
                    err = ocr.error_text.strip()
                    if err:
                        error_example = err
                if ocr.is_modal:
                    is_modal = True

        # 2) Learn-derived page messages (matched heuristically by URL/page_id)
        page_snaps = _iter_page_snapshots(page_name)
        learn_messages: List[str] = []
        for snap in page_snaps:
            for msg in snap.get("pageMessages") or []:
                if not isinstance(msg, dict):
                    continue
                txt = str(msg.get("messageText") or "").strip()
                if not txt:
                    continue
                learn_messages.append(txt)

        if not (header or error_example or is_modal or learn_messages):
            continue

        meta = page.get("meta")
        if not isinstance(meta, dict):
            meta = {}
            page["meta"] = meta

        if header and "header" not in meta:
            meta["header"] = header
        if is_modal and "isModal" not in meta:
            meta["isModal"] = True
        if error_example and "errorExample" not in meta:
            meta["errorExample"] = error_example

        # Attach Learn-derived common messages without overwriting existing ones.
        if learn_messages:
            existing_msgs = meta.get("commonMessages")
            if isinstance(existing_msgs, list):
                seen = {str(x).strip() for x in existing_msgs if isinstance(x, str)}
            else:
                seen = set()
            for msg in learn_messages:
                if msg not in seen:
                    seen.add(msg)
            if seen and not isinstance(existing_msgs, list):
                # only set when the key was missing or not a list
                meta["commonMessages"] = sorted(seen)

        updated_pages += 1

    if updated_pages:
        logger.info("Annotated %d pages with OCR/Learn-derived metadata", updated_pages)
    else:
        logger.info("No OCR/Learn-derived metadata applied; locator remains unchanged")

    # Optional LLM-based refinement (if provider and prompt are configured)
    if llm_provider:
        llm_nav = _llm_enrich_navigation(
            nav,
            project=project,
            scenario_suffix=scenario_suffix,
            screens_ocr_raw=screens_ocr_raw,
            prompt_override=prompt_path,
            llm_provider=llm_provider,
            logger=logger,
        )
        if isinstance(llm_nav, dict) and (llm_nav.get("pages") is not None):
            nav = llm_nav

    # >>> ADDED: preserve & enrich synthetic message controls (idempotent)
    _preserve_and_enrich_synthetic_controls(nav, logger)

    # Validate enriched locator before writing
    ok, errors = validate_locator(nav)
    if not ok:
        logger.error("Schema validation failed for enriched navigation locator; aborting write.")
        for e in errors:
            logger.error("   - %s", e)
        return

    # Backup current locator (if any) before overwriting
    out_path.parent.mkdir(parents=True, exist_ok=True)
    logs_dir = Path("logs")
    logs_dir.mkdir(parents=True, exist_ok=True)
    backup_path = None
    if out_path.exists():
        backup_path = backup_previous(out_path, logs_dir)

    out_path.write_text(json.dumps(nav, indent=2), encoding="utf-8")

    # Persist changelog entry
    pages_obj = nav.get("pages") or {}
    pages_count = len(pages_obj)
    total_controls = sum(len(p.get("controls", {})) for p in pages_obj.values())
    entry = {
        "tool": "enrich_navigation_locator",
        "source": {
            "locator": str(locator_path),
            "screens_ocr": str(screens_ocr_path) if screens_ocr_path else None,
            "events": str(events_path) if events_path else None,
        },
        "merge_target": str(out_path),
        "merged_from": None,
        "backup_file": str(backup_path) if backup_path else None,
        "pages": pages_count,
        "controls": total_controls,
        "scenario_suffix": scenario_suffix,
        "llm_provider": llm_provider,
        "ocr_pages_updated": updated_pages,
    }
    update_changelog(logs_dir, entry)



def main() -> None:
    ap = argparse.ArgumentParser(description="Enrich navigation locator using screenshots/OCR metadata")
    ap.add_argument("--project", required=True, help="Project root directory")
    ap.add_argument("--scenario-suffix", required=True, help="Scenario suffix (e.g., s001)")
    ap.add_argument("--locator", required=True, help="Input navigation locator JSON")
    ap.add_argument("--out", dest="out_file", required=True, help="Output (updated) navigation locator JSON")
    ap.add_argument(
        "--screens-ocr",
        required=False,
        help="Optional path to per-scenario OCR summary JSON (default: <project>/raw_logs/screens_ocr_<suffix>.json)",
    )
    ap.add_argument(
        "--events",
        required=False,
        help="Optional path to app events JSON (reserved for future enrichment)",
    )
    ap.add_argument(
        "--llm",
        required=False,
        help="Optional LLM provider key from config/llm_config.json (e.g., openrouter, openai, azure)",
    )
    ap.add_argument(
        "--prompt",
        required=False,
        help="Optional path to a prompt file for LLM-based enrichment (defaults to <project>/prompts/model/navigation_locator_enriched.prompt if present)",
    )
    args = ap.parse_args()

    project = Path(args.project)
    if not project.exists():
        print(f"❌ Project not found: {project}")
        raise SystemExit(2)

    locator = Path(args.locator)
    out_path = Path(args.out_file)

    if not locator.exists():
        print(f"❌ Missing locator: {locator}")
        raise SystemExit(2)

    suffix = getattr(args, "scenario_suffix", None)

    # Resolve default OCR/events paths relative to project when not explicitly provided
    ocr_path: Optional[Path]
    if getattr(args, "screens_ocr", None):
        ocr_path = Path(args.screens_ocr)
    else:
        ocr_path = project / "raw_logs" / f"screens_ocr_{suffix}.json" if suffix else None

    events_path: Optional[Path]
    if getattr(args, "events", None):
        events_path = Path(args.events)
    else:
        events_path = None

    enrich(
        locator,
        out_path,
        project=project,
        scenario_suffix=suffix,
        screens_ocr_path=ocr_path,
        events_path=events_path,
        llm_provider=getattr(args, "llm", None),
        prompt_path=getattr(args, "prompt", None),
    )


if __name__ == "__main__":
    main()
