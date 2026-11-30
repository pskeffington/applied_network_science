import itertools
import json
import unittest
from math import hypot, inf
from pathlib import Path
from archive import snapshot, expand
from multilevel import Hierarchy, query
from view_profile import describe
from polygon_render import build, svg, MARKER, CLEARANCE


def fixture():
    sectors={'A':'west','B':'west','C':'east','b1':'core','b2':'core','h':'core','z':'other'}
    records=[('r1','A','b1',1),('r2','B','b1',1),('r3','C','b2',1),('r4','b1','h',2),('r5','h','b2',3)]
    paths={v:(('K',) if v in ('b1','b2','h') else (v,)) for v in sectors}
    h=Hierarchy(snapshot(sectors,records,'synthetic','one','cost'),paths,['z'])
    centers={('cluster',(s,)):p for s,p in {'A':(810,65),'B':(110,345),'C':(110,545),'K':(810,345),'z':(445,345)}.items()}
    return h,centers


def dist(p,a,b):
    x,y=p; ax,ay=a; bx,by=b
    dx,dy=bx-ax,by-ay
    t=((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy) if a!=b else 0
    t=min(1,max(0,t))
    return hypot(x-ax-t*dx,y-ay-t*dy)


def cross(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


class Tests(unittest.TestCase):
    def check_view(self,h,state,centers=None):
        d=describe(h,state); view=d['query_view']; nodes,markers,owner,paths=build(d,centers)
        self.assertEqual(set(markers),set(view['retained']))
        self.assertEqual(set(paths),{(u,v) for u,v,_,_ in view['arcs']})
        minimum=inf; length=0; bends=0; crossings=0
        for g,n in nodes.items():
            for v,p in markers.items():
                if owner[v]!=g: continue
                if n['corners']:
                    poly=n['corners']
                    for a,b in zip(poly,poly[1:]+poly[:1]): self.assertGreaterEqual(cross(a,b,p)/hypot(b[0]-a[0],b[1]-a[1]),MARKER)
                else: self.assertLessEqual(hypot(p[0]-n['center'][0],p[1]-n['center'][1])+MARKER,n['radius'])
        for u,v,w,j in view['arcs']:
            e=paths[u,v]; p=e['points']; self.assertEqual((e['cost'],e['witness']),(w,j))
            self.assertEqual(e['derived'],len(expand(view,j))>1)
            for k,a,b in ((u,p[0],p[1]),(v,p[-1],p[-2])):
                x,y=markers[k]; self.assertAlmostEqual(hypot(a[0]-x,a[1]-y),MARKER,places=6)
                self.assertGreater((a[0]-x)*(b[0]-a[0])+(a[1]-y)*(b[1]-a[1]),0)
            for a,b in zip(p,p[1:]):
                length+=hypot(b[0]-a[0],b[1]-a[1])
                for k,m in markers.items():
                    if k not in (u,v): self.assertGreaterEqual(dist(m,a,b),MARKER+CLEARANCE-1e-6)
                for g,n in nodes.items():
                    if g not in (owner[u],owner[v]):
                        gap=dist(n['center'],a,b)-n['envelope']; minimum=min(minimum,gap); self.assertGreaterEqual(gap,CLEARANCE-1e-6)
                if owner[u]==owner[v]:
                    n=nodes[owner[u]]
                    for point in (a,b):
                        if n['corners']:
                            poly=n['corners']; self.assertTrue(all(cross(x,y,point)>=-1e-6 for x,y in zip(poly,poly[1:]+poly[:1])))
                        else: self.assertLessEqual(hypot(point[0]-n['center'][0],point[1]-n['center'][1]),n['radius'])
            bends+=len(p)-2
        for (uv,e),(xy,f) in itertools.combinations(paths.items(),2):
            if set(uv)&set(xy): continue
            for a,b in zip(e['points'],e['points'][1:]):
                for c,z in zip(f['points'],f['points'][1:]):
                    crossings+=cross(a,b,c)*cross(a,b,z)<-1e-8 and cross(c,z,a)*cross(c,z,b)<-1e-8
        original={(u,v):0 if u==v else inf for u in h.sectors for v in h.sectors}
        for _,u,v,w in h.records: original[u,v]=min(original[u,v],w)
        for k in h.sectors:
            for u,v in original: original[u,v]=min(original[u,v],original[u,k]+original[k,v])
        for u,v in itertools.product(markers,repeat=2): self.assertEqual(query(view,u,v)[0],original[u,v])
        metrics=dict(groups=len(nodes),retained=len(markers),arcs=len(paths),derived=sum(e['derived'] for e in paths.values()),ordered_pairs=len(markers)**2,min_envelope_clearance=round(minimum,3) if minimum!=inf else None,route_length=round(length,3),bends=bends,proper_nonincident_crossings=crossings)
        return svg(nodes,markers,owner,paths,sorted(set(h.sectors.values()))),metrics

    def test_collapsed(self):
        h,c=fixture(); drawing,m=self.check_view(h,[()],c)
        self.assertEqual((m['retained'],m['arcs'],m['derived']),(6,4,1))
        self.assertGreater(m['bends'],0)
        Path('collapsed.svg').write_text(drawing); print('collapsed',json.dumps(m,sort_keys=True))

    def test_expanded(self):
        h,_=fixture(); drawing,m=self.check_view(h,[(),('K',)])
        self.assertEqual((m['retained'],m['arcs'],m['derived']),(7,5,0))
        Path('expanded.svg').write_text(drawing); print('expanded',json.dumps(m,sort_keys=True))

    def test_overlap(self):
        h,c=fixture()
        with self.assertRaises(ValueError): build(describe(h,[()]),dict.fromkeys(c,(0,0)))

if __name__=='__main__': unittest.main(verbosity=2)
