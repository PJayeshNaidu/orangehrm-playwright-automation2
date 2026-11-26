def extract_journeys(graph, start_nodes, pages, max_depth=10):

    journeys = []

    def dfs(node, path):

        if len(path) > max_depth:
            journeys.append(path)
            return

        if node not in graph or not graph[node]:
            journeys.append(path)
            return

        for neighbor in graph[node]:

            if neighbor in path:
                journeys.append(path + [neighbor])
                continue

            dfs(neighbor, path + [neighbor])

    for start in start_nodes:
        dfs(start, [start])

    # ADD FULL JOURNEY
    if pages:
        journeys.append(pages)

    return journeys