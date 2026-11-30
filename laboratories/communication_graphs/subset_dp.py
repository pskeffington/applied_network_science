"""Exact support-only elimination ordering, with two-pass lexicographic DP."""
from math import inf


def optimize(vertices, edges, retain):
    v = tuple(vertices)
    if len(set(v)) != len(v):
        raise ValueError('duplicate vertex')
    keep = set(retain)
    if not keep <= set(v):
        raise ValueError('unknown retained vertex')
    internal = tuple(u for u in v if u not in keep)
    a = {u: set() for u in v}
    for u, w in edges:
        if u not in a or w not in a or u == w:
            raise ValueError('invalid loopless edge')
        a[u].add(w)
    k = len(internal)
    if k > 18:
        raise ValueError('prototype limit: 18 internal vertices')
    size = 1 << k
    states = [None] * size
    states[0] = a
    m = [0] * size
    for s in range(size):
        if s:
            bit = s & -s
            h = internal[bit.bit_length() - 1]
            p = states[s ^ bit]
            states[s] = {u: (row - {h}) | ((p[h] - {u}) if h in row else set())
                         for u, row in p.items() if u != h}
        m[s] = sum(map(len, states[s].values()))
    peak = [inf] * size
    peak[0] = m[0]
    for s in range(1, size):
        peak[s] = min(max(peak[s ^ (1 << i)], m[s]) for i in range(k) if s & (1 << i))
    limit = peak[-1]
    work = [inf] * size
    parent = [None] * size
    work[0] = 0
    for s in range(1, size):
        if m[s] > limit:
            continue
        for i, h in enumerate(internal):
            if not s & (1 << i):
                continue
            p = s ^ (1 << i)
            if work[p] == inf:
                continue
            a = states[p]
            pred = [u for u in a if h in a[u]]
            q = a[h]
            cost = len(pred) * len(q) - sum(u in q for u in pred)
            candidate = work[p] + cost
            if candidate < work[s]:
                work[s], parent[s] = candidate, i
    order = []
    s = size - 1
    while s:
        i = parent[s]
        order.append(internal[i])
        s ^= 1 << i
    return (limit, work[-1]), tuple(reversed(order)), states[-1]
