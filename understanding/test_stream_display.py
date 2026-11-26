import json
import time

def test_stream_display_fields():
    t0 = time.time()
    with open('app_json_PS-01.json', 'r', encoding='utf-8') as f:
        # Fast-forward to display_fields
        for line in f:
            if line.startswith('  "display_fields": ['):
                break
        
        seen_text = set()
        unique_fields = []
        current_lines = []
        in_obj = False
        brace_depth = 0
        total_raw = 0
        
        for line in f:
            if line.startswith('  "readonly_fields": ['):
                break
            
            if line.startswith('    {'):
                in_obj = True
                current_lines = [line]
                brace_depth = line.count('{') - line.count('}')
            elif in_obj:
                current_lines.append(line)
                brace_depth += line.count('{') - line.count('}')
                if brace_depth <= 0:
                    in_obj = False
                    total_raw += 1
                    text_chunk = "".join(current_lines).rstrip().rstrip(',')
                    try:
                        obj = json.loads(text_chunk)
                        txt = (obj.get('text') or '').strip()
                        txt_lower = txt.lower()
                        if txt and len(txt) > 1 and len(txt) < 120 and txt_lower not in seen_text:
                            seen_text.add(txt_lower)
                            # Minified schema
                            unique_fields.append({
                                'key': obj.get('key'),
                                'selector': obj.get('selector'),
                                'text': txt
                            })
                    except Exception:
                        pass
                    
                    if total_raw % 50000 == 0:
                        print(f"Processed {total_raw} raw display fields... unique so far: {len(unique_fields)}")

    print(f"Finished display_fields in {time.time()-t0:.2f}s!")
    print(f"Raw display fields: {total_raw:,} -> Unique deduplicated fields: {len(unique_fields):,}")

if __name__ == '__main__':
    test_stream_display_fields()
