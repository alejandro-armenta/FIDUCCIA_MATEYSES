from draw import plot_floorplan_and_graphs
from collections import deque
import matplotlib.patches as patches

import matplotlib.pyplot as plt


import os
os.environ["QT_QPA_PLATFORM"] = "xcb"


def remove_transitive_edges(adj):

    # esto te imprime las keys

    for u in adj:
        print(u)


def build_constraint_graphs(blocks):

    nodes = list(blocks.keys()) + ['s', 't']

    hcg = {n: set() for n in nodes}
    vcg = {n: set() for n in nodes}

    for n in blocks:
        # print(n)
        hcg['s'].add(n)
        hcg[n].add('t')

        vcg['s'].add(n)
        vcg[n].add('t')

    for a, (x1_a, y1_a, x2_a, y2_a) in blocks.items():
        for b, (x1_b, y1_b, x2_b, y2_b) in blocks.items():

            if a == b:
                continue

            if x2_a <= x1_b:
                hcg[a].add(b)

            if y2_a <= y1_b:
                vcg[a].add(b)

    plot_floorplan_and_graphs(floorplan, hcg, vcg)

    remove_transitive_edges(hcg)


floorplan = {
    'a': (0, 2, 2, 3),
    'b': (2, 2, 3, 3),
    'c': (0, 0, 1, 2),
    'd': (1, 0, 2, 2),
    'e': (2, 0, 3, 2)
}

build_constraint_graphs(floorplan)
