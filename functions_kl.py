import copy
import numpy as np


class kl:

    def initialize_top_bottom(self, part_a, part_b):

        self.a_d = copy.deepcopy(part_a)
        self.b_d = copy.deepcopy(part_b)

        self.a_removed = copy.deepcopy(self.a_d)
        self.b_removed = copy.deepcopy(self.b_d)

        self.a_original = copy.deepcopy(self.a_d)
        self.b_original = copy.deepcopy(self.b_d)

        self.best_pair = None

        self.all_gains = []

        self.all_swaps = []

    def __init__(self, graph):
        self.graph = graph

    def __calculate_cut_cost(self):

        cut_weight = 0.0

        for u in self.a_original:
            for v, weight in self.graph.get(u, {}).items():
                if v in self.b_original:
                    cut_weight += weight

        return cut_weight

    def __compute_d(self):

        d_values = {}

        for u in self.a_d:

            external = sum(w for v, w in self.graph.get(u, {}).items() if v in self.b_d)
            internal = sum(w for v, w in self.graph.get(u, {}).items() if v in self.a_d)

            d_values[u] = external - internal

        for u in self.b_d:

            external = sum(w for v, w in self.graph.get(u, {}).items() if v in self.a_d)
            internal = sum(w for v, w in self.graph.get(u, {}).items() if v in self.b_d)

            d_values[u] = external - internal

        return d_values

    def __calculate_best_gain(self, d_values):

        best_gain = float("-inf")
        self.best_pair = None

        for a in self.a_removed:
            for b in self.b_removed:

                a_dict = self.graph.get(a, {})

                w_ab = a_dict.get(b, 0.0)

                gain = d_values[a] + d_values[b] - 2.0 * w_ab

                if gain > best_gain:
                    best_gain = gain
                    self.best_pair = (a, b)

        self.all_gains.append(best_gain)
        self.all_swaps.append(self.best_pair)

    def swap(self, set_a, a, set_b, b):
        set_a.remove(a)
        set_a.add(b)

        set_b.remove(b)
        set_b.add(a)

    def __swap_and_remove_nodes(self):

        if (self.best_pair):

            a_max, b_max = self.best_pair

            self.swap(self.a_d, a_max, self.b_d, b_max)

            self.a_removed.remove(a_max)
            self.b_removed.remove(b_max)

    def __str__(self):
        return f"Best Pair: {self.best_pair}\nOriginal:\n\t{self.a_d}, {self.b_d}\nRemoved:\n\t{self.a_removed}, {self.b_removed}"

    def loop(self):

        nodes = list(self.graph.keys())

        if (len(nodes) % 2 != 0):
            raise ValueError("Graph must have an even number of vertices.")

        mid = len(nodes) // 2

        self.a_original = set(nodes[:mid])
        self.b_original = set(nodes[mid:])

        # print(self.a_original, self.b_original)

        while True:

            self.initialize_top_bottom(self.a_original, self.b_original)

            while (self.b_removed and self.a_removed):

                d_values = self.__compute_d()

                self.__calculate_best_gain(d_values)

                self.__swap_and_remove_nodes()

            cumulative_gain = 0.0

            cumulative_gain_list = []

            for gain in self.all_gains:
                cumulative_gain += gain
                cumulative_gain_list.append(cumulative_gain)

            # print("cumulative gain list:", cumulative_gain_list)

            max_index = np.argmax(cumulative_gain_list)

            # print("max index:", max_index)

            if cumulative_gain_list[max_index] > 1e-9:

                for j in range(0, max_index + 1):

                    a, b = self.all_swaps[j]

                    self.swap(self.a_original, a, self.b_original, b)

                # print("set:", self.a_original, self.b_original)

            else:
                # print("terminating algorithm", cumulative_gain_list[max_index])
                break

        final_cut = self.__calculate_cut_cost()

        return final_cut, self.a_original, self.b_original
