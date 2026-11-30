import unittest,itertools,random
from hierarchy import reduce,costs

def check(v,e,b,c):
    a,original,_=reduce(v,e,b)
    direct,_,_=reduce(v,e,c)
    second,_,_=reduce(b,[(u,t,w) for u,row in a.items() for t,(w,p) in row.items()],c)
    assert costs(direct)==costs(second)
    for graph,allowed in [(a,set(v)-set(b)),(direct,set(v)-set(c))]:
        for u,row in graph.items():
            for t,(w,p) in row.items():
                walk=[original[i] for i in p]
                assert walk[0][0]==u and walk[-1][1]==t
                assert all(x[1]==y[0] for x,y in zip(walk,walk[1:]))
                assert sum(x[2] for x in walk)==w
                assert all(x[1] in allowed for x in walk[:-1])
class Tests(unittest.TestCase):
    def test_exhaustive(self):
        v=list(range(3)); arcs=list(itertools.permutations(v,2)); n=0
        for weights in itertools.product((None,0,1,3),repeat=6):
            e=[(*p,w) for p,w in zip(arcs,weights) if w is not None]
            for levels in itertools.product(range(3),repeat=3):
                b=[u for u in v if levels[u]>=1]; c=[u for u in v if levels[u]==2]; check(v,e,b,c); n+=1
        print('hierarchy comparisons',n)
    def test_random(self):
        rng=random.Random(20261130)
        for _ in range(500):
            v=list(range(rng.randrange(1,12))); e=[(rng.choice(v),rng.choice(v),rng.randrange(10)) for _ in range(rng.randrange(60))]; b=[u for u in v if rng.randrange(2)]; c=[u for u in b if rng.randrange(2)]; check(v,e,b,c)
    def test_order(self):
        v=list(range(8)); e=[(0,3,1),(1,3,1),(2,3,1),(3,4,1),(3,5,1),(3,6,1),(4,7,1),(5,7,1),(6,7,1)]; b=[0,1,2,7]
        a,_,x=reduce(v,e,b,[3,4,5,6]); q,_,y=reduce(v,e,b); self.assertEqual(costs(a),costs(q)); self.assertLess(y['peak_edges'],x['peak_edges']); print('fixed',x,'greedy',y)
if __name__=='__main__': unittest.main(verbosity=2)
