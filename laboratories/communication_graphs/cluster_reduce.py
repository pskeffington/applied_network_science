"""Exact partition-boundary reduction with original record witnesses."""
from collections import defaultdict


def reduce_partition(sectors, records, terminals=()):
    records = tuple(records)
    keep = set(terminals)
    if not keep <= sectors.keys():
        raise ValueError('unknown terminal')
    groups = defaultdict(list)
    for v, s in sectors.items():
        groups[s].append(v)
    local = {s: {v: {} for v in vs} for s, vs in groups.items()}
    cross = []
    ids = set()
    def put(row, v, cost, witness):
        if v not in row or cost < row[v][0]:
            row[v] = (cost, witness)
    for rid, u, v, w in records:
        if rid in ids or u not in sectors or v not in sectors or type(w) is not int or w < 0:
            raise ValueError('invalid record')
        ids.add(rid)
        if sectors[u] != sectors[v]:
            keep.update((u, v))
            cross.append((rid, u, v, w))
        elif u != v:
            put(local[sectors[u]][u], v, w, (rid,))
    result = {v: {} for v in sectors if v in keep}
    for a in local.values():
        for h in list(a):
            if h in keep:
                continue
            for u in list(a):
                if h not in a[u]:
                    continue
                x, p = a[u].pop(h)
                for v, (y, q) in a[h].items():
                    if u != v:
                        put(a[u], v, x + y, p + q)
            del a[h]
        for u, row in a.items():
            result[u].update(row)
    for rid, u, v, w in cross:
        put(result[u], v, w, (rid,))
    return result
