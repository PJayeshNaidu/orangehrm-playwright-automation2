from urllib.parse import urlparse

def parse_events(raw_log):

    events = raw_log.get("events", [])

    parsed = []

    for e in events:

        if e.get("type") != "navigation":
            continue

        parsed.append({
            "step": e.get("step"),
            "url": e.get("url")
        })

    parsed.sort(key=lambda x: x["step"])

    return parsed


"""
def normalize_page(url):

    if not url:
        return None

    parts = url.split("/")

    if len(parts) > 3:
        return "/" + "/".join(parts[3:])

    return url
"""

# return login for http://localhost:5000/ or http://localhost:5000
def normalize_page(url):
    if not url:
        return None

    parts = url.split("/")

    if len(parts) > 3:
        path = "/".join(parts[3:]).strip("/")
        return path if path else "login"

    return "login"