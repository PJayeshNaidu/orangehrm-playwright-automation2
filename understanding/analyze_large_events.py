import json
from urllib.parse import urlparse

def analyze_events():
    events = []
    with open('app_json_PS-01.json', 'r', encoding='utf-8') as f:
        # Read until line 54240 (events section)
        lines = []
        for i, line in enumerate(f):
            if i < 54238:
                lines.append(line)
            elif i == 54238:
                lines.append("    }\n  ]\n")
                break
    
    # Parse just the events block
    events_json_str = "".join(lines) + "}"
    try:
        data = json.loads(events_json_str)
        events = data.get('events', [])
    except Exception as e:
        print(f"Error parsing events: {e}")
        return

    print(f"Parsed {len(events)} events.")
    
    event_types = {}
    urls = set()
    input_events = []
    
    for ev in events:
        t = ev.get('type')
        event_types[t] = event_types.get(t, 0) + 1
        u = ev.get('url')
        if u:
            urls.add(u)
        if t == 'input':
            input_events.append(ev)

    print("\nEvent types breakdown:")
    for t, c in sorted(event_types.items(), key=lambda x: x[1], reverse=True):
        print(f"  - {t}: {c}")

    print(f"\nTotal unique URLs: {len(urls)}")
    for u in sorted(urls):
        print(f"  - {u}")

    print(f"\nTotal input events: {len(input_events)}")
    # Analyze coalescing
    field_counts = {}
    for inp in input_events:
        name = inp.get('name') or inp.get('selector') or 'unknown'
        field_counts[name] = field_counts.get(name, 0) + 1
    
    print(f"Unique fields typed into: {len(field_counts)}")
    print("Top typed fields (showing keystroke flooding):")
    for fld, cnt in sorted(field_counts.items(), key=lambda x: x[1], reverse=True)[:10]:
        print(f"  - {fld}: {cnt} keystroke events")

if __name__ == '__main__':
    analyze_events()
