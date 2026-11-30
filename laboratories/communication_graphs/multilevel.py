"""Synthetic hierarchy views rebuilt from a checked canonical snapshot."""
from heapq import heappop, heappush
from math import inf
from archive import canonical, validate_snapshot, bundle, load, expand, digest
from cluster_reduce import reduce_partition

class Hierarchy:
    def __init__(self, snapshot, paths, terminals=()):
        body = validate_snapshot(snapshot)
        self._snapshot = canonical(snapshot)
        self.sectors = dict(body['vertices'])
        self.records = tuple(tuple(r) for r in body['records'])
        self.paths = {v: tuple(p) for v,p in paths.items()}
        if set(self.paths) != set(self.sectors) or any(not p or any(type(s) is not str or not s for s in p) for p in self.paths.values()):
            raise ValueError('invalid membership paths')
        # Leaf paths may be shared by members but cannot prefix another leaf.
        leaves = set(self.paths.values())
        if any(p[:i] in leaves for p in leaves for i in range(1,len(p))):
            raise ValueError('non-leaf membership')
        self.prefixes = {()} | {p[:i] for p in leaves for i in range(1,len(p)+1)}
        self.terminals = frozenset(terminals)
        if not self.terminals <= self.sectors.keys(): raise ValueError('unknown terminal')
        self.identity = digest([snapshot['snapshot'], sorted(self.paths.items()), sorted(self.terminals)])

    def state(self, expanded=()):
        x = frozenset(tuple(p) for p in expanded)
        if not x <= self.prefixes or any(p[:i] not in x for p in x for i in range(len(p))):
            raise ValueError('invalid expansion state')
        return x

    def open(self, state, prefix):
        return self.state(self.state(state) | {tuple(prefix)})

    def close(self, state, prefix):
        p=tuple(prefix)
        if p not in self.prefixes: raise ValueError('unknown cluster')
        return self.state(q for q in self.state(state) if q[:len(p)] != p)

    def view(self, state=()):
        import json
        x=self.state(state)
        groups={}
        for v,p in self.paths.items():
            groups[v]=next((('cluster',p[:i]) for i in range(len(p)+1) if p[:i] not in x), ('vertex',v))
        keep=self.terminals | {v for v,g in groups.items() if g[0]=='vertex'}
        reduced=reduce_partition(groups,self.records,keep)
        return load(bundle(json.loads(self._snapshot),reduced))


def query(view, source, target):
    """Return cost and original record keys; hidden endpoints are not unreachable."""
    a={u:[] for u in view['retained']}
    if source not in a or target not in a: raise ValueError('endpoint not retained; expand or retain it')
    for u,v,w,j in view['arcs']: a[u].append((v,w,j))
    d={source:0}; prev={}; heap=[(0,source)]
    while heap:
        cost,u=heappop(heap)
        if cost!=d[u]: continue
        if u==target:
            refs=[]
            while u!=source:
                u,j=prev[u]; refs.append(j)
            return cost, tuple(e for j in reversed(refs) for e in expand(view,j))
        for v,w,j in a[u]:
            if cost+w<d.get(v,inf):
                d[v]=cost+w; prev[v]=(u,j); heappush(heap,(d[v],v))
    return inf, ()
