import unittest
from itertools import combinations, product
from math import inf
from pathlib import Path
from archive import snapshot, expand
from multilevel import Hierarchy, query
from view_profile import describe
from adaptive_star import render, minimum_radius
from polygon_render import norm, CLEARANCE
from port_spacing import capacity
from test_polygon_render import dist
from fit_labels import fit
from label_audit import audit


class Tests(unittest.TestCase):
    def test_hub(self):
        s={'hub':'H',**{f's{i:02}':f'S{i//5}' for i in range(25)}}
        e=[(str(i),f's{i:02}','hub',i%4) for i in range(25)]
        h=Hierarchy(snapshot(s,e,'synthetic','one','cost'),{v:(sector,) for v,sector in s.items()})
        d=describe(h,[()]); view=d['query_view']
        image,(nodes,m,owner,p,r)=render(d)
        self.assertEqual(set(p),{(u,v) for u,v,w,j in view['arcs']})
        self.assertEqual(set(m),set(view['retained']))
        self.assertEqual(capacity(r['hub'],8)>=25,True)
        gap=min(norm(a['points'][-1],b['points'][-1]) for a,b in combinations(p.values(),2))
        self.assertGreaterEqual(gap,8)
        min_marker=inf; min_env=inf
        for u,v,w,j in view['arcs']:
            arc=p[u,v]; a,b=arc['points']
            self.assertEqual((arc['cost'],arc['witness'],arc['derived']),(w,j,len(expand(view,j))>1))
            for k,x,y in ((u,a,b),(v,b,a)):
                self.assertAlmostEqual(norm(x,m[k]),r[k])
                self.assertGreater(sum((i-c)*(j-i) for i,j,c in zip(x,y,m[k])),0)
            for k,c in m.items():
                if k not in (u,v): min_marker=min(min_marker,dist(c,a,b)-r[k])
            for g,n in nodes.items():
                if g not in (owner[u],owner[v]): min_env=min(min_env,dist(n['center'],a,b)-n['envelope'])
        self.assertGreaterEqual(min_marker,CLEARANCE); self.assertGreaterEqual(min_env,CLEARANCE)
        for k,c in m.items(): self.assertLessEqual(norm(c,nodes[owner[k]]['center'])+r[k],nodes[owner[k]]['radius'])
        costs={(u,v):w for _,u,v,w in e}
        for u,v in product(m,repeat=2): self.assertEqual(query(view,u,v)[0],0 if u==v else costs.get((u,v),inf))
        Path('adaptive_hub.svg').write_text(fit(image)); print('radius',r['hub'],'gap',gap,'marker clearance',min_marker,'envelope clearance',min_env,'label audit',audit('adaptive_hub.svg'))

    def test_legend(self):
        from test_stress import verify
        s={g+v:g for g in 'ABC' for v in 'ioh'}
        e=[(g+'1',g+'i',g+'h',2) for g in 'ABC']+[(g+'2',g+'h',g+'o',3) for g in 'ABC']+[(g+'3',g+'o',t+'i',1) for g,t in zip('ABC','BCA')]
        h=Hierarchy(snapshot(s,e,'synthetic','one','cost'),{v:(v[0],) for v in s})
        image,_,_=verify(h,[()]); Path('multi_collapsed.svg').write_text(image)
        before=audit('multi_collapsed.svg'); self.assertTrue(before['clipped'])
        Path('legend_fixed.svg').write_text(fit(Path('multi_collapsed.svg').read_text()))
        self.assertFalse(audit('legend_fixed.svg')['clipped']); print('legend before',before,'after',audit('legend_fixed.svg'))

    def test_invalid(self):
        with self.assertRaises(ValueError): minimum_radius(2,0)
        with self.assertRaises(ValueError): render({'edges':[],'nodes':{}})

if __name__=='__main__': unittest.main(verbosity=2)
