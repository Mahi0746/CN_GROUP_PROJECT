import heapq

# ---------------- Dijkstra's Algorithm ----------------
def dijkstra(graph, source):
    dist = {node: float('inf') for node in graph}
    prev = {node: None for node in graph}
    dist[source] = 0

    pq = [(0, source)]
    while pq:
        current_dist, current = heapq.heappop(pq)

        if current_dist > dist[current]:
            continue

        for neighbor, cost in graph[current].items():
            new_dist = current_dist + cost
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                prev[neighbor] = current
                heapq.heappush(pq, (new_dist, neighbor))
    return dist, prev

# ---------------- Build Routing Table ----------------
def build_routing_table(prev, source):
    table = {}
    for dest in prev:
        if dest == source:
            continue
        hop = dest
        while prev[hop] and prev[hop] != source:
            hop = prev[hop]
        table[dest] = hop
    return table
