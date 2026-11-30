import unittest
from math import cos,sin,pi,inf
from itertools import combinations,product
from pathlib import Path
from joint_ports import bearings,render
from polygon_render import norm,segment_distance,CLEARANCE
from archive import snapshot,expand
from multilevel import Hierarchy,query
from view_profile import describe
from smooth_curves import flatten,separated
from port_spacing import safe


class Tests(unittest.TestCase):
    def test_angles(self):
        q=bearings((-.1,0,.1,2.5),13,8)
        self.assertTrue(q)
        for a in q:
            p=[(13*cos(t),13*sin(t)) for t in a]
            self.assertGreaterEqual(min(norm(x,y) for x,y in combinations(p,2)),8-1e-6)
        self.assertFalse(bearings(tuple(i*2*pi/11 for i in range(11)),13,8))

    def test_mixed(self):
        s={'a':'A','b':'B',**{f's{i}':'S'+str(i//3) for i in range(9)}}
        e=[(f'{v}{h}',v,h,i%4) for i,v in enumerate(s) if v.startswith('s') for h in ('a','b')]
        e += [('ab','a','b',2),('ba','b','a',3),('a0','a','s0',1)]
        h=Hierarchy(snapshot(s,e,'synthetic','one','cost'),{v:(s[v],) for v in s})
        d=describe(h,[()]); image,a,(n,m,o,p,r,parts)=render(d)
        print('metrics',a,flush=True)
        self.assertLessEqual(a['port_after'],a['port_before'])
        self.assertEqual(set(p),{(u,v) for u,v,w,j in d['query_view']['arcs']})
        minimum=inf
        for u,v,w,j in d['query_view']['arcs']:
            self.assertEqual((p[u,v]['cost'],p[u,v]['witness'],p[u,v]['derived']),(w,j,len(expand(d['query_view'],j))>1))
            self.assertTrue(safe(n,m,o,(u,v),p[u,v]['points'],r))
            seq=parts[u,v]
            self.assertEqual((seq[0][0],seq[-1][-1]),(p[u,v]['points'][0],p[u,v]['points'][-1]))
            for x,y,err in flatten(seq):
                for g,z in n.items():
                    if g not in (o[u],o[v]): minimum=min(minimum,segment_distance(z['center'],x,y)-err-z['envelope'])
            if (v,u) in parts: self.assertTrue(separated(seq,parts[v,u],8))
        self.assertGreaterEqual(minimum,CLEARANCE-1e-6)
        D={(u,v):0 if u==v else inf for u,v in product(s,repeat=2)}
        for _,u,v,w in e: D[u,v]=min(D[u,v],w)
        for k in s:
            for u,v in D: D[u,v]=min(D[u,v],D[u,k]+D[k,v])
        for u,v in product(m,repeat=2): self.assertEqual(query(d['query_view'],u,v)[0],D[u,v])
        Path('joint.svg').write_text(image); print('clearance lower bound',minimum,flush=True)

if __name__=='__main__': unittest.main(verbosity=2)
