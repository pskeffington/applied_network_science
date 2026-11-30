"""Exact reachability abstractions for finite synthetic directed graphs."""

def adjacency(vertices, edges):
    adj = {v: set() for v in vertices}
    for u, v in edges:
        if u not in adj or v not in adj:
            raise ValueError('unknown endpoint')
        adj[u].add(v)
    return adj


def reach(adj, source):
    seen, stack = {source}, [source]
    while stack:
        for v in adj[stack.pop()]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return seen


def components(adj):
    """Iterative Kosaraju SCC decomposition; no recursion-depth limit."""
    seen, finish = set(), []
    for root in adj:
        if root in seen:
            continue
        seen.add(root)
        stack = [(root, iter(adj[root]))]
        while stack:
            u, it = stack[-1]
            v = next(it, _END)
            if v is _END:
                finish.append(u)
                stack.pop()
            elif v not in seen:
                seen.add(v)
                stack.append((v, iter(adj[v])))
    rev = {v: set() for v in adj}
    for u in adj:
        for v in adj[u]:
            rev[v].add(u)
    ids = {}
    count = 0
    for root in reversed(finish):
        if root in ids:
            continue
        ids[root] = count
        stack = [root]
        while stack:
            for v in rev[stack.pop()]:
                if v not in ids:
                    ids[v] = count
                    stack.append(v)
        count += 1
    return ids


_END = object()


def condense(adj, sectors=None):
    """Contract global SCCs, or SCCs of each sector-induced subgraph.

    Retain original vertex-to-component map for endpoint queries.
    """
    if sectors is not None and set(sectors) != set(adj):
        raise ValueError('sector mapping must cover exactly the vertices')
    within = adj if sectors is None else {
        u: {v for v in vs if sectors[u] == sectors[v]} for u, vs in adj.items()}
    ids = components(within)
    reduced = {i: set() for i in ids.values()}
    for u, vs in adj.items():
        for v in vs:
            if ids[u] != ids[v]:
                reduced[ids[u]].add(ids[v])
    return ids, reduced


def boundary_reduce(adj, sectors, terminals=()):
    """Retain intersector edge endpoints plus requested query terminals.

    Replace within-sector paths between retained vertices by shortcut edges.
    Exact only for retained endpoints; not necessarily smaller in edge count.
    """
    if set(sectors) != set(adj):
        raise ValueError('sector mapping must cover exactly the vertices')
    keep = set(terminals)
    if not keep <= set(adj):
        raise ValueError('unknown terminal')
    cross = []
    within = {u: set() for u in adj}
    for u, vs in adj.items():
        for v in vs:
            if sectors[u] == sectors[v]:
                within[u].add(v)
            else:
                keep.update((u, v))
                cross.append((u, v))
    reduced = adjacency(keep, cross)
    for u in keep:
        reduced[u].update((reach(within, u) & keep) - {u})
    return reduced


def sector_relation(adj, sectors):
    """Existential endpoint reachability; not necessarily transitive."""
    if set(sectors) != set(adj):
        raise ValueError('sector mapping must cover exactly the vertices')
    return {(sectors[u], sectors[v]) for u in adj for v in reach(adj, u)}
