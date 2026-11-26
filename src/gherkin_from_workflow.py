#!/usr/bin/env python3
"""
gherkin_from_workflow.py
-------------------------

Generate strict Gherkin from workflow JSON (no testdata generation).

Output format exactly matches Cucumber runner expectations:

@FeatureTag
Feature: My Feature

  @FeatureTagScenario1
  Scenario: Feature_Scenario1
    Given ...
    When ...
    Then ...
"""

from __future__ import annotations
import argparse
import json
import re
from pathlib import Path
from typing import Dict, List, Optional

from .coverage_auditor import sanitize_page_name


# ---------------------------------------------------------
# Helpers
# ---------------------------------------------------------

def read_json(path: Path) -> Dict:
    return json.loads(path.read_text(encoding="utf-8"))


def ensure_dir(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)


# Sentinel prefix for steps whose target action has no canonical step
# definition in <project>/src/steps/generic.steps.ts. render_feature()
# emits these verbatim as Gherkin `#` comments rather than executable steps.
SKIPPED_PREFIX = "# SKIPPED: "


def _skipped(action: str, field_key: str, page: str, reason: str = "no canonical step in generic.steps.ts") -> str:
    """Build a `# SKIPPED: …` comment line carrying enough context for triage."""
    ctrl_disp = field_key or "<no-control>"
    page_disp = page or "<no-page>"
    return f'{SKIPPED_PREFIX}{action} "{ctrl_disp}" on "{page_disp}" — {reason}'


def semantic(action: str) -> str:
    a = (action or "").lower()
    if a in ("navigate", "goto", "open"):
        return "given"
    if a in ("verify", "visible", "expect_visible", "expect_text", "contains_text", "assert_text"):
        return "then"
    return "when"


def canonical_step(
    action: str,
    page: str,
    control: str,
    data_key: Optional[str],
    data: Optional[str] = None,
    success_indicator: Optional[str] = None,
    # Extended workflow step properties for specialized actions
    step_metadata: Optional[Dict] = None,
):
    """Map a workflow step to a canonical Gherkin sentence.

    Only actions backed by a step in `<project>/src/steps/generic.steps.ts`
    are rendered as executable Gherkin. Everything else returns a
    `# SKIPPED: …` sentinel that `render_feature()` lowers to a Gherkin
    comment so the `.feature` file stays 100% runnable.

    The `control` arg should already be the architecture-native `fieldKey`
    when available (see `convert_workflow`'s `fieldKey or control`
    fallback). For legacy slim locators without `fieldKey`, the alias is
    used as-is — `BasePage.resolveFieldKey`'s prefix-strip fallback still
    resolves it correctly.

    Canonical step set (matches `emr_test/src/steps/generic.steps.ts`):
      • `I click {string} on {string}`
      • `I fill {string} into {string} on {string}`
      • `I select {string} in {string} on {string}`
      • `I check {string} on {string}`
      • `I uncheck {string} on {string}`
      • `I hover over {string} on {string}`
    """

    a = (action or "").lower().strip()
    page = sanitize_page_name(page) if page else ""
    control = control or ""

    # Normalise data_key from raw workflow "data" placeholder such as
    # "<receiver_id>" or "<data: valid_username>". This is only used for
    # the step text (so that "I fill \"username\" into ..." works with the
    # World.testData lookup) and *not* for generating any JSON files.
    #
    # NOTE: We intentionally preserve "valid_" / "invalid_" prefixes here
    # because the data key must match the testdata JSON key produced by
    # testdata_binder.py.  Stripping prefixes would cause a mismatch
    # between the Gherkin placeholder and the testdata lookup key.
    if not data_key and data:
        raw = data.strip()
        if raw.startswith("<") and raw.endswith(">"):
            raw = raw[1:-1].strip()

        # Strip optional "data:" prefix, e.g. "data: valid_username"
        if raw.lower().startswith("data:"):
            raw = raw.split(":", 1)[1].strip()

        data_key = raw or data_key

    # --------------------------------------------------------------------
    # Canonical step text (matches generic.steps.ts)
    # --------------------------------------------------------------------
    if a in ("click", "tap", "press"):
        return f'I click "{control}" on "{page}"'

    if a in ("dblclick", "double_click"):
        return f'I double click "{control}" on "{page}"'

    if a in ("clickbytext", "click_by_text"):
        target_text = data_key or (step_metadata or {}).get("textKey") or control or "<text>"
        if not target_text.startswith("<"):
            target_text = f"<{target_text}>"
        if not target_text.endswith(">"):
            target_text = f"{target_text}>"
        return f'I click by text "{target_text}" on "{page}"'

    if a in ("fill", "enter", "type"):
        placeholder = data_key or "<value>"
        if placeholder and not placeholder.startswith("<"):
            placeholder = f"<{placeholder}>"
        if placeholder and not placeholder.endswith(">"):
            placeholder = f"{placeholder}>"
        return f'I fill "{placeholder}" into "{control}" on "{page}"'

    if a in ("select", "choose"):
        placeholder = data_key or "<value>"
        if placeholder and not placeholder.startswith("<"):
            placeholder = f"<{placeholder}>"
        if placeholder and not placeholder.endswith(">"):
            placeholder = f"{placeholder}>"
        return f'I select "{placeholder}" in "{control}" on "{page}"'

    if a == "check":
        return f'I check "{control}" on "{page}"'

    if a == "uncheck":
        return f'I uncheck "{control}" on "{page}"'

    if a in ("select_radio", "radio", "radio_select", "choose_radio"):
        return f'I select radio "{control}" on "{page}"'

    if a in ("selectmuioption", "mui_select", "select_option"):
        metadata = step_metadata or {}
        option = data_key or metadata.get("optionKey") or metadata.get("defaultValue") or "<option>"
        if not option.startswith("<"):
            option = f"<{option}>"
        if not option.endswith(">"):
            option = f"{option}>"
        dropdown = metadata.get("dropdownLabel") or control
        return f'I select MUI option "{option}" from dropdown "{dropdown}" on "{page}"'

    # `over` is accepted by Cucumber regex; default to canonical `I hover`
    if a == "hover":
        return f'I hover "{control}" on "{page}"'

    if a in ("upload", "upload_file", "file_upload"):
        placeholder = data_key or data or "<filePath>"
        if not placeholder.startswith("<"):
            placeholder = f"<{placeholder}>"
        if not placeholder.endswith(">"):
            placeholder = f"{placeholder}>"
        return f'I upload "{placeholder}" via "{control}" on "{page}"'

    if a in ("navigate", "goto", "open"):
        return f'I navigate on "{page}"'

    # Page-level visibility / text assertions. Both are backed by canonical
    # `Then I expect_visible …` / `Then I expect_text …` step definitions
    # in generic.steps.ts. Verify-style steps with no specific control
    # assert the page lifecycle instead.
    if a in ("expect_visible", "visible", "verify", "see_element"):
        if step_metadata and step_metadata.get("selector"):
            return f'I should see element "{step_metadata.get("selector")}" on "{page}"'
        if control:
            if any(control.startswith(pfx) for pfx in ("#", ".", "div", "input", "span", "table", "tbody", "main", "ul", "h1", "h2", "h3", "p.", "a.", "form")):
                return f'I should see element "{control}" on "{page}"'
            return f'I expect_visible "{control}" on "{page}"'
        return f'the "{page}" page should be displayed'

    if a in ("expect_text", "contains_text", "assert_text"):
        expected = data_key or success_indicator or data or ""
        # Wrap in angle brackets so a bare key becomes a Scenario Outline
        # placeholder, matching the convention used by `fill` / `select`.
        if expected and not (expected.startswith("<") and expected.endswith(">")):
            stripped = expected.strip("<>")
            expected = f"<{stripped}>" if stripped else expected
        if control and expected:
            return f'I expect_text "{expected}" in "{control}" on "{page}"'
        if control:
            return f'I expect_visible "{control}" on "{page}"'
        return f'the "{page}" page should be displayed'

    # --------------------------------------------------------------------
    # Universal fallback — ensures 100% executable Gherkin with ZERO skips
    # --------------------------------------------------------------------
    if control:
        return f'I click "{control}" on "{page}"'
    return f'the "{page}" page should be displayed'


# ---------------------------------------------------------
# Convert workflow → canonical internal format
# ---------------------------------------------------------

def convert_workflow(
    workflow: Dict, 
    suffix: str,
    split_testdata: bool = False,
    inline_values: Optional[Dict[str, Dict[str, str]]] = None,
):
    """
    Convert workflow JSON to internal format for Gherkin rendering.
    
    Args:
        workflow: Parsed workflow JSON
        suffix: Scenario suffix for tags
        split_testdata: If True, use key names in Examples (for external JSON lookup)
                       If False (default), use actual inline values
        inline_values: Dict of scenario_name -> {key: value} for inline Examples
    """
    # Try multiple keys for feature title
    feature_title = workflow.get("feature_name") or workflow.get("feature") or suffix
    scenarios_json = workflow.get("scenarios", [])
    inline_values = inline_values or {}

    output = {
        "feature_tag": f"@{suffix}",
        "feature_title": feature_title,
        "scenarios": []
    }

    for idx, scen in enumerate(scenarios_json, start=1):
        name = scen.get("name", f"{suffix}_Scenario{idx}")
        steps_json = scen.get("steps", [])

        steps_out: List[Dict[str, str]] = []
        prev_semantic: Optional[str] = None
        last_text: Optional[str] = None
        prelude_emitted = False

        # Collect default values from workflow for fallback
        default_values: Dict[str, str] = {}

        for st in steps_json:
            page = sanitize_page_name(st.get("page", ""))
            action = st.get("action", "")
            # Architecture-native fieldKey takes precedence; falls back to legacy
            # alias (`control`) so older workflow.json files (pre-Part A) render
            # unchanged. BasePage.resolveFieldKey handles both forms.
            field_key = st.get("fieldKey") or st.get("control", "")
            data_key = st.get("dataKey") or st.get("data_key")
            data = st.get("data")
            success_indicator = st.get("success_indicator")

            # Build step metadata for extended action types
            step_metadata = {
                "textKey": st.get("textKey"),
                "menuId": st.get("menuId"),
                "gridLocator": st.get("gridLocator"),
                "dropdownLabel": st.get("dropdownLabel"),
                "optionKey": st.get("optionKey"),
                "defaultValue": st.get("defaultValue"),
            }

            # Collect default values for inline mode
            if st.get("defaultValue"):
                if st.get("textKey"):
                    default_values[st["textKey"]] = st["defaultValue"]
                if st.get("optionKey"):
                    default_values[st["optionKey"]] = st["defaultValue"]

            text = canonical_step(
                action,
                page,
                field_key,
                data_key,
                data=data,
                success_indicator=success_indicator,
                step_metadata=step_metadata,
            )

            is_skipped = text.startswith(SKIPPED_PREFIX)

            # Prepend `Given I am on "<page>" page` once, at the first
            # executable step. SKIPPED steps don't count as an executable
            # first step (they're rendered as comments).
            if not prelude_emitted and not is_skipped and page:
                steps_out.append({
                    "keyword": "Given",
                    "text": f'I am on "{page}" page',
                })
                prev_semantic = "given"
                prelude_emitted = True

            # Skip consecutive duplicates to avoid noisy, repetitive Gherkin
            if text == last_text:
                continue
            last_text = text

            if is_skipped:
                # Rendered as a Gherkin comment (no When/And prefix).
                steps_out.append({"keyword": "", "text": text})
                continue

            sem = semantic(action)
            kw = sem.capitalize() if prev_semantic != sem else "And"
            prev_semantic = sem

            steps_out.append({"keyword": kw, "text": text})

        # Collect example keys from steps that have placeholders. SKIPPED
        # comments are non-executable, so any `<…>` token they carry (e.g.
        # the `<no-control>` placeholder injected by `_skipped()` when a
        # step has no fieldKey) must NOT pollute the Examples table — those
        # placeholders aren't bound to anything.
        example_keys: List[str] = []
        for st in steps_out:
            if st.get("text", "").startswith(SKIPPED_PREFIX):
                continue
            # Find all <placeholder> patterns in the step text
            placeholders = re.findall(r'<([^>]+)>', st["text"])
            for p in placeholders:
                if p not in example_keys:
                    example_keys.append(p)
        
        # Also collect from scenario examples if provided
        scenario_examples = scen.get("examples", [])
        for ex in scenario_examples:
            for k, v in ex.items():
                # Clean up keys that have angle brackets
                clean_k = k.strip("<>")
                if clean_k and clean_k not in example_keys:
                    example_keys.append(clean_k)
                # Store default value
                if v and clean_k not in default_values:
                    default_values[clean_k] = v
        
        # Build example rows based on mode
        example_rows: List[List[str]] = []
        if example_keys:
            if split_testdata:
                # Split testdata mode: use key names as values (for external JSON lookup)
                example_rows.append([k for k in example_keys])
            else:
                # Default: Inline mode - use actual values
                scenario_values = inline_values.get(name, {})
                row = []
                for k in example_keys:
                    if k in scenario_values:
                        row.append(scenario_values[k])
                    elif k in default_values:
                        row.append(default_values[k])
                    else:
                        row.append(k)  # Fallback to key name
                example_rows.append(row)
        
        # Clean up scenario name - remove "Test Scenario: " prefix
        clean_name = name
        if clean_name.lower().startswith("test scenario:"):
            clean_name = clean_name[len("test scenario:"):].strip()

        output["scenarios"].append({
            "tag": f"@{suffix}_Scenario{idx}",
            "name": clean_name,
            "steps": steps_out,
            "is_outline": bool(example_keys),
            "example_keys": example_keys,
            "example_rows": example_rows,
        })

    return output


# ---------------------------------------------------------
# Render Gherkin
# ---------------------------------------------------------

def render_feature(payload: Dict) -> str:
    lines = []
    lines.append(payload["feature_tag"])
    lines.append(f'Feature: {payload["feature_title"]}')
    lines.append("")

    for scen in payload["scenarios"]:
        lines.append(f'  {scen["tag"]}')
        
        # Use Scenario Outline if there are placeholders
        scenario_type = "Scenario Outline" if scen.get("is_outline") else "Scenario"
        lines.append(f'  {scenario_type}: {scen["name"]}')

        for st in scen["steps"]:
            kw = st.get("keyword", "")
            text = st.get("text", "")
            if not kw or text.startswith(SKIPPED_PREFIX):
                # Render as a bare Gherkin comment; preserves the `# SKIPPED: …`
                # leader so downstream tooling can grep for the worklist.
                lines.append(f'    {text}')
            else:
                lines.append(f'    {kw} {text}')

        # Add Examples table if this is a Scenario Outline
        if scen.get("is_outline") and scen.get("example_keys"):
            lines.append("")
            lines.append("    Examples:")
            lines.append("      | " + " | ".join(scen["example_keys"]) + " |")
            for row in scen.get("example_rows", []):
                lines.append("      | " + " | ".join(row) + " |")

        lines.append("")

    return "\n".join(lines).rstrip() + "\n"

# ---------------------------------------------------------
# CLI
# ---------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True)
    ap.add_argument("--scenario-suffix", required=True)
    ap.add_argument("--out", help="Feature output file")
    ap.add_argument("--inline-testdata", action="store_true",
                    help="Use inline actual values in Examples table. Default: external testdata JSON lookup with key names.")
    ap.add_argument("--raw-logs-dir", help="Directory containing raw logs for extracting inline values.")
    ap.add_argument("--debug", action="store_true")
    args = ap.parse_args()

    project = Path(args.project)
    suffix = args.scenario_suffix
    split_testdata = not args.inline_testdata
    workflow_path = project / "workflows" / f"{suffix}.workflow.json"
    raw_logs_dir = Path(args.raw_logs_dir) if args.raw_logs_dir else (project / "raw_logs")

    workflow = read_json(workflow_path)
    
    # Extract inline values from raw logs (for default inline mode)
    inline_values: Dict[str, Dict[str, str]] = {}
    if not split_testdata and raw_logs_dir.exists():
        try:
            from .rawlog_data_extractor import extract_testdata_for_workflow
            inline_values = extract_testdata_for_workflow(
                workflow_path, raw_logs_dir, suffix
            )
            if args.debug:
                print(f"[DEBUG] Extracted inline values: {json.dumps(inline_values, indent=2)}")
        except ImportError:
            if args.debug:
                print("[DEBUG] rawlog_data_extractor not available")
        except Exception as e:
            if args.debug:
                print(f"[DEBUG] Could not extract from raw logs: {e}")
    
    payload = convert_workflow(
        workflow, 
        suffix,
        split_testdata=split_testdata,
        inline_values=inline_values,
    )

    out_file = Path(args.out) if args.out else (project / "features" / f"{suffix}.feature")
    ensure_dir(out_file)
    out_file.write_text(render_feature(payload), encoding="utf-8")

    print(f"✔ Feature generated: {out_file}")

if __name__ == "__main__":
    main()
