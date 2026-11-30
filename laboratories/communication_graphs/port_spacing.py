"""Guarded angular port adjustment for the RSNR rendering pipeline."""
from itertools import combinations
from math import asin, atan2, cos, floor, isfinite, pi, sin
from polygon_render import MARKER, CLEARANCE, EPS, norm, segment_distance, contains, build, svg
from render_pipeline import repair, segment_gap


def capacity(radius, gap):
    if not all(isfinite(x) and x > 0 for x in (radius, gap)):
        raise ValueError('positive finite radius and gap required')
    return 1 if gap > 2*radius else floor(pi/asin(gap/(2*radius))+1e-12)


def conflicts(markers, paths, gap):
    ports = {v: [] for v in markers}
    for (u,v), e in sorted(paths.items()):
        ports[u].append(((u,v), e['points'][0]))
        ports[v].append(((u,v), e['points'][-1]))
    return [(v,a,b,norm(p,q)) for v,items in ports.items()
            for (a,p),(b,q) in combinations(items,2) if norm(p,q)<gap-EPS]


def safe(nodes, markers, owner, pair, points, radii=None):
    radii=dict.fromkeys(markers,MARKER) if radii is None else radii
    u,v = pair
    for k,a,b in ((u,points[0],points[1]),(v,points[-1],points[-2])):
        c=markers[k]
        if abs(norm(a,c)-radii[k])>EPS or sum((x-y)*(z-x) for x,y,z in zip(a,c,b))<=EPS:
            return False
    for i,(a,b) in enumerate(zip(points,points[1:])):
        if norm(a,b)<=EPS: return False
        for k,c in markers.items():
            if (k==u and i==0) or (k==v and i==len(points)-2): continue
            if segment_distance(c,a,b)<radii[k]+CLEARANCE-EPS: return False
        for g,n in nodes.items():
            if g not in (owner[u],owner[v]) and segment_distance(n['center'],a,b)<n['envelope']+CLEARANCE-EPS: return False
    if owner[u]==owner[v]:
        n=nodes[owner[u]]
        if not all(contains(p,n['corners'],2) if n['corners'] else norm(p,n['center'])<=n['radius']-2+EPS for p in points): return False
    return True


def allocate(nodes, markers, owner, paths, gap=8.0, radii=None):
    radii=dict.fromkeys(markers,MARKER) if radii is None else radii
    limit=capacity(MARKER,gap)
    out={k:dict(e) for k,e in paths.items()}
    counts={v:sum(v in k for k in paths) for v in markers}
    impossible=tuple(v for v in sorted(counts) if counts[v]>capacity(radii[v],gap))
    def score():
        c=conflicts(markers,out,gap)
        return len(c),sum(gap-d for _,_,_,d in c)
    def pairgap(p,q):
        return min(segment_gap(a,b,c,d) for a,b in zip(p,p[1:]) for c,d in zip(q,q[1:]))
    # Each accepted move strictly improves the current objective; bounded sweeps.
    for _ in range(4):
        start=score()
        for v,ka,kb,_ in conflicts(markers,out,gap):
            if v in impossible: continue
            best=score(); choice=None
            for k in (ka,kb):
                old=out[k]['points']; reverse=k[::-1]
                p=old if k[0]==v else old[::-1]
                c=markers[v]; angle=atan2(p[0][1]-c[1],p[0][0]-c[0])
                for degrees in (10,-10,20,-20,30,-30,40,-40,50,-50,60,-60,75,-75,90,-90):
                    t=angle+degrees*pi/180
                    for reach in (radii[v]+9,radii[v]+17,radii[v]+27):
                        a=(c[0]+radii[v]*cos(t),c[1]+radii[v]*sin(t))
                        b=(c[0]+reach*cos(t),c[1]+reach*sin(t))
                        q=(a,b)+p[1:]; q=q if k[0]==v else q[::-1]
                        if not safe(nodes,markers,owner,k,q,radii): continue
                        if reverse in out and pairgap(q,out[reverse]['points'])<gap-EPS: continue
                        out[k]['points']=q; s=score(); out[k]['points']=old
                        if s<best: best=s; choice=k,q
            if choice:
                k,q=choice; out[k]['points']=q
        if score()>=start: break
    return out,dict(capacity=limit,capacities={v:capacity(radii[v],gap) for v in markers},infeasible=impossible,conflicts=tuple(conflicts(markers,out,gap)))


def render(desc, centers=None, sector_order=(), gap=8.0):
    nodes,markers,owner,paths=build(desc,centers)
    paths,repaired,unresolved=repair(nodes,markers,owner,paths,gap)
    paths,audit=allocate(nodes,markers,owner,paths,gap)
    audit.update(repaired=repaired,unresolved=unresolved)
    return svg(nodes,markers,owner,paths,sector_order),audit,(nodes,markers,owner,paths)
