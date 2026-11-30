"""Capacity-aware radial layout for a single retained incoming-star hub.
Reject unsupported topologies instead of silently changing the query graph.
"""
from itertools import combinations
from math import cos, sin, pi, isfinite
from polygon_render import MARKER, CLEARANCE, EPS, norm, segment_distance, svg
from port_spacing import capacity


def minimum_radius(count, gap=8.0):
    if type(count) is not int or count < 0 or not isfinite(gap) or gap <= 0:
        raise ValueError('invalid count or gap')
    return MARKER if count < 2 else max(MARKER, gap/(2*sin(pi/count)))


def build_star(desc, gap=8.0):
    edges=desc['edges']; groups=desc['nodes']
    if not edges or len({e['target'] for e in edges}) != 1:
        raise ValueError('expected one incoming star')
    hub=edges[0]['target']; hg=edges[0]['target_group']
    owner={v:g for g,n in groups.items() for v in n['retained_ports']}
    if len(owner)!=sum(len(n['retained_ports']) for n in groups.values()):
        raise ValueError('duplicate marker')
    sources=sorted({e['source'] for e in edges},key=lambda v:(repr(owner[v]),v))
    if (hub in sources or len(sources)!=len(edges) or set(owner)!=set(sources)|{hub}
            or groups[hg]['retained_ports']!=(hub,) or any(owner[v]==hg for v in sources)
            or set(owner.values())!=set(groups)):
        raise ValueError('expected isolated hub container and source-only containers')
    if any(e['source_group']!=owner[e['source']] or e['target_group']!=hg for e in edges):
        raise ValueError('invalid endpoint ownership')
    if any(n['shape']=='polygon' for n in groups.values()):
        raise ValueError('radial star layout supports circular/aggregate containers only')
    r=minimum_radius(len(sources),gap)+2
    radii={v:(r if v==hub else MARKER) for v in owner}
    for ring in (400,600,900,1350,2025,3037.5):
        markers={hub:(0.,0.)}
        for i,v in enumerate(sources):
            t=2*pi*i/len(sources)-pi/2
            markers[v]=(ring*cos(t),ring*sin(t))
        nodes={}
        for g,n in groups.items():
            ids=n['retained_ports']; c=tuple(sum(markers[v][j] for v in ids)/len(ids) for j in (0,1))
            radius=max(48,max(norm(c,markers[v])+radii[v]+18 for v in ids))
            nodes[g]=dict(center=c,radius=radius,envelope=radius+12,corners=(),polygon=False,
                          degree=n['external_degree'],member_count=n['member_count'],shares=n['sector_shares'])
        if any(norm(a['center'],b['center'])<a['envelope']+b['envelope']+2*CLEARANCE+16
               for a,b in combinations(nodes.values(),2)):
            continue
        paths={}
        for e in edges:
            u=e['source']; a=markers[u]; unit=tuple(x/ring for x in a)
            paths[u,hub]=dict(points=(tuple(x*(ring-MARKER) for x in unit),tuple(x*r for x in unit)),
                              cost=e['cost'],witness=e['witness'],derived=e['derived'])
        if any(segment_distance(c,*e['points'])<radii[v]+CLEARANCE-EPS
               for k,e in paths.items() for v,c in markers.items() if v not in k):
            continue
        if any(segment_distance(n['center'],*e['points'])<n['envelope']+CLEARANCE-EPS
               for k,e in paths.items() for g,n in nodes.items() if g not in (owner[k[0]],hg)):
            continue
        return nodes,markers,owner,paths,radii
    raise ValueError('no safe radial star layout in candidate radii')


def render(desc, gap=8.0):
    nodes,markers,owner,paths,radii=build_star(desc,gap)
    image=svg(nodes,markers,owner,paths)
    for v,(x,y) in markers.items():
        if radii[v]!=MARKER:
            old=f'<circle cx="{x}" cy="{y}" r="{MARKER}" fill="#27485f"'
            if image.count(old)!=1: raise ValueError('marker serialization changed')
            image=image.replace(old,f'<circle cx="{x}" cy="{y}" r="{radii[v]}" fill="#27485f"')
    return image,(nodes,markers,owner,paths,radii)
