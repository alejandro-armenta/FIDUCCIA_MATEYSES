class kl:

    def __init__(this, graph, part_a, part_b):

        this.unswapped_a = part_a
        this.unswapped_b = part_b

        this.removed_a = this.unswapped_a
        this.removed_b = this.unswapped_b

        this.graph = graph

    def calculate_cut_cost(this):

        cut_weight = 0.0

        for u in this.unswapped_a:
            for v, weight in this.graph.get(u, {}).items():
                if v in this.unswapped_b:
                    cut_weight += weight

        return cut_weight

    def compute_d(this):

        d_values = {}

        for u in this.unswapped_a:

            external = sum(w for v, w in this.graph.get(u, {}).items() if v in this.unswapped_b)
            internal = sum(w for v, w in this.graph.get(u, {}).items() if v in this.unswapped_a)

            d_values[u] = external - internal

        for u in this.unswapped_b:

            external = sum(w for v, w in this.graph.get(
                u, {}).items() if v in this.unswapped_a)
            internal = sum(w for v, w in this.graph.get(
                u, {}).items() if v in this.unswapped_b)

            d_values[u] = external - internal

        return d_values

    def calculate_best_gain(this, d_values):

        best_gain = float(
            "-inf")
        best_pair = None

        for a in this.removed_a:
            # set_a:
            for b in this.removed_b:
                # set_b:

                a_dict = this.graph.get(a, {})

                w_ab = a_dict.get(b, 0.0)

                gain = d_values[a] + d_values[b] - 2.0 * w_ab

                print(f"({a}, {b})", gain)

                if gain > best_gain:
                    best_gain = gain
                    best_pair = (a, b)

        return best_gain, best_pair

    def swap_nodes(unswapped_a, a_max, unswapped_b, b_max):

        unswapped_a.remove(a_max)
        unswapped_a.add(b_max)

        unswapped_b.remove(b_max)
        unswapped_b.add(a_max)

    def remove_nodes():
        pass
