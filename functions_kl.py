import copy


class kl:

    def __init__(self, graph, part_a, part_b):

        self.unswapped_a = part_a
        self.unswapped_b = part_b

        self.removed_a = copy.deepcopy(self.unswapped_a)
        self.removed_b = copy.deepcopy(self.unswapped_b)

        self.graph = graph

        self.best_pair = None

        self.all_gains = []

    def __calculate_cut_cost(self):

        cut_weight = 0.0

        for u in self.unswapped_a:
            for v, weight in self.graph.get(u, {}).items():
                if v in self.unswapped_b:
                    cut_weight += weight

        return cut_weight

    def __compute_d(self):

        d_values = {}

        for u in self.unswapped_a:

            external = sum(w for v, w in self.graph.get(u, {}).items() if v in self.unswapped_b)
            internal = sum(w for v, w in self.graph.get(u, {}).items() if v in self.unswapped_a)

            d_values[u] = external - internal

        for u in self.unswapped_b:

            external = sum(w for v, w in self.graph.get(u, {}).items() if v in self.unswapped_a)
            internal = sum(w for v, w in self.graph.get(u, {}).items() if v in self.unswapped_b)

            d_values[u] = external - internal

        return d_values

    def __calculate_best_gain(self, d_values):

        best_gain = float("-inf")
        self.best_pair = None

        for a in self.removed_a:
            for b in self.removed_b:

                a_dict = self.graph.get(a, {})

                w_ab = a_dict.get(b, 0.0)

                gain = d_values[a] + d_values[b] - 2.0 * w_ab

                if gain > best_gain:
                    best_gain = gain
                    self.best_pair = (a, b)

        self.all_gains.append(best_gain)

    def __swap_and_remove_nodes(self):

        if (self.best_pair):

            a_max, b_max = self.best_pair

            self.unswapped_a.remove(a_max)
            self.unswapped_a.add(b_max)

            self.unswapped_b.remove(b_max)
            self.unswapped_b.add(a_max)

            self.removed_a.remove(a_max)
            self.removed_b.remove(b_max)

    def __str__(self):
        return f"Best Pair: {self.best_pair}\nOriginal:\n\t{self.unswapped_a}, {self.unswapped_b}\nRemoved:\n\t{self.removed_a}, {self.removed_b}"

    def loop(self):

        a = self.__calculate_cut_cost()

        print(a)

        self.all_gains = []

        while (self.removed_b and self.removed_a):

            d_values = self.__compute_d()

            self.__calculate_best_gain(d_values)

            self.__swap_and_remove_nodes()

            print(self)

        print(self.all_gains)

        # find the best move sequence

        cumulative_gain = 0.0

        for gain in self.all_gains:
            cumulative_gain += gain
            print(cumulative_gain)
