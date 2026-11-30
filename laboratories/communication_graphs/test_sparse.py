import itertools
import unittest
from sparse_graph import aggregate


def partitions(n):
    if n == 0:
        yield ()
    else:
        for p in partitions(n-1):
            for k in range(max(p, default=-1)+2):
                yield p+(k,)


class SparseTests(unittest.TestCase):
    def test_all_four_vertex_partitions(self):
        pairs=list(itertools.permutations(range(4),2))
        ps=list(partitions(4))
        self.assertEqual(len(ps),15)
        for mask in range(4096):
            a=[[0]*4 for _ in range(4)]
            edges=[]
            for bit,(u,v) in enumerate(pairs):
                if mask>>bit&1:
                    a[u][v]=1
                    edges.append((u,v,1))
            for p in ps:
                q,roles=aggregate(dict(enumerate(p)),edges)
                expected={(s,t):sum(a[i][j] for i in range(4) for j in range(4) if p[i]==s and p[j]==t) for s in set(p) for t in set(p)}
                self.assertEqual(q,{k:v for k,v in expected.items() if v})
                self.assertEqual(sum(q.values()),len(edges))
                self.assertEqual(len(roles),4)

    def test_zero_duplicate_and_isolated(self):
        q,r=aggregate({'a':'X','b':'Y','c':'Z'}, [('a','b',0),('a','b',3),('b','a',0)])
        self.assertEqual(q,{('X','Y'):3,('Y','X'):0})
        self.assertEqual(r,{'a':'circle','b':'circle','c':'isolated'})

    def test_empty(self):
        self.assertEqual(aggregate({},[]),({},{}))

    def test_bad_edges(self):
        for e in [('a','b',1),('a','a',-1),('a','a',float('nan')),('a','a',True)]:
            with self.assertRaises(ValueError):
                aggregate({'a':0},[e])

    def test_relabel(self):
        q,r=aggregate({0:'X',1:'Y',2:'Z'},[(0,1,2),(2,1,5)])
        qq,rr=aggregate({'a':'X','b':'Y','c':'Z'},[('a','b',2),('c','b',5)])
        self.assertEqual(q,qq)
        self.assertEqual(list(r.values()),list(rr.values()))
        self.assertEqual(rr['b'],'rectangle')

if __name__=='__main__':
    unittest.main()
