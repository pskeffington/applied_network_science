"""Fixed-view RSNR SVG renderer; geometry never changes query graph arcs."""
from math import cos, sin, pi, hypot, sqrt, ceil, isfinite, atan2
from itertools import combinations
from heapq import heappush, heappop
from html import escape

MARKER = 13.0
CLEARANCE = 4.0
EPS = 1e-7
PALETTE = ('#2878a6', '#178477', '#a36b24', '#7756a5', '#b65069', '#596b78')


def norm(a,b):
    return hypot(a[0]-b[0],a[1]-b[1])


def segment_distance(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]
    z=dx*dx+dy*dy
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/z)) if z else 0
    return norm(p,(a[0]+t*dx,a[1]+t*dy))


def regular(n,r,c):
    return tuple((c[0]+r*cos(-pi/2+2*pi*i/n),c[1]+r*sin(-pi/2+2*pi*i/n)) for i in range(n))


def contains(p,poly,margin=0):
    return all(((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]))/norm(a,b)>=margin-EPS
               for a,b in zip(poly,poly[1:]+poly[:1]))


def build(desc, centers=None, radii=None):
    groups=sorted(desc['nodes'],key=repr)
    nodes={}; markers={}; owner={}
    ids_all={v for n in desc['nodes'].values() for v in n['retained_ports']}
    radii=dict.fromkeys(ids_all,MARKER) if radii is None else dict(radii)
    if set(radii)!=ids_all or any(not isfinite(r) or r<=0 for r in radii.values()):
        raise ValueError('invalid marker radii')
    # A conservative bounding radius includes the perimeter sector ring.
    for g in groups:
        n=desc['nodes'][g]; ids=n['retained_ports']; d=n['external_degree']; count=len(ids)
        cols=max(1,ceil(sqrt(count))); rows=max(1,ceil(count/cols))
        pitch=max(44,2*max((radii[v] for v in ids),default=MARKER)+18)
        offsets=[((i%cols-(cols-1)/2)*pitch,(i//cols-(rows-1)/2)*pitch) for i in range(count)]
        need=max((hypot(*p)+radii[v] for p,v in zip(offsets,ids)),default=MARKER)+18
        polygon=n['shape']=='polygon' and d>=3
        r=max(48,need/(cos(pi/d) if polygon else 1))
        nodes[g]=dict(radius=r,envelope=r+12,offsets=offsets,polygon=polygon,degree=d,
                      member_count=n['member_count'],shares=n['sector_shares'])
    spacing=2*max((n['envelope'] for n in nodes.values()),default=48)+90
    if centers is None:
        cols=max(1,ceil(sqrt(len(groups))))
        centers={g:(110+i%cols*spacing,130+i//cols*spacing) for i,g in enumerate(groups)}
    if set(centers)!=set(groups) or any(len(p)!=2 or not all(isfinite(x) for x in p) for p in centers.values()):
        raise ValueError('invalid centers')
    for a,b in combinations(groups,2):
        if norm(centers[a],centers[b])<nodes[a]['envelope']+nodes[b]['envelope']+2*CLEARANCE+16:
            raise ValueError('overlapping routing envelopes')
    for g,n in nodes.items():
        c=centers[g]; n['center']=c
        n['corners']=regular(n['degree'],n['radius'],c) if n['polygon'] else ()
        for v,p in zip(desc['nodes'][g]['retained_ports'],n.pop('offsets')):
            if v in markers: raise ValueError('duplicate retained marker')
            markers[v]=(c[0]+p[0],c[1]+p[1]); owner[v]=g
    paths={}
    for e in desc['edges']:
        u,v=e['source'],e['target']; pair=(u,v)
        if pair in paths or u==v or owner[u]!=e['source_group'] or owner[v]!=e['target_group']:
            raise ValueError('invalid arc')
        gu,gv=owner[u],owner[v]; a,b=markers[u],markers[v]
        obstacles=[(p,radii[k]) for k,p in markers.items() if k not in pair]
        obstacles += [(n['center'],n['envelope']) for g,n in nodes.items() if g not in (gu,gv)]
        # Include endpoint markers as obstacles except on their incident segment.
        obstacles += [(a,radii[u]),(b,radii[v])]
        internal=gu==gv; shape=nodes[gu]
        def inside(p):
            if not internal: return True
            return contains(p,shape['corners'],2) if shape['corners'] else norm(p,shape['center'])<=shape['radius']-2+EPS
        # Circumscribed sampling ensures adjacent candidate segments can clear discs.
        points=[a,b]
        for p,r in obstacles:
            rr=(r+CLEARANCE+1)/cos(pi/16)
            points.extend(q for q in regular(16,rr,p) if inside(q))
        def visible(i,j):
            x,y=points[i],points[j]
            if norm(x,y)<=EPS: return False
            for k,(p,r) in enumerate(obstacles):
                if k==len(obstacles)-2 and 0 in (i,j): continue
                if k==len(obstacles)-1 and 1 in (i,j): continue
                if segment_distance(p,x,y)<r+CLEARANCE-EPS: return False
            return True
        adj=[[] for _ in points]
        for i,j in combinations(range(len(points)),2):
            if visible(i,j):
                w=norm(points[i],points[j]); adj[i].append((j,w)); adj[j].append((i,w))
        q=[(0,0)]; best={0:0}; prev={}
        while q:
            cost,i=heappop(q)
            if cost!=best[i]: continue
            if i==1: break
            for j,w in adj[i]:
                if cost+w<best.get(j,float('inf')):
                    best[j]=cost+w; prev[j]=i; heappush(q,(cost+w,j))
        if 1 not in best: raise ValueError('no sampled route for '+repr(pair))
        ix=[1]
        while ix[-1]!=0: ix.append(prev[ix[-1]])
        p=[points[i] for i in reversed(ix)]
        def clip(a,b,r):
            length=norm(a,b)
            return tuple(x+(y-x)*r/length for x,y in zip(a,b))
        p[0]=clip(a,p[1],radii[u]); p[-1]=clip(b,p[-2] if len(p)>2 else a,radii[v])
        paths[pair]=dict(points=tuple(p),derived=e['derived'],cost=e['cost'],witness=e['witness'])
    return nodes,markers,owner,paths


def svg(nodes,markers,owner,paths,sector_order=(),radii=None):
    radii=dict.fromkeys(markers,MARKER) if radii is None else radii
    if not nodes: return '<svg xmlns="http://www.w3.org/2000/svg" width="200" height="100"/>\n'
    xs=[n['center'][0]+s*n['envelope'] for n in nodes.values() for s in (-1,1)]
    ys=[n['center'][1]+s*n['envelope'] for n in nodes.values() for s in (-1,1)]
    for e in paths.values():
        xs.extend(p[0] for p in e['points']); ys.extend(p[1] for p in e['points'])
    segments=[(a,b) for e in paths.values() for a,b in zip(e['points'],e['points'][1:])]
    labels={}
    for g,n in nodes.items():
        x,y=n['center']; r=n['envelope']
        name='/'.join(g[1]) if g[0]=='cluster' and g[1] else ('root' if g[0]=='cluster' else str(g[1]))
        label=name+' | d='+str(n['degree'])+' | n='+str(n['member_count'])
        half=max(12,len(label)*3.3); rr=hypot(half,7)
        # Conservative approximate text bounding circle; keep labels off routes.
        for angle in (-pi/2,pi/2,0,pi,pi/4,-pi/4,3*pi/4,-3*pi/4):
            q=(x+(r+rr+7)*cos(angle),y+(r+rr+7)*sin(angle))
            if all(segment_distance(q,a,b)>rr+2 for a,b in segments) and all(norm(q,m['center'])>rr+m['envelope'] for m in nodes.values()) and all(norm(q,l[0])>rr+l[1] for l in labels.values() if l is not None):
                labels[g]=(q,rr,label); xs.extend((q[0]-half,q[0]+half)); ys.extend((q[1]-8,q[1]+8)); break
        else:
            # Preserve information in the legend rather than obscure a path.
            labels[g]=None
    left,top=min(xs)-28,min(ys)-70; width=max(xs)-left+28; height=max(ys)-top+80+22*sum(x is None for x in labels.values())
    sectors=sorted(set(sector_order)|{s for n in nodes.values() for s in n['shares']}); colors={s:PALETTE[i%len(PALETTE)] for i,s in enumerate(sectors)}
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{left} {top} {width} {height}" width="{width}" height="{height}" font-family="DejaVu Sans,sans-serif">',f'<rect x="{left}" y="{top}" width="{width}" height="{height}" fill="#fff"/>']
    def text(x,y,t,size=12,fill='#213448'):
        out.append(f'<text x="{x:.3f}" y="{y:.3f}" text-anchor="middle" font-size="{size}" fill="{fill}">{escape(str(t))}</text>')
    text(left+width/2,top+26,'RSNR | Exact boundary graph',19)
    text(left+width/2,top+44,'Polygon = original external degree; circles = retained vertices',11)
    for g,n in nodes.items():
        x,y=n['center']; r=n['radius']; ring=r+7
        if n['corners']:
            pts=' '.join(f'{a:.4f},{b:.4f}' for a,b in n['corners']); out.append(f'<polygon points="{pts}" fill="#eaf2f7" stroke="#315d7a" stroke-width="1.5"/>')
        else: out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#eaf2f7" stroke="#315d7a" stroke-width="1.5"/>')
        offset=0
        for s,f in sorted(n['shares'].items()):
            perimeter=2*pi*ring; length=float(f)*perimeter
            out.append(f'<circle cx="{x}" cy="{y}" r="{ring}" fill="none" stroke="{colors[s]}" stroke-width="5" stroke-dasharray="{length:.5f} {max(0,perimeter-length):.5f}" stroke-dashoffset="{-offset:.5f}" transform="rotate(-90 {x} {y})"/>'); offset+=length
        if labels[g] is not None:
            q,_,label=labels[g]; text(q[0],q[1]+4,label,11)
    for (u,v),e in paths.items():
        p=e['points']; color='#ad7023' if e['derived'] else '#42647c'; dash=' stroke-dasharray="6 4"' if e['derived'] else ''
        pts=' '.join(f'{x:.4f},{y:.4f}' for x,y in p)
        out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="1.8" fill="none"{dash}/>')
        a,b=p[-2:]; t=atan2(b[1]-a[1],b[0]-a[0]); arrow=[b,(b[0]-9*cos(t)+4*sin(t),b[1]-9*sin(t)-4*cos(t)),(b[0]-9*cos(t)-4*sin(t),b[1]-9*sin(t)+4*cos(t))]
        out.append('<polygon points="'+' '.join(f'{x:.4f},{y:.4f}' for x,y in arrow)+f'" fill="{color}"/>')
        a,b=max(zip(p,p[1:]),key=lambda s:norm(*s)); length=norm(a,b); text((a[0]+b[0])/2+12*(b[1]-a[1])/length,(a[1]+b[1])/2-12*(b[0]-a[0])/length+4,e['cost'],11,color)
    for v,(x,y) in markers.items():
        out.append(f'<circle cx="{x}" cy="{y}" r="{radii[v]}" fill="#27485f" stroke="white" stroke-width="1.5"/>'); text(x,y+4,v,10,'white')
    missing=[g for g,l in labels.items() if l is None]
    for i,g in enumerate(missing):
        n=nodes[g]; text(left+width/2,top+height-60-22*(len(missing)-i),str(g)+' | d='+str(n['degree'])+' | n='+str(n['member_count']),11)
    text(left+width/2,top+height-42,'Solid: original arc   |   Dashed: derived shortcut   |   d: source degree   n: members',11)
    for i,s in enumerate(sectors):
        x=left+width/2+(i-(len(sectors)-1)/2)*85
        text(x,top+height-20,s,11,colors[s])
    return '\n'.join(out+['</svg>'])+'\n'
