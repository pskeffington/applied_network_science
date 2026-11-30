"""Per-retained-vertex radii in the existing polygon rendering pipeline."""
from collections import Counter
from math import isfinite
from adaptive_star import minimum_radius
from polygon_render import MARKER, build, svg
from render_pipeline import repair
from port_spacing import allocate, safe
from fit_labels import fit


def render(desc, centers=None, sector_order=(), gap=8.0):
    if not isfinite(gap) or gap <= 0:
        raise ValueError('invalid gap')
    counts=Counter(v for e in desc['edges'] for v in (e['source'],e['target']))
    radii={v:minimum_radius(counts[v],gap)+2 if minimum_radius(counts[v],gap)>MARKER else MARKER
           for n in desc['nodes'].values() for v in n['retained_ports']}
    nodes,markers,owner,paths=build(desc,centers,radii)
    paths,repaired,unresolved=repair(nodes,markers,owner,paths,gap,radii)
    paths,audit=allocate(nodes,markers,owner,paths,gap,radii)
    if any(not safe(nodes,markers,owner,k,e['points'],radii) for k,e in paths.items()):
        raise ValueError('unsafe final route')
    audit.update(repaired=repaired,unresolved=unresolved)
    image=svg(nodes,markers,owner,paths,sector_order,radii)
    return fit(image) if nodes else image,audit,(nodes,markers,owner,paths,radii)
