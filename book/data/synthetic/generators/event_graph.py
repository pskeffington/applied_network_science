"""Abstract adjacent-event graph from a fictional teaching fixture."""
import argparse
import json
from pathlib import Path
from generate_ems import FIELDS, read_csv, validate

def analyze(rows):
    n = validate(rows)
    groups = {}
    for r in rows:
        groups.setdefault(r["episode_id"], {})[r["event_type"]] = r["elapsed_seconds"]
    size = len(FIELDS)
    def zeros():
        return [[0 for _ in FIELDS] for _ in FIELDS]
    counts, full, partial, elapsed = zeros(), zeros(), zeros(), zeros()
    complete = 0
    for g in groups.values():
        is_complete = all(g[f] is not None for f in FIELDS)
        complete += int(is_complete)
        for i in range(size - 1):
            a, b = g[FIELDS[i]], g[FIELDS[i+1]]
            if a is None or b is None:
                continue
            counts[i][i+1] += 1
            (full if is_complete else partial)[i][i+1] += 1
            elapsed[i][i+1] += b-a
    normalized = [[v/sum(r) if sum(r) else 0 for v in r] for r in counts]
    return dict(vertices=list(FIELDS), episodes=n, complete_episodes=complete,
                counts=counts, adjacency=[[int(v>0) for v in r] for r in counts],
                complete_counts=full, incomplete_counts=partial,
                elapsed_sum_seconds=elapsed, row_normalized=normalized,
                pair_coverage=[[v/n for v in r] for r in counts],
                total_pairs=sum(map(sum, counts)))

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv", type=Path)
    args = p.parse_args()
    print(json.dumps(analyze(read_csv(args.csv)), indent=2))

if __name__ == "__main__":
    main()
