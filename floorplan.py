from draw import plot_floorplan_and_graphs
from collections import deque
import matplotlib.patches as patches

import matplotlib.pyplot as plt

import os
os.environ["QT_QPA_PLATFORM"] = "xcb"


def remove_transitive_edges(adj):

    # esta copiando las connecciones que no son redundantes
    # solo copias las keys

    reduced = {i: set()for i in adj}

    for cell, cells_connected_to_cell in adj.items():

        print(cell)

        for other_cell in cells_connected_to_cell:

            print("\t", other_cell)

            is_redundant = False

            # esta iterando en la celula pivote
            # tienes que analizar a la celula y a la otra celula
            # ahora te pivoteas en la segunda

            queue = deque(u for u in cells_connected_to_cell if u != other_cell)

            visited = set()

            # a tiene conexion con e b esa coneccion es redundante

            while queue:

                a = queue.popleft()

                print("\t", queue, a, other_cell)

                if a == other_cell:
                    print("\t is_redundant")
                    is_redundant = True
                    break

                # esta buscando si no se llega de cell a other cell por otro camino

                if a not in visited:
                    visited.add(a)
                    queue.extend(adj[a])

            if not is_redundant:
                reduced[cell].add(other_cell)

    # es como una limpieza del grafo

    return reduced


def build_constraint_graphs(blocks):

    nodes = list(blocks.keys()) + ['s', 't']

    hcg = {n: set() for n in nodes}
    vcg = {n: set() for n in nodes}

    # estas son las connecciones externas
    for n in blocks:
        # print(n)
        hcg['s'].add(n)
        hcg[n].add('t')

        vcg['s'].add(n)
        vcg[n].add('t')

    # estas son las connecciones internas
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

    # se esparcieron los nodos hacia adelante
    # esto solo es limpia

    reduced_hcg = remove_transitive_edges(hcg)

    reduced_vcg = remove_transitive_edges(vcg)

    plot_floorplan_and_graphs(floorplan, reduced_hcg, reduced_vcg)


floorplan = {
    'a': (0, 2, 2, 3),
    'b': (2, 2.2, 3, 3),
    'c': (0, 0, 1, 2),
    'd': (1, 0, 2, 2),
    'e': (2, 0, 3, 2.2)
}

build_constraint_graphs(floorplan)
