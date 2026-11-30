import unittest
from pathlib import Path
from itertools import combinations
from test_reciprocal_routes import make
from view_profile import describe
from polygon_render import build, MARKER, CLEARANCE, norm
from test_polygon_render import dist
from render_pipeline import render, segment_gap


class Tests(unittest.TestCase):
    def test_bent(self):
        h=make({'a':'S','b':'T','z':'Z'},[('a','b',1),('b','a',2)])
        c={('cluster',(v,)):p for v,p in {'a':(130,180),'b':(530,180),'z':(330,180)}.items()}
        desc=describe(h,[()]); old=build(desc,c)[3]
        image,audit,(nodes,markers,owner,paths)=render(desc,c,('S','T','Z'))
        self.assertEqual(audit['repaired'],(('a','b'),)); self.assertFalse(audit['unresolved']); self.assertFalse(audit['port_conflicts'])
        minimum=float('inf')
        for (u,v),e in paths.items():
            self.assertEqual({k:x for k,x in e.items() if k!='points'},{k:x for k,x in old[u,v].items() if k!='points'})
            p=e['points']; self.assertAlmostEqual(norm(p[0],markers[u]),MARKER); self.assertAlmostEqual(norm(p[-1],markers[v]),MARKER)
            for a,b in zip(p,p[1:]):
                gap=dist(markers['z'],a,b)-nodes[owner['z']]['envelope']; minimum=min(minimum,gap); self.assertGreaterEqual(gap,CLEARANCE)
        p,q=(e['points'] for e in paths.values()); gap=min(segment_gap(a,b,c,d) for a,b in zip(p,p[1:]) for c,d in zip(q,q[1:])); self.assertGreaterEqual(gap,8)
        print('bent reciprocal gap',round(gap,3),'obstacle clearance',round(minimum,3)); Path('bent.svg').write_text(image)

    def test_nine(self):
        s=dict(zip(('A1','A2','C1','H','R','D','B','C2','Z'),'AACBBABCA'))
        e=[('A1','R',2),('A1','R',3),('A2','R',0),('C1','R',4),('A1','H',3),('C1','H',2),('H','A2',1),('H','C2',3),('D','B',2),('D','C2',1),('B','C2',2)]
        c={('cluster',(v,)):p for v,p in zip(s,((125,140),(125,330),(125,520),(385,140),(385,330),(385,520),(645,520),(645,140),(645,330)))}
        desc=describe(make(s,e),[()]); _,audit,(_,_,_,paths)=render(desc,c)
        self.assertEqual(paths,build(desc,c)[3]); self.assertEqual(len(paths),10)
        self.assertTrue(audit['port_conflicts']); print('nine port conflicts',audit['port_conflicts'])

    def test_segment_gap(self):
        self.assertEqual(segment_gap((0,0),(2,2),(0,2),(2,0)),0)
        self.assertEqual(segment_gap((0,0),(2,0),(1,0),(3,0)),0)
        self.assertEqual(segment_gap((0,0),(2,0),(0,3),(2,3)),3)

if __name__=='__main__': unittest.main(verbosity=2)
