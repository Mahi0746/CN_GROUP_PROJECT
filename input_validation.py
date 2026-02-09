# ---------------- Input Section with Validation ----------------
def get_graph_and_source():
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

    return graph, source
