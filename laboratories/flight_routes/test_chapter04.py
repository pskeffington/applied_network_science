"""Chapter 4 independent mathematical and historical-fixture regressions."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import inf
import json
import unittest

from route_labs import DATA, adjacency, bfs, brandes, load_routes, pair_oracle


def graph(vertices, edges, undirected=False):
    a = {v: set() for v in vertices}
    for u, v in edges:
        a[u].add(v)
        if undirected:
            a[v].add(u)
    return a


def explicit_oracle(a):
    """Floyd distances and enumeration of distance-decreasing shortest paths."""
    vertices = list(a)
    d = {i: {j: 0 if i == j else 1 if j in a[i] else inf
             for j in vertices} for i in vertices}
    for k in vertices:
        for i in vertices:
            for j in vertices:
                d[i][j] = min(d[i][j], d[i][k]+d[k][j])
    counts = {s: {} for s in vertices}
    b = dict.fromkeys(vertices, F(0))
    for s in vertices:
        for t in vertices:
            if d[s][t] == inf:
                continue
            if s == t:
                counts[s][t] = 1
                continue
            paths = []
            def visit(u, path):
                if u == t:
                    paths.append(path)
                    return
                for w in a[u]:
                    if d[w][t] == d[u][t]-1:
                        visit(w, path+(w,))
            visit(s, (s,))
            counts[s][t] = len(paths)
            assert paths
            for v in vertices:
                if v != s and v != t:
                    b[v] += F(sum(v in p[1:-1] for p in paths), len(paths))
    return {s: {t: x for t, x in row.items() if x != inf}
            for s, row in d.items()}, counts, b


def hop_scores(a, v):
    d = bfs(a, v)[0]
    n = len(a)
    if n < 2:
        return None, None
    h = sum((F(1, x) for u,x in d.items() if u != v), F(0))/(n-1)
    c = F(n-1, sum(d.values())) if len(d) == n else None
    return c, h


class Chapter04Tests(unittest.TestCase):
    def test_exhaustive_directed_path_counts_and_brandes(self):
        vertices = range(4)
        arcs = list(permutations(vertices, 2))
        for mask in range(4096):
            a = graph(vertices, (e for k,e in enumerate(arcs) if mask >> k & 1))
            d, counts, expected = explicit_oracle(a)
            self.assertEqual(brandes(a), expected, mask)
            for s in vertices:
                dist, sigma, pred, order = bfs(a, s)
                self.assertEqual(dist, d[s], (mask,s))
                self.assertEqual(sigma, counts[s], (mask,s))
                self.assertTrue(all(dist[v]+1 == dist[w]
                                    for w in order for v in pred[w]))
                c,h = hop_scores(a,s)
                self.assertTrue(0 <= h <= 1)
                if c is not None:
                    self.assertTrue(0 < c <= h <= 1)
                self.assertTrue(0 <= expected[s]/6 <= 1)

    def test_two_regional_clusters(self):
        a = graph("ABCDEFG", ["AB","AC","BC","CD","DE","EF","EG","FG"], True)
        d, counts, b = explicit_oracle(a)
        self.assertEqual([len(a[v]) for v in a], [2,2,3,2,3,2,2])
        self.assertEqual([b[v]/2 for v in a], [0,0,8,9,8,0,0])
        self.assertEqual([hop_scores(a,v)[0] for v in a],
                         [F(2,5),F(2,5),F(6,11),F(3,5),F(6,11),F(2,5),F(2,5)])
        self.assertEqual([hop_scores(a,v)[1] for v in a],
                         [F(5,9),F(5,9),F(25,36),F(2,3),F(25,36),F(5,9),F(5,9)])
        self.assertEqual(b["D"]/30, F(3,5))
        self.assertEqual(b["C"]/30, F(8,15))
        self.assertEqual(F(len(a["D"]),6), F(1,3))
        self.assertEqual(brandes(a), b)

    def test_tree_identity(self):
        v = range(5)
        cases = 0
        for e in combinations(combinations(v,2),4):
            a = graph(v,e,True)
            if len(bfs(a,0)[0]) != 5:
                continue
            cases += 1
            _,_,b = explicit_oracle(a)
            for removed in v:
                remain = set(v)-{removed}
                sizes = []
                while remain:
                    stack = [remain.pop()]
                    count = 0
                    while stack:
                        u = stack.pop()
                        count += 1
                        for w in a[u] & remain:
                            remain.remove(w)
                            stack.append(w)
                    sizes.append(count)
                self.assertEqual(b[removed]/2, sum(x*y for x,y in combinations(sizes,2)))
        self.assertEqual(cases,125)

    def test_disconnected_direction_and_small_domains(self):
        a = graph("ABCD", ["AB","BC"])
        self.assertEqual(hop_scores(a,"A"),(None,F(1,2)))
        self.assertEqual(hop_scores(a,"D"),(None,F(0)))
        reverse = graph("ABCD",["BA","CB"])
        self.assertEqual(hop_scores(reverse,"A"),(None,F(0)))
        self.assertEqual(hop_scores(a,"C"),(None,F(0)))
        self.assertEqual(hop_scores({"A":set()},"A"),(None,None))
        self.assertEqual(brandes({"A":set()}),{"A":F(0)})
        self.assertEqual(brandes(graph("AB",["AB"])),dict.fromkeys("AB",F(0)))

    def test_shortest_path_ties(self):
        a = graph("svwt", [("s","v"),("s","w"),("v","t"),("w","t")])
        d,c,b = explicit_oracle(a)
        self.assertEqual(c["s"]["t"],2)
        self.assertEqual(d["s"]["t"],d["s"]["v"]+d["v"]["t"])
        self.assertEqual(F(c["s"]["v"]*c["v"]["t"],c["s"]["t"]),F(1,2))
        self.assertEqual(b["v"],F(1,2))
        self.assertEqual(b["w"],F(1,2))
        self.assertEqual(brandes(a),b)

    def test_spectral_support_and_periodicity(self):
        a = graph(range(5),[(0,i) for i in range(1,5)],True)
        def apply(x):
            return [sum(x[j] for j in a[i]) for i in a]
        x = [2,1,1,1,1]
        self.assertEqual(apply(x),[2*z for z in x])
        y = [1,1,1,1,1]
        self.assertEqual(apply(y),[4,1,1,1,1])
        self.assertEqual(apply(apply(y)),[4]*5)
        # Two disjoint equal-radius components have independent principal vectors.
        a = graph(range(4),[(0,1),(2,3)],True)
        for x in ([1,1,0,0],[0,0,1,1]):
            self.assertEqual(apply(x),x)

    def test_pagerank_dangling_and_contraction(self):
        p = [[F(0),F(1)],[F(1,2),F(1,2)]]
        q = [F(1,2)]*2
        alpha = F(1,2)
        def update(x):
            return [alpha*sum(p[i][j]*x[i] for i in range(2))+(1-alpha)*q[j]
                    for j in range(2)]
        stationary = [F(2,5),F(3,5)]
        self.assertEqual(update(stationary),stationary)
        for i in range(11):
            for j in range(11):
                x,y = [F(i,10),F(10-i,10)],[F(j,10),F(10-j,10)]
                u,v = update(x),update(y)
                self.assertEqual(sum(u),1)
                self.assertTrue(all(z>0 for z in u))
                self.assertLessEqual(sum(abs(a-b) for a,b in zip(u,v)),
                                     alpha*sum(abs(a-b) for a,b in zip(x,y)))
        x = [F(1),F(0)]
        for _ in range(30):
            x = update(x)
        self.assertLess(sum(abs(a-b) for a,b in zip(x,stationary)),F(1,10**9))

    def test_regional17_exact_rankings(self):
        codes,weights = load_routes(DATA/"openflights-regional17-raw.csv")
        a = adjacency(weights,codes)
        d,c,b = explicit_oracle(a)
        self.assertEqual(brandes(a),b)
        self.assertEqual(pair_oracle(a),b)
        self.assertEqual((len(a),len(weights),sum(weights.values())),(17,112,358))
        self.assertTrue(all(len(row)==17 for row in d.values()))
        exact = {codes[v]:b[v] for v in a}
        self.assertEqual({k:exact[k] for k in ("BOS","LAX","ACK")},
                         {"BOS":F(119),"LAX":F(443,15),"ACK":F(16)})
        expected = json.loads((DATA/"openflights-regional17-metrics.json").read_text())
        ids = {code:v for v,code in codes.items()}
        for row in expected["ranking"]:
            code = row["airport"]
            self.assertEqual(len(a[ids[code]]),row["out"])
            self.assertAlmostEqual(float(exact[code]/240),row["betweenness"],places=12)


if __name__ == "__main__":
    unittest.main()
