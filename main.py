from input_validation import get_graph_and_source
from dijkstra_algo import dijkstra, build_routing_table
from display import display_routing_table
from simulate_changes import simulate_link_changes

def main():
    # Get graph and source
    graph, source = get_graph_and_source()

    # Initial Routing Table
    dist, prev = dijkstra(graph, source)
    table = build_routing_table(prev, source)
    display_routing_table(graph, source, dist, table, "INITIAL LINK STATE ROUTING TABLE")

    # Simulate changes/failures
    simulate_link_changes(graph, source)

    print("\nSimulation complete.")

if __name__ == "__main__":
    main()
w