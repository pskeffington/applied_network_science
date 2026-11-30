"""Synthetic sector graph tests; Python standard library only."""
import itertools
import unittest


def classify(incoming, outgoing):
    i, o = set(incoming), set(outgoing)
    if not i and not o:
        return 'isolated'
    if len(i) > 1 and len(o) > 1:
        return 'hexagon'
    if len(i) > 1:
        return 'rectangle'
    if len(o) > 1:
        return 'diamond'
    if len(i | o) == 1:
        return 'circle'
    return 'bridge'


def quotient(a, sectors):
    k = max(sectors) + 1
    q = [[0]*k for _ in range(k)]
    for i, row in enumerate(a):
        for j, w in enumerate(row):
            q[sectors[i]][sectors[j]] += w
    return q


def reachable(a, s, t):
    seen, todo = {s}, [s]
    while todo:
        u = todo.pop()
        for v, w in enumerate(a[u]):
            if w and v not in seen:
                seen.add(v)
                todo.append(v)
    return t in seen


def equitable(a, sectors):
    k = max(sectors)+1
    profiles = [[sum(w for j,w in enumerate(row) if sectors[j]==b) for b in range(k)] for row in a]
    return all(profiles[i]==profiles[j] for i in range(len(a)) for j in range(len(a)) if sectors[i]==sectors[j])


class GraphTests(unittest.TestCase):
    def test_roles(self):
        cases = [([], [], 'isolated'), ([0,0], [], 'circle'), ([0,1], [], 'rectangle'), ([], [0,1], 'diamond'), ([0,1], [1,2], 'hexagon'), ([0], [1], 'bridge'), ([0], [0], 'circle')]
        for i,o,want in cases:
            self.assertEqual(classify(i,o), want)

    def test_exhaustive(self):
        n=4
        edges=list(itertools.permutations(range(n),2))
        for bits in range(1<<len(edges)):
            a=[[0]*n for _ in range(n)]
            for bit,(i,j) in enumerate(edges):
                a[i][j]=(bits>>bit)&1
            for s in [(0,0,1,1),(0,1,1,1),(0,1,2,3)]:
                q=quotient(a,s)
                self.assertEqual(sum(map(sum,a)),sum(map(sum,q)))
                for i in range(n):
                    for j in range(n):
                        if reachable(a,i,j):
                            self.assertTrue(reachable(q,s[i],s[j]))
                if equitable(a,s):
                    sizes=[s.count(b) for b in range(len(q))]
                    for i in range(n):
                        for b in range(len(q)):
                            self.assertEqual(sum(a[i][j] for j in range(n) if s[j]==b)*sizes[s[i]],q[s[i]][b])

    def test_false_quotient_path(self):
        a=[[0,1,0,0],[0,0,0,0],[0,0,0,1],[0,0,0,0]]
        s=(0,1,1,2)
        self.assertTrue(reachable(quotient(a,s),0,2))
        self.assertFalse(reachable(a,0,3))
        self.assertFalse(equitable(a,s))

    def test_weighted(self):
        a=[[0,2,3],[0,0,7],[4,0,0]]
        self.assertEqual(quotient(a,(0,0,1)),[[2,10],[4,0]])


if __name__=='__main__':
    unittest.main(verbosity=2)
