"""Audit and reduce near-parallel centerline overlap in an RSNR view."""
from itertools import combinations
from math import cos, pi
from polygon_render import norm, EPS, svg
from port_spacing import conflicts, safe
from render_pipeline import segment_gap, cross
from variable_render import render as baseline
from fit_labels import fit


def projected(a,b,c,d,width,angle):
    L,M=norm(a,b),norm(c,d)
    if min(L,M)<=EPS: return 0.
    ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L
    vx,vy=(d[0]-c[0])/M,(d[1]-c[1])/M
    if abs(ux*vx+uy*vy)<cos(angle): return 0.
    x,y=(c[0]-a[0])*ux+(c[1]-a[1])*uy,-(c[0]-a[0])*uy+(c[1]-a[1])*ux
    z,w=(d[0]-a[0])*ux+(d[1]-a[1])*uy,-(d[0]-a[0])*uy+(d[1]-a[1])*ux
    lo,hi=max(0,min(x,z)),min(L,max(x,z))
    if hi<=lo: return 0.
    slope=(w-y)/(z-x)
    if abs(slope)<1e-12: return hi-lo if abs(y)<=width+EPS else 0.
    p,q=x+(-width-y)/slope,x+(width-y)/slope
    return max(0,min(hi,max(p,q))-max(lo,min(p,q)))


def overlap(a,b,c,d,width=3.,angle=pi/18):
    return min(projected(a,b,c,d,width,angle),projected(c,d,a,b,width,angle))


def audit(paths):
    shared=near=0.; crossings=0; targets=set()
    for (k,e),(l,f) in combinations(sorted(paths.items()),2):
        for a,b in zip(e['points'],e['points'][1:]):
            for c,d in zip(f['points'],f['points'][1:]):
                shared+=overlap(a,b,c,d,1e-7,1e-7)
                q=overlap(a,b,c,d); near+=q
                if q>EPS: targets.update((k,l))
                crossings+=cross(a,b,c)*cross(a,b,d)<0 and cross(c,d,a)*cross(c,d,b)<0
    return dict(shared=shared,near=near,crossings=crossings,targets=tuple(sorted(targets)),length=sum(norm(a,b) for e in paths.values() for a,b in zip(e['points'],e['points'][1:])))


def optimize(n,m,o,p,r,gap=8.):
    out={k:dict(e) for k,e in p.items()}
    def score():
        a=audit(out)
        return len(conflicts(m,out,gap)),round(a['shared'],6),round(a['near'],6),a['crossings'],round(a['length'],6)
    for _ in range(2):
        start=score()
        targets=sorted(set(audit(out)['targets'])|{k for _,a,b,_ in conflicts(m,out,gap) for k in (a,b)})
        for k in targets:
            u,v=k; a,b=m[u],m[v]; L=norm(a,b); normal=(-(b[1]-a[1])/L,(b[0]-a[0])/L)
            old=out[k]['points']; best=score(); choice=old
            for h in (12,-12,24,-24,40,-40,60,-60,90,-90):
                q=tuple((x+y)/2+h*z for x,y,z in zip(a,b,normal))
                def clip(c,d,radius): return tuple(x+(y-x)*radius/norm(c,d) for x,y in zip(c,d))
                candidate=(clip(a,q,r[u]),q,clip(b,q,r[v]))
                if not safe(n,m,o,k,candidate,r): continue
                if k[::-1] in out:
                    rev=out[k[::-1]]['points']
                    if min(segment_gap(x,y,z,w) for x,y in zip(candidate,candidate[1:]) for z,w in zip(rev,rev[1:]))<gap-EPS: continue
                out[k]['points']=candidate; s=score(); out[k]['points']=old
                if all(s[i]<=best[i] for i in range(4)) and s<best: best=s; choice=candidate
            out[k]['points']=choice
        if score()>=start: break
    return out


def render(desc,centers=None,sector_order=(),gap=8.):
    _,old,(n,m,o,p,r)=baseline(desc,centers,sector_order,gap)
    q=optimize(n,m,o,p,r,gap)
    image=svg(n,m,o,q,sector_order,r)
    return (fit(image) if n else image),dict(before=audit(p),after=audit(q),port_before=len(conflicts(m,p,gap)),port_after=len(conflicts(m,q,gap)),unresolved=old['unresolved']),(n,m,o,q,r)
