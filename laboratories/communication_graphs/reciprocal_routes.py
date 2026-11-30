"""Separate direct reciprocal arcs without modifying mathematical arc metadata."""
from itertools import combinations
from math import hypot
from polygon_render import MARKER, CLEARANCE, EPS, norm, segment_distance, contains


def separate(nodes, markers, owner, paths, min_gap=8.0):
    """Return copied routes and unresolved pairs; never replace a route with an unsafe one.

    Only direct coincident reciprocal paths are repaired in this pass.
    Bent, coincident or closely approaching paths outside this case remain for audit.
    """
    out = {k: dict(v) for k, v in paths.items()}
    unresolved = []
    for u, v in sorted(paths):
        if u >= v or (v, u) not in paths:
            continue
        a, b = markers[u], markers[v]
        old = paths[u, v]['points']; reverse = paths[v, u]['points']
        if len(old) != 2 or len(reverse) != 2:
            unresolved.append((u, v)); continue
        length = norm(a, b)
        if length <= 2 * MARKER:
            unresolved.append((u, v)); continue
        normal = (-(b[1]-a[1])/length, (b[0]-a[0])/length)
        mid = ((a[0]+b[0])/2, (a[1]+b[1])/2)

        def candidate(x, y, q):
            def clip(p):
                d = norm(p, q)
                return tuple(p[i]+(q[i]-p[i])*MARKER/d for i in (0, 1))
            return (clip(x), q, clip(y))

        def safe(p, x, y):
            gx, gy = owner[x], owner[y]
            for i, (s, t) in enumerate(zip(p, p[1:])):
                for k, center in markers.items():
                    if (i == 0 and k == x) or (i == 1 and k == y):
                        continue
                    if segment_distance(center, s, t) < MARKER+CLEARANCE-EPS:
                        return False
                for g, n in nodes.items():
                    if g not in (gx, gy) and segment_distance(n['center'], s, t) < n['envelope']+CLEARANCE-EPS:
                        return False
            if gx == gy:
                n = nodes[gx]
                return all(contains(q, n['corners'], 2) if n['corners'] else norm(q, n['center']) <= n['radius']-2+EPS for q in p)
            return True

        for fraction in (.17, .22, .28, .35, .45, .60):
            offset = fraction*length
            q1 = tuple(mid[i]+offset*normal[i] for i in (0, 1))
            q2 = tuple(mid[i]-offset*normal[i] for i in (0, 1))
            p1, p2 = candidate(a,b,q1), candidate(b,a,q2)
            if min(norm(p1[0],p2[-1]), norm(p1[-1],p2[0])) < min_gap-EPS:
                continue
            if safe(p1,u,v) and safe(p2,v,u):
                out[u,v]['points'] = p1; out[v,u]['points'] = p2
                break
        else:
            unresolved.append((u,v))
    return out, tuple(unresolved)
