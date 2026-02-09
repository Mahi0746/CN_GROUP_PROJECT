from dijkstra_algo import dijkstra, build_routing_table
from display import display_routing_table

# ---------------- Simulate Link Cost Changes or Failures ----------------
def simulate_link_changes(graph, source):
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
