"""Chapter 10 typed multilayer examples and unit-aware checks."""
import unittest

from multilayer_labs import (Edge, bottleneck_rate, block, documented_chain,
    fictional_boston_delivery, independent_parallel_success, series_success,
    shared_dependency_success, store_forward_latency, supra_adjacency,
    time_respecting_path, walk_count)


class MultilayerTests(unittest.TestCase):
    def test_documented_chain_and_direction(self):
        nodes, edges = documented_chain()
        adjacency = supra_adjacency(nodes, edges, "modeled_data_path")
        self.assertEqual((len(adjacency), len(adjacency[0])), (4, 4))
        self.assertEqual(walk_count(adjacency, 0, 3, 3), 1)
        self.assertEqual(walk_count(adjacency, 3, 0, 3), 0)
        self.assertEqual(walk_count(adjacency, 0, 3, 2), 0)

    def test_relation_blocks_and_absent_entity_layer(self):
        obs = ("aircraft", "observation")
        rx = ("receiver", "observation")
        proc = ("decoder", "processing")
        comm = ("service", "communication")
        nodes = (obs, rx, proc, comm)
        edges = (Edge(obs, rx, "observed_broadcast", 1, "binary"),
                 Edge(rx, proc, "processing_input", 1, "binary"),
                 Edge(proc, comm, "synthetic_delivery", 1, "binary"))
        matrix = supra_adjacency(nodes, edges, "processing_input")
        self.assertEqual(block(matrix, [0, 1], [2, 3]), [[0, 0], [1, 0]])
        self.assertEqual(block(matrix, [2], [0, 1]), [[0, 0]])
        self.assertNotIn(("aircraft", "processing"), nodes)
        with self.assertRaises(ValueError):
            supra_adjacency(nodes, edges, "processing_input", "bit/s")
        with self.assertRaises(ValueError):
            supra_adjacency(nodes, edges + (Edge(obs, ("missing", "communication"), "processing_input", 1, "binary"),), "processing_input")

    def test_fictional_boston_layers_are_distinct(self):
        nodes, edges = fictional_boston_delivery()
        observation = supra_adjacency(nodes, edges, "observed_broadcast")
        delivery = supra_adjacency(nodes, edges, "synthetic_delivery")
        aircraft = nodes.index(("fictional aircraft", "observation"))
        endpoint = nodes.index(("fictional research endpoint", "processing"))
        self.assertEqual(sum(observation[aircraft]), 1)
        self.assertEqual(walk_count(delivery, aircraft, endpoint, 1), 0)
        self.assertEqual(walk_count(delivery, nodes.index(("research database", "processing")), endpoint, 2), 1)
        self.assertEqual(walk_count(delivery, nodes.index(("research database", "processing")), endpoint, 3), 1)
        # Same observation does not add any receiver-to-aircraft communication edge.
        self.assertEqual(observation[nodes.index(("Boston-area receiver", "observation"))][aircraft], 0)

    def test_latency_throughput_and_queue_arithmetic(self):
        links = ((0.12, 10_000_000), (0.12, 20_000_000), (0.01, 100_000_000))
        self.assertAlmostEqual(store_forward_latency(links, 1_000_000, 0.02), 0.43)
        self.assertAlmostEqual(store_forward_latency(links, 2_000_000, 0.02), 0.59)
        self.assertEqual(bottleneck_rate((10_000_000, 20_000_000, 100_000_000)), 10_000_000)
        self.assertEqual(20 * 0.25, 5)  # Little's law L=lambda*W; stated model inputs.
        with self.assertRaises(ValueError):
            store_forward_latency(((0.1, 0),), 100)

    def test_probability_assumptions_and_shared_dependency(self):
        self.assertAlmostEqual(series_success((0.99, 0.98, 0.995)), 0.965349)
        independent = independent_parallel_success((0.9, 0.8))
        self.assertAlmostEqual(independent, 0.98)
        self.assertAlmostEqual(shared_dependency_success(0.7, (0.9, 0.8)), 0.686)
        self.assertLess(shared_dependency_success(0.7, (0.9, 0.8)), independent)
        with self.assertRaises(ValueError):
            series_success((1.01,))

    def test_time_respecting_contacts(self):
        a, b, c, d = ((name, "communication") for name in "ABCD")
        edges = (Edge(a, b, "contact", 1, "binary", 10, 20),
                 Edge(b, c, "contact", 1, "binary", 20, 30),
                 Edge(c, d, "contact", 1, "binary", 40, 45))
        self.assertEqual(time_respecting_path(edges, a, d, 0), (a, b, c, d))
        self.assertIsNone(time_respecting_path(edges, a, d, 21))
        reversed_edges = tuple(Edge(e.target, e.source, e.relation, e.quantity, e.unit, e.start, e.end) for e in edges)
        self.assertIsNone(time_respecting_path(reversed_edges, a, d, 0))

    def test_edge_contracts(self):
        a, b = ("a", "communication"), ("b", "communication")
        with self.assertRaises(ValueError):
            Edge(a, b, "link", 1, "binary", 3, 3)
        with self.assertRaises(ValueError):
            Edge(a, b, "link", -1, "binary")
        with self.assertRaises(ValueError):
            supra_adjacency((a, b, a), (), "link")


if __name__ == "__main__":
    unittest.main(verbosity=2)
