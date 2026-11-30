import unittest
from polygon_render import norm, segment_distance
from port_spacing import safe, conflicts
from length_recovery import recover, metrics
from vector_overlap import audit
from archive import snapshot, expand
from multilevel import Hierarchy, query
from view_profile import describe
from local_bends import render as baseline
from joint_ports import optimize
from smooth_curves import smooth, flatten, export, separated
from itertools import product
from math import inf
from pathlib import Path

class Tests(unittest.TestCase):
    def test_shortcut(self):
        m={'a':(0.,0.),'b':(100.,0.)}; r=dict.fromkeys(m,13.); o={v:v for v in m}; n={v:dict(center=c,envelope=20.) for v,c in m.items()}
        p={('a','b'):dict(points=((13.,0.),(20.,0.),(50.,20.),(80.,0.),(87.,0.)),cost=1,witness=0,derived=False)}
        q,count=recover(n,m,o,p,r)
        self.assertEqual(count,1); self.assertAlmostEqual(audit(q)['length'],74.)
        self.assertTrue(safe(n,m,o,('a','b'),q['a','b']['points'],r))
    def test_mixed(self):
        s={'a':'A','b':'B',**{f's{i}':'S'+str(i//3) for i in range(9)}}
        e=[(f'{v}{h}',v,h,i%4) for i,v in enumerate(s) if v.startswith('s') for h in ('a','b')]
        e += [('ab','a','b',2),('ba','b','a',3),('a0','a','s0',1)]
        h=Hierarchy(snapshot(s,e,'synthetic','one','cost'),{v:(s[v],) for v in s})
        d=describe(h,[()]); _,_,(n,m,o,p,r)=baseline(d)
        p,_=optimize(n,m,o,p,r)
        q,count=recover(n,m,o,p,r)
        self.assertGreater(count,0); self.assertLess(audit(q)['length'],audit(p)['length'])
        for x,y in zip(metrics(q),metrics(p)): self.assertLessEqual(x,y+1e-6)
        self.assertEqual(conflicts(m,q,8),conflicts(m,p,8))
        for k,z in q.items():
            self.assertTrue(safe(n,m,o,k,z['points'],r)); self.assertEqual((z['points'][0],z['points'][-1]),(p[k]['points'][0],p[k]['points'][-1]))
            self.assertEqual({a:b for a,b in z.items() if a!='points'},{a:b for a,b in p[k].items() if a!='points'})
        parts,counts,bad=smooth(n,m,o,q,r)
        flat={k:dict(z,points=(parts[k][0][0],)+tuple(b for a,b,err in flatten(parts[k]))) for k,z in q.items()}
        print('before',audit(p),metrics(p),'after',audit(q),metrics(q),'shortcuts',count,'smooth',audit(flat),metrics(flat),'rounded',sum(counts.values()),'reverted',bad,flush=True)
        Path('shortened.svg').write_text(export(n,m,o,q,r,parts))

if __name__=='__main__': unittest.main(verbosity=2)
