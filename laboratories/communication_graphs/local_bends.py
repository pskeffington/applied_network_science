"""Local normal deformation of congested polyline intervals (sampled C1 bump)."""
from itertools import combinations
from math import sqrt, isfinite
from polygon_render import norm, EPS, svg
from port_spacing import safe, conflicts
from render_pipeline import segment_gap
from vector_overlap import audit, optimize as baseline_optimize
from variable_render import render as baseline
from fit_labels import fit


def merge(intervals):
    result=[]
    for a,b in sorted(intervals):
        if b<=a: continue
        if result and a<=result[-1][1]+EPS:
            result[-1]=(result[-1][0],max(b,result[-1][1]))
        else: result.append((a,b))
    return result


def tube(a,b,c,d,width=3.):
    """Arc-length intervals of AB lying in the closed radius-width capsule of CD."""
    L,M=norm(a,b),norm(c,d)
    if L<=EPS: return []
    ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L
    out=[]
    for p in (c,d):
        x,y=p[0]-a[0],p[1]-a[1]
        t=x*ux+y*uy; h=x*uy-y*ux
        if abs(h)<=width:
            q=sqrt(max(0,width*width-h*h)); out.append((max(0,t-q),min(L,t+q)))
    if M>EPS:
        vx,vy=(d[0]-c[0])/M,(d[1]-c[1])/M
        x,y=a[0]-c[0],a[1]-c[1]
        lo,hi=0.,L
        for value,slope,lower,upper in ((x*vx+y*vy,ux*vx+uy*vy,0.,M),
                                        (-x*vy+y*vx,-ux*vy+uy*vx,-width,width)):
            if abs(slope)<1e-12:
                if not lower<=value<=upper: lo,hi=1.,0.; break
            else:
                t,s=(lower-value)/slope,(upper-value)/slope
                lo,hi=max(lo,min(t,s)),min(hi,max(t,s))
        out.append((lo,hi))
    return merge(out)


def directed_length(p,q,width):
    return sum(hi-lo for a,b in zip(p,p[1:]) for lo,hi in merge(
        z for c,d in zip(q,q[1:]) for z in tube(a,b,c,d,width)))


def proximity(paths,width=3.):
    """Mean of directional capsule lengths, summed over unordered arc pairs."""
    return sum((directed_length(e['points'],f['points'],width)+
                directed_length(f['points'],e['points'],width))/2
               for e,f in combinations(paths.values(),2))


def bend(a,b,lo,hi,height,pad):
    """Keep at least six units of original segment at each end; sample smooth ramps."""
    L=norm(a,b)
    start=max(6.,lo-pad); end=min(L-6.,hi+pad)
    if end-start<12: return None
    left=max(start+4,min(lo,end-8)); right=min(end-4,max(hi,left+4))
    if right<=left: return None
    ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L
    def point(t,h): return (a[0]+t*ux-h*uy,a[1]+t*uy+h*ux)
    def smooth(t): return t*t*(3-2*t)
    p=[a,point(start,0.)]
    for i in range(1,5):
        t=i/4; p.append(point(start+t*(left-start),height*smooth(t)))
    p.append(point(right,height))
    for i in range(1,5):
        t=i/4; p.append(point(right+t*(end-right),height*(1-smooth(t))))
    p.append(b)
    return tuple(p)


def optimize(n,m,o,paths,r,gap=8.):
    out={k:dict(e) for k,e in paths.items()}
    def score():
        a=audit(out)
        return (round(proximity(out),6),round(a['shared'],6),round(a['near'],6),a['crossings'],round(a['length'],6))
    current=score(); changes=0
    # One bounded sweep, longest congestion interval first per edge.
    for k in sorted(out):
        p=out[k]['points']; targets=[]
        for i,(a,b) in enumerate(zip(p,p[1:])):
            for lo,hi in merge(z for l,f in out.items() if l!=k for c,d in zip(f['points'],f['points'][1:]) for z in tube(a,b,c,d)):
                if hi-lo>=8: targets.append((hi-lo,i,lo,hi))
        if not targets: continue
        best=current; choice=p
        for _,i,lo,hi in sorted(targets,reverse=True)[:2]:
            for h in (6,-6,12,-12,20,-20):
                for pad in (12,24):
                    q=bend(p[i],p[i+1],lo,hi,h,pad)
                    if q is None: continue
                    q=p[:i]+q+p[i+2:]
                    if not safe(n,m,o,k,q,r): continue
                    if k[::-1] in out:
                        rev=out[k[::-1]]['points']
                        if min(segment_gap(a,b,c,d) for a,b in zip(q,q[1:]) for c,d in zip(rev,rev[1:]))<gap-EPS: continue
                    out[k]['points']=q; s=score(); out[k]['points']=p
                    if all(s[i]<=best[i] for i in range(4)) and s[0]<best[0] and s[-1]<=current[-1]+40:
                        best=s; choice=q
        if choice!=p:
            out[k]['points']=choice; current=best; changes+=1
    return out,changes


def render(desc,centers=None,sector_order=(),gap=8.):
    if not isfinite(gap) or gap<=0: raise ValueError('invalid gap')
    _,old,(n,m,o,p,r)=baseline(desc,centers,sector_order,gap)
    p=baseline_optimize(n,m,o,p,r,gap)
    q,count=optimize(n,m,o,p,r,gap)
    image=svg(n,m,o,q,sector_order,r)
    return (fit(image) if n else image),dict(before=audit(p),after=audit(q),proximity_before=proximity(p),proximity_after=proximity(q),changes=count,port_before=len(conflicts(m,p,gap)),port_after=len(conflicts(m,q,gap)),unresolved=old['unresolved']),(n,m,o,q,r)
