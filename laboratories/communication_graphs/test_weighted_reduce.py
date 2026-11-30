import itertools, random, unittest
from math import inf
from weighted_reduce import reduce_graph

def oracle(v,e):
    d={(a,b):0 if a==b else inf for a in v for b in v}
    for a,b,w in e: d[a,b]=min(d[a,b],w)
    for h in v:
        for a in v:
            for b in v: d[a,b]=min(d[a,b],d[a,h]+d[h,b])
    return d

def check(v,e,b,o):
    r=reduce_graph(v,e,b,o)
    d=oracle(v,e); q=oracle(b,[(u,t,w) for u,row in r.items() for t,w in row.items()])
    assert set(r)==set(b)
    assert all(d[k]==w for k,w in q.items())

class Tests(unittest.TestCase):
    def test_exhaustive(self):
        v=tuple(range(3)); arcs=list(itertools.permutations(v,2)); n=0
        for weights in itertools.product((None,0,1,3),repeat=6):
            e=[(*p,w) for p,w in zip(arcs,weights) if w is not None]
            for mask in range(8):
                b=tuple(u for u in v if mask>>u&1)
                for o in itertools.permutations(set(v)-set(b)):
                    check(v,e,b,o); n+=1
        print('exhaustive comparisons:',n)
    def test_random(self):
        rng=random.Random(20261130)
        for _ in range(500):
            v=tuple(range(rng.randrange(1,15))); e=[(rng.choice(v),rng.choice(v),rng.randrange(20)) for _ in range(rng.randrange(100))]; b=tuple(u for u in v if rng.randrange(2)); o=list(set(v)-set(b)); rng.shuffle(o); check(v,e,b,o)
    def test_fill_and_zero(self):
        r=reduce_graph(range(7),[(i,3,0) for i in range(3)]+[(3,i,2) for i in range(4,7)],(0,1,2,4,5,6),[3]); self.assertEqual(sum(map(len,r.values())),9); self.assertEqual(r[0][4],2)
    def test_invalid(self):
        with self.assertRaises(ValueError): reduce_graph([0,1],[(0,1,-1)],[0])
        with self.assertRaises(ValueError): reduce_graph([0,1],[],[0],[])
        with self.assertRaises(ValueError): reduce_graph([0],[],[1])
if __name__=='__main__': unittest.main(verbosity=2)
