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

# ---------------- Input Section with Validation ----------------
graph = {}

# Number of routers
while True:
    try:
        n = int(input("Enter number of routers: "))
        if n <= 0:
            print("Error: Number of routers must be positive.")
            continue
        break
    except ValueError:
        print("Error: Please enter a valid integer.")

# Router names
routers = set()
for i in range(n):
    while True:
        router = input(f"Enter router name {i+1}: ").strip()
        if not router:
            print("Error: Router name cannot be empty.")
        elif router in routers:
            print("Error: Duplicate router name detected.")
        else:
            routers.add(router)
            graph[router] = {}
            break

# Number of links
while True:
    try:
        links = int(input("Enter number of links: "))
        if links < 0:
            print("Error: Number of links cannot be negative.")
            continue
        break
    except ValueError:
        print("Error: Please enter a valid integer.")

# Links input with duplicate check
i = 0
while i < links:
    try:
        raw = input(f"Enter link {i+1} (R1 R2 Cost): ").strip()
        if not raw:
            print("Error: Input cannot be empty.")
            continue
        r1, r2, cost = raw.split()
        if r1 == r2:
            print("Error: Self-loop is not allowed.")
            continue
        if r1 not in graph or r2 not in graph:
            print("Error: One or both routers do not exist.")
            continue
        cost = int(cost)
        if cost < 0:
            print("Error: Cost cannot be negative.")
            continue
        if r2 in graph[r1]:
            print(f"Warning: Link between {r1} and {r2} already exists with cost {graph[r1][r2]}. Ignoring.")
            i += 1
            continue
        graph[r1][r2] = cost
        graph[r2][r1] = cost
        i += 1
    except ValueError:
        print("Error: Enter exactly two routers followed by a numeric cost (e.g., A B 5).")

# Source router
while True:
    source = input("Enter source router: ").strip()
    if source not in graph:
        print("Error: Source router does not exist.")
    else:
        break

# ---------------- Initial Routing Table ----------------
dist, prev = dijkstra(graph, source)
table = build_routing_table(prev, source)
display_routing_table(graph, source, dist, table, "INITIAL LINK STATE ROUTING TABLE")

# ---------------- Simulate Link Cost Changes or Failures ----------------
while True:
    choice = input("\nDo you want to change a link cost or simulate failure? (yes/no): ").strip().lower()
    if choice == 'no':
        break
    elif choice == 'yes':
        while True:
            try:
                raw = input("Enter link to change/fail (R1 R2 NewCost or 'fail' instead of NewCost): ").strip()
                if not raw:
                    print("Error: Input cannot be empty.")
                    continue
                parts = raw.split()
                if len(parts) != 3:
                    print("Error: Enter exactly R1 R2 NewCost or 'fail'.")
                    continue
                r1, r2, newcost = parts
                if r1 not in graph or r2 not in graph:
                    print("Error: One or both routers do not exist.")
                    continue
                if newcost.lower() == 'fail':
                    # simulate link failure
                    graph[r1].pop(r2, None)
                    graph[r2].pop(r1, None)
                    print(f"Link {r1}-{r2} removed (failure simulated).")
                else:
                    newcost = int(newcost)
                    if newcost < 0:
                        print("Error: Cost cannot be negative.")
                        continue
                    graph[r1][r2] = newcost
                    graph[r2][r1] = newcost
                    print(f"Link {r1}-{r2} updated with new cost {newcost}.")
                break
            except ValueError:
                print("Error: Cost must be numeric or 'fail'.")
        # recompute routing table for same source
        dist, prev = dijkstra(graph, source)
        table = build_routing_table(prev, source)
        display_routing_table(graph, source, dist, table, "UPDATED LINK STATE ROUTING TABLE")
    else:
        print("Please type 'yes' or 'no'.")

print("\nSimulation complete.")
