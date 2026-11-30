"""RSNR rendering entry point with guarded reciprocal repair and port audit."""
from itertools import combinations
from math import isfinite
from polygon_render import build, svg, MARKER, CLEARANCE, EPS, norm, segment_distance, contains


def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def segment_gap(a,b,c,d):
    if cross(a,b,c)*cross(a,b,d)<0 and cross(c,d,a)*cross(c,d,b)<0:
        return 0.0
    return min(segment_distance(a,c,d),segment_distance(b,c,d),
               segment_distance(c,a,b),segment_distance(d,a,b))


def repair(nodes,markers,owner,paths,min_gap=8.0,radii=None):
    radii=dict.fromkeys(markers,MARKER) if radii is None else radii
    if not isfinite(min_gap) or min_gap<=0: raise ValueError('invalid gap')
    out={k:dict(e) for k,e in paths.items()}; unresolved=[]; repaired=[]
    def safe(p,u,v):
        gu,gv=owner[u],owner[v]
        for i,(a,b) in enumerate(zip(p,p[1:])):
            for k,c in markers.items():
                if (k==u and i==0) or (k==v and i==len(p)-2): continue
                if segment_distance(c,a,b)<radii[k]+CLEARANCE-EPS: return False
            for g,n in nodes.items():
                if g not in (gu,gv) and segment_distance(n['center'],a,b)<n['envelope']+CLEARANCE-EPS: return False
        if gu==gv:
            n=nodes[gu]
            if not all(contains(q,n['corners'],2) if n['corners'] else norm(q,n['center'])<=n['radius']-2+EPS for q in p): return False
        return True
    def gap(p,q):
        return min(segment_gap(a,b,c,d) for a,b in zip(p,p[1:]) for c,d in zip(q,q[1:]))
    def clip(a,b,r):
        length=norm(a,b)
        return tuple(x+(y-x)*r/length for x,y in zip(a,b))
    for u,v in sorted(paths):
        if u>=v or (v,u) not in paths: continue
        if gap(out[u,v]['points'],out[v,u]['points'])>=min_gap-EPS: continue
        a,b=markers[u],markers[v]; length=norm(a,b)
        normal=(-(b[1]-a[1])/length,(b[0]-a[0])/length)
        mid=tuple((x+y)/2 for x,y in zip(a,b))
        for f in (.17,.22,.28,.35,.45,.60,.80,1.0,1.5):
            c=tuple(x+f*length*y for x,y in zip(mid,normal)); d=tuple(x-f*length*y for x,y in zip(mid,normal))
            p=(clip(a,c,radii[u]),c,clip(b,c,radii[v])); q=(clip(b,d,radii[v]),d,clip(a,d,radii[u]))
            if gap(p,q)>=min_gap-EPS and safe(p,u,v) and safe(q,v,u):
                out[u,v]['points']=p; out[v,u]['points']=q; repaired.append((u,v)); break
        else: unresolved.append((u,v))
    return out,tuple(repaired),tuple(unresolved)


def render(desc,centers=None,sector_order=(),min_gap=8.0):
    nodes,markers,owner,paths=build(desc,centers)
    paths,repaired,unresolved=repair(nodes,markers,owner,paths,min_gap)
    ports={v:[] for v in markers}
    for (u,v),e in paths.items():
        ports[u].append(((u,v),e['points'][0])); ports[v].append(((u,v),e['points'][-1]))
    conflicts=tuple((v,a,b,round(norm(p,q),6)) for v,items in ports.items()
                    for (a,p),(b,q) in combinations(items,2) if norm(p,q)<min_gap-EPS)
    return svg(nodes,markers,owner,paths,sector_order),dict(repaired=repaired,unresolved=unresolved,port_conflicts=conflicts), (nodes,markers,owner,paths)
