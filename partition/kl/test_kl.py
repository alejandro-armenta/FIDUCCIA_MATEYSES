import unittest

from partition.kl.functions_kl import kl


def make_undirected_graph(edges, all_nodes=None):
    """Helper to build a symmetric adjacency dictionary from edge tuples (u, v, weight)."""
    graph = {node: {} for node in (all_nodes or [])}
    for u, v, w in edges:
        graph.setdefault(u, {})[v] = float(w)
        graph.setdefault(v, {})[u] = float(w)
    return graph


class TestKernighanLin(unittest.TestCase):

    def assertValidBalancedPartition(self, graph, part_a, part_b):
        """Verifies that partitions are disjoint, cover all nodes, and are equal in size."""
        all_nodes = set(graph.keys())
        self.assertEqual(len(part_a), len(part_b), "Partitions must be equal in size.")
        self.assertEqual(part_a & part_b, set(), "Partitions must not overlap.")
        self.assertEqual(part_a | part_b, all_nodes, "Partitions must cover all graph nodes.")

    def test_textbook_8_node_graph(self):
        """Verifies the 8-node textbook example reduces cut cost from 9.0 to 1.0."""
        # Initial split in loop() takes first 4 keys {a, b, c, d} vs {e, f, g, h}
        nodes = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
        edges = [
            # Internal cluster 1: {a, b, e, f}
            ('a', 'b', 1), ('a', 'e', 1), ('a', 'f', 1),
            ('b', 'e', 1), ('b', 'f', 1), ('e', 'f', 1),
            # Internal cluster 2: {c, d, g, h}
            ('c', 'd', 1), ('c', 'g', 1), ('c', 'h', 1),
            ('d', 'g', 1), ('d', 'h', 1), ('g', 'h', 1),
            # Single bridge edge between clusters
            ('b', 'c', 1),
        ]
        graph = make_undirected_graph(edges, nodes)
        solver = kl(graph)
        cut_cost, part_a, part_b = solver.loop()

        self.assertValidBalancedPartition(graph, part_a, part_b)
        self.assertAlmostEqual(cut_cost, 1.0)
        self.assertIn(part_a, [{'a', 'b', 'e', 'f'}, {'c', 'd', 'g', 'h'}])

    def test_disconnected_components(self):
        """Two separate K3 triangles interleaved in initial split should separate cleanly with 0 cut."""
        # Initial split: {1, 2, 4} vs {3, 5, 6} -> 4 crossing edges initially
        nodes = [1, 2, 4, 3, 5, 6]
        edges = [
            # Triangle 1: {1, 2, 3}
            (1, 2, 1), (2, 3, 1), (1, 3, 1),
            # Triangle 2: {4, 5, 6}
            (4, 5, 1), (5, 6, 1), (4, 6, 1),
        ]
        graph = make_undirected_graph(edges, nodes)
        solver = kl(graph)
        cut_cost, part_a, part_b = solver.loop()

        self.assertValidBalancedPartition(graph, part_a, part_b)
        self.assertAlmostEqual(cut_cost, 0.0)
        self.assertIn(part_a, [{1, 2, 3}, {4, 5, 6}])

    def test_weighted_edges(self):
        """Heavy edges should stay internal even if it requires cutting multiple light edges."""
        # Initial split: {n1, n3} vs {n2, n4}
        # Heavy edges (weight 10): (n1, n2) and (n3, n4)
        # Light edges (weight 1): (n1, n3), (n2, n4), (n1, n4)
        nodes = ['n1', 'n3', 'n2', 'n4']
        edges = [
            ('n1', 'n2', 10.0),
            ('n3', 'n4', 10.0),
            ('n1', 'n3', 1.0),
            ('n2', 'n4', 1.0),
            ('n1', 'n4', 1.0),
        ]
        graph = make_undirected_graph(edges, nodes)
        solver = kl(graph)
        cut_cost, part_a, part_b = solver.loop()

        self.assertValidBalancedPartition(graph, part_a, part_b)
        # Optimal groups {n1, n2} and {n3, n4} cut only the 3 light edges (total weight = 3.0)
        self.assertAlmostEqual(cut_cost, 3.0)
        self.assertIn(part_a, [{'n1', 'n2'}, {'n3', 'n4'}])

    def test_already_optimal_partition(self):
        """If the initial split is already optimal, Pass 1 terminates immediately without changing sets."""
        nodes = ['a', 'b', 'c', 'd']
        edges = [
            ('a', 'b', 5.0),
            ('c', 'd', 5.0),
            ('b', 'c', 1.0),
        ]
        graph = make_undirected_graph(edges, nodes)
        solver = kl(graph)
        cut_cost, part_a, part_b = solver.loop()

        self.assertValidBalancedPartition(graph, part_a, part_b)
        self.assertAlmostEqual(cut_cost, 1.0)
        self.assertEqual(part_a, {'a', 'b'})
        self.assertEqual(part_b, {'c', 'd'})

    def test_isolated_vertices_no_edges(self):
        """A graph with vertices but zero edges should return 0.0 cut cost cleanly."""
        graph = {'u1': {}, 'u2': {}, 'u3': {}, 'u4': {}}
        solver = kl(graph)
        cut_cost, part_a, part_b = solver.loop()

        self.assertValidBalancedPartition(graph, part_a, part_b)
        self.assertAlmostEqual(cut_cost, 0.0)

    def test_odd_number_of_vertices_raises_error(self):
        """KL requires balanced 2-way partitions; odd vertex counts must raise ValueError."""
        graph = make_undirected_graph([(1, 2, 1), (2, 3, 1)], [1, 2, 3])
        solver = kl(graph)
        with self.assertRaises(ValueError):
            solver.loop()


if __name__ == '__main__':
    unittest.main()
