from draw import plot_floorplan_and_graphs
from collections import deque
import os
os.environ["QT_QPA_PLATFORM"] = "xcb"


def remove_transitive_edges(adj):
    reduced = {i: set() for i in adj}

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

            # Check if blocks overlap along the perpendicular axis
            y_overlap = max(y1_a, y1_b) < min(y2_a, y2_b)
            x_overlap = max(x1_a, x1_b) < min(x2_a, x2_b)

            # HCG: 'a' is left of 'b' AND they overlap vertically
            if x2_a <= x1_b and y_overlap:
                hcg[a].add(b)

            # VCG: 'a' is below 'b' AND they overlap horizontally
            if y2_a <= y1_b and x_overlap:
                vcg[a].add(b)

    reduced_hcg = remove_transitive_edges(hcg)
    reduced_vcg = remove_transitive_edges(vcg)

    plot_floorplan_and_graphs(blocks, reduced_hcg, reduced_vcg)


floorplan = {
    'a': (0, 2, 2, 3),
    'b': (2, 2, 3, 3),
    'c': (0, 0, 1, 2),
    'd': (1, 0, 2, 2),
    'e': (2, 0, 3, 2)
}

build_constraint_graphs(floorplan)
