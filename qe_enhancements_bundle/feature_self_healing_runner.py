#!/usr/bin/env python3
"""Execute features and apply validated, localized step repairs."""
from __future__ import annotations

import argparse
import datetime as dt
import difflib
import hashlib
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import sys


def first_failure(report: object) -> dict | None:
    if not isinstance(report, list):
        return None
    for feature in report:
        for scenario in feature.get("elements", []):
            for step in scenario.get("before", []) + scenario.get("steps", []) + scenario.get("after", []):
                result = step.get("result", {})
                if result.get("status") in {"failed", "undefined", "ambiguous", "pending"}:
                    return {"scenario": scenario.get("name"), "scenario_line": scenario.get("line"),
                            "step": step.get("name", "hook"), "line": step.get("line"),
                            "definition_location": step.get("match", {}).get("location", ""),
                            "status": result.get("status"),
                            "error": result.get("error_message", "No error message provided by Cucumber.")}
    return None


def incomplete_report(report: list) -> str | None:
    scenarios = [scenario for feature in report for scenario in feature.get("elements", [])
                 if scenario.get("type") in (None, "scenario")]
    if not scenarios:
        return "Cucumber did not report any scenarios."
    for scenario in scenarios:
        steps = [step for step in scenario.get("steps", [])
                 if not step.get("hidden") and step.get("keyword", "").strip() not in {"Before", "After"}]
        if not steps:
            return f"Scenario has no executable steps: {scenario.get('name', 'unknown')}"
        if any(step.get("result", {}).get("status") != "passed" for step in steps):
            return f"Scenario has steps that did not pass: {scenario.get('name', 'unknown')}"
    return None


def classify_failure(failure: dict) -> str:
    status = failure.get("status")
    if status == "undefined":
        return "undefined_step"
    if status in {"ambiguous", "pending"}:
        return "step_binding_or_pending"
    if status == "parse_error":
        return "gherkin_parse_error"
    error = str(failure.get("error", "")).lower()
    if "parse error" in error:
        return "gherkin_parse_error"
    if re.search(r"(?:^|[/\\])custom_steps\.ts:\d+", failure.get("definition_location", ""), re.I) and re.search(r"custom_steps\.ts:\d+", error):
        return "custom_step_failure"
    if any(term in error for term in ("timeout", "not visible", "intercept", "locator", "not attached")):
        return "locator_or_runtime"
    if (re.search(r"(?:page|control|field) ['\"]?[^\n]+?(?:not found|unknown|does not exist)", error)
            or re.search(r"(?:unknown|missing) (?:page|control|field)", error)
            or re.search(r"(?:page|control|field) not found\s*:", error)
            or "no field strategy defined for" in error):
        return "missing_page_or_control"
    if re.search(r"\b(invalid|incorrect|malformed)\b.*\b(value|input|data|format)\b", error):
        return "data_mismatch"
    return "unclassified"


def locator_evidence(project: Path) -> tuple[dict, set[str]]:
    evidence = {}
    keys: set[str] = set()
    files = sorted((project / "locators").glob("*.json")) if (project / "locators").is_dir() else []
    if (project / "config/alias_mapping.json").is_file():
        files.append(project / "config/alias_mapping.json")
    for file in files:
        try:
            data = json.loads(file.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        evidence[str(file.relative_to(project))] = data
        for name, page in (data.get("pages", {}) if isinstance(data, dict) else {}).items():
            keys.add(name)
            for control, spec in page.get("controls", {}).items():
                keys.add(control)
                if isinstance(spec, dict) and isinstance(spec.get("fieldKey"), str):
                    keys.add(spec["fieldKey"])
    return evidence, keys


def page_object_evidence(project: Path) -> dict[str, str]:
    pages = project / "src/pom/pages"
    if not pages.is_dir():
        return {}
    return {str(file.relative_to(project)): file.read_text(encoding="utf-8")[:30000]
            for file in sorted(pages.glob("*.ts")) if file.name != "BasePage.ts"}


def resolve_base_url(project: Path, supplied: str | None) -> str | None:
    if supplied:
        return supplied
    config = project / "playwright.config.ts"
    if config.is_file():
        source = config.read_text(encoding="utf-8")
        match = re.search(r"\bbaseURL\s*:\s*(?:process\.env\.BASE_URL\s*\|\|\s*)?(['\"])(https?://[^'\"]+)\1", source)
        if match:
            return match.group(2)
    if project.name.lower() == "restful_booker_app":
        return "https://automationintesting.online"
    return None


def scenario_lines(node: str, feature: Path) -> list[dict]:
    result = subprocess.run([node, str(Path(__file__).with_name("self_healing_gherkin.js")), str(feature)],
                            capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        raise ValueError(result.stderr.strip() or "Gherkin parsing failed")
    return json.loads(result.stdout)


def propose_repair(feature: Path, project: Path, failure: dict, attempt: Path) -> str:
    root = Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(root))
    from src._llm_client_impl import LLMClient
    definitions = next((p for p in (project / "src/steps/generic.steps.ts", root / "engine/core/generic.steps.ts") if p.is_file()), None)
    if not definitions:
        raise ValueError("No generic step definitions available as repair evidence")
    lines = feature.read_text(encoding="utf-8").splitlines()
    line = failure.get("line")
    if not isinstance(line, int) or not 1 <= line <= len(lines):
        raise ValueError("Cucumber did not identify a feature step line")
    dom = attempt / "reports/failure.html"
    evidence, _ = locator_evidence(project)
    context = {"step_line": lines[line - 1], "scenario": failure.get("scenario"),
               "error": failure.get("error"), "dom": dom.read_text(encoding="utf-8")[:30000] if dom.exists() else "",
               "step_definitions": definitions.read_text(encoding="utf-8"), "locator_evidence": evidence}
    config = root / "config/llm_config.json"
    client = LLMClient(config_path=str(config))
    response = client.chat(messages=[{"role": "user", "content": json.dumps(context, ensure_ascii=False)}],
                           system_prompt="Return ONLY one corrected Gherkin step line. Preserve intent and assertions; change a control or page name only if supported by evidence. "
                           "Use an existing step definition. If evidence is insufficient return INSUFFICIENT_EVIDENCE.")
    return response["choices"][0]["message"]["content"].strip()


def propose_custom_step(feature: Path, project: Path, failure: dict, attempt: Path) -> str:
    root = Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(root))
    from src._llm_client_impl import LLMClient
    dom = attempt / "reports/failure.html"
    evidence, _ = locator_evidence(project)
    context = {"step": failure.get("step"), "scenario": failure.get("scenario"),
               "error": failure.get("error"), "feature": feature.read_text(encoding="utf-8"),
               "dom": dom.read_text(encoding="utf-8")[:30000] if dom.exists() else "", "locators": evidence,
               "page_objects": page_object_evidence(project)}
    if not context["dom"] and not evidence:
        raise ValueError("No DOM or locator evidence for a novel step definition")
    client = LLMClient(config_path=str(root / "config/llm_config.json"))
    response = client.chat(messages=[{"role": "user", "content": json.dumps(context, ensure_ascii=False)}],
        system_prompt="Return only one TypeScript Cucumber Given, When, or Then registration expression using a typed function(this: TestWorld) and this.page. No imports, markdown, placeholders, skips, or weakened assertions. Use only evidenced locators. If the interaction is not supported by the evidence return INSUFFICIENT_EVIDENCE.")
    return response["choices"][0]["message"]["content"].strip()


def inspect_custom_registration(node: str, file: Path, line: int) -> dict:
    result = subprocess.run([node, str(Path(__file__).with_name("self_healing_custom_inspect.js")), str(file), str(line)],
                            capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        raise ValueError(result.stderr.strip() or "Cannot identify custom step registration")
    return json.loads(result.stdout)


def repair_existing_custom_step(feature: Path, project: Path, node: str, cli: Path,
                                failure: dict, attempt: Path) -> str:
    destination = project / "src/steps/custom_steps.ts"
    location = str(failure.get("definition_location", ""))
    match = re.search(r"(?:^|[/\\])custom_steps\.ts:(\d+)$", location, re.I)
    if not destination.is_file() or not match:
        raise ValueError("Failure does not identify the project custom step")
    original_bytes = destination.read_bytes()
    original = original_bytes.decode("utf-8")
    registration = inspect_custom_registration(node, destination, int(match.group(1)))
    root = Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(root))
    from src._llm_client_impl import LLMClient
    dom = attempt / "reports/failure.html"
    evidence, _ = locator_evidence(project)
    context = {"registration": registration["text"], "failure": failure, "locators": evidence, "page_objects": page_object_evidence(project),
               "dom": dom.read_text(encoding="utf-8")[:30000] if dom.exists() else ""}
    client = LLMClient(config_path=str(root / "config/llm_config.json"))
    response = client.chat(messages=[{"role": "user", "content": json.dumps(context, ensure_ascii=False)}],
        system_prompt="Return only the corrected single TypeScript Cucumber registration, preserving the exact Given/When/Then expression and its intent. Do not bypass actions or weaken assertions. Use available evidence; otherwise return INSUFFICIENT_EVIDENCE.")
    proposal = response["choices"][0]["message"]["content"].strip()
    snippet = attempt / "custom_repair_snippet.ts"
    snippet.write_text(proposal + "\n", encoding="utf-8")
    guard = subprocess.run([node, str(Path(__file__).with_name("self_healing_step_check.js")), str(snippet)], capture_output=True, text=True)
    if guard.returncode:
        raise ValueError("Custom repair rejected by structural checks")
    proposed = inspect_custom_registration(node, snippet, 1)
    if proposed["signature"] != registration["signature"]:
        raise ValueError("Custom repair changed the step binding")
    # JavaScript AST offsets are UTF-16 code units, not Python code points.
    encoded = original.encode("utf-16-le")
    updated = (encoded[:registration["start"] * 2] + proposal.encode("utf-16-le") + encoded[registration["end"] * 2:]).decode("utf-16-le")
    if updated == original:
        raise ValueError("Custom repair made no change")
    (attempt / "custom_steps_before.ts").write_bytes(original_bytes)
    candidate = attempt / "custom_repair_candidate.ts"
    if re.search(r"(?:from|require\()\s*['\"]\.(?!/support/world['\"])", updated):
        raise ValueError("Cannot safely relocate custom file with additional relative imports")
    candidate.write_text(updated.replace("'./support/world'", json.dumps((destination.parent / 'support/world').as_posix())).replace('"./support/world"', json.dumps((destination.parent / 'support/world').as_posix())), encoding="utf-8")
    config = attempt / "custom_repair_config.js"
    config.write_text("const glob=require('glob'), path=require('path');\n" +
        f"const config=require({json.dumps((project / 'cucumber.js').as_posix())});\n" +
        f"const original={json.dumps(destination.as_posix())};\n" +
        "const profile=config.default; if (!profile || !Array.isArray(profile.require)) throw Error('Unsupported Cucumber config');\n" +
        "const files=profile.require.flatMap(p => glob.sync(p.replace(/\\\\/g,'/'), {absolute:true,nodir:true}));\n" +
        f"module.exports={{default:{{...profile,require:[...new Set(files.filter(f=>path.resolve(f)!==path.resolve(original))),{json.dumps(candidate.as_posix())}]}}}};\n", encoding="utf-8")
    source_line = failure.get("line")
    locations = [s["line"] for s in scenario_lines(node, feature) if isinstance(source_line, int) and s["line"] <= source_line]
    if not locations:
        raise ValueError("Cannot identify failed scenario")
    report = attempt / "custom_repair_validation.json"
    cmd = [node, str(cli), f"{feature}:{max(locations)}", "--config", os.path.relpath(config, project), "--dry-run", "--format", f"json:{report.as_posix()}"]
    checked = subprocess.run(cmd, cwd=project, capture_output=True, text=True, encoding="utf-8", errors="replace")
    (attempt / "custom_repair_validation.log").write_text(checked.stdout + checked.stderr, encoding="utf-8")
    if checked.returncode or not report.exists():
        raise ValueError("Custom repair failed isolated Cucumber dry-run")
    data = json.loads(report.read_text(encoding="utf-8"))
    steps = [s for f in data for e in f.get("elements", []) for s in e.get("steps", []) if s.get("line") == source_line]
    if not steps or any(s.get("result", {}).get("status") not in {"skipped", "passed"} for s in steps):
        raise ValueError("Custom repair does not uniquely bind the failed step")
    if destination.read_bytes() != original_bytes:
        raise ValueError("Custom step file changed during validation")
    diff = "".join(difflib.unified_diff(original.splitlines(keepends=True), updated.splitlines(keepends=True), fromfile=str(destination), tofile=str(destination)))
    (attempt / "repair_diff.patch").write_text(diff, encoding="utf-8", newline="")
    destination.write_bytes(updated.encode("utf-8"))
    return proposal


def add_custom_step(feature: Path, project: Path, node: str, cli: Path, failure: dict,
                    attempt: Path, definition: str) -> None:
    if "INSUFFICIENT_EVIDENCE" in definition or not definition.strip():
        raise ValueError("Insufficient evidence for a novel step definition")
    destination = project / "src/steps/custom_steps.ts"
    world = destination.parent / "support/world.ts"
    if not world.is_file():
        raise ValueError("Cannot locate project TestWorld for custom step")
    snippet = attempt / "custom_step_snippet.ts"
    snippet.write_text(definition + "\n", encoding="utf-8")
    check = subprocess.run([node, str(Path(__file__).with_name("self_healing_step_check.js")), str(snippet)],
                           capture_output=True, text=True)
    if check.returncode:
        raise ValueError("Custom definition failed TypeScript structural validation")
    imports = "import { Given, When, Then } from '@cucumber/cucumber';\nimport { TestWorld } from './support/world';\n"
    before = destination.read_bytes() if destination.exists() else b""
    original = before.decode("utf-8")
    for symbol in ("@cucumber/cucumber", "./support/world"):
        if original and symbol not in original:
            raise ValueError(f"Existing custom step file lacks required import {symbol}; refusing to rewrite it")
    addition = ("\n" if original and not original.endswith("\n") else "") + definition + "\n"
    updated = original + addition if original else imports + "\n" + definition + "\n"
    candidate = attempt / "custom_step_candidate.ts"
    # Only the proposed registration is loaded for validation; existing project definitions load normally.
    candidate.write_text("import { Given, When, Then } from '@cucumber/cucumber';\n" +
                         f"import {{ TestWorld }} from {json.dumps(world.with_suffix('').as_posix())};\n" + definition + "\n", encoding="utf-8")
    number = failure.get("line")
    locations = [s["line"] for s in scenario_lines(node, feature) if isinstance(number, int) and s["line"] <= number]
    if not locations:
        raise ValueError("Cannot identify failed scenario")
    report = attempt / "custom_validation.json"
    cmd = [node, str(cli), f"{feature}:{max(locations)}", "--config", "cucumber.js", "--dry-run",
           "--require", str(candidate), "--format", f"json:{report.as_posix()}"]
    result = subprocess.run(cmd, cwd=project, capture_output=True, text=True, encoding="utf-8", errors="replace")
    (attempt / "custom_validation.log").write_text(result.stdout + result.stderr, encoding="utf-8")
    if result.returncode or not report.exists():
        raise ValueError("Custom definition failed Cucumber dry-run; see custom_validation.log")
    data = json.loads(report.read_text(encoding="utf-8"))
    steps = [s for f in data for e in f.get("elements", []) for s in e.get("steps", []) if s.get("line") == number]
    if not steps or any(s.get("result", {}).get("status") not in {"skipped", "passed"} for s in steps):
        raise ValueError("Custom definition does not uniquely bind the failing step")
    if (destination.read_bytes() if destination.exists() else b"") != before:
        raise ValueError("Custom step file changed during validation")
    diff = "".join(difflib.unified_diff(original.splitlines(keepends=True), updated.splitlines(keepends=True),
                                        fromfile=str(destination), tofile=str(destination)))
    (attempt / "repair_diff.patch").write_text(diff, encoding="utf-8", newline="")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(updated.encode("utf-8"))


def propose_example_value(feature: Path, failure: dict) -> str:
    root = Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(root))
    from src._llm_client_impl import LLMClient
    client = LLMClient(config_path=str(root / "config/llm_config.json"))
    response = client.chat(messages=[{"role": "user", "content": json.dumps({"failure": failure,
                                "feature": feature.read_text(encoding="utf-8")}, ensure_ascii=False)}],
        system_prompt="Return ONLY the corrected value for the explicitly identified failing Examples cell. Preserve the scenario intent. If the evidence does not identify both the exact cell and its correct value, return INSUFFICIENT_EVIDENCE.")
    return response["choices"][0]["message"]["content"].strip()


def patch_example_cell(feature: Path, project: Path, node: str, cli: Path, failure: dict,
                       attempt: Path, proposal: str) -> None:
    before = feature.read_bytes()
    lines = before.decode("utf-8").splitlines(keepends=True)
    row = failure.get("scenario_line")
    if not isinstance(row, int) or not 1 <= row <= len(lines):
        raise ValueError("Failure does not identify an Examples row")
    text = lines[row - 1]
    if not text.lstrip().startswith("|"):
        raise ValueError("Failure location is not an Examples row")
    separators = [m.start() for m in re.finditer(r"(?<!\\)\|", text)]
    values = []
    for start, end in zip(separators, separators[1:]):
        raw = text[start + 1:end]
        values.append((start + 1, end, raw, raw.strip()))
    reported = re.findall(r"['\"]([^'\"\r\n]+)['\"]", str(failure.get("error", "")))
    matches = [item for item in values if item[3] and item[3] in reported]
    if len(matches) != 1:
        raise ValueError("Error does not uniquely identify an Examples cell")
    if (not proposal or proposal == "INSUFFICIENT_EVIDENCE" or
            any(c in proposal for c in "|\r\n\\") or proposal == matches[0][3]):
        raise ValueError("Examples proposal is empty, unsafe, or unchanged")
    start, end, raw, _ = matches[0]
    left = len(raw) - len(raw.lstrip())
    right = len(raw) - len(raw.rstrip())
    lines[row - 1] = text[:start] + raw[:left] + proposal + (raw[len(raw)-right:] if right else "") + text[end:]
    candidate = attempt / "candidate.feature"
    candidate.write_bytes("".join(lines).encode("utf-8"))
    locations = [s["line"] for s in scenario_lines(node, candidate) if s["line"] <= row]
    if not locations:
        raise ValueError("Cannot identify the Examples scenario")
    report = attempt / "validation.json"
    cmd = [node, str(cli), f"{candidate}:{max(locations)}", "--config", "cucumber.js", "--dry-run",
           "--format", f"json:{report.as_posix()}"]
    checked = subprocess.run(cmd, cwd=project, capture_output=True, text=True, encoding="utf-8", errors="replace")
    (attempt / "validation.log").write_text(checked.stdout + checked.stderr, encoding="utf-8")
    if checked.returncode or not report.exists():
        raise ValueError("Cucumber rejected the Examples candidate; see validation.log")
    data = json.loads(report.read_text(encoding="utf-8"))
    if not any(e.get("steps") for f in data for e in f.get("elements", [])):
        raise ValueError("Examples validation selected no executable scenario")
    if feature.read_bytes() != before:
        raise ValueError("Feature changed during validation")
    diff = "".join(difflib.unified_diff(before.decode("utf-8").splitlines(keepends=True), lines,
                                        fromfile=str(feature), tofile=str(feature)))
    (attempt / "repair_diff.patch").write_text(diff, encoding="utf-8", newline="")
    feature.write_bytes("".join(lines).encode("utf-8"))


def validate_and_patch(feature: Path, project: Path, node: str, cli: Path, failure: dict,
                       attempt: Path, proposal: str) -> None:
    before = feature.read_bytes()
    lines = before.decode("utf-8").splitlines(keepends=True)
    number = failure.get("line")
    if not isinstance(number, int) or not 1 <= number <= len(lines):
        raise ValueError("No uniquely identified failing source line")
    old = lines[number - 1]
    match = re.match(r"^(\s*)(Given|When|Then|And|But|\*)\s+(.+?)(\r?\n)?$", old)
    new = re.match(r"^\s*(Given|When|Then|And|But|\*)\s+([^\r\n]+)$", proposal)
    if not match or not new or match.group(2) != new.group(1):
        raise ValueError("Proposal must be one step with its original Gherkin keyword")
    old_values = re.findall(r'"[^"\r\n]*"|<[^>\r\n]*>', match.group(3))
    new_values = re.findall(r'"[^"\r\n]*"|<[^>\r\n]*>', new.group(2))
    if old_values != new_values:
        _, keys = locator_evidence(project)
        changes = [(a, b) for a, b in zip(old_values, new_values) if a != b]
        if (classify_failure(failure) != "missing_page_or_control" or len(old_values) != len(new_values)
                or len(changes) != 1 or not changes[0][0].startswith('"') or not changes[0][1].startswith('"')
                or changes[0][0][1:-1] not in str(failure.get("error", ""))
                or changes[0][1][1:-1] not in keys):
            raise ValueError("Proposal changed a value without matching failure and locator evidence")
    replacement = match.group(1) + proposal.strip() + (match.group(4) or "")
    if replacement == old:
        raise ValueError("Proposal did not change the failing line")
    lines[number - 1] = replacement
    candidate = attempt / "candidate.feature"
    candidate.write_bytes("".join(lines).encode("utf-8"))
    scenarios = scenario_lines(node, candidate)
    locations = [s["line"] for s in scenarios if s["line"] <= number]
    if not locations:
        raise ValueError("Cannot identify the failing scenario")
    report = attempt / "validation.json"
    cmd = [node, str(cli), f"{candidate}:{max(locations)}", "--config", "cucumber.js", "--dry-run",
           "--format", f"json:{report.as_posix()}"]
    custom = project / "src/steps/custom_steps.ts"
    if custom.is_file():
        cmd.extend(["--require", str(custom)])
    checked = subprocess.run(cmd, cwd=project, capture_output=True, text=True, encoding="utf-8", errors="replace")
    (attempt / "validation.log").write_text(checked.stdout + checked.stderr, encoding="utf-8")
    if checked.returncode or not report.exists():
        raise ValueError("Cucumber rejected the candidate or its step bindings; see validation.log")
    data = json.loads(report.read_text(encoding="utf-8"))
    steps = [s for f in data for e in f.get("elements", []) for s in e.get("steps", []) if s.get("line") == number]
    if not steps or any(s.get("result", {}).get("status") not in {"skipped", "passed"} for s in steps):
        raise ValueError("Candidate step was not uniquely bound by Cucumber; inspect validation.json")
    if feature.read_bytes() != before:
        raise ValueError("Feature changed during validation; refusing to overwrite")
    diff = "".join(difflib.unified_diff(before.decode("utf-8").splitlines(keepends=True), lines,
                                        fromfile=str(feature), tofile=str(feature)))
    (attempt / "repair_diff.patch").write_text(diff, encoding="utf-8", newline="")
    feature.write_bytes("".join(lines).encode("utf-8"))


def repair_gherkin_parse_error(feature: Path, node: str, failure: dict, attempt: Path) -> None:
    before = feature.read_bytes()
    lines = before.decode("utf-8").splitlines(keepends=True)
    candidate_lines = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("|") and not line.strip().endswith("|") and i + 1 < len(lines):
            combined = line.rstrip("\r\n")
            i += 1
            while i < len(lines):
                next_line = lines[i]
                combined += " " + next_line.strip()
                i += 1
                if combined.strip().endswith("|"):
                    break
            candidate_lines.append(combined + "\n")
        else:
            candidate_lines.append(line)
            i += 1
    candidate = attempt / "candidate.feature"
    candidate.write_bytes("".join(candidate_lines).encode("utf-8"))
    check = subprocess.run([node, str(Path(__file__).with_name("self_healing_gherkin.js")), str(candidate)],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check.returncode != 0:
        root = Path(__file__).resolve().parent.parent
        sys.path.insert(0, str(root))
        from src._llm_client_impl import LLMClient
        client = LLMClient(config_path=str(root / "config/llm_config.json"))
        prompt = f"Fix the Gherkin parse error in this feature file:\n\n{failure.get('error')}\n\nFeature content:\n{candidate.read_text(encoding='utf-8')}"
        response = client.chat(messages=[{"role": "user", "content": prompt}],
                               system_prompt="Return ONLY the full corrected Gherkin text. Ensure valid Gherkin syntax, all table rows on single lines, and valid keywords. Do not delete scenarios or change test data.")
        llm_fix = response["choices"][0]["message"]["content"].strip()
        if llm_fix.startswith("```"):
            llm_fix = re.sub(r"^```(?:gherkin|cucumber)?\r?\n", "", llm_fix)
            llm_fix = re.sub(r"\r?\n```$", "", llm_fix)
        candidate.write_text(llm_fix, encoding="utf-8")
        check = subprocess.run([node, str(Path(__file__).with_name("self_healing_gherkin.js")), str(candidate)],
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
        if check.returncode != 0:
            raise ValueError(f"Unable to resolve Gherkin parse error: {check.stderr.strip()}")
        candidate_lines = candidate.read_text(encoding="utf-8").splitlines(keepends=True)

    if feature.read_bytes() != before:
        raise ValueError("Feature changed during validation")
    diff = "".join(difflib.unified_diff(before.decode("utf-8").splitlines(keepends=True), candidate_lines,
                                        fromfile=str(feature), tofile=str(feature)))
    (attempt / "repair_diff.patch").write_text(diff, encoding="utf-8", newline="")
    feature.write_bytes("".join(candidate_lines).encode("utf-8"))


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--feature", required=True, type=Path)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--max-attempts", type=int, default=5, choices=range(1, 6))
    parser.add_argument("--resume-mode", choices=["scenario-forward"], default="scenario-forward")
    parser.add_argument("--browser", choices=["firefox"], default="firefox")
    parser.add_argument("--base-url", default=os.environ.get("BASE_URL"))
    parser.add_argument("--no-repair", action="store_true", help="Capture evidence without invoking the repair model")
    args = parser.parse_args()
    feature, project = args.feature.resolve(), args.project.resolve()
    base_url = resolve_base_url(project, args.base_url)
    if not feature.is_file() or not project.is_dir() or not (project / "cucumber.js").is_file():
        parser.error("feature, project directory, and project/cucumber.js must exist")
    script_dir = Path(__file__).resolve().parent
    roots = [project, *project.parents, script_dir, *script_dir.parents]
    cli = next((root / "node_modules" / "@cucumber" / "cucumber" / "bin" / "cucumber.js"
                for root in roots if (root / "node_modules" / "@cucumber" / "cucumber" / "bin" / "cucumber.js").is_file()), None)
    node = shutil.which("node")
    if not node or cli is None:
        parser.error("Node.js and an accessible @cucumber/cucumber installation are required")

    previous = None
    resume_line = None
    checkpoint = None
    for attempt_number in range(1, args.max_attempts + 1):
        outcome, failure, attempt = run_attempt(feature, project, node, cli, attempt_number, resume_line, checkpoint, base_url)
        if outcome:
            return 0
        classification = classify_failure(failure)
        fingerprint = hashlib.sha256(json.dumps(failure, sort_keys=True).encode()).hexdigest()
        if args.no_repair:
            reason = "Repair disabled; stopping after evidence capture."
        elif fingerprint == previous:
            reason = "Repeated identical failure fingerprint; stopping to prevent a loop."
        elif attempt_number == args.max_attempts:
            reason = "Exhausted retries: maximum attempt count reached."
        elif classification not in {"undefined_step", "step_binding_or_pending", "missing_page_or_control", "data_mismatch", "gherkin_parse_error", "custom_step_failure"}:
            reason = "Failure is outside the supported repair scope; operator investigation required."
        else:
            try:
                if classification == "custom_step_failure":
                    proposal = repair_existing_custom_step(feature, project, node, cli, failure, attempt)
                elif classification == "gherkin_parse_error":
                    repair_gherkin_parse_error(feature, node, failure, attempt)
                    proposal = "repaired Gherkin syntax / table formatting"
                    resume_line = None
                elif classification == "data_mismatch":
                    proposal = propose_example_value(feature, failure)
                    patch_example_cell(feature, project, node, cli, failure, attempt, proposal)
                else:
                    proposal = propose_repair(feature, project, failure, attempt)
                    if classification == "undefined_step" and proposal.strip() == "INSUFFICIENT_EVIDENCE":
                        proposal = propose_custom_step(feature, project, failure, attempt)
                        add_custom_step(feature, project, node, cli, failure, attempt, proposal)
                    else:
                        try:
                            validate_and_patch(feature, project, node, cli, failure, attempt, proposal)
                        except ValueError as exc:
                            if classification != "undefined_step" or not str(exc).startswith(("Cucumber rejected", "Candidate step was not uniquely bound")):
                                raise
                            proposal = propose_custom_step(feature, project, failure, attempt)
                            add_custom_step(feature, project, node, cli, failure, attempt, proposal)
                if classification == "gherkin_parse_error":
                    resume_line = None
                else:
                    scenarios = scenario_lines(node, feature)
                    source_line = failure.get("line")
                    candidates = [s["line"] for s in scenarios if s["line"] <= source_line]
                    if not candidates:
                        raise ValueError("Cannot identify failed scenario for continuation")
                    resume_line = max(candidates)
                checkpoints = sorted((attempt / "reports/checkpoints").glob("scenario_*.json"))
                for candidate_checkpoint in reversed(checkpoints):
                    saved = json.loads(candidate_checkpoint.read_text(encoding="utf-8"))
                    if saved.get("scenario") != failure.get("scenario"):
                        checkpoint = candidate_checkpoint
                        break
                previous = fingerprint
                with (attempt / "failure_analysis.md").open("a", encoding="utf-8") as out:
                    out.write(f"\nValidated repair: `{proposal}`\n")
                continue
            except Exception as exc:
                reason = f"Repair stopped: {type(exc).__name__}: {exc}"
        with (attempt / "failure_analysis.md").open("a", encoding="utf-8") as out:
            out.write(f"\n{reason}\n")
        with (attempt / "result.txt").open("a", encoding="utf-8") as out:
            out.write(reason + "\n")
        print(reason, file=sys.stderr)
        return 1
    return 1


def run_attempt(feature: Path, project: Path, node: str, cli: Path, attempt_number: int,
                resume_line: int | None, checkpoint: Path | None, base_url: str | None = None) -> tuple[bool, dict, Path]:
    history = project / "execution"
    history.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    attempt = history / f"{feature.stem}_attempt_{attempt_number:02d}_{stamp}"
    attempt.mkdir()
    reports = attempt / "reports"
    reports.mkdir()
    shutil.copyfile(feature, attempt / "feature_file_before_the_changes.feature")
    report_path = reports / "cucumber.json"
    selected = [str(feature)] if resume_line is None else [f"{feature}:{s['line']}" for s in scenario_lines(node, feature) if s['line'] >= resume_line]
    cmd = [node, str(cli), *selected, "--config", "cucumber.js",
           "--fail-fast", "--require", str(Path(__file__).with_name("self_healing_evidence_hook.js")),
           "--format", f"json:{report_path.as_posix()}"]
    custom = project / "src/steps/custom_steps.ts"
    if custom.is_file():
        cmd.extend(["--require", str(custom)])
    env = os.environ.copy()
    if base_url:
        env["BASE_URL"] = base_url
    env["SELF_HEALING_REPORT_DIR"] = str(reports)
    if checkpoint:
        env["SELF_HEALING_CHECKPOINT"] = str(checkpoint)
    print(f"Evidence: {attempt}", flush=True)
    with (attempt / "console.log").open("w", encoding="utf-8", newline="") as log:
        try:
            process = subprocess.Popen(cmd, cwd=project, stdout=subprocess.PIPE,
                                       stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", env=env)
            assert process.stdout is not None
            for line in process.stdout:
                log.write(line)
                log.flush()
                print(line, end="", flush=True)
            process.stdout.close()
            code = process.wait()
        except OSError as exc:
            log.write(str(exc) + "\n")
            code = 1
    failure = None
    report_error = None
    try:
        report = json.loads(report_path.read_text(encoding="utf-8"))
        failure = first_failure(report)
        if not isinstance(report, list):
            report_error = "Cucumber report is not a feature list."
        else:
            report_error = incomplete_report(report)
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        report_error = f"Cucumber report unavailable or invalid: {exc}"
    if code == 0 and not failure and not report_error:
        (attempt / "result.txt").write_text("PASSED: Cucumber completed without a reported failure.\n", encoding="utf-8")
        return True, {}, attempt
    if not failure:
        log_content = (attempt / "console.log").read_text(encoding="utf-8")
        parse_errors = re.findall(r'(?:Parse error in "[^"]+"\s*)?\((\d+):(\d+)\):\s*(.+)', log_content)
        if parse_errors:
            first_line = int(parse_errors[0][0])
            failure = {
                "status": "parse_error",
                "line": first_line,
                "error": "\n".join(f"Line {m[0]}:{m[1]}: {m[2]}" for m in parse_errors)
            }
    failure = failure or {"status": "execution_error", "error": report_error or f"Cucumber exited {code}"}
    fingerprint = hashlib.sha256(json.dumps(failure, sort_keys=True).encode()).hexdigest()
    classification = classify_failure(failure)
    (attempt / "failure.log").write_text(str(failure.get("error", "")) + "\n", encoding="utf-8")
    analysis = (f"# Failure analysis\n\nScenario: {failure.get('scenario', 'unknown')}\n\n"
                f"Scenario line: {failure.get('scenario_line', 'unknown')}\n\n"
                f"Step: {failure.get('step', 'unknown')}\n\nLine: {failure.get('line', 'unknown')}\n\n"
                f"Status: {failure['status']}\n\nClassification: {classification}\n\nFingerprint: {fingerprint}\n\n"
                "Inspect failure.log, console.log, and available browser evidence.\n")
    (attempt / "failure_analysis.md").write_text(analysis, encoding="utf-8")
    (attempt / "result.txt").write_text(f"FAILED\nFingerprint: {fingerprint}\n", encoding="utf-8")
    return False, failure, attempt


if __name__ == "__main__":
    raise SystemExit(main())
