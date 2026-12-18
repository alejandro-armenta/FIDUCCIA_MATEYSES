from collections import deque
import heapq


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

            y_overlap = ((y2_a - y1_b) > 0) and ((y1_a - y2_b) < 0)
            x_overlap = ((x2_a - x1_b) > 0) and ((x1_a - x2_b) < 0)

            if x2_a <= x1_b and y_overlap:
                hcg[a].add(b)

            if y2_a <= y1_b and x_overlap:
                vcg[a].add(b)

    reduced_hcg = remove_transitive_edges(hcg)
    reduced_vcg = remove_transitive_edges(vcg)

    return reduced_hcg, reduced_vcg


def topological_sort(adj):
    """Returns a deterministic topological ordering of a DAG using a min-heap."""
    in_degree = {u: 0 for u in adj}
    for u in adj:
        for v in adj[u]:
            in_degree[v] += 1

    # Use a min-heap so ties are broken alphabetically
    heap = [u for u, deg in in_degree.items() if deg == 0]
    heapq.heapify(heap)

    order = []
    while heap:
        u = heapq.heappop(heap)
        order.append(u)
        for v in adj[u]:
            in_degree[v] -= 1
            if in_degree[v] == 0:
                heapq.heappush(heap, v)

    if len(order) != len(adj):
        raise ValueError('Cycle detected: constraint graphs are inconsistent.')

    return order


def graphs_to_sequence_pair(hcg, vcg):
    """
      Converts reduced HCG and VCG dictionaries into a Sequence Pair (S_plus, S_minus).
      Ignores boundary nodes 's' and 't'.
      """
    blocks = [n for n in hcg if n not in ('s', 't')]

    graph_plus = {b: set() for b in blocks}
    graph_minus = {b: set() for b in blocks}

    # 1. HCG edges (u is left of v): u comes before v in BOTH S+ and S-
    for u in blocks:
        for v in hcg[u]:
            if v in ('s', 't'):
                continue
            graph_plus[u].add(v)
            graph_minus[u].add(v)

    # 2. VCG edges (u is below v): v comes before u in S+, u comes before v in S-
    for u in blocks:
        for v in vcg[u]:
            if v in ('s', 't'):
                continue
            graph_plus[v].add(u)  # Reversed for S+
            graph_minus[u].add(v)  # Same direction for S-

    s_plus = topological_sort(graph_plus)
    s_minus = topological_sort(graph_minus)

    return s_plus, s_minus


if __name__ == '__main__':

    floorplan = {
        'a': (0, 2, 2, 3),
        'b': (2, 2.2, 3, 3),
        'c': (0, 0, 1, 2),
        'd': (1, 0, 2, 2),
        'e': (2, 0, 3, 2.2),
    }

    reduced_hcg, reduced_vcg = build_constraint_graphs(floorplan)
    s_plus, s_minus = graphs_to_sequence_pair(reduced_hcg, reduced_vcg)

    print('S+:', f"<{''.join(s_plus)}>")
    print('S-:', f"<{''.join(s_minus)}>")
