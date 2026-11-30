"""Sparse sector aggregation of synthetic directed edge records."""
from collections import defaultdict


def aggregate(sectors, edges):
    """Return sector-pair integer sums and vertex roles; preserve zero edges.

    sectors maps hashable vertex IDs to hashable sector IDs. Each edge is
    (source, destination, nonnegative integer weight); duplicates are additive.
    All weights must represent the same additive quantity and time window.
    """
    incoming = {v: set() for v in sectors}
    outgoing = {v: set() for v in sectors}
    q = defaultdict(int)
    for u, v, w in edges:
        if u not in sectors or v not in sectors:
            raise ValueError('unknown vertex')
        if type(w) is not int or w < 0:
            raise ValueError('weight must be a nonnegative integer')
        q[sectors[u], sectors[v]] += w
        incoming[v].add(sectors[u])
        outgoing[u].add(sectors[v])
    roles = {}
    for v in sectors:
        i, o = incoming[v], outgoing[v]
        roles[v] = ('isolated' if not i and not o else
                    'hexagon' if len(i)>1 and len(o)>1 else
                    'rectangle' if len(i)>1 else 'diamond' if len(o)>1 else
                    'circle' if len(i|o)==1 else 'bridge')
    return dict(q), roles
