import unittest, random, itertools
from persistent import Reduction, compare

def oracle(v,e,keep):
    a={u:{} for u in v}
    for u,t,w in e: a[u][t]=min(a[u].get(t,float('inf')),w)
    out={u:{} for u in keep}
    for u in keep:
        stack=[(u,0,{u})]
        while stack:
            x,c,seen=stack.pop()
            for y,w in a[x].items():
                if y in seen: continue
                if y in keep: out[u][y]=min(out[u].get(y,float('inf')),c+w)
                else: stack.append((y,c+w,seen|{y}))
    return out

class Tests(unittest.TestCase):
    def test_staged(self):
        v=range(3); arcs=list(itertools.permutations(v,2)); count=0
        for ws in itertools.product((None,0,1),repeat=6):
            e=[(*p,w) for p,w in zip(arcs,ws) if w is not None]
            for levels in itertools.product(range(3),repeat=3):
                b={u for u in v if levels[u]>0}; c={u for u in v if levels[u]>1}
                g=Reduction(v,e).stage(b).stage(c)
                self.assertEqual(g.costs(),oracle(v,e,c))
                for u,row in g.a.items():
                    for t,(w,r) in row.items():
                        path=[g.records[k] for k in g.expand(r)]
                        self.assertEqual((path[0][0],path[-1][1]),(u,t))
                        self.assertEqual(sum(x[2] for x in path),w)
                        self.assertTrue(all(x[1]==y[0] for x,y in zip(path,path[1:])))
                        self.assertTrue(all(x[1] not in c for x in path[:-1]))
                count+=1
        print('staged cases',count)
    def test_orders(self):
        rng=random.Random(20261130); misses=0; peak_misses=0; witness=None
        for _ in range(500):
            v=list(range(7)); e=[(u,t,1) for u,t in itertools.permutations(v,2) if rng.random()<.27]; keep={0,1}
            g,b=compare(v,e,keep)
            self.assertGreaterEqual(g,b)
            misses+=g>b; peak_misses+=g[0]>b[0]
            if g[0]>b[0] and witness is None: witness=(e,g,b)
        print('order cases 500; lexicographic misses',misses,'peak misses',peak_misses,'counterexample',witness)
    def test_invalid(self):
        with self.assertRaises(ValueError): Reduction([0],[(0,0,-1)])
        with self.assertRaises(ValueError): Reduction([0],[]).stage([1])
        with self.assertRaises(ValueError): Reduction([0,1],[]).stage([0],[])
if __name__=='__main__': unittest.main(verbosity=2)
