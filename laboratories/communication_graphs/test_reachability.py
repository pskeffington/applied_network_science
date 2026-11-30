import itertools
import random
import unittest
from reachability import adjacency, boundary_reduce, condense, reach, sector_relation


def partitions(n):
    if not n:
        yield ()
    else:
        for p in partitions(n-1):
            for s in range(max(p, default=-1)+2):
                yield p+(s,)


def oracle(adj):
    """Independent Boolean Warshall transitive closure, reflexive."""
    r = {(u,v): u == v or v in adj[u] for u in adj for v in adj}
    for k in adj:
        for i in adj:
            for j in adj:
                r[i,j] = r[i,j] or (r[i,k] and r[k,j])
    return r


def acyclic(adj):
    return all(u not in reach(adj,v) for u in adj for v in adj[u])


class ReductionTests(unittest.TestCase):
    def check_condensation(self, adj, truth, sectors=None):
        ids, reduced = condense(adj, sectors)
        self.assertEqual(set(ids), set(adj))
        paths = {c: reach(reduced,c) for c in reduced}
        for u,v in truth:
            self.assertEqual(ids[v] in paths[ids[u]],truth[u,v])
            if sectors is None:
                self.assertEqual(ids[u]==ids[v], truth[u,v] and truth[v,u])
            elif ids[u]==ids[v]:
                self.assertEqual(sectors[u],sectors[v])
        if sectors is None:
            self.assertTrue(acyclic(reduced))

    def check_boundary(self, adj, truth, sectors, terminals):
        reduced = boundary_reduce(adj,sectors,terminals)
        expected = set(terminals)
        for u,vs in adj.items():
            for v in vs:
                if sectors[u]!=sectors[v]:
                    expected.update((u,v))
        self.assertEqual(set(reduced),expected)
        for u in reduced:
            found=reach(reduced,u)
            self.assertEqual(found,{v for v in reduced if truth[u,v]})
        return len(reduced)**2

    def test_exhaustive(self):
        pairs=list(itertools.permutations(range(4),2))
        ps=list(partitions(4))
        self.assertEqual(len(set(ps)),15)
        bchecks=0
        for mask in range(4096):
            a=adjacency(range(4),(e for i,e in enumerate(pairs) if mask>>i&1))
            truth=oracle(a)
            self.check_condensation(a,truth)
            for p in ps:
                s=dict(enumerate(p))
                self.check_condensation(a,truth,s)
                bchecks+=self.check_boundary(a,truth,s,(0,3))
        print('exhaustive: global=4096; sector=61440; boundary=61440; boundary endpoint pairs=',bchecks,flush=True)

    def test_random(self):
        rng=random.Random(20261130)
        for _ in range(250):
            n=rng.randrange(1,16)
            a=adjacency(range(n),[(rng.randrange(n),rng.randrange(n)) for _ in range(rng.randrange(3*n+1))])
            s={v:rng.randrange(4) for v in a}
            truth=oracle(a)
            self.check_condensation(a,truth)
            self.check_condensation(a,truth,s)
            self.check_boundary(a,truth,s,(0,n-1))

    def test_false_quotient(self):
        a=adjacency('abcd',[('a','b'),('c','d')])
        s=dict(zip('abcd','ABBC'))
        rel=sector_relation(a,s)
        self.assertIn(('A','B'),rel)
        self.assertIn(('B','C'),rel)
        self.assertNotIn(('A','C'),rel)
        reduced=boundary_reduce(a,s)
        self.assertNotIn('d',reach(reduced,'a'))

    def test_boundary_fill_in(self):
        # 3 entries and 3 exits through one internal hub; shortcut fill-in.
        ins=[('i',i) for i in range(3)]
        outs=[('o',i) for i in range(3)]
        external=[('x',i) for i in range(6)]
        a=adjacency(ins+outs+external+['hub'],
                    list(zip(external[:3],ins))+[(u,'hub') for u in ins]
                    +[('hub',v) for v in outs]+list(zip(outs,external[3:])))
        s={v:('inner' if v in ins+outs or v=='hub' else 'outer') for v in a}
        b=boundary_reduce(a,s)
        self.assertLess(len(b),len(a))
        self.assertGreater(sum(map(len,b.values())),sum(map(len,a.values())))
        self.check_boundary(a,oracle(a),s,())

    def test_edge_cases(self):
        self.assertEqual(condense({}),({},{}))
        self.assertEqual(boundary_reduce({},{}),{})
        a=adjacency([None,'x'],[(None,'x'),('x',None),('x','x')])
        self.check_condensation(a,oracle(a))
        with self.assertRaises(ValueError): adjacency([0],[(0,1)])
        with self.assertRaises(ValueError): condense(a,{})
        with self.assertRaises(ValueError): boundary_reduce(a,{None:0,'x':0},['bad'])
        chain=adjacency(range(3000),[(i,i+1) for i in range(2999)])
        ids,b=condense(chain)
        self.assertEqual(len(b),3000)
        self.assertIn(ids[2999],reach(b,ids[0]))


if __name__=='__main__':
    unittest.main(verbosity=2)
