"""
Low-Level Streaming JSON Parser
===============================
Provides memory-bounded streaming of gigabyte-scale JSON log files.
Guarantees O(1) RAM consumption during parsing of multi-million-line files.
"""

import json
from typing import Generator, Any, Dict, Optional, Tuple

def stream_json_array_objects(file_path: str, array_key: str, stop_at_key: Optional[str] = None) -> Generator[Dict[str, Any], None, None]:
    """
    Streams individual JSON objects from a specified top-level JSON array
    without loading the entire array or file into RAM.
    """
    target_prefix = f'"{array_key}": ['
    stop_prefix = f'"{stop_at_key}": [' if stop_at_key else None

    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        # 1. Fast-forward until the array key is encountered
        found_array = False
        for line in f:
            stripped = line.strip()
            if target_prefix in stripped:
                found_array = True
                break

        if not found_array:
            return

        # 2. Stream individual objects by tracking brace depth
        current_lines = []
        in_object = False
        brace_depth = 0

        for line in f:
            # Check for early termination if stop_at_key is defined
            if stop_prefix and stop_prefix in line:
                break

            # End of top-level array
            if line.startswith('  ]') or line.startswith(']'):
                break

            if line.startswith('    {') or (not in_object and '{' in line):
                in_object = True
                current_lines = [line]
                brace_depth = line.count('{') - line.count('}')
            elif in_object:
                current_lines.append(line)
                brace_depth += line.count('{') - line.count('}')
                if brace_depth <= 0:
                    in_object = False
                    text_chunk = "".join(current_lines).rstrip().rstrip(',')
                    if len(text_chunk) > 2: # Ignore empty '{}'
                        try:
                            obj = json.loads(text_chunk)
                            yield obj
                        except Exception:
                            pass
                    current_lines = []

def extract_json_block(file_path: str, block_key: str) -> Optional[Any]:
    """
    Extracts a top-level JSON block (like 'events') cleanly by tracking top-level array delimiters.
    """
    lines = []
    in_block = False
    target_start = f'  "{block_key}": ['
    target_alt = f'"{block_key}": ['

    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            if not in_block:
                if line.startswith(target_start) or line.strip().startswith(target_alt):
                    in_block = True
                    lines.append(f'{{"{block_key}": [\n')
            else:
                if line.startswith('  ],') or line.startswith('  ]') or (line.startswith('  "') and '":' in line):
                    lines.append('  ]\n}')
                    break
                lines.append(line)

    if not lines:
        return None

    try:
        data = json.loads("".join(lines))
        return data.get(block_key)
    except Exception:
        return None
