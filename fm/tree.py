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


class cluster_set:

    A: cluster
    B: cluster

    def __init__(self, A, B):

        self.A = A
        self.B = B

    def check_balance_criterion(self, areas, ratio_factor, area_a):

        area_v = 0.0

        area_max_v = 0.0

        values = list(areas.values())

        area_v = sum(values)

        area_max_v = max(values)

        min_area = ratio_factor * area_v - area_max_v

        max_area = ratio_factor * area_v + area_max_v

        return area_a > min_area and area_a < max_area

    def recalculate_area_A(self, areas, ratio_factor):

        area_a = self.A.recalculate_area(areas)

        return self.check_balance_criterion(areas, ratio_factor, area_a)


class node:

    parent: Optional["node"]
    partition: cluster_set
    children: List["node"]

    def __init__(self, partition):

        self.parent = None

        self.partition = partition

        self.children = []

    def add_node(self, partition):

        temp = node(partition)

        self.children.append(temp)

    def __str__(self):

        str = f"A: {self.partition['part_a']} | B: {self.partition['part_b']}\n"

        for partition in self.children:

            str += f"\t{partition}"

        return str

    def recalculate_area_A_for_children(self, areas, ratio_factor):

        is_valid = [False for c in self.children]

        for i, child in enumerate(self.children):

            is_valid[i] = child.partition.recalculate_area_A(areas, ratio_factor)

        if all(is_valid):

            pass


class tree:

    def __init__(self, partition):
        self.root = node(partition)
        self.current: node = self.root

    def record_move(self, partition):
        self.current.add_node(partition)

    def __str__(self):
        return f"{self.root}"

    def check_balance_criterion(self):
        self.current.partition.recalculate_area_A(areas, ratio_factor)
