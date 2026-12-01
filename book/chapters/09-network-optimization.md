# Chapter 9 — Optimization of aviation networks

**Reader navigation:** [← Previous chapter](./08-spatial-and-temporal-networks.md) · [Contents](../outline.md) · [Next chapter →](./10-multilayer-aviation-and-satellite-networks.md)

Instructional draft. Prerequisites: Chapters 1–8. Historical OpenFlights topology is the primary empirical graph; modeled costs and capacities below are hypothetical. No operational flight or dispatch guidance.

## 9.1 Learning objectives
Formulate objectives and constraints; distinguish shortest paths, spanning trees, flows and assignments; understand algorithmic complexity and infeasibility; distinguish measured topology from modeled costs and capacities.

## 9.2 Optimization problem
Chapter 8 distinguished static connectivity from time-constrained feasibility. Optimization begins by specifying feasible decisions and only then comparing objective values.

**Definition 9.1 (Minimization).** Given a feasible set $X$ and a real objective $f$, seek

$
x^\star\in\operatorname*{arg\,min}_{x\in X}f(x).
$

Equivalently, $f(x^\star)\le f(x)$ for every $x\in X$. Existence is immediate for nonempty finite X. The objective, units, constraints and decision variables define the problem. A shortest path, minimum-cost assignment and maximum flow solve different problems, even on the same airport graph.

## 9.3 Shortest paths
**Definition 9.2 (Additive path cost).** For a directed graph $G=(V,E)$ with nonnegative edge costs $c_{uv}$, a path $P=(v_0,\ldots,v_r)$ has cost

$
c(P)=\sum_{\ell=1}^r c_{v_{\ell-1},v_\ell}.
$ Let d(s)=0 and all other tentative labels infinity. Dijkstra repeatedly settles the smallest unsettled label and relaxes each outgoing edge via d(v)=min(d(v),d(u)+c_uv). **Theorem 9.1 (Dijkstra label correctness).** With nonnegative costs, each settled label is a shortest-path distance.

**Proof sketch.** if a shorter path existed, its first unsettled vertex would have a tentative label no greater than that path prefix, contradicting minimality and nonnegative costs. Unreachable vertices retain infinity. A binary heap with adjacency lists gives O((n+m) log n) time for a decrease-key implementation, O(n+m) graph storage. BFS suffices for unit costs; negative costs require a different method.

Worked example on historical core7 edges: consider the restricted BOS, ORD, DEN, SFO network. Assign illustrative costs in common abstract units BOS->SFO=9, BOS->ORD=3, ORD->SFO=5, BOS->DEN=6, DEN->SFO=3; no other edges are eligible for this exercise. The minimum cost is 8 via ORD, compared with 9 directly or via DEN. These are teaching costs, not measured fares or timings. For a geometric cost, use Chapter 8 planar Cartesian convention and document projection; for published segment distance retain observed units. Do not turn OpenFlights record multiplicity into time or capacity.

## 9.4 Minimum spanning trees
For connected undirected graph with edge costs, a spanning tree joins all vertices without cycles. **Proposition 9.2 (Tree edge count).** Every finite tree on $n\ge1$ vertices has $n-1$ edges. For one vertex the count is zero. For a larger tree, an endpoint of a longest simple path is a leaf; deleting it leaves a tree on $n-1$ vertices. Induction gives the result. Kruskal sorts edges by increasing cost and accepts those joining distinct current components. The cut property follows by exchanging a heavier edge crossing the cut in an optimal tree for the chosen minimum crossing edge. A tie may give multiple optima. Sorting and union-find yield O(m log m) time. On a disconnected graph the result is a minimum spanning forest.

Worked model: hypothetical ground data distribution links among BOS, ACK, MVY and HYA with costs BOS–ACK=4, BOS–MVY=3, ACK–MVY=2, ACK–HYA=1, MVY–HYA=5. Kruskal selects ACK–HYA, ACK–MVY and BOS–MVY, total 6. These are modeled ground-network links, not measured physical cabling or aviation routes. A tree deliberately lacks redundant paths; it is not an appropriate reliability prescription.

## 9.5 Maximum flow and minimum cut
Assign each directed arc nonnegative capacity c_uv. Choose flows 0<=f_uv<=c_uv and impose incoming=outgoing flow for every intermediate vertex. For distinct source $s$ and sink $t$, maximize the net source outflow

$
|f|=\sum_{(s,v)\in E}f_{sv}-\sum_{(u,s)\in E}f_{us}.
$

**Theorem 9.3 (Flow-cut certificate).** The value of any feasible flow is bounded by every source-sink cut capacity. If a feasible flow has no residual augmenting path, it attains a cut capacity and is maximum. For any cut S containing s but not t, summing conservation gives flow value = outgoing cut flow minus incoming cut flow, hence value <= sum of outgoing cut capacities. A residual graph permits augmentation along unused forward capacity or cancellation of earlier flow. When no residual s-to-t path exists, let S be vertices reachable from s in the residual graph. All original arcs leaving S are saturated and all arcs entering S have zero flow, so the cut bound is attained. This proves optimality of a feasible flow with no augmenting path. Edmonds and Karp's first-labeled-first-scanned search selects a residual path with the fewest arcs and bounds augmentations by (n^3-n)/4 (Edmonds & Karp, 1972, §1.2, Theorem 1). Their per-arc bottleneck argument gives O(n*m) augmentations; with O(m) adjacency-list BFS work per augmentation, this yields O(n*m^2). The edge-sensitive bound follows from the proof and BFS implementation, while the paper states the node-only bound in Theorem 1.

Worked aggregate transportation scenario: BOS->ORD capacity 4, BOS->DEN 3, ORD->SFO 3, DEN->SFO 4, ORD->DEN 1. Units are hypothetical identical consignments per period, not seats or actual flight volume. Send 3 via ORD directly to SFO, 1 via ORD and DEN, and 3 via DEN directly. Total 7, matching the source cut 4+3; therefore optimal. The model ignores timetable and handling constraints.

## 9.6 Assignment and scheduling
At BOS, suppose three fictional processing tasks (route-file parsing, metadata validation, graph aggregation) must be assigned to three interchangeable compute slots. Let x_ij in {0,1} indicate assignment and minimize sum c_ij*x_ij subject to each row and column sum equaling one. For cost rows (2,5,4), (3,2,6), (4,3,1), assignment of each task to the corresponding slot costs 5 and attains the sum of row minima, proving optimality. Costs are hypothetical processing units; this is an offline data workload, not airport staffing. Ineligible assignments are prohibited rather than silently assigned zero cost. Real scheduling adds time, precedence and resource constraints.

## 9.7 Multiple objectives
If minimizing both cost and delay, a feasible point dominates another when it is no worse in all objectives and strictly better in at least one. A Pareto frontier retains nondominated points. A weighted sum requires declared scaling and weights and need not recover every nondominated point in discrete/nonconvex problems. Report infeasibility and tradeoffs rather than pretending a mathematical optimum establishes approved service.

## 9.8 Empirical and source boundaries
OpenFlights supports adjacency and record multiplicity. Dated BTS T-100 segment records are required for empirical capacity measures; even seat totals are not simultaneous network-flow capacity without an explicit time model. Barrat et al. (2004) distinguish weighted topology and available seats. Primary-source locators for shortest paths, spanning trees, max-flow/min-cut, and assignment are checked in the [Chapter 9 optimization source audit](../../research/optimization-source-audit.md) and [historical mathematics register](../../research/historical-mathematics.tsv). This chapter's proofs and fixtures are original teaching derivations; the implementation uses small teaching solvers and does not claim to reproduce every cited algorithm.

## 9.9 Codex laboratory
The executable small-fixture implementations are in [optimization_labs.py](../../laboratories/flight_routes/optimization_labs.py), with regression and exhaustive oracle checks in [test_optimization_labs.py](../../laboratories/flight_routes/test_optimization_labs.py). Run from `laboratories/flight_routes` with `python -m unittest -v test_optimization_labs`. The test record and finite enumeration scope are in [BOOK-R06](../../laboratories/flight_routes/BOOK-R06.md#r065--chapter-9-optimization-laboratory). The assignment solver is bitmask dynamic programming, not the Hungarian method; the flow solver is Edmonds–Karp, not an algorithm from the 1956 Ford–Fulkerson article. No method uses OpenFlights multiplicity as a cost or capacity, and none claims production-scale performance. Independent mathematical review remains pending.

## Exercises and answers
1. Replace BOS->SFO cost 9 by 7 in 9.3: direct route wins at 7.
2. Explain why multiplying every positive edge cost by the same positive constant preserves shortest-path rankings: all path sums scale equally.
3. Remove the ORD->DEN arc in 9.5: at most 3 units via ORD and 3 via DEN; feasible value 6, certified by cut {BOS,ORD}.
4. Explain why minimum spanning trees are not redundant networks: each tree edge is a bridge.
5. Prove the assignment example optimal using row minima (2+2+1=5).
6. Explain why route-record count is not physical flow capacity.

## Chapter synthesis

A graph optimization result is conditional on its feasible set and chosen objective. A minimum-cost path, spanning tree and maximum flow are not interchangeable certificates. Chapter 10 combines these distinctions with typed communication and processing relations so that only compatible quantities are combined across layers.

## Review gate
Instructional draft; implementation executes on small synthetic fixtures. The four core algorithm families have checked primary-source locators. Mathematical review, broader source crosswalk completion, full book production, and independent code review remain pending.

## Airline passenger allocation under variable seating and fuel prices

Sources: ANS-S003 (BTS T-100), ANS-S093 (Form 41 P12A fuel), ANS-S094 (O&D ticket survey), ANS-S095–097 (fleet assignment and schedule planning, publisher abstracts). The following is an original simplified instructional MILP, not a transcription of the cited papers. Use historical OpenFlights only as candidate topology; acquire dated T-100 to establish observed seat, passenger and departure weights. BTS T-100 field descriptions: https://transtats.bts.gov/Fields.asp?gnoyr_VQ=FMG . O&D DB1B sampled 10% quarterly before July 2025; DB1C samples 40% monthly effective July 2025; use documented expansion rules and matched carrier/service/time scope. Observed passenger counts are carried traffic, not unconstrained demand. Do not combine leg passengers and itinerary passengers as if independent persons.

For a planning month t, let E be candidate directed legs, K aircraft types, H origin-destination markets, and P_h a declared set of feasible candidate itineraries for market h. Let f_ek be nonnegative integer departures, y_hp nonnegative integer accepted passengers on itinerary p, u_h nonnegative integer unserved demand. Parameters: D_h scenario demand (persons), s_k seats/departure, q_ek modeled gallons/departure, c_ek nonfuel dollars/departure, p_t aggregate BTS dollars/gallon scenario, r_hp net fare contribution dollars/person (excluding modeled flight costs), a_ep leg occurrence count, and b_k aircraft-hour budget with tau_ek hours/departure.

Maximize sum_hp r_hp*y_hp - sum_ek (c_ek+p_t*q_ek)*f_ek, subject to:
- sum_p y_hp + u_h = D_h for each market;
- sum_hp a_ep*y_hp <= sum_k s_k*f_ek for each leg;
- sum_e tau_ek*f_ek <= b_k for each type;
- per-airport type balance sum_out f_ek = sum_in f_ek for a closed aggregate planning horizon (or explicit starting/ending inventory);
- declared route frequency bounds and optional minimum service levels.

For a service objective instead of profit, minimize unmet passengers first and then costs lexicographically. If using an additional unserved-demand penalty in the profit objective, label it as a service penalty, not duplicate lost fare. Aggregate aircraft-hour and balance constraints are necessary abstractions, not sufficient for feasible flight schedules, aircraft rotations, crew or maintenance. Time-expanded scheduling is an extension only. No live airline decisions or operational suitability are claimed.

### Worked classroom scenario (synthetic except fuel prices)

Compare two aircraft choices on a single directed leg conditional on one departure being required and return/fleet feasibility held outside the exercise. Small: 100 seats, 600 gallons, $3,000 nonfuel cost. Large: 160 seats, 900 gallons, $4,000 nonfuel cost. Net revenue $120 per accepted passenger; demand scenario 120 passengers. At BTS domestic annual 2020 price $1.43/gal, compare profit 100*120-3000-600*1.43 versus 120*120-4000-900*1.43. At 2022 price $3.36/gal repeat with the same demand; also vary demand to 80, 110, 160. Break-even incremental passengers = (1000+300*p_t)/120, with integer passenger requirement ceiling for nonnegative incremental profit. All aircraft economics are fictional, not performance estimates. The 2026 YTD $3.44 scenario includes preliminary July–September observations. No actual route fuel burn is inferred from aggregate data.

### Empirical lab development

Compute leg occupancy ratio passengers/seats for positive seats, distinct from distance-weighted system load factor sum(passengers*distance)/sum(seats*distance). Compute monthly seat supply, passengers and performed departures with a declared carrier and service-class filter. Compare baseline against demand/fuel scenarios; use chronological holdout for any demand forecasting and preserve unknown unmet demand. Report accepted passengers, unmet demand, seats, departures, fuel gallons, fuel expenditure and modeled margin separately. Compare leg-only and itinerary models, demand and price sensitivity, and capacity shadow prices from the LP relaxation (not integer duals). Codex to ingest and validate data, enumerate small fixtures, solve MILP, verify constraints and objective, and report evidence. No solver or tests executed here.

## Longitudinal and stochastic extension
See [FR13 longitudinal economics laboratory](../../laboratories/flight_routes/FR13-longitudinal-economics.md). Define monthly performed-service adjacency and seat/passenger weights from BTS T-100 (ANS-S098–099), preserving reporting coverage. For positive departure counts in both periods, S=F*m gives delta S=m0*delta F+F0*delta m+delta F*delta m. Separate route entry/exit and frequency from average seating mix. Extend the earlier MILP to common first-stage departure decisions and scenario-specific itinerary allocations, with explicit scenario probabilities, expected contribution and minimum-service alternatives. The 2019–2025 panel and all solver validation remain pending Codex. These are original teaching models, not source-attributed equations.

---

**Reader navigation:** [← Previous chapter](./08-spatial-and-temporal-networks.md) · [Contents](../outline.md) · [Next chapter →](./10-multilayer-aviation-and-satellite-networks.md)
