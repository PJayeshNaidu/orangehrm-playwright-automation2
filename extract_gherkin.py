import os
import re
import json

# Regex for decorator-based steps (e.g., @Then('...'))
DECORATOR_RE = re.compile(r'@(Then|When|Given)\([\'"](.+?)[\'"]\)')
DECORATOR_METHOD_RE = re.compile(r'async\s+(\w+)\s*\(([^)]*)\)')

# Regex for function-based steps (e.g., Given('...', async (...)))
FUNC_STEP_RE = re.compile(r'(Given|When|Then)\(\s*[\'"](.+?)[\'"]\s*,\s*async\s*\(([^)]*)\)')

# Patterns to identify quoted or numeric parameters in Gherkin
QUOTED_PARAM_RE = re.compile(r'(["\'])(.+?)\1')
NUMBER_PARAM_RE = re.compile(r'\d+')
FLOAT_PARAM_RE = re.compile(r'[-+]?\d*\.\d+|\d+\.\d*')  # Optional: floats

def extract_params(param_str):
    # Remove destructured object parameters (like { pages, components })
    param_str = re.sub(r'\{[^}]*\}', '', param_str)
    params = []
    for p in param_str.split(','):
        p = p.strip()
        if not p or p.startswith('{'):
            continue
        # Remove type annotations and default values
        p = re.sub(r':.*?(=|,|$)', '', p)
        p = re.sub(r'=.*?(,|$)', '', p)
        p = p.strip()
        if p:
            params.append(p)
    return params

def make_generic_pattern(gherkin):
    # Replace quoted strings with {string}
    generic = QUOTED_PARAM_RE.sub('{string}', gherkin)
    # Replace floats with {float}
    generic = FLOAT_PARAM_RE.sub('{float}', generic)
    # Replace numbers with {int}
    generic = NUMBER_PARAM_RE.sub('{int}', generic)
    return generic

def guess_param_names(generic):
    # Guess parameter names as param1, param2, ...
    param_names = []
    for i, match in enumerate(re.finditer(r'\{(string|int|float)\}', generic)):
        param_names.append(f"param{i+1}")
    return param_names

def parse_ts_file(filepath, root_folder):
    with open(filepath, encoding='utf-8') as f:
        content = f.read()

    results = []

    relpath = os.path.relpath(filepath, root_folder)

    # 1. Decorator-based steps (component classes)
    lines = content.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        deco_match = DECORATOR_RE.search(line)
        if deco_match:
            gherkin_pattern = deco_match.group(2)
            # Look ahead for the next async method definition
            j = i + 1
            while j < len(lines):
                method_line = lines[j]
                method_match = DECORATOR_METHOD_RE.search(method_line)
                if method_match:
                    action = method_match.group(1)
                    params = extract_params(method_match.group(2))
                    entry = {
                        "gherkin": gherkin_pattern,
                        "parameters": params,
                        "file": relpath
                    }
                    if action:
                        entry["action"] = action
                    results.append(entry)
                    # --- Always add generic pattern ---
                    generic = make_generic_pattern(gherkin_pattern)
                    if generic != gherkin_pattern:
                        param_names = guess_param_names(generic)
                        generic_entry = {
                            "gherkin": generic,
                            "parameters": param_names,
                            "file": relpath,
                            "generated": True
                        }
                        if action:
                            generic_entry["action"] = action
                        results.append(generic_entry)
                    break
                j += 1
            i = j
        else:
            i += 1

    # 2. Function-based steps (step files)
    # Regex to find a named function before the step definition (e.g., async functionName(...))
    FUNC_STEP_ACTION_RE = re.compile(
        r'(Given|When|Then)\(\s*[\'"](.+?)[\'"]\s*,\s*async\s+(?:(\w+)\s*)?\(([^)]*)\)'
    )
    for match in FUNC_STEP_ACTION_RE.finditer(content):
        gherkin_pattern = match.group(2)
        action = match.group(3)  # May be None for anonymous arrow functions
        params = extract_params(match.group(4))
        entry = {
            "gherkin": gherkin_pattern,
            "parameters": params,
            "file": relpath
        }
        if action:
            entry["action"] = action
        results.append(entry)
        # --- Always add generic pattern ---
        generic = make_generic_pattern(gherkin_pattern)
        if generic != gherkin_pattern:
            param_names = guess_param_names(generic)
            generic_entry = {
                "gherkin": generic,
                "parameters": param_names,
                "file": relpath,
                "generated": True
            }
            if action:
                generic_entry["action"] = action
            results.append(generic_entry)

    # Fallback: also match anonymous async arrow functions (no named action)
    for match in FUNC_STEP_RE.finditer(content):
        gherkin_pattern = match.group(2)
        # Skip if already captured by FUNC_STEP_ACTION_RE
        if any(r["gherkin"] == gherkin_pattern and not r.get("generated") for r in results):
            continue
        params = extract_params(match.group(3))
        results.append({
            "gherkin": gherkin_pattern,
            "parameters": params,
            "file": relpath
        })
        # --- Always add generic pattern ---
        generic = make_generic_pattern(gherkin_pattern)
        if generic != gherkin_pattern:
            param_names = guess_param_names(generic)
            results.append({
                "gherkin": generic,
                "parameters": param_names,
                "file": relpath,
                "generated": True
            })

    return results

def scan_folder_grouped(folder):
    grouped = {}
    ts_files_found = 0
    for root, dirs, files in os.walk(folder):
        for file in files:
            if file.endswith('.ts'):
                ts_files_found += 1
                filepath = os.path.join(root, file)
                key = os.path.splitext(file)[0]
                steps = parse_ts_file(filepath, folder)  # Pass root folder for relative path
                if steps:
                    if key not in grouped:
                        grouped[key] = []
                    seen_patterns = set(step['gherkin'] for step in grouped[key])
                    for step in steps:
                        if step['gherkin'] not in seen_patterns:
                            grouped[key].append(step)
                            seen_patterns.add(step['gherkin'])
                else:
                    print(f"  No patterns found in: {filepath}")
    print(f"Total .ts files found: {ts_files_found}")
    return grouped

# python extract_gherkin.py C:\Automation-Latest\automation\ui-test\ui-test-icn\steps -o reusable_steps.json
# python extract_gherkin.py C:\Automation-Latest\automation\ui-test\page-object-pattern\components -o reusable_components.json

def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(description="Extract and group Gherkin patterns from TypeScript files, including auto-generated generic patterns.")
    parser.add_argument("folder", help="Folder to scan")
    parser.add_argument("-o", "--output", default="gherkin_steps_grouped.json", help="Output JSON file")
    args = parser.parse_args(argv)

    print(f"Scanning folder: {args.folder}")
    grouped_steps = scan_folder_grouped(args.folder)
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(grouped_steps, f, indent=2)
    print(f"Extracted and grouped Gherkin patterns (with generics) to {args.output}")
    print(f"Total groups found: {len(grouped_steps)}")

if __name__ == "__main__":
    main()