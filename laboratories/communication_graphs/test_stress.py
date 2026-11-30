"""RSNR-05.9 full-render stress fixtures; reported conflicts are not passes."""
import itertools
import json
import unittest
from math import inf
from pathlib import Path
from archive import snapshot, expand
from multilevel import Hierarchy, query
from view_profile import describe
from port_spacing import render, safe
from test_polygon_render import dist
from polygon_render import CLEARANCE


def verify(h, state, centers=None):
    d=describe(h,state)
    image,audit,(nodes,markers,owner,paths)=render(d,centers)
    view=d['query_view']
    assert set(paths)=={(u,v) for u,v,_,_ in view['arcs']}
    assert set(markers)==set(view['retained'])
    minimum=inf
    for u,v,w,j in view['arcs']:
        e=paths[u,v]
        assert (e['cost'],e['witness'],e['derived'])==(w,j,len(expand(view,j))>1)
        assert safe(nodes,markers,owner,(u,v),e['points'])
        for a,b in zip(e['points'],e['points'][1:]):
            for g,n in nodes.items():
                if g not in (owner[u],owner[v]):
                    minimum=min(minimum,dist(n['center'],a,b)-n['envelope'])
    assert minimum>=CLEARANCE-1e-6
    D={(u,v):0 if u==v else inf for u in h.sectors for v in h.sectors}
    for _,u,v,w in h.records: D[u,v]=min(D[u,v],w)
    for k in h.sectors:
        for u,v in D: D[u,v]=min(D[u,v],D[u,k]+D[k,v])
    for u,v in itertools.product(markers,repeat=2): assert query(view,u,v)[0]==D[u,v]
    metrics=dict(groups=len(nodes),retained=len(markers),arcs=len(paths),derived=sum(e['derived'] for e in paths.values()),ordered_pairs=len(markers)**2,clearance=None if minimum==inf else round(minimum,6),conflicts=len(audit['conflicts']),infeasible=audit['infeasible'],unresolved=audit['unresolved'])
    return image,metrics,nodes


class Tests(unittest.TestCase):
    def test_multicluster(self):
        s={g+v:g for g in 'ABC' for v in 'ioh'}
        e=[(g+'1',g+'i',g+'h',2) for g in 'ABC']+[(g+'2',g+'h',g+'o',3) for g in 'ABC']+[(g+'3',g+'o',t+'i',1) for g,t in zip('ABC','BCA')]
        h=Hierarchy(snapshot(s,e,'synthetic','one','cost'),{v:(v[0],) for v in s})
        for name,state in [('multi_collapsed',[()]),('multi_mixed',[(),('B',)])]:
            image,m,_=verify(h,state)
            self.assertEqual(m['derived'],3 if name=='multi_collapsed' else 2)
            self.assertEqual(m['arcs'],6 if name=='multi_collapsed' else 7)
            Path(name+'.svg').write_text(image); print(name,json.dumps(m,sort_keys=True),flush=True)

    def test_high_degree(self):
        # Twenty-five original source vertices grouped into five containers.
        s={'hub':'H',**{f's{i:02}':f'S{i//5}' for i in range(25)}}
        e=[(str(i),f's{i:02}','hub',i%4) for i in range(25)]
        h=Hierarchy(snapshot(s,e,'synthetic','one','cost'),{v:(sector,) for v,sector in s.items()})
        image,m,n=verify(h,[()])
        hub=n['cluster',('H',)]
        self.assertEqual(hub['degree'],25); self.assertFalse(hub['polygon'])
        self.assertEqual(m['arcs'],25); self.assertEqual(m['infeasible'],('hub',))
        Path('high_degree.svg').write_text(image); print('high_degree',json.dumps(m,sort_keys=True),flush=True)

if __name__=='__main__': unittest.main(verbosity=2)
