"""Original-edge glyph profiles, independent of reduced shortcut geometry."""
from collections import Counter
from fractions import Fraction


def profiles(sectors, records, groups, retained):
    if set(groups) != set(sectors) or not set(retained) <= set(sectors):
        raise ValueError('invalid membership or retained IDs')
    members = {}
    for v, g in groups.items():
        members.setdefault(g, set()).add(v)
    incoming = {g: set() for g in members}
    boundary = {g: set() for g in members}
    seen = set()
    for rid, u, v, w in records:
        if rid in seen or u not in groups or v not in groups or type(w) is not int or w < 0:
            raise ValueError('invalid record')
        seen.add(rid)
        a, b = groups[u], groups[v]
        if a != b:
            incoming[b].add(u)
            boundary[a].add(u)
            boundary[b].add(v)
    retained = set(retained)
    if any(not b <= retained for b in boundary.values()):
        raise ValueError('missing boundary vertex')
    result = {}
    for g, vs in members.items():
        src = incoming[g]
        counts = dict(Counter(sectors[u] for u in src))
        result[g] = dict(members=frozenset(vs), sources=frozenset(src), degree=len(src),
                         counts=counts, shares={s: Fraction(c, len(src)) for s, c in counts.items()},
                         boundary=frozenset(boundary[g]), retained=frozenset(vs & retained))
    return result
