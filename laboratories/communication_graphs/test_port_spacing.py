import unittest
from pathlib import Path
from test_reciprocal_routes import make
from view_profile import describe
from polygon_render import build, MARKER, norm
from port_spacing import render, allocate, capacity, conflicts, safe


class Tests(unittest.TestCase):
    def test_nine(self):
        s=dict(zip(('A1','A2','C1','H','R','D','B','C2','Z'),'AACBBABCA'))
        e=[('A1','R',2),('A1','R',3),('A2','R',0),('C1','R',4),('A1','H',3),('C1','H',2),('H','A2',1),('H','C2',3),('D','B',2),('D','C2',1),('B','C2',2)]
        c={('cluster',(v,)):p for v,p in zip(s,((125,140),(125,330),(125,520),(385,140),(385,330),(385,520),(645,520),(645,140),(645,330)))}
        d=describe(make(s,e),[()]); old=build(d,c)[3]
        image,audit,(n,m,o,p)=render(d,c)
        self.assertEqual(len(conflicts(m,old,8)),3)
        self.assertEqual(audit['conflicts'],())
        self.assertEqual(set(p),set(old))
        for k,x in p.items():
            self.assertTrue(safe(n,m,o,k,x['points']))
            self.assertEqual({a:b for a,b in x.items() if a!='points'},{a:b for a,b in old[k].items() if a!='points'})
        print('nine conflicts 3 ->',len(audit['conflicts']))
        Path('spaced.svg').write_text(image)

    def test_capacity(self):
        self.assertEqual(capacity(13,8),10)
        self.assertEqual(capacity(13,27),1)
        self.assertEqual(capacity(13,26),2)
        with self.assertRaises(ValueError): capacity(13,0)
        # Capacity audit independent of expensive routing: eleven radial arcs.
        from math import cos,sin,pi
        m={'hub':(0,0)}; p={}
        for i in range(11):
            v=str(i); t=2*pi*i/11; m[v]=(100*cos(t),100*sin(t))
            p[v,'hub']={'points':((87*cos(t),87*sin(t)),(13*cos(t),13*sin(t)))}
        q,a=allocate({},m,{},p)
        self.assertEqual(a['infeasible'],('hub',)); self.assertEqual(p,q)
        self.assertEqual(len(a['conflicts']),11)
        print('capacity',a['capacity'],'infeasible',a['infeasible'],'conflicts',len(a['conflicts']))

    def test_reciprocal(self):
        h=make({'a':'S','b':'T','z':'Z'},[('a','b',1),('b','a',2)])
        c={('cluster',(v,)):p for v,p in {'a':(130,180),'b':(530,180),'z':(330,180)}.items()}
        _,a,_=render(describe(h,[()]),c)
        self.assertEqual(a['repaired'],(('a','b'),)); self.assertFalse(a['unresolved']); self.assertFalse(a['conflicts'])

if __name__=='__main__': unittest.main(verbosity=2)
