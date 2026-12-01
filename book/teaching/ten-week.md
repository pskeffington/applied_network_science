# Ten-week teaching plan

[Project home](../../README.md) · [Teaching plans](README.md) · [Book contents](../outline.md) · [Laboratory guide](../../laboratories/flight_routes/README.md) · [Five-week alternative](five-week.md)

**Format:** One chapter per week. Suggested weekly effort: 5–6 hours, including reading, instruction, exercises and laboratory work. Use the [shared outcomes and assessment](README.md).

## Weekly sequence

| Week | Reading | Instruction and mathematics | Laboratory | Submission |
| :---: | :--- | :--- | :--- | :--- |
| 1 | [1. Graph theory](../chapters/01-graph-theory.md) | Graph representation, matrix powers, bipartite observation, incidence and Laplacian. | [Route laboratory](../../laboratories/flight_routes/route_labs.py): construct Core7 adjacency, verify 42 arcs and degree sums, calculate two-hop walks and contrast aircraft–receiver observations. | Graph contract, hand-derived adjacency example and reproducible degree checks. |
| 2 | [2. Connectivity and graph reduction](../chapters/02-connectivity-and-reduction.md) | Reachability, Boolean closure, SCCs, condensation and limitations of sector quotienting. | [CG-04](../../laboratories/communication_graphs/CG-04.md) and [route laboratory](../../laboratories/flight_routes/route_labs.py): compare BFS to closure and show a quotient counterexample. | Reachability proof or counterexample, SCC computation and graph-reduction interpretation. |
| 3 | [3. Degree and strength](../chapters/03-degree-and-strength.md) | Degree, density, strength and record multiplicity; directed in/out conventions. | [Route laboratory](../../laboratories/flight_routes/route_labs.py): compare Core7 and Regional17, reconcile degree and strength totals. | Degree/strength table with edge units and sample-selection caveat. |
| 4 | [4. Centrality and aviation hubs](../chapters/04-centrality-and-aviation-hubs.md) | Distance, betweenness, spectral measures and cost/strength distinctions. | [Route laboratory](../../laboratories/flight_routes/route_labs.py): reproduce Regional17 centrality and independently verify a small tied-path example. | Centrality ranking comparison and interpretation of hub versus bridge roles. |
| 5 | [5. Weighted networks](../chapters/05-weighted-networks.md) | Weighted adjacency, weighted walks, Barrat clustering and reception weights. | [Weighted/null laboratory](../../laboratories/flight_routes/weighted_null_labs.py): compare binary and weighted clustering and hand-check the weighted walk calculation. | Weighted-versus-unweighted comparison, with explicit weight definition. |
| 6 | [6. Probability and random networks](../chapters/06-probability-and-random-networks.md) | Bernoulli and fixed-edge models, degree-preserving swaps, geometric reception and missingness. | [Weighted/null laboratory](../../laboratories/flight_routes/weighted_null_labs.py): seeded null simulations, verify swap invariants, derive a geometric reception PMF. | Null-model comparison and mid-course synthesis: one graph, competing metrics and limitations. |
| 7 | [7. Community structure](../chapters/07-community-structure.md) | Local cohesion, directed/undirected modularity, geographic comparison groups and community algorithms. | [Weighted/null laboratory](../../laboratories/flight_routes/weighted_null_labs.py): hand-check modularity, compare predefined partitions and deterministic greedy merges. | Community comparison with null-model and partition limitations; no causal interpretation. |
| 8 | [8. Spatial and temporal networks](../chapters/08-spatial-and-temporal-networks.md) | Coordinate conventions, event-state DAGs, transfer delays, temporal reachability and observation windows. | [Spatial/temporal laboratory](../../laboratories/flight_routes/spatial_temporal_labs.py): reproduce the fictional timetable and compare static with time-respecting reachability. | Timeline, path calculation and declared units, transfer and window semantics. |
| 9 | [9. Network optimization](../chapters/09-network-optimization.md) | Shortest paths, spanning forests, max-flow/min-cut, assignment and multiple objectives. | [Optimization laboratory](../../laboratories/flight_routes/optimization_labs.py): use fictional costs/capacities and certify one path, forest, cut or assignment against an oracle. | Optimization formulation, feasible solution, certificate, assumptions and sensitivity. |
| 10 | [10. Multilayer aviation and satellite networks](../chapters/10-multilayer-aviation-and-satellite-networks.md) | Typed multilayer graphs, message latency, throughput, reliability and shared dependencies. | [Multilayer laboratory](../../laboratories/flight_routes/multilayer_labs.py): typed supra-adjacency, chronological reachability and reliability example; integrate earlier work. | Final integrated case: report, code, figure, provenance and limitations. |

## Assessment milestones

| Timing | Gate |
| :--- | :--- |
| Week 1 | Readiness exercise; establish graph notation, data rules and test environment |
| Week 2 | Mathematical foundations: adjacency, reachability and counterexample |
| Week 4 | Historical route analysis; compare centrality against degree |
| Week 6 | Mid-course synthesis; compare weighted metrics and null models |
| Week 8 | Final case proposal: typed graph, source and temporal assumptions |
| Week 9 | Verify final case optimization with a small-instance certificate |
| Week 10 | Submit integrated case and reproducibility evidence |

Laboratories and mathematical exercises are assessed weekly. Retain the same data and source boundaries as the [shared teaching guide](README.md). No empirical fuel or live communication claim is required.

## Reproduction

Use the documented Python commands in the [flight-route laboratory guide](../../laboratories/flight_routes/README.md) and the [communication graph laboratory](../../laboratories/communication_graphs/README.md). Save command, Python version, input revision, random seed where applicable, tests and output. The final submission should be reproducible without live network access using the committed historical and synthetic fixtures.
