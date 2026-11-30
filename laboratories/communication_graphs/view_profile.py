"""Synthetic RSNR view adapter: source slots are not graph ports."""
from archive import digest
from cluster_profile import profiles
from polygon_glyph import glyph


def describe(hierarchy, state=(), radius=48.0, min_gap=12.0):
    state = hierarchy.state(state)
    groups = {v: next((('cluster', p[:i]) for i in range(len(p)+1)
                       if p[:i] not in state), ('vertex', v))
              for v, p in hierarchy.paths.items()}
    view = hierarchy.view(state)
    data = profiles(hierarchy.sectors, hierarchy.records, groups, view['retained'])
    nodes = {}
    for g, p in data.items():
        shape = glyph(sorted(p['sources']), radius, min_gap)
        nodes[g] = dict(member_count=len(p['members']), external_degree=p['degree'],
                        members=tuple(sorted(p['members'])), sources=tuple(sorted(p['sources'])),
                        sector_counts=p['counts'], sector_shares=p['shares'],
                        boundary_ports=tuple(sorted(p['boundary'])),
                        retained_ports=tuple(sorted(p['retained'])),
                        shape=shape['mode'], corners=shape['corners'],
                        source_slots=shape['ports'], shortcut_in=0, shortcut_out=0)
    edges = []
    for u, v, w, ref in view['arcs']:
        derived = view['nodes'][ref][0] != 'edge'
        edges.append(dict(source=u, target=v, cost=w, witness=ref,
                          source_group=groups[u], target_group=groups[v], derived=derived))
        if derived:
            nodes[groups[u]]['shortcut_out'] += 1
            nodes[groups[v]]['shortcut_in'] += 1
    return dict(identity=digest([hierarchy.identity, sorted(state), view]),
                snapshot=view['snapshot']['snapshot'], expanded=tuple(sorted(state)),
                nodes=nodes, edges=edges, query_view=view)
