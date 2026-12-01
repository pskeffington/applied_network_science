"""Chapter 9 optimization methods with small, explicit teaching fixtures.

Only Python's standard library is required. Costs and capacities are model
inputs; route records in OpenFlights are never interpreted as either.
"""
from collections import deque
from itertools import combinations, permutations
from math import inf, isfinite


def dijkstra(vertices, arcs, source):
    """Return nonnegative additive shortest distances and predecessor paths."""
    vertices = tuple(vertices)
    if len(set(vertices)) != len(vertices) or source not in vertices:
        raise ValueError("vertices must be unique and include source")
    adj = {v: [] for v in vertices}
    for u, v, cost in arcs:
        if u not in adj or v not in adj or not isfinite(cost) or cost < 0:
            raise ValueError("arc endpoints and finite nonnegative costs required")
        adj[u].append((v, cost))
    dist = dict.fromkeys(vertices, inf)
    pred = {}
    dist[source] = 0
    unsettled = set(vertices)
    while unsettled:
        u = min(unsettled, key=dist.__getitem__)
        if dist[u] == inf:
            break
        unsettled.remove(u)
        for v, cost in adj[u]:
            candidate = dist[u] + cost
            if candidate < dist[v]:
                dist[v], pred[v] = candidate, u
    paths = {}
    for target, value in dist.items():
        if value == inf:
            paths[target] = None
            continue
        route = [target]
        while route[-1] != source:
            route.append(pred[route[-1]])
        paths[target] = tuple(reversed(route))
    return dist, paths


def bellman_ford(vertices, arcs, source):
    """Independent shortest-path oracle; rejects a reachable negative cycle."""
    vertices = tuple(vertices)
    dist = dict.fromkeys(vertices, inf)
    dist[source] = 0
    for _ in range(max(0, len(vertices) - 1)):
        changed = False
        for u, v, cost in arcs:
            if dist[u] != inf and dist[u] + cost < dist[v]:
                dist[v], changed = dist[u] + cost, True
        if not changed:
            break
    if any(dist[u] != inf and dist[u] + cost < dist[v] for u, v, cost in arcs):
        raise ValueError("reachable negative-cost cycle")
    return dist


class UnionFind:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}
        self.rank = dict.fromkeys(vertices, 0)

    def find(self, value):
        while self.parent[value] != value:
            self.parent[value] = self.parent[self.parent[value]]
            value = self.parent[value]
        return value

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self.rank[a] < self.rank[b]:
            a, b = b, a
        self.parent[b] = a
        if self.rank[a] == self.rank[b]:
            self.rank[a] += 1
        return True


def kruskal(vertices, edges):
    """Return a minimum spanning forest of an undirected weighted graph."""
    vertices = tuple(vertices)
    if len(set(vertices)) != len(vertices):
        raise ValueError("vertices must be unique")
    uf = UnionFind(vertices)
    chosen = []
    for u, v, cost in sorted(edges, key=lambda edge: edge[2]):
        if u not in uf.parent or v not in uf.parent or u == v or not isfinite(cost):
            raise ValueError("known distinct endpoints and finite costs required")
        if uf.union(u, v):
            chosen.append((u, v, cost))
    return tuple(chosen), sum(edge[2] for edge in chosen)


def exhaustive_tree_cost(vertices, edges):
    """Independent small-graph oracle by enumerating all forest edge subsets."""
    vertices = tuple(vertices)
    components = UnionFind(vertices)
    for u, v, _ in edges:
        components.union(u, v)
    target_components = len({components.find(v) for v in vertices})
    best = inf
    for size in range(max(0, len(vertices) - target_components + 1)):
        for candidate in combinations(edges, size):
            uf = UnionFind(vertices)
            if all(uf.union(u, v) for u, v, _ in candidate) and len({uf.find(v) for v in vertices}) == target_components:
                best = min(best, sum(cost for _, _, cost in candidate))
    return best


def max_flow(vertices, arcs, source, sink):
    """Edmonds-Karp max flow; returns value, per-arc flow, and residual cut."""
    vertices = tuple(vertices)
    if source == sink or source not in vertices or sink not in vertices:
        raise ValueError("distinct source and sink in vertices required")
    residual = {u: {} for u in vertices}
    originals = {}
    for u, v, capacity in arcs:
        if u not in residual or v not in residual or u == v or not isfinite(capacity) or capacity < 0:
            raise ValueError("known endpoints and finite nonnegative capacities required")
        if (u, v) in originals:
            raise ValueError("parallel arcs must be combined before this teaching solver")
        originals[u, v] = capacity
        residual[u][v] = capacity
        residual[v].setdefault(u, 0)
    value = 0
    while True:
        parent = {source: None}
        queue = deque([source])
        while queue and sink not in parent:
            u = queue.popleft()
            for v, capacity in residual[u].items():
                if capacity > 0 and v not in parent:
                    parent[v] = u
                    queue.append(v)
        if sink not in parent:
            break
        amount, v = inf, sink
        while parent[v] is not None:
            u = parent[v]
            amount = min(amount, residual[u][v])
            v = u
        v = sink
        while parent[v] is not None:
            u = parent[v]
            residual[u][v] -= amount
            residual[v][u] = residual[v].get(u, 0) + amount
            v = u
        value += amount
    reachable = {source}
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v, capacity in residual[u].items():
            if capacity > 0 and v not in reachable:
                reachable.add(v)
                queue.append(v)
    flow = {(u, v): capacity - residual[u].get(v, 0) for (u, v), capacity in originals.items()}
    return value, flow, frozenset(reachable)


def minimum_cut_capacity(vertices, arcs, source, sink):
    """Independent small-graph max-flow oracle by enumerating source cuts."""
    others = [v for v in vertices if v not in (source, sink)]
    return min(sum(c for u, v, c in arcs if u in side and v not in side)
               for size in range(len(others) + 1)
               for subset in combinations(others, size)
               for side in [set(subset) | {source}])


def assignment(costs):
    """Exact square assignment via bitmask dynamic programming; None is banned."""
    n = len(costs)
    if any(len(row) != n for row in costs):
        raise ValueError("cost matrix must be square")
    dp = {0: (0, ())}
    for i, row in enumerate(costs):
        nxt = {}
        for mask, (total, chosen) in dp.items():
            for j, cost in enumerate(row):
                if mask >> j & 1 or cost is None:
                    continue
                key = mask | (1 << j)
                candidate = total + cost, chosen + (j,)
                if key not in nxt or candidate < nxt[key]:
                    nxt[key] = candidate
        dp = nxt
    return dp.get((1 << n) - 1)


def exhaustive_assignment(costs):
    """Independent permutation oracle for the small assignment fixture."""
    n = len(costs)
    candidates = [(sum(costs[i][j] for i, j in enumerate(order)), order)
                  for order in permutations(range(n))
                  if all(costs[i][j] is not None for i, j in enumerate(order))]
    return min(candidates, key=lambda candidate: (candidate[0], candidate[1])) if candidates else None


def demo():
    route_arcs = [("BOS", "SFO", 9), ("BOS", "ORD", 3), ("ORD", "SFO", 5),
                  ("BOS", "DEN", 6), ("DEN", "SFO", 3)]
    d, p = dijkstra(("BOS", "ORD", "DEN", "SFO", "JFK"), route_arcs, "BOS")
    tree, tree_cost = kruskal("BOS ACK MVY HYA".split(),
        [("BOS", "ACK", 4), ("BOS", "MVY", 3), ("ACK", "MVY", 2),
         ("ACK", "HYA", 1), ("MVY", "HYA", 5)])
    flow_arcs = [("BOS", "ORD", 4), ("BOS", "DEN", 3), ("ORD", "SFO", 3),
                 ("DEN", "SFO", 4), ("ORD", "DEN", 1)]
    flow = max_flow(("BOS", "ORD", "DEN", "SFO"), flow_arcs, "BOS", "SFO")
    assignment_costs = ((2, 5, 4), (3, 2, 6), (4, 3, 1))
    return {"shortest": {"distances": d, "paths": p},
            "tree": {"edges": tree, "cost": tree_cost},
            "flow": {"value": flow[0], "flow": flow[1], "cut": flow[2]},
            "assignment": assignment(assignment_costs)}


if __name__ == "__main__":
    print(demo())
