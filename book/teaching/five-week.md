# Five-week intensive teaching plan

[Project home](../../README.md) · [Teaching plans](README.md) · [Book contents](../outline.md) · [Laboratory guide](../../laboratories/flight_routes/README.md) · [Ten-week alternative](ten-week.md)

**Format:** Two chapters per week. Suggested weekly effort: 10–12 hours, including reading, instruction, mathematical exercises and programming. This is an accelerated version of the same ten-chapter course, not a reduced-content survey. Use the [shared outcomes and assessment](README.md).

## Weekly sequence

| Week | Reading | Instruction and mathematics | Laboratory | Submission |
| :---: | :--- | :--- | :--- | :--- |
| 1 | [1. Graph theory](../chapters/01-graph-theory.md); [2. Connectivity and graph reduction](../chapters/02-connectivity-and-reduction.md) | **Graph foundations and connectivity.** Represent directed and bipartite aviation graphs; derive matrix walk counts; compare SCCs and exact reachability with a sector quotient. | Core7 adjacency, Boolean closure and a quotient counterexample. | Integrated foundations lab: graph contract, hand derivation, connectivity results and independent checks. |
| 2 | [3. Degree and strength](../chapters/03-degree-and-strength.md); [4. Centrality and aviation hubs](../chapters/04-centrality-and-aviation-hubs.md) | **Airport topology and centrality.** Compute in/out degree, density and record strength; interpret betweenness, cost and spectral measures. | Core7 and Regional17 route analyses, tied-path oracle and hub/bridge comparison. | Integrated historical analysis: degree and centrality table, validation and interpretation. |
| 3 | [5. Weighted networks](../chapters/05-weighted-networks.md); [6. Probability and random networks](../chapters/06-probability-and-random-networks.md) | **Weighted and probabilistic networks.** Differentiate strength and cost; derive weighted clustering, random-graph invariants and geometric reception probability. | Weighted/null laboratory: hand-check clustering, reproduce seeded null comparisons and explain missing reception. | Weighted/null lab and mid-course synthesis: compare graph measures and competing assumptions. |
| 4 | [7. Community structure](../chapters/07-community-structure.md); [8. Spatial and temporal networks](../chapters/08-spatial-and-temporal-networks.md) | **Communities and space-time.** Interpret modularity and partitions; model coordinates, timetables, event ordering and time-respecting paths. | Partition comparison and synthetic timetable; demonstrate static versus temporal reachability. | Integrated community and temporal lab; submit final case proposal and data contract. |
| 5 | [9. Network optimization](../chapters/09-network-optimization.md); [10. Multilayer aviation and satellite networks](../chapters/10-multilayer-aviation-and-satellite-networks.md) | **Optimization and multilayer synthesis.** Formulate path, forest, flow/cut and assignment problems; distinguish observation, processing and communication layers; assess modeled latency and reliability. | Optimization and multilayer fixtures; independent certificate, shared-dependency counterexample and final integration. | Final integrated case, including optimization and multilayer lab evidence, report, code, figure and limitations. |

## Laboratory schedule and milestones

| Week | Laboratory resources | Gate |
| :---: | :--- | :--- |
| 1 | [Route laboratory](../../laboratories/flight_routes/route_labs.py); [CG-04](../../laboratories/communication_graphs/CG-04.md) | Readiness exercise and reachability proof |
| 2 | [Route laboratory](../../laboratories/flight_routes/route_labs.py) | Historical subset comparison and centrality oracle |
| 3 | [Weighted/null laboratory](../../laboratories/flight_routes/weighted_null_labs.py) | Seeded checks and mid-course synthesis |
| 4 | [Community laboratory](../../laboratories/flight_routes/weighted_null_labs.py); [Spatial/temporal laboratory](../../laboratories/flight_routes/spatial_temporal_labs.py) | Final case proposal and time-respecting path |
| 5 | [Optimization laboratory](../../laboratories/flight_routes/optimization_labs.py); [Multilayer laboratory](../../laboratories/flight_routes/multilayer_labs.py) | Small-instance certificate and integrated final case |

## Suggested weekly rhythm

- Session A: assigned first chapter, mathematical derivation and worked example.
- Session B: second chapter, methods comparison and aviation application.
- Laboratory: complete both chapter exercises, compare with a hand calculation or independent oracle, and submit a single reproducible weekly evidence record.

Assess mathematics and the five grouped laboratory submissions separately; Week 5 laboratory work can form the technical appendix of the final case without changing its separate assessment criteria. The shared rubric applies unchanged. Reserve time for feedback and revision, especially before the Week 5 synthesis.

Use the [data guide](../data/README.md) and [laboratory guide](../../laboratories/flight_routes/README.md). No live radio collection, current schedules, flight-level fuel acquisition or full PDF production is required for successful completion.
