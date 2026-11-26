#!/usr/bin/env python3
"""
pom_from_workflow.py (App-Agnostic, Fixed Version — 2025-11-24)
----------------------------------------------------------------
Fixes:
  ✔ Missing pages in Pages.ts
  ✔ Empty control → safe expect_visible()
  ✔ Clean mapping of workflow actions
  ✔ Unique scenario method names
  ✔ Zero application-specific logic
  ✔ NEW: selectMuiOption, waitForDialog, check, clickByText, selectRadio actions (2026-01-08)
"""

import json
import argparse
import re
from pathlib import Path

from .coverage_auditor import sanitize_page_name


# -------------------------------------------------------------------------
# Helpers
# -------------------------------------------------------------------------

def load_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))

def ensure_dir(p: Path):
    p.mkdir(parents=True, exist_ok=True)

def camel(name: str):
    return "".join(part.capitalize() for part in name.replace("-", "_").replace(" ", "_").split("_"))

def pascal(s: str) -> str:
    cleaned = s.replace("-", "_").replace(" ", "_")
    parts = [p for p in cleaned.split("_") if p]
    return "".join((p[0].upper() + p[1:]) if p else p for p in parts)

def safe_ts(s: str) -> str:
    return (s or "").replace('"', '\\"')

def normalize_data_key(key: str) -> str:
    # Handle double brackets <<key>> first
    if key.startswith("<<") and key.endswith(">>"):
        return key[2:-2].strip()
    # Handle single brackets <key>
    if key.startswith("<") and key.endswith(">"):
        return key[1:-1].strip()
    return key

# -------------------------------------------------------------------------
# Base Page
# -------------------------------------------------------------------------
#
# DEPRECATED — kept for reference only. This string describes the OLD
# `BasePage` shape (single `data-testid` locator + `pageObj.click/fill/...`
# methods). It is superseded by the canonical `<project>/src/pom/pages/
# BasePage.ts`, which exposes `performAction(action, fieldKey, components,
# ...args)` plus the MUI / AG-Grid helpers (`selectMuiOption`,
# `clickGridRowMenuTrigger`, `clickAgIcon`, ...).
#
# No callers write this to disk (the `main()` block that emitted it is
# commented out). Do NOT resurrect — the canonical engine file is part of
# the framework and lives under `<project>/src/`.
# -------------------------------------------------------------------------

BASE_PAGE_TS = """
import { Page } from '@playwright/test';

export class BasePage {
  constructor(public page: Page) {}

  async click(controlId: string) {
    if (!controlId || controlId.trim() === "") return;
    await this.page.click(`[data-testid="${controlId}"]`);
  }

  async fill(controlId: string, value: string) {
    if (!controlId || controlId.trim() === "") return;
    await this.page.fill(`[data-testid="${controlId}"]`, value);
  }

  async select(controlId: string, value: string) {
    if (!controlId || controlId.trim() === "") return;
    await this.page.selectOption(`[data-testid="${controlId}"]`, value);
  }

  async selectRadio(controlId: string) {
    if (!controlId || controlId.trim() === "") return;
    await this.page.check(`[data-testid="${controlId}"]`);
  }

  async expect_visible(controlId?: string) {
    if (!controlId || controlId.trim() === "") {
      await this.page.waitForLoadState('domcontentloaded');
      return;
    }
    await this.page.waitForSelector(`[data-testid="${controlId}"]`, { state: 'visible' });
  }

  async expect_text(controlId: string, text: string) {
    if (!controlId || controlId.trim() === "") return;
    await this.page.waitForSelector(`[data-testid="${controlId}"]`, { state: 'visible' });
    const content = await this.page.textContent(`[data-testid="${controlId}"]`);
    if (!content || !content.includes(text)) {
      throw new Error(
        `Expected text '${text}' not found in control '${controlId}'.`
      );
    }
  }

  async expect_contains(text: string) {
    await this.page.waitForSelector(`text=${text}`);
  }
}
"""


# -------------------------------------------------------------------------
# Generate Page class
# -------------------------------------------------------------------------

def _render_strategy(s: dict) -> str:
    """Render one locator strategy object as TS source."""
    parts = [
        f'type: {json.dumps(str(s.get("type", "")))}',
        f'value: {json.dumps(str(s.get("value", "")))}',
    ]
    if s.get("role"):
        parts.append(f'role: {json.dumps(str(s["role"]))}')
    if s.get("anchor"):
        parts.append(f'anchor: {json.dumps(str(s["anchor"]))}')
    if s.get("unstable"):
        parts.append("unstable: true")
    return "{ " + ", ".join(parts) + " }"


def generate_page_ts(page_name: str, controls: dict):
    """Emit an architecture-style page object that populates `fieldStrategies`.

    Each control in the slim locator may carry `fieldKey` + an exhaustive,
    priority-ranked `strategies[]` (produced by the raw-log → slim-locator
    stage). Controls without enriched data fall back to a single `css`
    strategy derived from their legacy `locator` so mixed/old slim locators
    keep working.
    """
    # Detect autocomplete fields: a _txt_ alias with a matching _opt_ alias on
    # the same page is an Angular typeahead — it requires fillAutocomplete().
    opt_aliases = {alias for alias in (controls or {}) if "_opt_" in alias.lower()}

    def _is_autocomplete(alias: str) -> bool:
        if "_txt_" not in alias.lower():
            return False
        suffix = alias.lower().split("_txt_", 1)[-1].replace("txt", "")
        for opt in opt_aliases:
            opt_suffix = opt.lower().split("_opt_", 1)[-1].replace("option", "").replace("opt", "")
            if suffix and opt_suffix and (suffix in opt_suffix or opt_suffix in suffix):
                return True
        return False

    # Track which aliases map to each fieldKey (for alias-key emission below)
    alias_to_fieldkey: dict = {}

    # Collapse aliases onto their architecture fieldKey, merging strategy lists
    # when two aliases resolve to the same key.
    by_field_key: dict = {}
    order: list = []
    field_key_component: dict = {}  # fieldKey → component type
    for alias, meta in (controls or {}).items():
        meta = meta if isinstance(meta, dict) else {}
        field_key = meta.get("fieldKey") or alias
        strategies = meta.get("strategies")
        if not strategies:
            locator = meta.get("locator") or alias
            strategies = [{"type": "css", "value": locator}]
        if field_key in by_field_key:
            seen = {(x.get("type"), x.get("value")) for x in by_field_key[field_key]}
            for s in strategies:
                if (s.get("type"), s.get("value")) not in seen:
                    by_field_key[field_key].append(s)
                    seen.add((s.get("type"), s.get("value")))
        else:
            by_field_key[field_key] = list(strategies)
            order.append(field_key)

        alias_to_fieldkey[alias] = field_key
        if _is_autocomplete(alias):
            field_key_component[field_key] = "autocomplete"

    out = []
    out.append("import { BasePage } from './BasePage';\n")
    out.append("import { Page } from '@playwright/test';\n\n")
    out.append(f"export class {page_name} extends BasePage {{\n")
    out.append("  constructor(page: Page) {\n")
    out.append("    super(page);\n")

    for field_key in order:
        component = field_key_component.get(field_key, "none")
        out.append("\n")
        out.append(f"    this.fieldStrategies[{json.dumps(str(field_key))}] = {{\n")
        out.append("      strategies: [\n")
        for s in by_field_key[field_key]:
            out.append(f"        {_render_strategy(s)},\n")
        out.append("      ],\n")
        out.append(f'      component: "{component}",\n')
        out.append("    };\n")

    # Emit alias-keyed entries for any alias that differs from its fieldKey.
    # This gives resolveFieldStrategyKey() a direct match for workflow control
    # names like "AppointmentVisitPage_txt_Txtdepartment" without relying on
    # fuzzy matching against "Department Name".
    emitted_aliases = set(order)
    for alias, field_key in alias_to_fieldkey.items():
        if alias in emitted_aliases or alias == field_key:
            continue
        emitted_aliases.add(alias)
        component = field_key_component.get(field_key, "none")
        # Also promote alias component if it's autocomplete
        if _is_autocomplete(alias):
            component = "autocomplete"
        out.append("\n")
        out.append(f"    this.fieldStrategies[{json.dumps(str(alias))}] = {{\n")
        out.append("      strategies: [\n")
        for s in by_field_key[field_key]:
            out.append(f"        {_render_strategy(s)},\n")
        out.append("      ],\n")
        out.append(f'      component: "{component}",\n')
        out.append("    };\n")

    out.append("  }\n")
    out.append("}\n")
    return "".join(out)


# -------------------------------------------------------------------------
# Action mapping
# -------------------------------------------------------------------------

def map_action(action: str, control: str, success: str, data_expr: str | None = None, step: dict | None = None):
    """
    Map a workflow step into executable Playwright code targeting the
    canonical `BasePage.performAction(action, fieldKey, components, ...args)`
    entry point (see `<project>/src/pom/pages/BasePage.ts`).

    Returns a single TS statement string (with trailing newline) or None
    when the step should not generate code.

    The `control` arg is the architecture-native `fieldKey` (caller pulls
    `step.get("fieldKey") or step.get("control")`). For older workflow.json
    inputs without `fieldKey`, the legacy alias falls through unchanged and
    `BasePage.resolveFieldKey`'s prefix-strip fallback still resolves it.

    Native actions route through `performAction` (which dispatches via
    `performNativeAction`'s switch: click | fill | check | uncheck |
    selectOption | hover | dblclick).

    Extended actions (`selectMuiOption`, `gridRowMenuAction`) route to the
    named `BasePage` helper directly — those methods exist on the canonical
    `BasePage`.

    Steps whose target has no canonical method on `BasePage`
    (`clickByText`, `select_radio`, `expect_visible`, `expect_text`,
    `contains_text`, `assert_text`) are emitted as `// SKIPPED: ...`
    comments so the generated `.ts` stays compilable. They mirror the
    `# SKIPPED:` Gherkin comments emitted by `gherkin_from_workflow.py`.
    """

    action = (action or "").lower().strip()
    ctrl = control or ""
    txt = safe_ts(success or "")
    step = step or {}

    def _skipped(reason: str) -> str:
        return f'// SKIPPED: {action} "{ctrl}" — {reason}\n'

    # --- Verify-style actions → performAction(expect_*) -----------------
    # `BasePage.performNativeAction` now handles `expect_visible` and
    # `expect_text` via Playwright's `expect(loc).toBeVisible/toContainText`.
    if action in ("visible", "expect_visible", "verify"):
        if not ctrl:
            return "await pageObj.assertPageLoaded();\n"
        return f'await pageObj.performAction(\'expect_visible\', "{ctrl}", this.components);\n'

    if action in ("expect_text", "contains_text", "assert_text"):
        # Expected value lives in either data_expr (placeholder) or success_indicator (literal).
        if not ctrl:
            return _skipped(f"{action} needs a fieldKey to bind to")
        if data_expr:
            return f'await pageObj.performAction(\'expect_text\', "{ctrl}", this.components, {data_expr});\n'
        if txt:
            return f'await pageObj.performAction(\'expect_text\', "{ctrl}", this.components, "{txt}");\n'
        return _skipped(f"{action} needs an expected value")

    # --- Native actions → performAction dispatch -------------------------
    if action in ("click", "press", "tap"):
        return f'await pageObj.performAction(\'click\', "{ctrl}", this.components);\n'

    if action in ("dblclick", "double_click"):
        return f'await pageObj.performAction(\'dblclick\', "{ctrl}", this.components);\n'

    if action == "hover":
        return f'await pageObj.performAction(\'hover\', "{ctrl}", this.components);\n'

    if action in ("fill", "type", "enter"):
        val_expr = data_expr if data_expr else '""'
        return f'await pageObj.performAction(\'fill\', "{ctrl}", this.components, {val_expr});\n'

    if action in ("select", "choose"):
        val_expr = data_expr if data_expr else '""'
        return f'await pageObj.performAction(\'selectOption\', "{ctrl}", this.components, {val_expr});\n'

    if action == "check":
        return f'await pageObj.performAction(\'check\', "{ctrl}", this.components);\n'

    if action == "uncheck":
        return f'await pageObj.performAction(\'uncheck\', "{ctrl}", this.components);\n'

    # --- Extended actions → named BasePage helpers ----------------------
    if action == "selectmuioption":
        dropdown_label = safe_ts(step.get("dropdownLabel", ""))
        option_key = step.get("optionKey", "")  # Key in testdata
        default_value = safe_ts(step.get("defaultValue", ""))

        if option_key:
            return f'await pageObj.selectMuiOption("{dropdown_label}", data["{option_key}"] ?? "{default_value}");\n'
        elif data_expr:
            return f'await pageObj.selectMuiOption("{dropdown_label}", {data_expr});\n'
        else:
            return f'await pageObj.selectMuiOption("{dropdown_label}", "{default_value}");\n'

    if action in ("gridrowmenuaction", "grid_row_menu_action"):
        grid_locator = safe_ts(step.get("gridLocator", ".ag-root-wrapper"))
        menu_id = safe_ts(step.get("menuId", "actions-menu"))
        return f'await pageObj.clickGridRowMenuTrigger("{grid_locator}", "{menu_id}", data["targetRow"] ?? 0);\n'

    if action == "waitfordialog":
        timeout = step.get("data", "5000")
        return f'await pageObj.waitForDialog({timeout});\n'

    if action in ("clickbytext", "click_by_text"):
        text_key = step.get("textKey") or ""
        default_text = safe_ts(step.get("defaultValue") or ctrl)
        if text_key:
            return f'await pageObj.clickByText(data["{safe_ts(text_key)}"] ?? "{default_text}");\n'
        if data_expr:
            return f"await pageObj.clickByText(String({data_expr}));\n"
        return f'await pageObj.clickByText("{default_text}");\n'

    if action in ("select_radio", "radio", "radio_select", "choose_radio"):
        return f'await pageObj.performAction(\'select_radio\', "{ctrl}", this.components);\n'

    # ❌ Drop everything else silently
    return None



# -------------------------------------------------------------------------
# Generate Workflow class
# -------------------------------------------------------------------------

# -------------------------------------------------------------------------
# Generate Workflow class
# -------------------------------------------------------------------------

def generate_workflow_ts(suffix: str, workflow: dict):
    cname = pascal(suffix) + "Workflow"
    out = []
    out.append("import { Pages } from '../pages/Pages';\n\n")
    out.append(f"export class {cname} {{\n")
    # `components` is the same components map fixtures.ts hands to
    # generic.steps.ts — passed through to BasePage.performAction. Optional,
    # so non-BDD callers that don't use the component library still work.
    out.append("  constructor(private pages: Pages, private components: any = {}) {}\n\n")

    used_names = set()
    first_method_name = None
    scenario_method_map = []   # [(scenario_id, method_name)]

    for idx, sc in enumerate(workflow["scenarios"], start=1):
        raw_name = sc.get("name") or f"Scenario{idx}"
        scenario_id = f"{suffix}_Scenario{idx}"
        raw_name = sc.get("name") or f"Scenario{idx}"

        # Sanitize scenario name for TS method safety
        # Replace all non-alphanumeric characters (commas, colons, dashes, etc.) with underscore
        import re as _re
        safe_name = _re.sub(r'[^a-zA-Z0-9]', '_', raw_name)
        # Remove any double underscores created by replacements
        while "__" in safe_name:
            safe_name = safe_name.replace("__", "_")
        safe_name = safe_name.strip("_") or f"Scenario{idx}"

        base = camel(safe_name) or f"Scenario{idx}"
        mname = base
        suffix_idx = 2
        while mname in used_names:
            mname = f"{base}_{suffix_idx}"
            suffix_idx += 1
        used_names.add(mname)

        scenario_method_map.append((scenario_id, mname))

        if first_method_name is None:
            first_method_name = mname

        out.append(f"  async {mname}(data: any = {{}}) {{\n")

        for step in sc["steps"]:
            page = step["page"]
            action = step.get("action", "")
            # Architecture-native fieldKey takes precedence; falls back to
            # the legacy alias so pre-Part-A workflow.json files keep rendering.
            field_key = step.get("fieldKey") or step.get("control", "")
            success = step.get("success_indicator", "")

            step_data = step.get("data") or ""
            data_expr: str | None = None

            if isinstance(step_data, str):
                key = normalize_data_key(step_data)
                if key != step_data:
                    data_expr = f'data["{safe_ts(key)}"] ?? ""'

            out.append(f'    // {action} on {page} {field_key}\n')
            out.append(f'    {{ const pageObj = this.pages.get("{page}")!;\n')

            ts = map_action(action, field_key, success, data_expr, step)
            if not ts:
                out.append("    }\n")
                continue

            for line in ts.splitlines():
                out.append(f"      {line}\n")

            out.append("    }\n")

        out.append("  }\n\n")

    # -------------------------------------------------------------
    # Canonical Playwright entry point (REQUIRED)
    # -------------------------------------------------------------
    out.append("  async execute(data: any = {}) {\n")
    if first_method_name:
        out.append(f"    await this.{first_method_name}(data);\n")
    else:
        out.append(
            "    throw new Error('No executable scenario found in workflow');\n"
        )
    out.append("  }\n\n")

    # -------------------------------------------------------------
    # Scenario-specific execution (execution-plan driven)
    # -------------------------------------------------------------
    out.append("  async executeScenario(scenarioName: string, data: any = {}) {\n")
    out.append("    switch (scenarioName) {\n")

    for sid, mname in scenario_method_map:
        out.append(f'      case "{sid}":\n')
        out.append(f"        return this.{mname}(data);\n")

    out.append("      default:\n")
    out.append(
        '        throw new Error("Unknown scenario: " + scenarioName);\n'
    )
    out.append("    }\n")
    out.append("  }\n\n")

    out.append("}\n")
    return "".join(out)


# -------------------------------------------------------------------------
# Generate Pages.ts (dynamic, app-agnostic)
# -------------------------------------------------------------------------

def generate_pages_registry(page_names):
    out = []
    out.append("import { Page } from '@playwright/test';\n")

    for p in page_names:
        out.append(f"import {{ {p} }} from './{p}';\n")

    out.append("\nexport class Pages {\n")
    out.append("  constructor(private page: Page) {}\n\n")
    out.append("  keys(): string[] {\n")
    out.append("    return [\n")
    for p in page_names:
        out.append(f'      "{p}",\n')
    out.append("    ];\n")
    out.append("  }\n\n")
    out.append("  get(name: string) {\n")
    out.append("    switch(name) {\n")

    for p in page_names:
        out.append(f'      case "{p}": return new {p}(this.page);\n')

    out.append('      default: throw new Error("Unknown page: " + name);\n')
    out.append("    }\n")
    out.append("  }\n")
    out.append("}\n")

    return "".join(out)


# -------------------------------------------------------------------------
# MAIN
# -------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True)
    ap.add_argument("--scenario-suffix", required=True)
    ap.add_argument("--llm", default="none")
    args = ap.parse_args()

    project = Path(args.project)
    workflow_path = project / "workflows" / f"{args.scenario_suffix}.workflow.json"
    locator_path = project / "locators" / f"slim_locator_{args.scenario_suffix}.json"

    pages_dir = project / "pom" / "pages"
    workflows_dir = project / "pom" / "workflows"

    ensure_dir(pages_dir)
    ensure_dir(workflows_dir)

    workflow = load_json(workflow_path)
    locators = load_json(locator_path) if locator_path.exists() else {"pages": {}}

    # Defensively sanitize all step page names and scenario names in workflow
    dirty_found = False
    for sc in workflow.get("scenarios", []):
        for step in sc.get("steps", []):
            if "page" in step:
                clean_p = sanitize_page_name(step["page"])
                if clean_p != step["page"]:
                    step["page"] = clean_p
                    dirty_found = True
        sc_name = sc.get("name")
        if isinstance(sc_name, str) and "http" in sc_name:
            cleaned_sc_name = re.sub(r"https?://[^\s]+", lambda m: sanitize_page_name(m.group(0)), sc_name)
            if cleaned_sc_name != sc_name:
                sc["name"] = cleaned_sc_name
                dirty_found = True

    if dirty_found:
        workflow_path.write_text(json.dumps(workflow, indent=2), encoding="utf-8")

    # Collect pages from workflow
    pages = sorted({step["page"] for sc in workflow["scenarios"] for step in sc["steps"] if step.get("page")})

    # Write BasePage - - Not required as it is part of framework
    # (pages_dir / "BasePage.ts").write_text(BASE_PAGE_TS, encoding="utf-8")

    # Write Page classes
    for p in pages:
        ctrls = locators.get("pages", {}).get(p, {}).get("controls", {})
        code = generate_page_ts(p, ctrls)
        (pages_dir / f"{p}.ts").write_text(code, encoding="utf-8")

    # Write Pages.ts — required because the generated workflow `.ts` imports
    # `{ Pages } from '../pages/Pages'`. The architecture's fixtures-based
    # registry covers the test (.feature → playwright-bdd) path; this
    # `Pages.ts` registry covers the non-BDD programmatic harness path.
    registry = generate_pages_registry(pages)
    (pages_dir / "Pages.ts").write_text(registry, encoding="utf-8")

    # Write Workflow class
    wf_ts = generate_workflow_ts(args.scenario_suffix, workflow)
    target_name = pascal(args.scenario_suffix)
    (workflows_dir / f"{target_name}Workflow.ts").write_text(wf_ts, encoding="utf-8")
    if target_name != args.scenario_suffix:
        (workflows_dir / f"{args.scenario_suffix}Workflow.ts").write_text(wf_ts, encoding="utf-8")

    print("✅ POM generated successfully.")


if __name__ == "__main__":
    main()
