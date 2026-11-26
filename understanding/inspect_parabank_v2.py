import os
import json
import glob

v2_path = 'parabank_app/raw_logs/app_json_ParaBankTransferFlow_v2.json'
with open(v2_path, 'r', encoding='utf-8') as f:
    lines = sum(1 for _ in f)

with open(v2_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

events = data.get('events', [])
keyframes = data.get('keyframes', [])
stats = data.get('stats', {})

inputs = [e for e in events if e.get('type') == 'input']
clicks = [e for e in events if e.get('type') == 'click']
navs = [e for e in events if e.get('type') == 'navigation']

screens_dir = 'parabank_app/raw_logs/app_json_ParaBankTransferFlow_v2_screens'
screens = glob.glob(os.path.join(screens_dir, '*'))
screens_size = sum(os.path.getsize(x) for x in screens)

print(f"File size: {os.path.getsize(v2_path):,} Bytes ({os.path.getsize(v2_path)/1024:.2f} KB)")
print(f"Line count: {lines}")
print(f"Stats reported: {stats}")
print(f"Total events: {len(events)}")
print(f"  Inputs: {len(inputs)}")
print(f"  Clicks: {len(clicks)}")
print(f"  Navigations: {len(navs)}")
print(f"Keyframes: {len(keyframes)}")
print(f"Screenshots count: {len(screens)} (Size: {screens_size:,} Bytes, {screens_size/1024/1024:.2f} MB)")
print("\nRecorded Inputs:")
for inp in inputs:
    print(f"  - Target: {inp.get('name')} -> Value: '{inp.get('value')}'")

print("\nKeyframe titles / URLs:")
for kf in keyframes:
    print(f"  - [{kf.get('keyframe_id')}] URL: {kf.get('url')} | Path: {kf.get('pathname')} | Display fields count: {len(kf.get('display_fields', []))}")
