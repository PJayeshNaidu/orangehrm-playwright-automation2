from collections import defaultdict
from .event_parser import normalize_page


def build_navigation_graph(events):

    graph = defaultdict(set)

    pages = []

    for e in events:

        page = normalize_page(e["url"])

        if not page:
            continue

        pages.append(page)

    for i in range(len(pages) - 1):

        src = pages[i]
        dst = pages[i + 1]

        if src != dst:
            graph[src].add(dst)

    # return full journey along with branched journeys
    full_journey = pages.copy()
    
    return graph, pages, full_journey