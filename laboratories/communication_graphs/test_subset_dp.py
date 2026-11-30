import itertools
import random
import unittest
from subset_dp import optimize


def simulate(vertices, edges, order):
    a = set(edges)
    peak, work = len(a), 0
    for h in order:
        p = {u for u,v in a if v == h}
        q = {v for u,v in a if u == h}
        pairs = {(u,v) for u in p for v in q if u != v}
        work += len(pairs)
        a = {(u,v) for u,v in a if h not in (u,v)} | pairs
        peak = max(peak,len(a))
    return (peak,work), a


class Tests(unittest.TestCase):
    def test_exhaustive(self):
        v = tuple(range(4)); arcs = tuple(itertools.permutations(v,2)); count=0
        for mask in range(1 << len(arcs)):
            e = [a for i,a in enumerate(arcs) if mask >> i & 1]
            for keepmask in range(16):
                keep = {u for u in v if keepmask >> u & 1}
                objective, order, state = optimize(v,e,keep)
                best = min(simulate(v,e,o)[0] for o in itertools.permutations(set(v)-keep))
                self.assertEqual(objective,best)
                self.assertEqual(simulate(v,e,order),(best,{(u,w) for u,row in state.items() for w in row}))
                count+=1
        print('exhaustive graph/retention cases',count)

    def test_seeded(self):
        rng=random.Random(20261130)
        v=tuple(range(8)); keep={0,1}
        for j in range(100):
            e=[a for a in itertools.permutations(v,2) if rng.random()<(.15,.3,.5)[j%3]]
            obj,order,state=optimize(v,e,keep)
            best=min(simulate(v,e,o)[0] for o in itertools.permutations(range(2,8)))
            self.assertEqual(obj,best)
            self.assertEqual(simulate(v,e,order)[0],best)

    def test_invalid(self):
        for args in [([0,0],[],[]),([0],[],[1]),([0],[(0,0)],[]),([0],[(0,1)],[])]:
            with self.assertRaises(ValueError): optimize(*args)
        self.assertEqual(optimize([],[],[]),((0,0),(),{}))

if __name__=='__main__': unittest.main(verbosity=2)
