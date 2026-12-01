"""Independent certificates for Chapter 9 teaching optimization methods."""
import itertools
import unittest

from optimization_labs import (assignment, bellman_ford, dijkstra,
    exhaustive_assignment, exhaustive_tree_cost, kruskal, max_flow,
    minimum_cut_capacity)


class OptimizationTests(unittest.TestCase):
    def test_shortest_paths_and_unreachable(self):
        arcs = [("BOS", "SFO", 9), ("BOS", "ORD", 3), ("ORD", "SFO", 5),
                ("BOS", "DEN", 6), ("DEN", "SFO", 3)]
        vertices = ("BOS", "ORD", "DEN", "SFO", "JFK")
        distance, paths = dijkstra(vertices, arcs, "BOS")
        self.assertEqual(distance, bellman_ford(vertices, arcs, "BOS"))
        self.assertEqual((distance["SFO"], paths["SFO"]), (8, ("BOS", "ORD", "SFO")))
        self.assertIsNone(paths["JFK"])
        with self.assertRaises(ValueError):
            dijkstra(("a", "b"), [("a", "b", -1)], "a")
        with self.assertRaises(ValueError):
            bellman_ford(("a", "b", "c"), [("a", "b", 1), ("b", "c", -2), ("c", "b", 0)], "a")

    def test_all_four_vertex_nonnegative_graphs(self):
        vertices = tuple(range(4))
        pairs = tuple(itertools.permutations(vertices, 2))
        # Every directed simple support; present arcs receive deterministic costs 0..2.
        for mask in range(1 << len(pairs)):
            arcs = [(u, v, (i * 7 + mask) % 3) for i, (u, v) in enumerate(pairs) if mask >> i & 1]
            for source in vertices:
                self.assertEqual(dijkstra(vertices, arcs, source)[0], bellman_ford(vertices, arcs, source), mask)

    def test_kruskal_and_exhaustive_tree_oracle(self):
        vertices = ("BOS", "ACK", "MVY", "HYA")
        edges = [("BOS", "ACK", 4), ("BOS", "MVY", 3), ("ACK", "MVY", 2),
                 ("ACK", "HYA", 1), ("MVY", "HYA", 5)]
        tree, cost = kruskal(vertices, edges)
        self.assertEqual(cost, 6)
        self.assertEqual(len(tree), len(vertices) - 1)
        self.assertEqual(cost, exhaustive_tree_cost(vertices, edges))
        forest, forest_cost = kruskal((0, 1, 2, 3), [(0, 1, 2), (2, 3, 1)])
        self.assertEqual((len(forest), forest_cost), (2, 3))

    def test_exhaustive_four_vertex_undirected_tree_costs(self):
        vertices = (0, 1, 2, 3)
        pairs = tuple(itertools.combinations(vertices, 2))
        for mask in range(1 << len(pairs)):
            edges = [(u, v, (i * 5 + mask) % 4) for i, (u, v) in enumerate(pairs) if mask >> i & 1]
            self.assertEqual(kruskal(vertices, edges)[1], exhaustive_tree_cost(vertices, edges), mask)

    def test_flow_conservation_cut_and_exhaustive_oracle(self):
        vertices = ("BOS", "ORD", "DEN", "SFO")
        arcs = [("BOS", "ORD", 4), ("BOS", "DEN", 3), ("ORD", "SFO", 3),
                ("DEN", "SFO", 4), ("ORD", "DEN", 1)]
        value, flow, side = max_flow(vertices, arcs, "BOS", "SFO")
        self.assertEqual(value, 7)
        self.assertEqual(value, minimum_cut_capacity(vertices, arcs, "BOS", "SFO"))
        self.assertEqual(value, sum(c for u, v, c in arcs if u in side and v not in side))
        for v in vertices[1:-1]:
            self.assertEqual(sum(f for (u, w), f in flow.items() if w == v),
                             sum(f for (w, z), f in flow.items() if w == v))
        with self.assertRaises(ValueError):
            max_flow(vertices, arcs + [("BOS", "ORD", 1)], "BOS", "SFO")

    def test_exhaustive_four_vertex_capacities(self):
        vertices = (0, 1, 2, 3)
        pairs = tuple(itertools.permutations(vertices, 2))
        for mask in range(1 << len(pairs)):
            arcs = [(u, v, (i + mask) % 3) for i, (u, v) in enumerate(pairs) if mask >> i & 1]
            value, _, side = max_flow(vertices, arcs, 0, 3)
            cut = sum(c for u, v, c in arcs if u in side and v not in side)
            self.assertEqual(value, cut, mask)
            self.assertEqual(value, minimum_cut_capacity(vertices, arcs, 0, 3), mask)

    def test_assignment_and_infeasibility(self):
        costs = ((2, 5, 4), (3, 2, 6), (4, 3, 1))
        self.assertEqual(assignment(costs), (5, (0, 1, 2)))
        self.assertEqual(assignment(costs), exhaustive_assignment(costs))
        self.assertIsNone(assignment(((1, None), (2, None))))
        self.assertIsNone(assignment(((1, None), (2, None))))
        self.assertEqual(assignment(((1, None), (None, 2))), exhaustive_assignment(((1, None), (None, 2))))

    def test_exhaustive_three_by_three_assignment_matrices(self):
        # Each cell is either unavailable or has one of two costs: 3^9 small cases.
        for code in range(3 ** 9):
            x, rows = code, []
            for _ in range(3):
                row = []
                for _ in range(3):
                    x, digit = divmod(x, 3)
                    row.append(None if digit == 0 else digit - 1)
                rows.append(tuple(row))
            matrix = tuple(rows)
            self.assertEqual(assignment(matrix), exhaustive_assignment(matrix), code)


if __name__ == "__main__":
    unittest.main(verbosity=2)
