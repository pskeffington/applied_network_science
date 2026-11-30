import itertools
import math
import random
import unittest
from collections import Counter
from fractions import Fraction
from polygon_glyph import glyph, incoming_profile, polygon_possible, sector_fractions


def partitions(n):
    if not n:
        yield ()
    else:
        for p in partitions(n-1):
            for s in range(max(p, default=-1)+2):
                yield p+(s,)


class PolygonTests(unittest.TestCase):
    def test_exhaustive_profiles(self):
        pairs = list(itertools.permutations(range(4), 2))
        ps = list(partitions(4))
        comparisons = 0
        for mask in range(1<<len(pairs)):
            e = [(u,v,0) for i,(u,v) in enumerate(pairs) if mask>>i&1]
            for p in ps:
                s = dict(enumerate(p))
                for v in s:
                    want = tuple(u for u in s if any(a==u and b==v for a,b,_ in e))
                    sources, counts = incoming_profile(s,e,v)
                    self.assertEqual(sources, want)
                    self.assertEqual(counts, dict(Counter(p[u] for u in want)))
                    self.assertEqual(sum(counts.values()), len(sources))
                    comparisons += 1
        self.assertEqual(comparisons,245760)

    def test_geometry(self):
        for d in range(1025):
            g = glyph(range(d))
            self.assertEqual(g['degree'], d)
            if d > 24:
                self.assertEqual(g['mode'], 'aggregate')
                self.assertFalse(g['ports'])
                continue
            self.assertEqual(g['mode'], 'polygon' if d>=3 else 'circle')
            self.assertEqual(tuple(u for u,_ in g['ports']), tuple(range(d)))
            points = [xy for _,xy in g['ports']]
            self.assertTrue(all(math.isfinite(z) for xy in points for z in xy))
            for a,b in itertools.combinations(points,2):
                self.assertGreaterEqual(math.dist(a,b), 12-1e-9)
            if d>=3:
                p = g['corners']
                self.assertEqual(len(set(p)),d)
                ell = 96*math.sin(math.pi/d)
                for i,(x,y) in enumerate(p):
                    xx,yy = p[(i+1)%d]
                    self.assertAlmostEqual(math.hypot(x,y),48,places=9)
                    self.assertAlmostEqual(math.dist((x,y),(xx,yy)),ell,places=9)
                    self.assertEqual(points[i],((x+xx)/2,(y+yy)/2))
                area = sum(x*p[(i+1)%d][1]-y*p[(i+1)%d][0] for i,(x,y) in enumerate(p))/2
                self.assertAlmostEqual(area,d*48**2*math.sin(2*math.pi/d)/2,places=8)
                # All remaining corners lie strictly to the left of every edge.
                for i,(x,y) in enumerate(p):
                    xx,yy=p[(i+1)%d]
                    for j,(a,b) in enumerate(p):
                        if j not in (i,(i+1)%d):
                            self.assertGreater((xx-x)*(b-y)-(yy-y)*(a-x),0)

    def test_fractions_and_closure(self):
        for abc in itertools.product(range(13),repeat=3):
            counts=dict(zip('ABC',abc))
            f=sector_fractions(counts)
            d=sum(abc)
            self.assertEqual(sum(f.values()), int(bool(d)))
            for s,c in counts.items():
                if c:
                    self.assertEqual(f[s], Fraction(c,d))
            self.assertEqual(polygon_possible(counts), all(abc) and max(abc)<d-max(abc) if all(abc) else False)
        self.assertFalse(polygon_possible({'A':6,'B':2,'C':1}))
        self.assertTrue(polygon_possible({'A':3,'B':3,'C':3}))

    def test_order_and_relabel(self):
        rng=random.Random(20261130)
        for _ in range(500):
            n=rng.randrange(1,40)
            s={u:rng.randrange(5) for u in range(n)}
            e=[(rng.randrange(n),rng.randrange(n),rng.randrange(8)) for _ in range(rng.randrange(200))]
            v=rng.randrange(n)
            src,c=incoming_profile(s,e,v)
            rng.shuffle(e)
            self.assertEqual(incoming_profile(s,e,v),(src,c))
            renamed={('v',u):('s',a) for u,a in s.items()}
            src2,c2=incoming_profile(renamed,[(('v',u),('v',w),z) for u,w,z in e],('v',v))
            self.assertEqual(src2,tuple(('v',u) for u in src))
            self.assertEqual(c2,{('s',a):b for a,b in c.items()})
            self.assertEqual(glyph(src)['corners'],glyph(src2)['corners'])
            self.assertEqual(sector_fractions(c2),{('s',a):b for a,b in sector_fractions(c).items()})

    def test_semantics_and_limits(self):
        s={'a':'A','b':'B','r':'R','x':'X'}
        self.assertEqual(incoming_profile(s,[('a','r',0),('a','r',7),('b','r',1),('r','r',9),('r','x',4)],'r'), (('a','b'),{'A':1,'B':1}))
        self.assertEqual(incoming_profile(s,[],'r'),((),{}))
        for e in [[('bad','r',0)],[('a','r',-1)],[('a','r',True)]]:
            with self.assertRaises(ValueError): incoming_profile(s,e,'r')
        with self.assertRaises(ValueError): incoming_profile(s,[],'bad')
        with self.assertRaises(ValueError): glyph([1,1])
        for x in [0,-1,float('nan'),float('inf')]:
            with self.assertRaises(ValueError): glyph([1],radius=x)
        with self.assertRaises(ValueError): sector_fractions({'A':-1})
        self.assertEqual(glyph(range(2),radius=2,min_gap=5)['mode'],'aggregate')


if __name__ == '__main__':
    unittest.main(verbosity=2)
