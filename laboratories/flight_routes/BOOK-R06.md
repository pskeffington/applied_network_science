# BOOK-R06 — Enriched route laboratory integration

[Laboratory guide](README.md) · [Book contents](../../book/outline.md) · [Data guide](../../book/data/README.md) · [Execution register](CODEX-HANDOFF.md)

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
Source revisions c5f0f17 and d739407 introduce eight synthetic test methods. The synthetic regression methods passed in the dated run below; the full enriched input remains blocked.

## R06.2 — Historical graph laboratories
[route_labs.py](route_labs.py) and [test_route_labs.py](test_route_labs.py) implement Chapters 1–4 using existing populated historical fixtures. Run from repository root:

```sh
python laboratories/flight_routes/route_labs.py core7
python laboratories/flight_routes/route_labs.py regional17
cd laboratories/flight_routes
python -m unittest -v test_route_labs test_enriched
```

Five historical regression methods include exact count-table reconciliation, regional metric comparison, tied shortest paths, disconnected vertices and exhaustive enumeration of all 4096 loopless directed graphs on four labeled vertices. Brandes scores are compared using exact fractions against a separate shortest-path counting oracle; BFS reachability is compared with Boolean closure. The small-graph closure and pair oracle are not intended for worldwide analysis.

### R06.1–R06.4 execution record — 2026-12-01

Environment: Python 3.12.14. From `laboratories/flight_routes`, `python -m unittest -v test_enriched test_route_labs test_weighted_null_labs test_spatial_temporal_labs` ran 28 tests in 1.096 s; all passed. This executes the eight enriched synthetic checks, five historical route checks (including all 4096 four-vertex digraphs), seven weighted/null/community checks (including exhaustive modularity comparisons), and eight spatial/temporal checks (including 3600 seeded timetable/oracle comparisons). These are finite code checks, not independent proof or full-dataset validation. The populated enriched CSV and source reconciliation remain outstanding. R06.2–R06.4 empirical acceptance is partial: only the existing pinned fixtures and synthetic inputs were exercised.

## R06.5 — Chapter 9 optimization laboratory

[optimization_labs.py](optimization_labs.py) implements Dijkstra shortest paths, Kruskal minimum spanning forests, Edmonds–Karp maximum flow, and exact bitmask dynamic programming for square assignment matrices. It includes Bellman–Ford, edge-subset enumeration, cut enumeration, and permutation enumeration as small-fixture oracles. Parallel flow arcs must be combined before input; absent assignment edges use `None`. These are teaching implementations, not production-scale solvers. Costs/capacities are explicit model parameters, not inferred from route multiplicity.

Run from `laboratories/flight_routes`:

```sh
python optimization_labs.py
python -m unittest -v test_optimization_labs
python -m unittest -v test_optimization_labs test_spatial_temporal_labs test_weighted_null_labs test_route_labs test_enriched
```

### R06.5 execution record — 2026-12-01

Python 3.12.14: eight test methods passed in 0.411 s. Independent comparisons covered every nonnegative-cost directed support on four vertices from each of four sources, every capacity assignment on those supports with capacities 0–2 (cut certificate and exhaustive cut oracle), every undirected support on four vertices with deterministic costs 0–3 (forest cost enumeration), and all 19,683 three-by-three assignment matrices with unavailable or 0/1 cost cells. Worked checks reproduce shortest BOS–SFO cost 8 through ORD; ground-link tree cost 6; hypothetical flow 7 with source cut capacity 7; and assignment cost 5. Negative shortest costs and reachable negative cycles are rejected; disconnected shortest-path vertices return `None`; disconnected spanning-forest output is tested; assignment infeasibility is represented as `None`. Exact run is synthetic and finite; no operational cost/capacity claims or full-scale performance claims.

For the Chapter 9 flow example, the residual source-side cut may be `{BOS}` or `{BOS, ORD}` depending on the augmenting path order; both have capacity 7. The acceptance certificate is the returned reachable residual side and its recomputed cut capacity, not a fixed cut label.

## R06.6 — Chapter 10 typed multilayer communication models

[multilayer_labs.py](multilayer_labs.py) defines entity-layer node states, typed directed edges with declared units and optional contact windows, relation-specific supra-adjacency, block extraction, exact-hop walk counts, store-and-forward latency, bottleneck rate, explicit-independence reliability arithmetic, and time-respecting reachability. Its NASA chain is a four-node logical schematic based on public descriptions; its Boston research data delivery network is fictional. Neither encodes live service or access.

Run from `laboratories/flight_routes`:

```sh
python -m unittest -v test_multilayer_labs
python -m unittest -v test_multilayer_labs test_optimization_labs test_spatial_temporal_labs test_weighted_null_labs test_route_labs test_enriched
```

### R06.6 execution record — 2026-12-01

Python 3.12.14: seven methods passed in 0.001 s. Checks include relation-specific supra-adjacency and block dimensions, state absence from unmodeled layers, directed three-hop chain count, observation/processing/delivery separation, strict units, 0.43 s and 0.59 s serialization examples, 10 Mbit/s bottleneck, Little's law example, series and parallel success arithmetic with a shared-failure dependency, and time-ordered contacts. All inputs are synthetic or schematic; no network contact, RF activity, empirical latency or satellite coverage analysis.

### Combined laboratory regression — 2026-11-30

From this directory, `python -m unittest -v test_enriched test_route_labs test_weighted_null_labs test_spatial_temporal_labs test_optimization_labs test_multilayer_labs` passed 43 tests in 1.880 s. This re-ran all six current flight-route laboratory test modules, including the Chapter 9 exhaustive optimization oracles and Chapter 10 typed multilayer checks. It validates only these finite local fixtures; it does not unblock the populated enriched-data gate, independently verify mathematical proofs, or establish aviation service/performance claims.


## R06.3 — Weighted networks, probability and communities

[weighted_null_labs.py](weighted_null_labs.py) implements weighted walk sums, combined-direction record weights, ordinary and Barrat weighted clustering, transitivity, seeded directed Bernoulli and fixed-edge graphs, directed degree-preserving swaps, exact directed and undirected modularity, and deterministic greedy community merging. Geographic labels are comparison partitions, not detected communities. The greedy merge routine is not Louvain; swap invariants do not establish mixing or uniform sampling. Generators enumerate possible arcs and are restricted to small teaching fixtures.

From repository root:

```sh
python laboratories/flight_routes/weighted_null_labs.py --seed 20261130 --replicates 20
cd laboratories/flight_routes
python -m unittest -v test_weighted_null_labs test_route_labs test_enriched
```

Seven regression methods cover the weighted two-hop contribution of 32, ORD clustering of 1/3 versus weighted 5/22, uniform-weight equivalence and zero-strength handling, random graph boundary conditions, swap degree invariants, Chapter 7 modularity of 7/18, and 1008 exhaustive directed/undirected modularity comparisons (63 nonempty three-vertex digraphs times 8 binary label assignments times 2 direction conventions). All seven methods passed in the combined 43-test run recorded above. This verifies finite synthetic fixtures, not new empirical modularity or simulation statistics; the separate historical-data demonstration and full enriched-data validation remain distinct gates.

R06.4 is implemented and has recorded synthetic regression results (see below). Populated enriched coordinate input remains blocked.


## R06.4 — Spatial and temporal networks

[spatial_temporal_labs.py](spatial_temporal_labs.py) implements Cartesian distance and elapsed time, an independent spherical distance oracle using unit-vector dot/cross products, chronological finite-duration leg scanning, an expanded event-state graph, static reachability, instantaneous contact slices and half-open observation windows.

The time-expanded graph distinguishes arrival from boarding-ready states, applies the minimum transfer delay after each arrival, and allows a zero-transfer transition at equal timestamps only from arrival to ready. The lexicographic (time, state order) invariant proves acyclicity even when a transfer consumes zero minutes. Legs themselves must have positive durations. Time is an integer minute index on a declared common UTC timeline; cross-midnight examples require increasing indices rather than resetting the clock. No live schedule or navigation inference.

Run from repository root:

```sh
python laboratories/flight_routes/spatial_temporal_labs.py
cd laboratories/flight_routes
python -m unittest -v test_spatial_temporal_labs test_weighted_null_labs test_route_labs test_enriched
```

Eight regression methods, including 3600 seeded timetable/query comparisons (300 fixtures, four origins, three transfer settings), static-versus-temporal counterexamples, simultaneous contact semantics, zero-transfer edge cases, nested observation windows and independent spherical distance checks, passed in the combined 43-test run recorded above. The Chapter 8 synthetic timetable requires earliest modeled arrival 20:00 for a 30-minute transfer and 19:10 for a 10-minute transfer. Coordinate acquisition, projection distortion analysis and measured aviation events remain separate pending tasks.

R06.5 is implemented and has recorded finite synthetic optimization tests (see above). Empirical optimization and independent review remain open.
