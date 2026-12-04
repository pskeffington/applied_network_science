"""Chapter 1 mathematical fixtures; finite checks, not theorem proofs."""
from itertools import combinations, product
import unittest


def transpose(a):
    return list(zip(*a))


def multiply(a, b):
    return [[sum(x * y for x, y in zip(row, col))
             for col in transpose(b)] for row in a]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


class Chapter01Tests(unittest.TestCase):
    def test_directed_degree_and_walks(self):
        n = 4
        arcs = [(i, j) for i in range(n) for j in range(n) if i != j]
        for mask in range(1 << len(arcs)):
            a = [[0] * n for _ in range(n)]
            for k, (i, j) in enumerate(arcs):
                a[i][j] = (mask >> k) & 1
            self.assertEqual(sum(map(sum, a)), mask.bit_count())
            self.assertEqual(sum(map(sum, transpose(a))), mask.bit_count())
            powers = identity(n)
            for length in range(5):
                for start in range(n):
                    counts = [0] * n
                    for suffix in product(range(n), repeat=length):
                        walk = (start,) + suffix
                        if all(a[u][v] for u, v in zip(walk, walk[1:])):
                            counts[walk[-1]] += 1
                    self.assertEqual(powers[start], counts, (mask, length, start))
                powers = multiply(powers, a)

    def test_chapter_route_fixture(self):
        a = [[0, 1, 1, 0], [0, 0, 1, 0], [1, 0, 0, 1], [0, 0, 0, 0]]
        w = [[0, 100, 200, 0], [0, 0, 80, 0], [150, 0, 0, 50], [0, 0, 0, 0]]
        self.assertEqual(list(map(sum, a)), [2, 1, 2, 0])
        self.assertEqual(list(map(sum, transpose(a))), [1, 1, 2, 1])
        self.assertEqual(multiply(a, a), [[1, 0, 1, 1], [1, 0, 0, 1],
                                          [0, 1, 1, 0], [0, 0, 0, 0]])
        self.assertEqual(list(map(sum, w)), [300, 80, 200, 0])
        self.assertEqual(list(map(sum, transpose(w))), [150, 100, 280, 50])
        self.assertEqual(sum(map(sum, w)), 580)

    def test_undirected_laplacian(self):
        n = 4
        possible = list(combinations(range(n), 2))
        for mask in range(1 << len(possible)):
            e = [edge for k, edge in enumerate(possible) if mask >> k & 1]
            a = [[int(tuple(sorted((i, j))) in e) for j in range(n)] for i in range(n)]
            d = [[-1 if i == u else 1 if i == v else 0 for u, v in e] for i in range(n)]
            lap = [[sum(x * y for x, y in zip(d[i], d[j])) for j in range(n)]
                   for i in range(n)]
            self.assertEqual(sum(map(sum, a)), 2 * len(e))
            self.assertEqual(lap, [[(sum(a[i]) if i == j else 0) - a[i][j]
                                    for j in range(n)] for i in range(n)])
            self.assertTrue(all(sum(row) == 0 for row in lap))
            for x in product((-1, 0, 1), repeat=n):
                energy = sum(x[i] * lap[i][j] * x[j] for i in range(n) for j in range(n))
                self.assertEqual(energy, sum((x[u] - x[v]) ** 2 for u, v in e))

    def test_bipartite_projections(self):
        for bits in product((0, 1), repeat=6):
            b = [list(bits[i:i+2]) for i in range(0, 6, 2)]
            for a in (b, transpose(b)):
                p = multiply(a, transpose(a))
                sets = [{i for i, x in enumerate(row) if x} for row in a]
                self.assertEqual(p, [[len(s & t) for t in sets] for s in sets])
        b = [[1, 1], [1, 0], [0, 1]]
        self.assertEqual(multiply(b, transpose(b)), [[2, 1, 1], [1, 1, 0], [1, 0, 1]])
        self.assertEqual(multiply(transpose(b), b), [[2, 1], [1, 2]])
        b[0][0] = 0
        self.assertEqual(multiply(b, transpose(b)), [[1, 0, 1], [0, 1, 0], [1, 0, 1]])

    def test_path_and_complete_graph(self):
        d = [[-1, 0], [1, -1], [0, 1]]
        lap = multiply(d, transpose(d))
        self.assertEqual(lap, [[1, -1, 0], [-1, 2, -1], [0, -1, 1]])
        for x in product((-1, 0, 1), repeat=3):
            self.assertEqual(all(sum(v * y for v, y in zip(row, x)) == 0 for row in lap),
                             x[0] == x[1] == x[2])
        for n in range(1, 9):
            a = [[int(i != j) for j in range(n)] for i in range(n)]
            self.assertEqual(multiply(a, a), [[n - 1 if i == j else n - 2
                                               for j in range(n)] for i in range(n)])

    def test_multigraph_counterexample(self):
        binary = [[0, 1], [0, 0]]
        multiplicity = [[0, 2], [0, 0]]
        self.assertNotEqual(binary[0][1], multiplicity[0][1])
        self.assertEqual(sum(binary[0]), 1)
        self.assertEqual(sum(multiplicity[0]), 2)


if __name__ == "__main__":
    unittest.main()
