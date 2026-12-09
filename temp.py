from typing import Dict, Set, Tuple, List

# Graph type: {node: {neighbor: edge_weight}}
Graph = Dict[int, Dict[int, float]]


def calculate_cut_size(graph: Graph, part_a: Set[int], part_b: Set[int]) -> float:
    """Computes the total weight of edges crossing between part_a and part_b."""
    cut_weight = 0.0
    for u in part_a:
        for v, weight in graph.get(u, {}).items():
            if v in part_b:
                cut_weight += weight
    return cut_weight


def compute_d_values(graph: Graph, part_a: Set[int], part_b: Set[int]) -> Dict[int, float]:
    """Computes D_v = E_v - I_v for every vertex in the graph."""
    d_values: Dict[int, float] = {}

    for u in part_a:
        external = sum(w for v, w in graph.get(u, {}).items() if v in part_b)
        internal = sum(w for v, w in graph.get(u, {}).items() if v in part_a)
        d_values[u] = external - internal

    for u in part_b:
        external = sum(w for v, w in graph.get(u, {}).items() if v in part_a)
        internal = sum(w for v, w in graph.get(u, {}).items() if v in part_b)
        d_values[u] = external - internal

    return d_values


def kernighan_lin(graph: Graph) -> Tuple[Set[int], Set[int], float]:
    """
    Partitions an undirected weighted graph into two equal-sized sets
    to minimize the cut weight between them.
    """
    nodes = list(graph.keys())
    if len(nodes) % 2 != 0:
        raise ValueError("Graph must have an even number of vertices (2n).")

    # 1. Initialization: arbitrary 50/50 split
    mid = len(nodes) // 2
    part_a = set(nodes[:mid])
    part_b = set(nodes[mid:])

    pass_num = 0
    while True:
        pass_num += 1
        # 2. Compute initial D-values for this pass
        d_values = compute_d_values(graph, part_a, part_b)

        unswapped_a = set(part_a)
        unswapped_b = set(part_b)

        swaps: List[Tuple[int, int]] = []
        gains: List[float] = []

        # 3. Greedy Pairing Loop (n iterations per pass)
        for _ in range(mid):
            best_gain = float("-inf")
            best_pair = None

            # Find unlocked pair (a, b) maximizing g = D_a + D_b - 2*w(a, b)
            for a in unswapped_a:
                for b in unswapped_b:
                    w_ab = graph.get(a, {}).get(b, 0.0)
                    gain = d_values[a] + d_values[b] - 2 * w_ab
                    if gain > best_gain:
                        best_gain = gain
                        best_pair = (a, b)

            a_max, b_max = best_pair
            swaps.append((a_max, b_max))
            gains.append(best_gain)

            # Lock the chosen vertices for the remainder of this pass
            unswapped_a.remove(a_max)
            unswapped_b.remove(b_max)

            # Update D-values for all remaining unlocked vertices
            for x in unswapped_a:
                w_xa = graph.get(x, {}).get(a_max, 0.0)
                w_xb = graph.get(x, {}).get(b_max, 0.0)
                d_values[x] += 2 * w_xa - 2 * w_xb

            for y in unswapped_b:
                w_yb = graph.get(y, {}).get(b_max, 0.0)
                w_ya = graph.get(y, {}).get(a_max, 0.0)
                d_values[y] += 2 * w_yb - 2 * w_ya

        # 4. Find prefix k that maximizes cumulative gain G_k
        max_cumulative_gain = float("-inf")
        best_k = -1
        current_sum = 0.0

        for k, g in enumerate(gains):
            current_sum += g
            if current_sum > max_cumulative_gain:
                max_cumulative_gain = current_sum
                best_k = k

        # 5. Commit optimal prefix if G_k > 0, otherwise terminate
        if max_cumulative_gain > 1e-9:  # Tolerance for floating-point math
            for i in range(best_k + 1):
                a_swap, b_swap = swaps[i]
                part_a.remove(a_swap)
                part_b.add(a_swap)
                part_b.remove(b_swap)
                part_a.add(b_swap)
            print(
                f"Pass {pass_num}: Committed {best_k + 1} swap(s), cut reduced by {max_cumulative_gain}")
        else:
            print(
                f"Pass {pass_num}: No positive gain found (max G_k = {max_cumulative_gain}). Terminating.")
            break

    final_cut = calculate_cut_size(graph, part_a, part_b)
    return part_a, part_b, final_cut


# --- Example Usage ---
if __name__ == "__main__":
    # Create an 8-node graph with two dense clusters: {0, 2, 4, 6} and {1, 3, 5, 7}
    # connected by a single bridge edge (0, 1).
    # Initial split {0, 1, 2, 3} vs {4, 5, 6, 7} mixes the clusters badly.
    edges = [
        # Cluster 1 (even nodes)
        (0, 2, 1), (0, 4, 1), (0, 6, 1),
        (2, 4, 1), (2, 6, 1), (4, 6, 1),
        # Cluster 2 (odd nodes)
        (1, 3, 1), (1, 5, 1), (1, 7, 1),
        (3, 5, 1), (3, 7, 1), (5, 7, 1),
        # Bridge between clusters
        (0, 1, 1)
    ]

    # Build symmetric adjacency dictionary
    sample_graph: Graph = {i: {} for i in range(8)}
    for u, v, w in edges:
        sample_graph[u][v] = w
        sample_graph[v][u] = w

    initial_a, initial_b = {0, 1, 2, 3}, {4, 5, 6, 7}
    print(
        f"Initial Cut Size: {calculate_cut_size(sample_graph, initial_a, initial_b)}\n")

    final_a, final_b, final_cut = kernighan_lin(sample_graph)

    print(f"\nFinal Partition A: {sorted(final_a)}")
    print(f"Final Partition B: {sorted(final_b)}")
    print(f"Final Cut Size:    {final_cut}")
