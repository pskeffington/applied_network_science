"""CG-05.2: fixed-position synthetic graph drawing comparison, not a layout solver."""
from collections import Counter
from html import escape
from itertools import combinations
from math import atan2, cos, dist, hypot, isfinite, pi, sin
from polygon_glyph import glyph, sector_fractions
from sparse_graph import aggregate

R = 48.0
RING = 56.0
GAP = 12.0
EPS = 1e-8
PALETTE = ('#2965a0', '#147e70', '#99512e', '#76529c', '#657380')
ROLES = ('isolated', 'circle', 'rectangle', 'diamond', 'hexagon', 'bridge')


def regular(n, r=R):
    return tuple((r*cos(-pi/2+2*pi*i/n), r*sin(-pi/2+2*pi*i/n)) for i in range(n))


def role_corners(role):
    if role == 'rectangle':
        return ((-40,-26),(40,-26),(40,26),(-40,26))
    return regular({'diamond':4, 'hexagon':6, 'bridge':3}[role]) if role in ('diamond','hexagon','bridge') else ()


def cross(a, b):
    return a[0]*b[1]-a[1]*b[0]


def sub(a, b):
    return (a[0]-b[0], a[1]-b[1])


def add(a, b):
    return (a[0]+b[0], a[1]+b[1])


def boundary(corners, direction):
    """Ray intersection with centered convex glyph, or the fallback circle."""
    norm = hypot(*direction)
    if norm == 0:
        raise ValueError('coincident ray endpoints')
    d = tuple(x/norm for x in direction)
    if not corners:
        return tuple(R*x for x in d)
    ts = []
    for a,b in zip(corners, corners[1:]+corners[:1]):
        e = sub(b,a)
        den = cross(d,e)
        if abs(den)>EPS:
            t = cross(a,e)/den
            u = cross(a,d)/den
            if t>=0 and -EPS<=u<=1+EPS:
                ts.append(t)
    return tuple(min(ts)*x for x in d)


def proper_cross(a,b,c,d):
    """Strict interior intersection; excludes touching and collinear segments."""
    p,q = cross(sub(b,a),sub(c,a)),cross(sub(b,a),sub(d,a))
    r,s = cross(sub(d,c),sub(a,c)),cross(sub(d,c),sub(b,c))
    return ((p>EPS and q<-EPS) or (q>EPS and p<-EPS)) and ((r>EPS and s<-EPS) or (s>EPS and r<-EPS))


def point_segment(p,a,b):
    dx,dy=sub(b,a)
    denom=dx*dx+dy*dy
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/denom)) if denom else 0
    return dist(p,(a[0]+t*dx,a[1]+t*dy))


def build(sectors, edges, positions, processing=(), mode='role'):
    """Loopless, single-layer fixture; parallel records collapse visually."""
    if mode not in ('role','adaptive') or set(positions)!=set(sectors):
        raise ValueError('invalid mode or positions')
    if any(len(p)!=2 or not all(isfinite(x) for x in p) for p in positions.values()) or len(set(positions.values()))!=len(positions):
        raise ValueError('positions must be distinct finite pairs')
    processing=set(processing)
    if not processing<=set(sectors):
        raise ValueError('unknown processing node')
    edges=tuple(edges)
    _,roles=aggregate(sectors,edges)
    weights=Counter()
    incoming={v:[] for v in sectors}
    for u,v,w in edges:
        if u==v:
            raise ValueError('self-loops not supported in this drawing')
        if (u,v) not in weights:
            incoming[v].append(u)
        weights[u,v]+=w
    order={v:i for i,v in enumerate(sectors)}
    nodes={}
    for v in sectors:
        src=tuple(sorted(incoming[v],key=order.get))
        counts=dict(Counter(sectors[u] for u in src))
        g=glyph(src,R,GAP)
        corners=role_corners(roles[v]) if mode=='role' else g['corners']
        ports={}
        if mode=='adaptive' and g['ports']:
            # Only cyclic shifts of bearing order; fixed polygon orientation.
            # Minimize squared distance from ideal radial positions to ports.
            bearing=sorted(src,key=lambda u:atan2(*sub(positions[u],positions[v])[::-1]))
            points=[p for _,p in g['ports']]
            def cost(shift):
                return sum(dist(boundary(corners,sub(positions[u],positions[v])),points[(i+shift)%len(src)])**2 for i,u in enumerate(bearing))
            shift=min(range(len(src)),key=cost)
            ports={u:points[(i+shift)%len(src)] for i,u in enumerate(bearing)}
        nodes[v]={'role':roles[v],'degree':len(src),'counts':counts,'fractions':sector_fractions(counts),'corners':corners,'ports':ports,'mode':g['mode'] if mode=='adaptive' else 'role','processing':v in processing}
    segments={}
    wrong_side=0
    for u,v in weights:
        target=nodes[v]
        p=target['ports'].get(u)
        if p is None:
            p=boundary(target['corners'],sub(positions[u],positions[v]))
        end=add(positions[v],p)
        start=add(positions[u],boundary(nodes[u]['corners'],sub(end,positions[u])))
        segments[u,v]=(start,end)
        if u in target['ports']:
            # Regular-polygon side midpoint normal is radial. A negative
            # dot product means a straight approach enters the glyph interior.
            a=sub(start,end)
            if a[0]*p[0]+a[1]*p[1]<-EPS:
                wrong_side+=1
    return nodes,segments,weights,wrong_side


def metrics(positions,nodes,segments,wrong_side,mode):
    env=RING+3 if mode=='adaptive' else R
    crossing=sum(proper_cross(*a,*b) for (e,a),(f,b) in combinations(segments.items(),2) if not set(e)&set(f))
    overlap=sum(dist(a,b)<2*env for a,b in combinations(positions.values(),2))
    other_hits=sum(point_segment(p,*line)<env-EPS for e,line in segments.items() for v,p in positions.items() if v not in e)
    incoming={v:[] for v in nodes}
    for (_,v),(_,end) in segments.items(): incoming[v].append(end)
    gaps=[dist(a,b) for points in incoming.values() for a,b in combinations(points,2)]
    xs,ys=zip(*positions.values()) if positions else ((),())
    area=(max(xs)-min(xs)+2*env)*(max(ys)-min(ys)+2*env) if positions else 0
    return {'vertices':len(nodes),'displayed_edges':len(segments),'proper_nonincident_crossings':crossing,'envelope_overlap_pairs':overlap,'edge_other_envelope_hits':other_hits,'min_incoming_endpoint_gap':round(min(gaps),3) if gaps else None,'wrong_side_dedicated_approaches':wrong_side,'envelope_bbox_area':area,'total_segment_length':round(sum(dist(*line) for line in segments.values()),3)}


def fixture():
    # Fictional logical endpoint graph, one observation window. No real sites.
    sectors=dict(zip(('A1','A2','C1','H','R','D','B','C2','Z'),'AACBBABCA'))
    positions=dict(zip(sectors,((125,140),(125,330),(125,520),(385,140),(385,330),(385,520),(645,520),(645,140),(645,330))))
    edges=[('A1','R',2),('A1','R',3),('A2','R',0),('C1','R',4),('A1','H',3),('C1','H',2),('H','A2',1),('H','C2',3),('D','B',2),('D','C2',1),('B','C2',2)]
    return sectors,edges,positions,('H',)


def render(sectors,edges,positions,processing=(),mode='role'):
    nodes,lines,weights,wrong=build(sectors,edges,positions,processing,mode)
    labels=tuple(dict.fromkeys(sectors.values()))
    if len(labels)>len(PALETTE):
        raise ValueError('teaching renderer supports at most five sector colors')
    colors=dict(zip(labels,PALETTE))
    def txt(x,y,t,size=12):
        return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle">{escape(str(t))}</text>'
    def shape(x,y,corners,dashed=False,r=R,scale=1):
        dash=' stroke-dasharray="5 4"' if dashed else ''
        style=f'fill="#edf3f8" stroke="#294d69" stroke-width="1.6"{dash}'
        if corners:
            pts=' '.join(f'{x+scale*a:.4f},{y+scale*b:.4f}' for a,b in corners)
            return f'<polygon points="{pts}" {style}/>'
        return f'<circle cx="{x}" cy="{y}" r="{r}" {style}/>'
    xs,ys=zip(*positions.values()) if positions else ((0,),(0,))
    left=min(xs)-90; top=min(ys)-120; width=max(xs)-min(xs)+180; height=max(ys)-min(ys)+310
    mid=left+width/2
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{left} {top} {width} {height}" width="{width}" height="{height}" font-family="sans-serif" fill="#172b3d">',f'<rect x="{left}" y="{top}" width="{width}" height="{height}" fill="white"/>','<defs><marker id="arrow" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6 Z" fill="#68849a"/></marker></defs>',txt(mid,top+24,'Fixed role glyphs' if mode=='role' else 'Degree geometry + sector proportions',20),txt(mid,top+45,'Fictional logical message graph | edge presence includes zero weights',11)]
    for (u,v),(a,b) in lines.items():
        port=nodes[v]["ports"].get(u)
        delta=sub(a,b)
        bad=port is not None and delta[0]*port[0]+delta[1]*port[1]<-EPS
        style='stroke="#aa4646" stroke-dasharray="5 3"' if bad else 'stroke="#68849a"'
        out.append(f'<line x1="{a[0]:.4f}" y1="{a[1]:.4f}" x2="{b[0]:.4f}" y2="{b[1]:.4f}" {style} stroke-width="1.5" marker-end="url(#arrow)"/>')
    for v,n in nodes.items():
        x,y=positions[v]
        out.append(shape(x,y,n['corners'],n['role']=='isolated'))
        if mode=='adaptive':
            t=-pi/2
            for s,f in n['fractions'].items():
                dt=2*pi*float(f)
                if f==1:
                    out.append(f'<circle cx="{x}" cy="{y}" r="{RING}" fill="none" stroke="{colors[s]}" stroke-width="6"/>')
                else:
                    a,b=x+RING*cos(t),y+RING*sin(t)
                    c,d=x+RING*cos(t+dt),y+RING*sin(t+dt)
                    out.append(f'<path d="M {a:.4f} {b:.4f} A {RING} {RING} 0 {int(f>0.5)} 1 {c:.4f} {d:.4f}" fill="none" stroke="{colors[s]}" stroke-width="6"/>')
                t+=dt
            for a,b in n['ports'].values(): out.append(f'<circle cx="{x+a:.4f}" cy="{y+b:.4f}" r="2.5" fill="#294d69"/>')
            out.append(shape(x,y-15,role_corners(n['role']),n['role']=='isolated',10,.21))
            out.append(txt(x,y+12,n['degree'],17))
        else:
            out.append(txt(x,y+5,n['degree'],17))
        if n['processing']: out.append(txt(x+25,y-21,'P',13))
        out.append(txt(x,y+75,f'{v} [{sectors[v]}] | {n["role"]}',11))
        if mode=='adaptive': out.append(txt(x,y+90,' '.join(f'{s}:{c}' for s,c in n['counts'].items()),10))
    legend_y=max(ys)+120
    out.append(txt(mid,legend_y,'P = processing attribute | center number = distinct incoming vertices',11))
    if mode=='adaptive':
        out.append(txt(mid,legend_y+16,'Ring = incoming sector shares; exact counts below each node',11))
        for i,(sector,color) in enumerate(colors.items()):
            x=mid+(i-(len(colors)-1)/2)*65
            out.append(f'<rect x="{x-18}" y="{legend_y+26}" width="10" height="10" fill="{color}"/>')
            out.append(txt(x+8,legend_y+35,sector,11))
        out.append(txt(mid,legend_y+54,'Red dashed edges: wrong-side port approaches (routing defect)',11))
    out.append('</svg>')
    return '\n'.join(out)+'\n',metrics(positions,nodes,lines,wrong,mode)


if __name__=='__main__':
    import json
    from pathlib import Path
    for mode in ('role','adaptive'):
        svg,result=render(*fixture(),mode=mode)
        Path(f'graph-{mode}.svg').write_text(svg,encoding='utf-8')
        print(mode,json.dumps(result,sort_keys=True))
