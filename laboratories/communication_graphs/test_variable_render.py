import unittest
from itertools import product
from math import inf
from pathlib import Path
from archive import snapshot, expand
from multilevel import Hierarchy, query
from view_profile import describe
from variable_render import render
from polygon_render import MARKER, norm, contains, segment_distance, CLEARANCE
from port_spacing import capacity

class Tests(unittest.TestCase):
    def test_two_hubs(self):
        s={'a':'A','b':'B',**{f's{i}':'S'+str(i//3) for i in range(9)}}
        e=[(f'{v}{h}',v,h,i%4) for i,v in enumerate(s) if v.startswith('s') for h in ('a','b')]
        e += [('ab','a','b',2),('ba','b','a',3),('a0','a','s0',1)]
        h=Hierarchy(snapshot(s,e,'synthetic','one','cost'),{v:(s[v],) for v in s})
        d=describe(h,[()]); image,audit,(n,m,o,p,r)=render(d)
        self.assertGreater(r['a'],MARKER); self.assertGreater(r['a'],r['b'])
        self.assertFalse(audit['infeasible']); self.assertGreaterEqual(capacity(r['a'],8),11)
        self.assertEqual(set(p),{(u,v) for u,v,w,j in d['query_view']['arcs']})
        clearance=inf
        for v,c in m.items():
            g=n[o[v]]
            self.assertTrue(contains(c,g['corners'],r[v]) if g['corners'] else norm(c,g['center'])+r[v]<=g['radius'])
        for u,v,w,j in d['query_view']['arcs']:
            x=p[u,v]; self.assertEqual((x['cost'],x['witness'],x['derived']),(w,j,len(expand(d['query_view'],j))>1))
            self.assertAlmostEqual(norm(m[u],x['points'][0]),r[u]); self.assertAlmostEqual(norm(m[v],x['points'][-1]),r[v])
            for a,b in zip(x['points'],x['points'][1:]):
                for g,z in n.items():
                    if g not in (o[u],o[v]): clearance=min(clearance,segment_distance(z['center'],a,b)-z['envelope'])
        self.assertGreaterEqual(clearance,CLEARANCE-1e-6)
        D={(u,v):0 if u==v else inf for u,v in product(s,repeat=2)}
        for _,u,v,w in e: D[u,v]=min(D[u,v],w)
        for k in s:
            for u,v in D: D[u,v]=min(D[u,v],D[u,k]+D[k,v])
        for u,v in product(m,repeat=2): self.assertEqual(query(d['query_view'],u,v)[0],D[u,v])
        Path('mixed_hubs.svg').write_text(image)
        print('hubs',r['a'],r['b'],'arcs',len(p),'queries',len(m)**2,'clearance',clearance,'conflicts',len(audit['conflicts']),'unresolved',audit['unresolved'])
    def test_empty_invalid(self):
        self.assertEqual(render({'nodes':{},'edges':[]})[2][-1],{})
        with self.assertRaises(ValueError): render({'nodes':{},'edges':[]},gap=0)
