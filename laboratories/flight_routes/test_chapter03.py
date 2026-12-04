"""Chapter 3 exact mathematical fixtures and pinned historical data checks."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
import unittest

from route_labs import DATA, adjacency, degrees, load_routes


def profile(vertices, edges):
    """Endpoint sums for one record per unordered nonloop edge."""
    k = dict.fromkeys(vertices, 0)
    s = dict.fromkeys(vertices, 0)
    for u, v, w in edges:
        for x in (u, v):
            k[x] += 1
            s[x] += w
    return k, s


def density(n, m, directed):
    if n < 2:
        return None
    return Fraction(m if directed else 2*m, n*(n-1))


class Chapter03Tests(unittest.TestCase):
    def test_directed_conservation_and_distribution(self):
        v = tuple(range(4))
        arcs = list(permutations(v, 2))
        for mask in range(4096):
            weights = {e: 1+(7*e[0]+3*e[1])%5
                       for k,e in enumerate(arcs) if mask >> k & 1}
            a = adjacency(weights,v)
            ko,ki,so,si = degrees(a,weights)
            m = len(weights)
            total = sum(weights.values())
            for i in v:
                self.assertEqual(ko[i],sum(u==i for u,w in weights))
                self.assertEqual(ki[i],sum(w==i for u,w in weights))
                self.assertEqual(so[i],sum(z for (u,w),z in weights.items() if u==i))
                self.assertEqual(si[i],sum(z for (u,w),z in weights.items() if w==i))
            self.assertEqual(sum(ko.values()),m)
            self.assertEqual(sum(ki.values()),m)
            self.assertEqual(sum(so.values()),total)
            self.assertEqual(sum(si.values()),total)
            for k in (ko,ki):
                counts = Counter(k.values())
                p = {d:Fraction(h,4) for d,h in counts.items()}
                self.assertEqual(sum(p.values()),1)
                mean = sum(d*f for d,f in p.items())
                self.assertEqual(mean,Fraction(m,4))
                self.assertEqual(mean/3,density(4,m,True))

    def test_undirected_density_and_strength(self):
        v = tuple(range(4))
        pairs = list(combinations(v,2))
        for mask in range(64):
            e = [(u,w,k%3) for k,(u,w) in enumerate(pairs) if mask >> k & 1]
            k,s = profile(v,e)
            self.assertEqual(sum(k.values()),2*len(e))
            self.assertEqual(sum(s.values()),2*sum(z for _,_,z in e))
            p = {d:Fraction(h,4) for d,h in Counter(k.values()).items()}
            self.assertEqual(sum(p.values()),1)
            mean = sum(d*f for d,f in p.items())
            self.assertEqual(mean,Fraction(2*len(e),4))
            self.assertEqual(mean/3,density(4,len(e),False))
            for c in (0,1,7):
                kk,ss = profile(v,[(u,w,c) for u,w,_ in e])
                self.assertEqual(kk,k)
                self.assertEqual(ss,{i:c*k[i] for i in v})

    def test_density_boundaries_and_presence(self):
        for n in (0,1):
            self.assertIsNone(density(n,0,True))
            self.assertIsNone(density(n,0,False))
        for n in range(2,9):
            for directed in (True,False):
                cap = n*(n-1) if directed else n*(n-1)//2
                self.assertEqual(density(n,0,directed),0)
                self.assertEqual(density(n,cap,directed),1)
        k,s = profile("ABC",[("A","B",0)])
        self.assertEqual(k,{"A":1,"B":1,"C":0})
        self.assertEqual(s,dict.fromkeys("ABC",0))
        self.assertEqual(density(3,1,False),Fraction(1,3))

    def test_weighted_fixture_and_exercises(self):
        e = [("A","B",100),("A","C",200),("B","C",50),("C","D",300)]
        k,s = profile("ABCD",e)
        self.assertEqual(list(k.values()),[2,2,3,1])
        self.assertEqual(list(s.values()),[300,150,550,300])
        self.assertEqual(sum(s.values()),1300)
        self.assertEqual(sum(z for _,_,z in e),650)
        self.assertEqual(density(4,4,False),Fraction(2,3))
        self.assertEqual(Counter(k.values()),{1:1,2:2,3:1})
        kk,ss = profile("ABCD",[(u,v,2*w) for u,v,w in e])
        self.assertEqual(kk,k)
        self.assertEqual(list(ss.values()),[600,300,1100,600])
        kk,ss = profile("ABCD",[x for x in e if x[:2]!=("B","C")])
        self.assertEqual(list(kk.values()),[2,1,2,1])
        self.assertEqual(list(ss.values()),[300,100,500,300])
        self.assertEqual(density(4,3,False),Fraction(1,2))

    def test_rectangular_observation_identities(self):
        for values in product(range(4),repeat=6):
            m = [values[i:i+2] for i in range(0,6,2)]
            b = [[int(x>0) for x in row] for row in m]
            sr = list(map(sum,m))
            sc = list(map(sum,zip(*m)))
            dr = list(map(sum,b))
            dc = list(map(sum,zip(*b)))
            self.assertEqual(sum(sr),sum(sc))
            self.assertEqual(sum(dr),sum(dc))
            self.assertTrue(0<=Fraction(sum(dr),6)<=1)
            sets = [{j for j,x in enumerate(row) if x} for row in b]
            for i,j in product(range(3),repeat=2):
                self.assertEqual(sum(x*y for x,y in zip(b[i],b[j])),
                                 len(sets[i]&sets[j]))

    def test_observation_example_and_denominator(self):
        m = [[8,4],[0,6],[2,0]]
        b = [[int(x>0) for x in row] for row in m]
        self.assertEqual(list(map(sum,b)),[2,1,1])
        self.assertEqual(list(map(sum,zip(*b))),[2,2])
        self.assertEqual(list(map(sum,m)),[12,6,2])
        self.assertEqual(list(map(sum,zip(*m))),[10,10])
        self.assertEqual(sum(map(sum,m)),20)
        self.assertEqual(Fraction(sum(map(sum,b)),6),Fraction(2,3))
        self.assertEqual([[sum(x*y for x,y in zip(r,s)) for s in b] for r in b],
                         [[2,1,1],[1,1,0],[1,0,1]])
        self.assertNotEqual(Fraction(10,20),Fraction(10,100))

    def test_core7_airport_strengths(self):
        codes,w = load_routes(DATA/"openflights-core7-raw.csv")
        ko,ki,so,si = degrees(adjacency(w,codes),w)
        self.assertEqual({codes[i]:x for i,x in so.items()},
                         {"BOS":25,"JFK":31,"ORD":29,"DEN":24,"SFO":32,"LAX":41,"SEA":28})
        self.assertEqual({codes[i]:x for i,x in si.items()},
                         {"BOS":25,"JFK":31,"ORD":30,"DEN":26,"SFO":30,"LAX":40,"SEA":28})
        self.assertEqual(set(ko.values()),{6})
        self.assertEqual(set(ki.values()),{6})
        self.assertEqual(len(w),42)
        self.assertEqual(sum(so.values()),210)
        self.assertEqual(sum(si.values()),210)
        self.assertEqual(density(len(codes),len(w),True),1)


if __name__ == "__main__":
    unittest.main()
