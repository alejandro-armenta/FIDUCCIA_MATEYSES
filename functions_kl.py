def calculate_cut_cost(graph, part_a, part_b) -> float:

    cut_weight = 0.0

    for u in part_a:
        for v, weight in graph.get(u, {}).items():
            if v in part_b:
                cut_weight += weight

    return cut_weight


# es hacer un compute_d con lockeo
def compute_d(graph, part_a, part_b):

    d_values = {}

    for u in part_a:

        external = sum(w for v, w in graph.get(u, {}).items() if v in part_b)
        internal = sum(w for v, w in graph.get(u, {}).items() if v in part_a)

        d_values[u] = external - internal

    for u in part_b:

        external = sum(w for v, w in graph.get(u, {}).items() if v in part_a)
        internal = sum(w for v, w in graph.get(u, {}).items() if v in part_b)

        d_values[u] = external - internal

    return d_values


def calculate_best_gain(graph, d_values, set_a, set_b):

    best_gain = float("-inf")
    best_pair = None

    for a in set_a:
        for b in set_b:

            a_dict = graph.get(a, {})

            w_ab = a_dict.get(b, 0.0)

            gain = d_values[a] + d_values[b] - 2.0 * w_ab

            # print(f"({a}, {b})", gain)

            if gain > best_gain:
                best_gain = gain
                best_pair = (a, b)

    return best_gain, best_pair


def swap_nodes(unswapped_a, a_max, unswapped_b, b_max):

    unswapped_a.remove(a_max)
    unswapped_a.add(b_max)

    unswapped_b.remove(b_max)
    unswapped_b.add(a_max)
