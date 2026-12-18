from floorplanning.floorplan import build_constraint_graphs

from floorplanning.draw import plot_floorplan_and_graphs

from floorplanning.sequence import graphs_to_sequence_pair

floorplan = {
    'a': (0, 2, 2, 3),
    'b': (2, 2.2, 3, 3),
    'c': (0, 0, 1, 2),
    'd': (1, 0, 2, 2),
    'e': (2, 0, 3, 2.2)
}

reduced_hcg, reduced_vcg = build_constraint_graphs(floorplan)

plot_floorplan_and_graphs(floorplan, reduced_hcg, reduced_vcg)

graph_plus, graph_minus = graphs_to_sequence_pair(reduced_hcg, reduced_vcg)

print(graph_plus, graph_minus)
