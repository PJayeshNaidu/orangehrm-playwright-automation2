def test_streaming():
    with open('app_json_PS-01.json', 'r', encoding='utf-8') as f:
        # Fast-forward to dom_metadata
        for line in f:
            if line.startswith('  "dom_metadata": ['):
                break
        
        snapshot_idx = 0
        current_lines = []
        in_snapshot = False
        brace_depth = 0
        
        for line in f:
            if line.startswith('  "display_fields": ['):
                break
            
            # Check for snapshot boundaries
            if line.startswith('    {'):
                in_snapshot = True
                current_lines = [line]
                brace_depth = line.count('{') - line.count('}')
            elif in_snapshot:
                current_lines.append(line)
                brace_depth += line.count('{') - line.count('}')
                if brace_depth <= 0:
                    snapshot_idx += 1
                    in_snapshot = False
                    # Test first 3 snapshots
                    text = "".join(current_lines).rstrip().rstrip(',')
                    print(f"Snapshot {snapshot_idx}: {len(current_lines)} lines, text size={len(text)} chars")
                    if snapshot_idx >= 5:
                        break

if __name__ == '__main__':
    test_streaming()
