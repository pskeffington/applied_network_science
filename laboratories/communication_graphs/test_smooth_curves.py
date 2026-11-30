import unittest
from pathlib import Path
from math import inf
from itertools import product
from archive import snapshot, expand
from multilevel import Hierarchy, query
from view_profile import describe
from smooth_curves import certify, chords, smooth, render, flatten, separated
from polygon_render import norm, segment_distance, CLEARANCE


class Tests(unittest.TestCase):
    def test_certificate(self):
        c=((0.,0.),(0.,10.),(10.,10.),(10.,0.))
        self.assertFalse(certify(c,[((5.,7.5),1.)]))
        self.assertTrue(certify(c,[((5.,15.),1.)]))
        self.assertTrue(all(e<=.05 for _,_,e in chords(c)))
        # Endpoint-only sampling misses the interior collision above.
        self.assertGreater(norm(c[0],(5.,7.5)),1)
        self.assertGreater(norm(c[-1],(5.,7.5)),1)

    def test_corner(self):
        m={'a':(0.,0.),'b':(100.,100.)}; r=dict.fromkeys(m,13.)
        o={v:v for v in m}; n={v:dict(center=c,envelope=20.) for v,c in m.items()}
        p={('a','b'):dict(points=((13.,0.),(100.,0.),(100.,87.)),cost=1,witness=0,derived=False)}
        q,c,bad=smooth(n,m,o,p,r)
        k=('a','b'); self.assertEqual(c[k],1); self.assertFalse(bad)
        self.assertEqual((q[k][0][0],q[k][-1][-1]),(p[k]['points'][0],p[k]['points'][-1]))
        a,b,d,e=q[k][1]; self.assertEqual(a[1],b[1]); self.assertEqual(d[0],e[0])

    def test_mixed(self):
        s={'a':'A','b':'B',**{f's{i}':'S'+str(i//3) for i in range(9)}}
        e=[(f'{v}{h}',v,h,i%4) for i,v in enumerate(s) if v.startswith('s') for h in ('a','b')]
        e += [('ab','a','b',2),('ba','b','a',3),('a0','a','s0',1)]
        h=Hierarchy(snapshot(s,e,'synthetic','one','cost'),{v:(s[v],) for v in s})
        d=describe(h,[()]); image,a,(n,m,o,p,r,parts)=render(d)
        self.assertGreater(a['corners'],0); self.assertEqual(set(parts),set(p))
        minimum=inf
        for u,v,w,j in d['query_view']['arcs']:
            self.assertEqual((p[u,v]['cost'],p[u,v]['witness'],p[u,v]['derived']),(w,j,len(expand(d['query_view'],j))>1))
            seq=parts[u,v]; self.assertEqual((seq[0][0],seq[-1][-1]),(p[u,v]['points'][0],p[u,v]['points'][-1]))
            for x,y,err in flatten(seq):
                for g,z in n.items():
                    if g not in (o[u],o[v]): minimum=min(minimum,segment_distance(z['center'],x,y)-err-z['envelope'])
            if (v,u) in parts and (u,v) not in a['reverted_pairs'] and (v,u) not in a['reverted_pairs']:
                self.assertTrue(separated(seq,parts[v,u],8))
        self.assertGreaterEqual(minimum,CLEARANCE-1e-6)
        D={(u,v):0 if u==v else inf for u,v in product(s,repeat=2)}
        for _,u,v,w in e: D[u,v]=min(D[u,v],w)
        for k in s:
            for u,v in D: D[u,v]=min(D[u,v],D[u,k]+D[k,v])
        for u,v in product(m,repeat=2): self.assertEqual(query(d['query_view'],u,v)[0],D[u,v])
        self.assertIn(' C ',image); Path('smooth.svg').write_text(image)
        print('metrics',a,'clearance lower bound',minimum,flush=True)

if __name__=='__main__': unittest.main(verbosity=2)
