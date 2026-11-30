"""Conservative cubic corner rounding for congestion-responsive routes."""
from math import isfinite
import xml.etree.ElementTree as ET
from polygon_render import norm, segment_distance, contains, svg, CLEARANCE, EPS
from port_spacing import safe
from render_pipeline import segment_gap
from local_bends import render as baseline, proximity
from vector_overlap import audit
from fit_labels import fit


def mix(a,b,t):
    return tuple(x+(y-x)*t for x,y in zip(a,b))


def split(c):
    a,b,d,e=c
    f,g,h=mix(a,b,.5),mix(b,d,.5),mix(d,e,.5)
    i,j=mix(f,g,.5),mix(g,h,.5); k=mix(i,j,.5)
    return (a,f,i,k),(k,j,h,e)


def chords(c,tol=.05,depth=18):
    """Return chord and conservative control-hull tube radius for each subcurve."""
    a,b,d,e=c
    error=max(segment_distance(b,a,e),segment_distance(d,a,e))
    if error<=tol: return [(a,e,error)]
    if depth<=0: raise ValueError('subdivision limit')
    l,r=split(c)
    return chords(l,tol,depth-1)+chords(r,tol,depth-1)


def certify(c,discs,container=None,tol=.05):
    if container is not None:
        if not all(contains(p,container['corners'],2) if container['corners'] else
                   norm(p,container['center'])<=container['radius']-2 for p in c): return False
    return all(segment_distance(p,a,b)-err>=r+1e-8
               for a,b,err in chords(c,tol) for p,r in discs)


def round_path(n,m,o,k,p,r,tol=.05):
    if not safe(n,m,o,k,p,r): raise ValueError('unsafe input path')
    u,v=k
    discs=[(c,r[x]+CLEARANCE) for x,c in m.items()]
    discs += [(z['center'],z['envelope']+CLEARANCE) for g,z in n.items() if g not in (o[u],o[v])]
    container=n[o[u]] if o[u]==o[v] else None
    result=[]; last=p[0]; accepted=0
    for a,b,c in zip(p,p[1:],p[2:]):
        L,M=norm(a,b),norm(b,c)
        # Reject collinear and reversal corners; retain at least 60% of each segment.
        dot=sum((y-x)*(z-y) for x,y,z in zip(a,b,c))/(L*M)
        if abs(dot)>1-1e-10:
            result.append((last,b)); last=b; continue
        for f in (.2,.1,.05):
            cut=min(12.,f*L,f*M)
            x,y=mix(b,a,cut/L),mix(b,c,cut/M)
            cubic=(x,mix(x,b,2/3),mix(y,b,2/3),y)
            if certify(cubic,discs,container,tol):
                result.extend(((last,x),cubic)); last=y; accepted+=1; break
        else:
            result.append((last,b)); last=b
    result.append((last,p[-1]))
    return tuple(result),accepted


def flatten(parts,tol=.05):
    return [q for p in parts for q in (chords(p,tol) if len(p)==4 else [(p[0],p[1],0.)])]


def separated(a,b,gap,tol=.05):
    return all(segment_gap(x,y,z,w)-e-f>=gap+1e-8
               for x,y,e in flatten(a,tol) for z,w,f in flatten(b,tol))


def smooth(n,m,o,paths,r,gap=8.,tol=.05):
    if not isfinite(tol) or tol<=0: raise ValueError('invalid tolerance')
    original={k:tuple(zip(e['points'],e['points'][1:])) for k,e in paths.items()}
    parts={}; counts={}
    for k,e in paths.items(): parts[k],counts[k]=round_path(n,m,o,k,e['points'],r,tol)
    rejected=[]
    for k in sorted(parts):
        rev=k[::-1]
        if k<rev and rev in parts and not separated(parts[k],parts[rev],gap,tol):
            parts[k],parts[rev]=original[k],original[rev]
            counts[k]=counts[rev]=0; rejected.append(k)
    return parts,counts,tuple(rejected)


def export(n,m,o,paths,r,parts,sector_order=()):
    root=ET.fromstring(svg(n,m,o,paths,sector_order,r)); ns='{http://www.w3.org/2000/svg}'
    lines=root.findall(ns+'polyline')
    if len(lines)!=len(paths): raise ValueError('SVG arc mismatch')
    def xy(p): return ' '.join(repr(x) for x in p)
    for el,k in zip(lines,paths):
        seq=parts[k]; d='M '+xy(seq[0][0])
        for p in seq: d+=(' C ' if len(p)==4 else ' L ')+' '.join(xy(q) for q in p[1:])
        el.tag=ns+'path'; del el.attrib['points']; el.set('d',d)
    ET.register_namespace('',ns[1:-1])
    image=ET.tostring(root,encoding='unicode')
    return fit(image) if n else image


def render(desc,centers=None,sector_order=(),gap=8.,tol=.05):
    _,old,(n,m,o,p,r)=baseline(desc,centers,sector_order,gap)
    parts,counts,rejected=smooth(n,m,o,p,r,gap,tol)
    q={k:dict(e,points=(parts[k][0][0],)+tuple(b for a,b,err in flatten(parts[k],tol))) for k,e in p.items()}
    metrics=dict(corners=sum(counts.values()),routes=sum(c>0 for c in counts.values()),reverted_pairs=rejected,
                 before=audit(p),after=audit(q),proximity_before=proximity(p),proximity_after=proximity(q),
                 port_conflicts=old['port_after'],max_chord_error=max((err for s in parts.values() for a,b,err in flatten(s,tol)),default=0.))
    return export(n,m,o,p,r,parts,sector_order),metrics,(n,m,o,p,r,parts)
