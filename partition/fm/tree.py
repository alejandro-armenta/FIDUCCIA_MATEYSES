import numpy as np
from typing import Dict, Set, Optional, List


class cluster:

    cells: set[str]

    def __init__(self, cells):
        self.cells = cells

    # areas no pertenece a cluster
    def recalculate_area(self, areas):

        area = 0.0
        for c in self.cells:
            area += areas[c]

        return area

    def __str__(self):
        return f"{self.cells}"


class cluster_set:

    A: cluster
    B: cluster

    def __init__(self, A, B):
        self.A = cluster(A)
        self.B = cluster(B)

    def check_balance_criterion(self, areas, ratio_factor, area_a):

        area_v = 0.0

        area_max_v = 0.0

        values = list(areas.values())

        area_v = sum(values)

        area_max_v = max(values)

        min_area = ratio_factor * area_v - area_max_v

        max_area = ratio_factor * area_v + area_max_v

        return ((min_area) <= area_a and (area_a <= max_area))

    # el problema esta cuando es 11 {b,a,e}

    def recalculate_area_A(self, areas, ratio_factor):

        area_a = self.A.recalculate_area(areas)

        is_valid = self.check_balance_criterion(areas, ratio_factor, area_a)

        return is_valid, area_a

    def __str__(self):
        return f"A: {self.A}, B: {self.B}"


class node:

    partition: cluster_set

    children: List["node"]

    def __init__(self, partition):

        self.partition = cluster_set(partition["part_a"], partition["part_b"])

        self.children = []

    def add_node_to_children(self, partition):

        temp = node(partition)
        self.children.append(temp)

    def __str__(self):

        str = f"{self.partition}\n"

        for child in self.children:
            str += f"\t{child}"

        return str

    def get_best_child(self, areas, ratio_factor, optimal_area_a):

        is_valid_list = [False for c in self.children]

        children_areas = [0.0 for c in self.children]

        for i, child in enumerate(self.children):

            is_valid,  area_a = child.partition.recalculate_area_A(areas, ratio_factor)

            is_valid_list[i] = is_valid

            children_areas[i] = area_a

        if all(is_valid_list):

            diffs = [0.0 for c in children_areas]

            for i, area in enumerate(children_areas):

                diffs[i] = abs(area - optimal_area_a)

            indices = np.argmin(diffs)

            # print(indices)

            best_index = indices

            return self.children[best_index]


class tree:

    def __init__(self, partition):

        self.root = node(partition)
        self.locked_nodes = set()
        self.current = self.root

    def add_node_to_current(self, partition):
        self.current.add_node_to_children(partition)

    def make_new_current(self, areas, ratio_factor, optimal_area_a):
        best_child = self.current.get_best_child(areas, ratio_factor, optimal_area_a)
        self.current = best_child

    def __str__(self):

        str = "TREE ANALYSIS:\n//////////////////////////////////////////////\n"
        str += f"ROOT:\n{self.root}\nCURRENT:\n{self.current}"
        str += "//////////////////////////////////////////////"

        return str
