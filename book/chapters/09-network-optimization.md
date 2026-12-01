# Chapter 9 — Optimization of aviation networks

**Reader navigation:** [← Previous chapter](./08-spatial-and-temporal-networks.md) · [Contents](../outline.md) · [Next chapter →](./10-multilayer-aviation-and-satellite-networks.md)

Instructional draft. Prerequisites: Chapters 1–8. Historical OpenFlights topology is the primary empirical graph; modeled costs and capacities below are hypothetical. No operational flight or dispatch guidance.

## 9.1 Learning objectives
Formulate objectives and constraints; distinguish shortest paths, spanning trees, flows and assignments; understand algorithmic complexity and infeasibility; distinguish measured topology from modeled costs and capacities.

## 9.2 Optimization problem
Chapter 8 distinguished static connectivity from time-constrained feasibility. Optimization begins by specifying feasible decisions and only then comparing objective values.

**Definition 9.1 (Minimization).** Given a feasible set $X$ and a real objective $f$, seek

$$
x^\star\in\mathrm{arg\,min}_{x\in X}f(x).
$$

Equivalently, $f(x^\star)\le f(x)$ for every $x\in X$. Existence is immediate for nonempty finite $X$. The objective, units, constraints and decision variables define the problem. A shortest path, minimum-cost assignment and maximum flow solve different problems, even on the same airport graph.

## 9.3 Shortest paths
**Definition 9.2 (Additive path cost).** For a directed graph $G=(V,E)$ with nonnegative edge costs $c_{uv}$, a path $P=(v_0,\ldots,v_r)$ has cost

$$
c(P)=\sum_{\ell=1}^r c_{v_{\ell-1},v_\ell}.
$$

Initialize $d(s)=0$ and all other tentative labels to infinity. Dijkstra repeatedly settles the smallest unsettled label and relaxes each outgoing edge using

$$
d(v)\leftarrow\min\{d(v),d(u)+c_{uv}\}.
$$

**Theorem 9.1 (Dijkstra label correctness).** With nonnegative costs, each settled label is a shortest-path distance.

**Proof sketch.** If a shorter path existed, its first unsettled vertex would have a tentative label no greater than that path prefix, contradicting minimality and nonnegative costs. Unreachable vertices retain infinity. A binary heap with adjacency lists gives $O((n+m)\log n)$ time for a decrease-key implementation and $O(n+m)$ graph storage. BFS suffices for unit costs; negative costs require a different method.

Worked example on historical core7 edges: consider the restricted BOS, ORD, DEN, SFO network. Assign illustrative costs in common abstract units BOS–SFO: 9, BOS–ORD: 3, ORD–SFO: 5, BOS–DEN: 6, DEN–SFO: 3 (all directed from the first airport to the second); no other edges are eligible for this exercise. The minimum cost is 8 via ORD, compared with 9 directly or via DEN. These are teaching costs, not measured fares or timings. For a geometric cost, use Chapter 8 planar Cartesian convention and document projection; for published segment distance retain observed units. Do not turn OpenFlights record multiplicity into time or capacity.

## 9.4 Minimum spanning trees
For connected undirected graph with edge costs, a spanning tree joins all vertices without cycles. **Proposition 9.2 (Tree edge count).** Every finite tree on $n\ge1$ vertices has $n-1$ edges. For one vertex the count is zero. For a larger tree, an endpoint of a longest simple path is a leaf; deleting it leaves a tree on $n-1$ vertices. Induction gives the result. Kruskal sorts edges by increasing cost and accepts those joining distinct current components. The cut property follows by exchanging a heavier edge crossing the cut in an optimal tree for the chosen minimum crossing edge. A tie may give multiple optima. Sorting and union-find yield $O(m\log m)$ time. On a disconnected graph the result is a minimum spanning forest.

Worked model: hypothetical ground data distribution links among BOS, ACK, MVY and HYA with costs BOS–ACK=4, BOS–MVY=3, ACK–MVY=2, ACK–HYA=1, MVY–HYA=5. Kruskal selects ACK–HYA, ACK–MVY and BOS–MVY, total 6. These are modeled ground-network links, not measured physical cabling or aviation routes. A tree deliberately lacks redundant paths; it is not an appropriate reliability prescription.

## 9.5 Maximum flow and minimum cut
Assign each directed arc nonnegative capacity $c_{uv}$. Choose flows satisfying the capacity constraints

$$
0\le f_{uv}\le c_{uv},\qquad (u,v)\in E.
$$

Impose conservation at every intermediate vertex $v$:

$$
\sum_{(u,v)\in E}f_{uv}=\sum_{(v,w)\in E}f_{vw},
\qquad v\in V\setminus\{s,t\}.
$$

For distinct source $s$ and sink $t$, maximize the net source outflow

$$
|f|=\sum_{(s,v)\in E}f_{sv}-\sum_{(u,s)\in E}f_{us}.
$$

**Theorem 9.3 (Flow-cut certificate).** The value of any feasible flow is bounded by every source-sink cut capacity. If a feasible flow has no residual augmenting path, it attains a cut capacity and is maximum. For any cut $S$ containing $s$ but not $t$, summing conservation gives

$$
\begin{aligned}
|f|&=\sum_{(u,v)\in E:\,u\in S,\,v\notin S}f_{uv}
-\sum_{(u,v)\in E:\,u\notin S,\,v\in S}f_{uv}\\
&\le\sum_{(u,v)\in E:\,u\in S,\,v\notin S}c_{uv}.
\end{aligned}
$$

 A residual graph permits augmentation along unused forward capacity or cancellation of earlier flow. When no residual s-to-t path exists, let S be vertices reachable from s in the residual graph. All original arcs leaving S are saturated and all arcs entering S have zero flow, so the cut bound is attained. This proves optimality of a feasible flow with no augmenting path. Edmonds and Karp's first-labeled-first-scanned search selects a residual path with the fewest arcs and bounds augmentations by $(n^3-n)/4$ (Edmonds & Karp, 1972, §1.2, Theorem 1). Their per-arc bottleneck argument gives $O(nm)$ augmentations; with $O(m)$ adjacency-list BFS work per augmentation, this yields $O(nm^2)$. The edge-sensitive bound follows from the proof and BFS implementation, while the paper states the node-only bound in Theorem 1.

Worked aggregate transportation scenario: BOS to ORD: capacity 4; BOS to DEN: 3; ORD to SFO: 3; DEN to SFO: 4; ORD to DEN: 1. Units are hypothetical identical consignments per period, not seats or actual flight volume. Send 3 via ORD directly to SFO, 1 via ORD and DEN, and 3 via DEN directly. Total 7, matching the source cut 4+3; therefore optimal. The model ignores timetable and handling constraints.

## 9.6 Assignment and scheduling
At BOS, suppose three fictional processing tasks (route-file parsing, metadata validation, graph aggregation) must be assigned to three interchangeable compute slots. Let $x_{ij}\in\{0,1\}$ indicate assignment of task $i$ to slot $j$. Minimize

$$
\sum_{i=1}^{3}\sum_{j=1}^{3}c_{ij}x_{ij}
$$

subject to each row and column sum equaling one:

$$
\sum_{j=1}^{3}x_{ij}=1,\qquad
\sum_{i=1}^{3}x_{ij}=1.
$$

The cost matrix is

$$
\mathbf C=\begin{pmatrix}
2&5&4\\
3&2&6\\
4&3&1
\end{pmatrix}.
$$

Assignment of each task to the corresponding slot costs 5 and attains the sum of row minima, proving optimality. Costs are hypothetical processing units; this is an offline data workload, not airport staffing. Ineligible assignments are prohibited rather than silently assigned zero cost. Real scheduling adds time, precedence and resource constraints.

## 9.7 Multiple objectives
If minimizing both cost and delay, a feasible point dominates another when it is no worse in all objectives and strictly better in at least one. A Pareto frontier retains nondominated points. A weighted sum requires declared scaling and weights and need not recover every nondominated point in discrete/nonconvex problems. Report infeasibility and tradeoffs rather than pretending a mathematical optimum establishes approved service.

## 9.8 Empirical and source boundaries
OpenFlights supports adjacency and record multiplicity. Dated BTS T-100 segment records are required for empirical capacity measures; even seat totals are not simultaneous network-flow capacity without an explicit time model. Barrat et al. (2004) distinguish weighted topology and available seats. Primary-source locators for shortest paths, spanning trees, max-flow/min-cut, and assignment are checked in the [Chapter 9 optimization source audit](../../research/optimization-source-audit.md) and [historical mathematics register](../../research/historical-mathematics.tsv). This chapter's proofs and fixtures are original teaching derivations; the implementation uses small teaching solvers and does not claim to reproduce every cited algorithm.

## 9.9 Codex laboratory
The executable small-fixture implementations are in [optimization_labs.py](../../laboratories/flight_routes/optimization_labs.py), with regression and exhaustive oracle checks in [test_optimization_labs.py](../../laboratories/flight_routes/test_optimization_labs.py). Run from `laboratories/flight_routes` with `python -m unittest -v test_optimization_labs`. The test record and finite enumeration scope are in [BOOK-R06](../../laboratories/flight_routes/BOOK-R06.md#r065--chapter-9-optimization-laboratory). The assignment solver is bitmask dynamic programming, not the Hungarian method; the flow solver is Edmonds–Karp, not an algorithm from the 1956 Ford–Fulkerson article. No method uses OpenFlights multiplicity as a cost or capacity, and none claims production-scale performance. Independent mathematical review remains pending.

## Exercises and answers
1. Replace the BOS-to-SFO cost of 9 by 7 in 9.3: direct route wins at 7.
2. Explain why multiplying every positive edge cost by the same positive constant preserves shortest-path rankings: all path sums scale equally.
3. Remove the ORD-to-DEN arc in 9.5: at most 3 units via ORD and 3 via DEN; feasible value 6, certified by the cut containing BOS and ORD.
4. Explain why minimum spanning trees are not redundant networks: each tree edge is a bridge.
5. Prove the assignment example optimal using row minima (2+2+1=5).
6. Explain why route-record count is not physical flow capacity.

## Chapter synthesis

A graph optimization result is conditional on its feasible set and chosen objective. A minimum-cost path, spanning tree and maximum flow are not interchangeable certificates. Chapter 10 combines these distinctions with typed communication and processing relations so that only compatible quantities are combined across layers.

## Review gate
Instructional draft; implementation executes on small synthetic fixtures. The four core algorithm families have checked primary-source locators. Mathematical review, broader source crosswalk completion, full book production, and independent code review remain pending.

## Airline passenger allocation under variable seating and fuel prices

Sources: ANS-S003 (BTS T-100), ANS-S093 (Form 41 P12A fuel), ANS-S094 (O&D ticket survey), ANS-S095–097 (fleet assignment and schedule planning, publisher abstracts). The following is an original simplified instructional MILP, not a transcription of the cited papers. Use historical OpenFlights only as candidate topology; acquire dated T-100 to establish observed seat, passenger and departure weights. BTS T-100 field descriptions: https://transtats.bts.gov/Fields.asp?gnoyr_VQ=FMG . O&D DB1B sampled 10% quarterly before July 2025; DB1C samples 40% monthly effective July 2025; use documented expansion rules and matched carrier/service/time scope. Observed passenger counts are carried traffic, not unconstrained demand. Do not combine leg passengers and itinerary passengers as if independent persons.

For planning month $t$, let $E$ be candidate directed legs, $K$ aircraft types, $H$ origin-destination markets, and $P_h$ the declared set of feasible candidate itineraries for market $h$. Let $f_{ek}$ be nonnegative integer departures, $y_{hp}$ nonnegative integer accepted passengers on itinerary $p$, and $u_h$ nonnegative integer unserved demand.

| Parameter | Definition and unit |
|---|---|
| $D_h$ | Scenario demand (persons) |
| $s_k$ | Seats per departure |
| $q_{ek}$ | Modeled gallons per departure |
| $c_{ek}$ | Nonfuel dollars per departure |
| $p_t$ | Aggregate BTS fuel-price scenario (dollars per gallon) |
| $r_{hp}$ | Net fare contribution (dollars per person), excluding modeled flight costs |
| $a_{ep}$ | Leg occurrence count |
| $b_k$ | Aircraft-hour budget |
| $\tau_{ek}$ | Hours per departure |

**Objective.** Maximize modeled contribution:

$$
\max\left[
\sum_{h\in H}\sum_{p\in P_h}r_{hp}y_{hp}
-\sum_{e\in E}\sum_{k\in K}(c_{ek}+p_tq_{ek})f_{ek}
\right].
$$

**Demand balance**, for each market:

$$
\sum_{p\in P_h}y_{hp}+u_h=D_h.
$$

**Seat capacity**, for each leg:

$$
\sum_{h\in H}\sum_{p\in P_h}a_{ep}y_{hp}
\le\sum_{k\in K}s_kf_{ek}.
$$

**Aircraft-hour budget**, for each type:

$$
\sum_{e\in E}\tau_{ek}f_{ek}\le b_k.
$$

**Aircraft balance**, for each airport $v$ and type $k$ in a closed aggregate planning horizon:

$$
\sum_{e\in E_{\mathrm{out}}(v)}f_{ek}
=\sum_{e\in E_{\mathrm{in}}(v)}f_{ek}.
$$

Here the two edge sets denote legs departing from and arriving at the airport. Alternatively, specify starting and ending aircraft inventory. Apply declared route frequency bounds and optional minimum service levels.

For a service objective instead of profit, minimize unmet passengers first and then costs lexicographically. If using an additional unserved-demand penalty in the profit objective, label it as a service penalty, not duplicate lost fare. Aggregate aircraft-hour and balance constraints are necessary abstractions, not sufficient for feasible flight schedules, aircraft rotations, crew or maintenance. Time-expanded scheduling is an extension only. No live airline decisions or operational suitability are claimed.

### Worked classroom scenario (synthetic except fuel prices)

Compare two aircraft choices on a single directed leg conditional on one departure being required and return/fleet feasibility held outside the exercise. Small: 100 seats, 600 gallons, USD 3,000 nonfuel cost. Large: 160 seats, 900 gallons, USD 4,000 nonfuel cost. Net revenue is USD 120 per accepted passenger; demand scenario is 120 passengers. At the BTS domestic annual 2020 price of USD 1.43/gal, compare modeled profit:

$$
\begin{aligned}
\pi_{\mathrm{small}}&=100(120)-3000-600(1.43),\\
\pi_{\mathrm{large}}&=120(120)-4000-900(1.43).
\end{aligned}
$$

At the 2022 price of USD 3.36/gal, repeat with the same demand; also vary demand to 80, 110 and 160. The break-even incremental passenger count is

$$
\Delta y_{\mathrm{BE}}=\frac{1000+300p_t}{120},
$$

with the integer passenger requirement given by its ceiling for nonnegative incremental profit. All aircraft economics are fictional, not performance estimates. The 2026 YTD USD 3.44 scenario includes preliminary July–September observations. No actual route fuel burn is inferred from aggregate data.

### Empirical lab development

For positive seat supply, compute the leg occupancy ratio (passengers divided by seats). Distinguish this from the distance-weighted system load factor

$$
\mathrm{LF}=\frac{\sum_{e\in E}P_e d_e}{\sum_{e\in E}S_e d_e},
$$

where $P_e$, $S_e$ and $d_e$ are leg passengers, seats and distance, respectively, and the denominator is positive. Compute monthly seat supply, passengers and performed departures with a declared carrier and service-class filter. Compare baseline against demand/fuel scenarios; use chronological holdout for any demand forecasting and preserve unknown unmet demand. Report accepted passengers, unmet demand, seats, departures, fuel gallons, fuel expenditure and modeled margin separately. Compare leg-only and itinerary models, demand and price sensitivity, and capacity shadow prices from the LP relaxation (not integer duals). Codex to ingest and validate data, enumerate small fixtures, solve MILP, verify constraints and objective, and report evidence. No solver or tests executed here.

## Longitudinal and stochastic extension
See [FR13 longitudinal economics laboratory](../../laboratories/flight_routes/FR13-longitudinal-economics.md). Define monthly performed-service adjacency and seat/passenger weights from BTS T-100 (ANS-S098–099), preserving reporting coverage. For positive departure counts in both periods, write seat supply as $S=Fm$, where $F$ is departures and $m$ is mean seats per departure in this longitudinal model. The exact change is

$$
\Delta S=m_0\Delta F+F_0\Delta m+\Delta F\Delta m.
$$

Separate route entry/exit and frequency from average seating mix. Extend the earlier MILP to common first-stage departure decisions and scenario-specific itinerary allocations, with explicit scenario probabilities, expected contribution and minimum-service alternatives. The 2019–2025 panel and all solver validation remain pending Codex. These are original teaching models, not source-attributed equations.

---

**Reader navigation:** [← Previous chapter](./08-spatial-and-temporal-networks.md) · [Contents](../outline.md) · [Next chapter →](./10-multilayer-aviation-and-satellite-networks.md)
