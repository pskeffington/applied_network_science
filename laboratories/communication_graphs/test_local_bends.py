import unittest
from itertools import product
from math import inf
from pathlib import Path
from archive import snapshot, expand
from multilevel import Hierarchy, query
from view_profile import describe
from local_bends import tube, proximity, bend, optimize, render
from polygon_render import norm, segment_distance, CLEARANCE
from port_spacing import safe, conflicts
from vector_overlap import audit


class Tests(unittest.TestCase):
    def test_capsule(self):
        self.assertEqual(tube((0,0),(100,0),(30,0),(70,0)),[(27.,73.)])
        self.assertEqual(tube((0,0),(100,0),(50,-10),(50,10)),[(47.,53.)])
        self.assertEqual(tube((0,0),(100,0),(30,4),(70,4)),[])
        p={('a','b'):{'points':((0,0),(100,0))},('c','d'):{'points':((30,0),(70,0))}}
        old=proximity(p); p['a','b']['points']=((0,0),(50,0),(100,0))
        self.assertAlmostEqual(proximity(p),old)
        self.assertAlmostEqual(old,43.)
        q=bend((0,0),(100,0),30,70,12,12)
        self.assertEqual((q[0],q[1],q[-2],q[-1]),((0,0),(18,0),(82,0),(100,0)))

    def test_local_corridor(self):
        m={'a':(0,0),'b':(240,0),'c':(75,70),'d':(165,70)}
        r=dict.fromkeys(m,13.); o={v:('vertex',v) for v in m}
        n={o[v]:dict(center=p,envelope=25) for v,p in m.items()}
        p={('a','b'):dict(points=((13,0),(227,0)),cost=2,witness=0,derived=False),
           ('c','d'):dict(points=((75,57),(75,0),(165,0),(165,57)),cost=3,witness=1,derived=False)}
        q,count=optimize(n,m,o,p,r)
        self.assertGreater(count,0); self.assertLess(proximity(q),proximity(p))
        self.assertLess(audit(q)['shared'],audit(p)['shared'])
        for k,e in q.items():
            self.assertTrue(safe(n,m,o,k,e['points'],r))
            self.assertEqual((e['points'][0],e['points'][-1]),(p[k]['points'][0],p[k]['points'][-1]))
            self.assertEqual({a:b for a,b in e.items() if a!='points'},{a:b for a,b in p[k].items() if a!='points'})
        self.assertEqual(conflicts(m,q,8),conflicts(m,p,8))
        print('local corridor',proximity(p),proximity(q),audit(p),audit(q),count)

    def test_mixed(self):
        s={'a':'A','b':'B',**{f's{i}':'S'+str(i//3) for i in range(9)}}
        e=[(f'{v}{h}',v,h,i%4) for i,v in enumerate(s) if v.startswith('s') for h in ('a','b')]
        e += [('ab','a','b',2),('ba','b','a',3),('a0','a','s0',1)]
        h=Hierarchy(snapshot(s,e,'synthetic','one','cost'),{v:(s[v],) for v in s})
        d=describe(h,[()]); image,a,(n,m,o,p,r)=render(d)
        self.assertEqual(set(p),{(u,v) for u,v,w,j in d['query_view']['arcs']})
        self.assertLessEqual(a['proximity_after'],a['proximity_before']+1e-6)
        self.assertEqual(a['port_after'],a['port_before'])
        D={(u,v):0 if u==v else inf for u,v in product(s,repeat=2)}
        for _,u,v,w in e: D[u,v]=min(D[u,v],w)
        for k in s:
            for u,v in D: D[u,v]=min(D[u,v],D[u,k]+D[k,v])
        for u,v in product(m,repeat=2): self.assertEqual(query(d['query_view'],u,v)[0],D[u,v])
        minimum=inf
        for u,v,w,j in d['query_view']['arcs']:
            self.assertEqual((p[u,v]['cost'],p[u,v]['witness'],p[u,v]['derived']),(w,j,len(expand(d['query_view'],j))>1))
            self.assertTrue(safe(n,m,o,(u,v),p[u,v]['points'],r))
            for x,y in zip(p[u,v]['points'],p[u,v]['points'][1:]):
                for g,z in n.items():
                    if g not in (o[u],o[v]): minimum=min(minimum,segment_distance(z['center'],x,y)-z['envelope'])
        self.assertGreaterEqual(minimum,CLEARANCE-1e-6)
        Path('local_bends.svg').write_text(image); print('mixed',a,'clearance',minimum)

if __name__=='__main__': unittest.main(verbosity=2)
