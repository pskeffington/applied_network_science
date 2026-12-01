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

## R06.1 — Enriched regression gate
Source revisions c5f0f17 and d739407 introduce eight synthetic test methods. Execution remains pending; full enriched input remains blocked.

## R06.2 — Historical graph laboratories
[route_labs.py](route_labs.py) and [test_route_labs.py](test_route_labs.py) implement Chapters 1–4 using existing populated historical fixtures. Run from repository root:

```sh
python laboratories/flight_routes/route_labs.py core7
python laboratories/flight_routes/route_labs.py regional17
cd laboratories/flight_routes
python -m unittest -v test_route_labs test_enriched
```

Five historical regression methods include exact count-table reconciliation, regional metric comparison, tied shortest paths, disconnected vertices and exhaustive enumeration of all 4096 loopless directed graphs on four labeled vertices. Brandes scores are compared using exact fractions against a separate shortest-path counting oracle; BFS reachability is compared with Boolean closure. These are authored checks, not executed results. The small-graph closure and pair oracle are not intended for worldwide analysis. Preserve source hashes, stdout, test results and Python version in the acceptance record. R06.3 READY: weighted networks, null models and community statistics on these fixtures; acceptance of R06.2 remains pending.
