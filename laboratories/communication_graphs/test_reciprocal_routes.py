import unittest
from pathlib import Path
from archive import snapshot
from multilevel import Hierarchy
from view_profile import describe
from polygon_render import build, svg, MARKER, CLEARANCE, norm
from reciprocal_routes import separate
from test_polygon_render import Tests as Baseline, dist


def make(s, e, groups=None):
    return Hierarchy(snapshot(s,[(str(i),*x) for i,x in enumerate(e)],'synthetic','one','cost'), groups or {v:(v,) for v in s}, s)


class Tests(unittest.TestCase):
    def test_nine(self):
        s=dict(zip(('A1','A2','C1','H','R','D','B','C2','Z'),'AACBBABCA'))
        e=[('A1','R',2),('A1','R',3),('A2','R',0),('C1','R',4),('A1','H',3),('C1','H',2),('H','A2',1),('H','C2',3),('D','B',2),('D','C2',1),('B','C2',2)]
        c={('cluster',(v,)):p for v,p in zip(s,((125,140),(125,330),(125,520),(385,140),(385,330),(385,520),(645,520),(645,140),(645,330)))}
        h=make(s,e); image,m=Baseline().check_view(h,[()],c)
        self.assertEqual((m['retained'],m['arcs'],m['ordered_pairs']),(9,10,81))
        Path('nine.svg').write_text(image); print('nine',m)

    def test_reciprocal(self):
        h=make({'a':'S','b':'T','z':'Z'},[('a','b',1),('b','a',2)])
        c={('cluster',(v,)):p for v,p in {'a':(130,180),'b':(430,180),'z':(280,390)}.items()}
        n,m,o,p=build(describe(h,[()]),c)
        self.assertEqual(p['a','b']['points'],tuple(reversed(p['b','a']['points'])))
        q,bad=separate(n,m,o,p); self.assertEqual(bad,())
        for (u,v),e in q.items():
            self.assertEqual({k:x for k,x in e.items() if k!='points'},{k:x for k,x in p[u,v].items() if k!='points'})
            pts=e['points']; self.assertEqual(len(pts),3)
            self.assertAlmostEqual(norm(pts[0],m[u]),MARKER)
            self.assertAlmostEqual(norm(pts[-1],m[v]),MARKER)
            for a,b in zip(pts,pts[1:]):
                self.assertGreaterEqual(dist(m['z'],a,b),MARKER+CLEARANCE)
                self.assertGreaterEqual(dist(n[o['z']]['center'],a,b),n[o['z']]['envelope']+CLEARANCE)
        gap=min(norm(q['a','b']['points'][0],q['b','a']['points'][-1]),norm(q['a','b']['points'][-1],q['b','a']['points'][0]))
        self.assertGreaterEqual(gap,8); print('reciprocal attachment separation',round(gap,3))
        Path('reciprocal.svg').write_text(svg(n,m,o,q,('S','T','Z')))

    def test_blocked_bent_pair(self):
        h=make({'a':'S','b':'T','z':'Z'},[('a','b',1),('b','a',2)])
        c={('cluster',(v,)):p for v,p in {'a':(130,180),'b':(530,180),'z':(330,180)}.items()}
        n,m,o,p=build(describe(h,[()]),c)
        q,bad=separate(n,m,o,p)
        self.assertEqual(bad,(('a','b'),)); self.assertEqual(q,p)

if __name__=='__main__': unittest.main(verbosity=2)
