"""Joint cyclic port assignment with guarded local reconnection."""
from math import asin, atan2, cos, sin, pi, isfinite
from polygon_render import norm, EPS
from port_spacing import safe, conflicts
from render_pipeline import segment_gap
from vector_overlap import audit
from smooth_curves import smooth, flatten, export
from local_bends import render as baseline, proximity


def bearings(angles, radius, gap):
    """Order-preserving spacing candidates from linear isotonic regression."""
    if radius <= 0 or gap <= 0 or not all(isfinite(x) for x in (radius,gap,*angles)):
        raise ValueError('invalid geometry')
    count=len(angles)
    if count<2: return [tuple(angles)]
    if gap>2*radius: return []
    delta=2*asin(gap/(2*radius))
    if count*delta>2*pi+EPS: return []
    order=sorted(range(count),key=lambda i:(angles[i]%(2*pi),i)); results=[]
    for cut in range(count):
        ix=order[cut:]+order[:cut]; t=[angles[i]%(2*pi) for i in ix]
        for j in range(1,count):
            while t[j]<t[j-1]: t[j]+=2*pi
        blocks=[]
        for j,x in enumerate(t):
            blocks.append([x-j*delta,1])
            while len(blocks)>1 and blocks[-2][0]/blocks[-2][1]>blocks[-1][0]/blocks[-1][1]:
                a,b=blocks.pop(); blocks[-1][0]+=a; blocks[-1][1]+=b
        z=[a/b for a,b in blocks for _ in range(b)]
        q=[z[j]+j*delta for j in range(count)]
        if q[-1]-q[0]>2*pi-delta+EPS: continue
        out=[0.]*count
        for i,x in zip(ix,q): out[i]=x
        results.append(tuple(out))
    return results


def reconnect(p,c,r,t,reach,cut):
    a=(c[0]+r*cos(t),c[1]+r*sin(t)); b=(c[0]+(r+reach)*cos(t),c[1]+(r+reach)*sin(t))
    for i,(x,y) in enumerate(zip(p,p[1:])):
        length=norm(x,y)
        if cut<length-EPS:
            q=tuple(u+(v-u)*cut/length for u,v in zip(x,y))
            return (a,b,q)+p[i+1:]
        cut-=length
    return None


def optimize(n,m,o,p,r,gap=8.):
    out={k:dict(e) for k,e in p.items()}; accepted=[]
    for v in sorted(m):
        if not any(x[0]==v for x in conflicts(m,out,gap)): continue
        keys=[k for k in sorted(out) if v in k]
        paths=[out[k]['points'] if k[0]==v else out[k]['points'][::-1] for k in keys]
        c=m[v]; angles=[atan2(q[0][1]-c[1],q[0][0]-c[0]) for q in paths]
        old=audit(out); old_conf=len(conflicts(m,out,gap)); best=None; choice=None
        for assignment in bearings(angles,r[v],gap+1e-5):
            for reach,cut in ((6,18),(9,28),(12,40),(17,55),(22,75),(30,100)):
                trial={k:dict(e) for k,e in out.items()}
                for k,q,t,a in zip(keys,paths,assignment,angles):
                    if abs(sin((t-a)/2))<EPS: continue
                    z=reconnect(q,c,r[v],t,reach,cut)
                    if z is None: break
                    z=z if k[0]==v else z[::-1]
                    if not safe(n,m,o,k,z,r): break
                    trial[k]['points']=z
                else:
                    if any(x[0]==v for x in conflicts(m,trial,gap)): continue
                    if any(min(segment_gap(a,b,c,d) for a,b in zip(trial[k]['points'],trial[k]['points'][1:]) for c,d in zip(trial[k[::-1]]['points'],trial[k[::-1]]['points'][1:]))<gap-EPS for k in keys if k[::-1] in trial): continue
                    a=audit(trial); count=len(conflicts(m,trial,gap))
                    if count>=old_conf or a['shared']>old['shared']+EPS: continue
                    score=(count,a['crossings'],a['near'],a['length'])
                    if best is None or score<best: best=score; choice=trial
        if choice is not None: out=choice; accepted.append(v)
    return out,tuple(accepted)


def render(desc,centers=None,sector_order=(),gap=8.,tol=.05):
    _,_,(n,m,o,p,r)=baseline(desc,centers,sector_order,gap)
    q,accepted=optimize(n,m,o,p,r,gap)
    parts,counts,rejected=smooth(n,m,o,q,r,gap,tol)
    flat={k:dict(e,points=(parts[k][0][0],)+tuple(b for a,b,err in flatten(parts[k],tol))) for k,e in q.items()}
    return export(n,m,o,q,r,parts,sector_order),dict(before=audit(p),after=audit(q),smooth=audit(flat),proximity_before=proximity(p),proximity_after=proximity(q),port_before=len(conflicts(m,p,gap)),port_after=len(conflicts(m,q,gap)),accepted=accepted,corners=sum(counts.values()),reverted=rejected),(n,m,o,q,r,parts)
