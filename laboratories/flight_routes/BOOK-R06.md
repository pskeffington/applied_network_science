# BOOK-R06 — Enriched route laboratory integration

Status: implementation source committed; enriched empirical execution BLOCKED by empty partial export. Existing pinned historical results remain authoritative for their stated filters. The 44-field dictionary is a schema contract, not evidence of a populated dataset.

Run from repository root with Python 3:
```sh
python laboratories/flight_routes/enriched.py /path/to/full-enriched.csv --out /path/to/new-output-directory
```

Outputs: profile.json (raw SHA-256, header, row quality, missingness, distinct counts, numeric ranges); networks.json (candidate sparse representations and review flags). Ingestion rejects missing/extra headers, malformed rows, parse errors and empty data. Nonstop nonloop airport IDs are required for graph rows. Missing carrier/country/coordinate information is flagged and omitted from affected layers only. Distance uses an independent spherical great-circle calculation (mean Earth radius 6371.0088 km); differences over max(1 km, 0.5%) are review flags, not automatic corrections. Wrapped longitude direction is not flight heading. Conflicting airport metadata or distance candidates require reconciliation before weighted analysis.

| Chapter | Laboratory | Acceptance |
|---|---|---|
| 1 | Binary airport adjacency | No loops; ordered pair deduplication |
| 2 | Reachability and SCC | Compare independent closure on small graph |
| 3 | Degree and record strength | Sum in/out degrees = arcs; strengths = accepted records |
| 4 | Centrality | Compare BFS oracle with Brandes; declare normalization |
| 5 | Weighted distance and counts | Reconcile distance candidates; never interpret count as seat capacity |
| 6 | Null models | Seeded independent-edge/fixed-edge/swap invariants |
| 7 | Community structure | Compare modularity formulas and multiple partitions |
| 8 | Spatial embedding | Coordinate and distance checks; synthetic timetable separately |
| 9 | Optimization | Nonnegative distance costs; independent optimality certificates |
| 10 | Carrier layers and affiliations | Union of carrier layers compared with known-carrier route subset; equipment and airline bipartite edges distinct |

Seven representations: adjacency, record weights, geographic distance candidates, airline-airport affiliation, country counts, airport-equipment affiliation, carrier layers. Export formats are sparse tuples, not dense matrices. Country self-edges represent domestic records. Equipment codes are listed types, not realized aircraft operations. Carrier identities require numeric IDs; unknowns do not become invented nodes.

Acceptance requires populated full CSV, upstream revision and join/filter documentation, licensing/attribution, source digest, validated entity conflicts, independent calculations, and dated execution evidence. No timestamps, actual departures, capacity, ADS-B or ACARS records are supplied. Do not replace existing pinned datasets until reconciled.