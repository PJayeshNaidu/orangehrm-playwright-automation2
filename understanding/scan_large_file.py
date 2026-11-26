import json

def inspect_file(file_path):
    top_keys = []
    line_count = 0
    in_top_level = False
    
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        for i, line in enumerate(f):
            line_count += 1
            stripped = line.strip()
            # Look for top-level keys like "events": [ or "dom_metadata": [
            if line.startswith('  "') and '": ' in line:
                key = line.split('":')[0].strip(' "\t')
                top_keys.append((key, i + 1))
            if i > 200000 and len(top_keys) > 5:
                # We have a sense of structure
                pass

    print(f"Total lines: {line_count:,}")
    print("Top-level keys found:")
    for k, ln in top_keys:
        print(f"  - '{k}' at line {ln}")

if __name__ == '__main__':
    inspect_file('app_json_PS-01.json')
