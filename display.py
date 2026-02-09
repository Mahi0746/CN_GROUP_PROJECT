# ---------------- Display Routing Table ----------------
def display_routing_table(graph, source, dist, table, title="LINK STATE ROUTING TABLE"):
    print(f"\n{title}")
    print(f"Source Router: {source}")
    print("Destination | Next Hop | Cost")
    print("-" * 32)
    for dest in graph:
        if dest == source:
            continue
        if dist[dest] == float('inf'):
            print(f"{dest:^11} | {'-':^8} | Unreachable")
        else:
            print(f"{dest:^11} | {table[dest]:^8} | {dist[dest]}")
