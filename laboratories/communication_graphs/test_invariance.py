"""CG-03: exhaustive small-graph and metamorphic tests of committed aggregate."""
import itertools
import random
import unittest
from collections import Counter
from sparse_graph import aggregate


VERTICES = tuple(range(4))
PAIRS = tuple(itertools.permutations(VERTICES, 2))
PERMS = tuple(itertools.permutations(VERTICES))


def partitions(n):
    # Restricted-growth strings enumerate each unlabeled set partition once.
    if n == 0:
        yield ()
    else:
        for p in partitions(n - 1):
            for label in range(max(p, default=-1) + 2):
                yield p + (label,)


def graphs():
    for mask in range(1 << len(PAIRS)):
        yield [(u, v, 1) for bit, (u, v) in enumerate(PAIRS) if mask & (1 << bit)]


def role_oracle(ni, no, nu):
    # Independent disjoint truth table; 2 represents two or more sectors.
    key = min(ni, 2), min(no, 2), min(nu, 2)
    return {(0, 0, 0): 'isolated', (0, 1, 1): 'circle',
            (1, 0, 1): 'circle', (1, 1, 1): 'circle',
            (1, 1, 2): 'bridge', (2, 0, 2): 'rectangle',
            (2, 1, 2): 'rectangle', (0, 2, 2): 'diamond',
            (1, 2, 2): 'diamond', (2, 2, 2): 'hexagon'}[key]


def oracle(sectors, edges):
    # Presence from endpoint incidence, independent of weight or edge ordering.
    presence = {(u, v) for u, v, _ in edges}
    labels = set(sectors.values())
    roles = {}
    for v in sectors:
        i = {s for s in labels if any(t == v and sectors[u] == s for u, t in presence)}
        o = {s for s in labels if any(u == v and sectors[t] == s for u, t in presence)}
        roles[v] = role_oracle(len(i), len(o), len(i | o))
    return roles


class InvarianceTests(unittest.TestCase):
    def test_all_roles(self):
        ps = list(partitions(4))
        self.assertEqual(len(set(ps)), 15)
        counts = Counter()
        for edges in graphs():
            for p in ps:
                sectors = dict(enumerate(p))
                _, roles = aggregate(sectors, edges)
                self.assertEqual(roles, oracle(sectors, edges))
                counts.update(roles.values())
        self.assertEqual(sum(counts.values()), 245760)
        self.assertEqual(set(counts), {'isolated', 'circle', 'rectangle', 'diamond', 'hexagon', 'bridge'})
        print('CG03 role counts:', dict(sorted(counts.items())), flush=True)

    def test_all_vertex_permutations(self):
        cases = 0
        for edges in graphs():
            for p in partitions(4):
                sectors = dict(enumerate(p))
                q, roles = aggregate(sectors, edges)
                # Simultaneously rename sectors to tuple identifiers.
                tau = {s: ('sector', -s) for s in set(p)}
                want_q = {(tau[a], tau[b]): w for (a, b), w in q.items()}
                for perm in PERMS:
                    renamed = {perm[u]: tau[sectors[u]] for u in reversed(VERTICES)}
                    moved = [(perm[u], perm[v], w) for u, v, w in reversed(edges)]
                    new_q, new_roles = aggregate(renamed, moved)
                    self.assertEqual(new_q, want_q)
                    self.assertEqual(new_roles, {perm[u]: r for u, r in roles.items()})
                    cases += 1
        self.assertEqual(cases, 1474560)
        print('CG03 combined relabeling comparisons:', cases, flush=True)

    def test_all_sector_permutations(self):
        # Each partition and all bijections of its labels, on a weighted fixture.
        edges = [(0, 0, 0), (0, 1, 5), (0, 1, 7), (1, 2, 0), (2, 0, 3), (3, 1, 1)]
        count = 0
        for p in partitions(4):
            sectors = dict(enumerate(p))
            q, roles = aggregate(sectors, edges)
            for labels in itertools.permutations(sorted(set(p))):
                tau = dict(zip(sorted(set(p)), labels))
                new_q, new_roles = aggregate({v: tau[s] for v, s in sectors.items()}, edges)
                self.assertEqual(new_q, {(tau[a], tau[b]): w for (a, b), w in q.items()})
                self.assertEqual(new_roles, roles)
                count += 1
        self.assertEqual(count, 75)

    def test_seeded_weighted_records(self):
        rng = random.Random(20261130)
        for _ in range(500):
            n = rng.randrange(1, 13)
            sectors = {i: rng.randrange(4) for i in range(n)}
            edges = [(rng.randrange(n), rng.randrange(n), rng.randrange(20)) for _ in range(rng.randrange(80))]
            q, roles = aggregate(sectors, edges)
            self.assertEqual(roles, oracle(sectors, edges))
            expected = {(a,b): sum(w for u,v,w in edges if sectors[u]==a and sectors[v]==b)
                        for a,b in {(sectors[u], sectors[v]) for u,v,w in edges}}
            self.assertEqual(q, expected)
            self.assertEqual(sum(q.values()), sum(w for _,_,w in edges))
            rng.shuffle(edges)
            self.assertEqual(aggregate(sectors, edges), (q, roles))

    def test_repartition_counterexample(self):
        edges = [(0, 2, 1), (1, 2, 1)]
        _, before = aggregate({0:'A', 1:'A', 2:'B'}, edges)
        _, after = aggregate({0:'A', 1:'C', 2:'B'}, edges)
        self.assertEqual(before[2], 'circle')
        self.assertEqual(after[2], 'rectangle')


if __name__ == '__main__':
    unittest.main(verbosity=2)
