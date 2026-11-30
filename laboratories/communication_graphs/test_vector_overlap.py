import unittest
from pathlib import Path
from itertools import product
from math import inf
from archive import snapshot, expand
from multilevel import Hierarchy, query
from view_profile import describe
from vector_overlap import overlap, audit, optimize, render
from polygon_render import CLEARANCE, segment_distance, norm
from port_spacing import safe, conflicts


class Tests(unittest.TestCase):
    def test_geometry(self):
        self.assertAlmostEqual(overlap((0,0),(10,0),(8,0),(3,0)),5)
        self.assertAlmostEqual(overlap((0,0),(10,0),(3,2),(8,2)),5)
        self.assertEqual(overlap((0,0),(10,0),(3,4),(8,4)),0)
        self.assertEqual(overlap((0,0),(10,0),(5,-5),(5,5)),0)
        self.assertEqual(overlap((0,0),(10,0),(10,0),(20,0)),0)
        self.assertAlmostEqual(overlap((0,0),(10,0),(3,2),(8,2)),overlap((8,2),(3,2),(10,0),(0,0)))

    def test_shared_trunk(self):
        m={'a':(0,0),'b':(200,60),'c':(200,-60)}
        r=dict.fromkeys(m,13.); o={v:('vertex',v) for v in m}
        n={o[v]:dict(center=p,envelope=42) for v,p in m.items()}
        mid=(100,0)
        def attach(v):
            c=m[v]; return tuple(x+(y-x)*13/norm(c,mid) for x,y in zip(c,mid))
        p={('a',v):dict(points=((13,0),mid,attach(v)),cost=i,witness=i,derived=False) for i,v in enumerate(('b','c'))}
        self.assertAlmostEqual(audit(p)['shared'],87)
        self.assertEqual(len(conflicts(m,p,8)),1)
        q=optimize(n,m,o,p,r)
        self.assertEqual(audit(q)['shared'],0)
        self.assertFalse(conflicts(m,q,8))
        for k,e in q.items():
            self.assertTrue(safe(n,m,o,k,e['points'],r))
            self.assertEqual({a:b for a,b in e.items() if a!='points'},{a:b for a,b in p[k].items() if a!='points'})
        print('shared trunk',audit(p),audit(q))

    def test_mixed_hubs(self):
        s={'a':'A','b':'B',**{f's{i}':'S'+str(i//3) for i in range(9)}}
        e=[(f'{v}{h}',v,h,i%4) for i,v in enumerate(s) if v.startswith('s') for h in ('a','b')]
        e += [('ab','a','b',2),('ba','b','a',3),('a0','a','s0',1)]
        h=Hierarchy(snapshot(s,e,'synthetic','one','cost'),{v:(s[v],) for v in s})
        d=describe(h,[()]); image,a,(n,m,o,p,r)=render(d)
        self.assertEqual(set(p),{(u,v) for u,v,w,j in d['query_view']['arcs']})
        for k in ('near','shared','crossings'): self.assertLessEqual(a['after'][k],a['before'][k]+1e-6)
        self.assertLess(a['after']['near'],a['before']['near'])
        self.assertLessEqual(a['port_after'],a['port_before'])
        D={(u,v):0 if u==v else inf for u,v in product(s,repeat=2)}
        for _,u,v,w in e: D[u,v]=min(D[u,v],w)
        for k in s:
            for u,v in D: D[u,v]=min(D[u,v],D[u,k]+D[k,v])
        for u,v in product(m,repeat=2): self.assertEqual(query(d['query_view'],u,v)[0],D[u,v])
        clearance=inf
        for u,v,w,j in d['query_view']['arcs']:
            self.assertEqual((p[u,v]['cost'],p[u,v]['witness'],p[u,v]['derived']),(w,j,len(expand(d['query_view'],j))>1))
            self.assertTrue(safe(n,m,o,(u,v),p[u,v]['points'],r))
            for x,y in zip(p[u,v]['points'],p[u,v]['points'][1:]):
                for g,z in n.items():
                    if g not in (o[u],o[v]): clearance=min(clearance,segment_distance(z['center'],x,y)-z['envelope'])
        self.assertGreaterEqual(clearance,CLEARANCE-1e-6)
        Path('overlap_reduced.svg').write_text(image)
        print('before',a['before']); print('after',a['after']); print('ports',a['port_before'],a['port_after'],'clearance',clearance)

if __name__=='__main__': unittest.main(verbosity=2)
