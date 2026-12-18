from floorplanning.draw import plot_floorplan_and_graphs
from collections import deque
import matplotlib.patches as patches

import matplotlib.pyplot as plt

import os
os.environ["QT_QPA_PLATFORM"] = "xcb"


def remove_transitive_edges(adj):

    reduced = {i: set()for i in adj}

    for cell, cells_connected_to_cell in adj.items():

        for other_cell in cells_connected_to_cell:

            is_redundant = False

            queue = deque(u for u in cells_connected_to_cell if u != other_cell)

            visited = set()

            while queue:

                a = queue.popleft()

                if a == other_cell:
                    is_redundant = True
                    break

                if a not in visited:
                    visited.add(a)
                    queue.extend(adj[a])

            if not is_redundant:
                reduced[cell].add(other_cell)

    return reduced


def build_constraint_graphs(blocks):

    nodes = list(blocks.keys()) + ['s', 't']

    hcg = {n: set() for n in nodes}
    vcg = {n: set() for n in nodes}

    for n in blocks:
        hcg['s'].add(n)
        hcg[n].add('t')

        vcg['s'].add(n)
        vcg[n].add('t')

    for a, (x1_a, y1_a, x2_a, y2_a) in blocks.items():
        for b, (x1_b, y1_b, x2_b, y2_b) in blocks.items():

            if a == b:
                continue

            y_overlap = ((y2_a - y1_b) > 0) and ((y1_a - y2_b) < 0)

            x_overlap = ((x2_a - x1_b) > 0) and ((x1_a - x2_b) < 0)

            if x2_a <= x1_b and y_overlap:
                hcg[a].add(b)

            if y2_a <= y1_b and x_overlap:
                vcg[a].add(b)

    reduced_hcg = remove_transitive_edges(hcg)

    reduced_vcg = remove_transitive_edges(vcg)

    return reduced_hcg, reduced_vcg
