"""Historical OpenFlights route graph. Python 3.10+, standard library only."""
import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from urllib.request import urlopen

SOURCE = "https://raw.githubusercontent.com/jpatokal/openflights/5d623a6969a1adee7961cf1c9a8a212c4a784713/data/routes.dat"


def components(adj, reverse):
    seen, order = set(), []
    for start in adj:
        if start in seen:
            continue
        stack = [(start, False)]
        while stack:
            u, done = stack.pop()
            if done:
                order.append(u)
                continue
            if u in seen:
                continue
            seen.add(u)
            stack.append((u, True))
            stack.extend((v, False) for v in adj[u] if v not in seen)
    seen.clear()
    sizes = []
    for start in reversed(order):
        if start in seen:
            continue
        stack = [start]
        seen.add(start)
        size = 0
        while stack:
            u = stack.pop()
            size += 1
            for v in reverse[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        sizes.append(size)
    return sorted(sizes, reverse=True)


def analyze(raw):
    rows = list(csv.reader(raw.decode("utf-8").splitlines()))
    adj, reverse = defaultdict(set), defaultdict(set)
    names, weights = {}, Counter()
    accepted = 0
    for row in rows:
        if len(row) != 9:
            continue
        _, _, code_a, a, code_b, b, _, stops, _ = row
        if stops != "0" or not a.isascii() or not b.isascii() or not a.isdigit() or not b.isdigit() or a == b:
            continue
        accepted += 1
        names[a], names[b] = code_a, code_b
        adj[a].add(b)
        adj[b]
        reverse[b].add(a)
        reverse[a]
        weights[a, b] += 1
    n, m = len(adj), len(weights)
    out = Counter()
    inc = Counter()
    for (a, b), w in weights.items():
        out[a] += w
        inc[b] += w
    assert sum(out.values()) == sum(inc.values()) == accepted
    assert sum(map(len, adj.values())) == sum(map(len, reverse.values())) == m
    sizes = components(adj, reverse)
    assert sum(sizes) == n
    ranking = sorted(adj, key=lambda v: (-len(adj[v]), int(v)))
    return {
        "sha256": hashlib.sha256(raw).hexdigest(),
        "source_rows": len(rows), "accepted_rows": accepted,
        "excluded_rows": len(rows)-accepted, "n": n, "m": m,
        "density": m/(n*(n-1)) if n > 1 else 0,
        "mean_out_degree": m/n if n else 0,
        "scc_count": len(sizes), "largest_scc": sizes[0] if sizes else 0,
        "top_out_degree": [{"id": v, "airport": names[v], "degree": len(adj[v]),
                            "record_strength": out[v]} for v in ranking[:10]]
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--source", type=Path, required=True, help="Local raw routes.dat")
    p.add_argument("--download", action="store_true", help="Fetch pinned source if local file is absent")
    p.add_argument("--verify-global", action="store_true")
    args = p.parse_args()
    if args.download and not args.source.exists():
        with urlopen(SOURCE, timeout=60) as response:
            args.source.write_bytes(response.read())
    result = analyze(args.source.read_bytes())
    if args.verify_global:
        expected = dict(source_rows=67663, accepted_rows=67228, excluded_rows=435,
                        n=3330, m=37273, scc_count=45, largest_scc=3259)
        for key, value in expected.items():
            if result[key] != value:
                raise AssertionError((key, result[key], value))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
