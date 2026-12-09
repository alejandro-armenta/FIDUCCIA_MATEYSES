
def calculate_cut_cost(graph, part_a, part_b) -> float:

    cut_weight = 0.0

    for u in part_a:
        for v, weight in graph.get(u, {}).items():
            if v in part_b:
                cut_weight += weight

    return cut_weight


sample_graph = {
    "a": {"b": 1, "e": 1, "f": 1},
    "b": {"a": 1, "e": 1, "f": 1},
    "c": {"d": 1, "g": 1, "h": 1, "f": 1},
    "d": {"c": 1, "g": 1, "h": 1},
    "e": {"a": 1, "b": 1, "f": 1},
    "f": {"a": 1, "b": 1, "e": 1, "c": 1},
    "g": {"c": 1, "d": 1, "h": 1},
    "h": {"c": 1, "d": 1, "g": 1}
}


part_a = {"a", "b", "c", "d"}
part_b = {"e", "f", "g", "h"}

a = calculate_cut_cost(sample_graph, part_a=part_a, part_b=part_b)


def compute_d(graph, part_a, part_b):

    d_values = {}

    for u in part_a:

        external = sum(w for v, w in graph.get(u, {}).items() if v in part_b)
        internal = sum(w for v, w in graph.get(u, {}).items() if v in part_a)

        d_values[u] = external - internal

        print(f"D({u})", external - internal)

    for u in part_b:

        external = sum(w for v, w in graph.get(u, {}).items() if v in part_a)
        internal = sum(w for v, w in graph.get(u, {}).items() if v in part_b)

        d_values[u] = external - internal

        print(f"D({u})", external - internal)

    return d_values


dict = compute_d(sample_graph, part_a, part_b)

for k, v in dict.items():
    print(k, v)


# tienes que encontrar el maximum gain
