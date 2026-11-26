import json
import time
from urllib.parse import urlparse

def test_full_catalog_extraction():
    start_t = time.time()
    
    # 1. First get step -> url mapping from events
    step_to_url = {}
    keyframe_list = []
    seen_urls = set()
    
    with open('app_json_PS-01.json', 'r', encoding='utf-8') as f:
        lines = []
        for i, line in enumerate(f):
            if i < 54238:
                lines.append(line)
            elif i == 54238:
                lines.append("    }\n  ]\n")
                break
    
    events_data = json.loads("".join(lines) + "}")
    events = events_data['events']
    
    for ev in events:
        step = ev.get('step')
        url = ev.get('url') or 'unknown'
        if step is not None:
            step_to_url[step] = url
        if url not in seen_urls and url != 'unknown':
            seen_urls.add(url)
            p = urlparse(url).path
            kf_id = f"kf_{len(keyframe_list) + 1:03d}"
            keyframe_list.append({
                'keyframe_id': kf_id,
                'trigger_step': step,
                'url': url,
                'pathname': p,
                'document_title': '',
                'reason': ev.get('reason', 'navigation'),
                'catalog': {},
                'display_fields': [],
                'readonly_fields': [],
                'mandatory_fields': [],
                'popups': [],
                'inline_errors': [],
                'messages': []
            })
            
    print(f"Loaded {len(events)} events, mapped {len(keyframe_list)} keyframes in {time.time()-start_t:.2f}s")
    
    # Map url -> keyframe dict
    kf_by_url = {kf['url']: kf for kf in keyframe_list}
    
    # 2. Stream through dom_metadata
    snap_t = time.time()
    with open('app_json_PS-01.json', 'r', encoding='utf-8') as f:
        for line in f:
            if line.startswith('  "dom_metadata": ['):
                break
        
        snapshot_idx = 0
        current_lines = []
        in_snapshot = False
        brace_depth = 0
        total_controls_harvested = 0
        
        for line in f:
            if line.startswith('  "display_fields": ['):
                break
            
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
                    
                    text = "".join(current_lines).rstrip().rstrip(',')
                    if len(text) > 2: # not just {}
                        try:
                            snap_obj = json.loads(text)
                            # Associate with page URL
                            target_url = step_to_url.get(snapshot_idx, 'unknown')
                            if target_url in kf_by_url:
                                page_catalog = kf_by_url[target_url]['catalog']
                                for ctrl_key, ctrl_meta in snap_obj.items():
                                    if ctrl_key not in page_catalog:
                                        page_catalog[ctrl_key] = ctrl_meta
                                        total_controls_harvested += 1
                        except Exception as e:
                            pass
                    
                    if snapshot_idx % 250 == 0:
                        print(f"Processed {snapshot_idx} snapshots... total unique controls so far: {total_controls_harvested}")

    print(f"Finished {snapshot_idx} snapshots in {time.time()-snap_t:.2f}s! Total unique controls: {total_controls_harvested}")
    for kf in keyframe_list:
        print(f"  [{kf['keyframe_id']}] {kf['pathname']} -> {len(kf['catalog'])} controls")

if __name__ == '__main__':
    test_full_catalog_extraction()
