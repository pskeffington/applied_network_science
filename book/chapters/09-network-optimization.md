# Chapter 9 — Optimization of aviation networks

Instructional draft. Prerequisites: Chapters 1–8. Historical OpenFlights topology is the primary empirical graph; modeled costs and capacities below are hypothetical. All computational validation is reserved for Codex. No operational flight or dispatch guidance.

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

**Theorem 9.3 (Flow-cut certificate).** The value of any feasible flow is bounded by every source-sink cut capacity. If a feasible flow has no residual augmenting path, it attains a cut capacity and is maximum. For any cut S containing s but not t, summing conservation gives flow value = outgoing cut flow minus incoming cut flow, hence value <= sum of outgoing cut capacities. A residual graph permits augmentation along unused forward capacity or cancellation of earlier flow. When no residual s-to-t path exists, let S be vertices reachable from s in the residual graph. All original arcs leaving S are saturated and all arcs entering S have zero flow, so the cut bound is attained. This proves optimality of a feasible flow with no augmenting path. Edmonds–Karp uses BFS augmentations, O(n*m^2) time under standard graph-operation assumptions.

Worked aggregate transportation scenario: BOS->ORD capacity 4, BOS->DEN 3, ORD->SFO 3, DEN->SFO 4, ORD->DEN 1. Units are hypothetical identical consignments per period, not seats or actual flight volume. Send 3 via ORD directly to SFO, 1 via ORD and DEN, and 3 via DEN directly. Total 7, matching the source cut 4+3; therefore optimal. The model ignores timetable and handling constraints.

## 9.6 Assignment and scheduling
At BOS, suppose three fictional processing tasks (route-file parsing, metadata validation, graph aggregation) must be assigned to three interchangeable compute slots. Let x_ij in {0,1} indicate assignment and minimize sum c_ij*x_ij subject to each row and column sum equaling one. For cost rows (2,5,4), (3,2,6), (4,3,1), assignment of each task to the corresponding slot costs 5 and attains the sum of row minima, proving optimality. Costs are hypothetical processing units; this is an offline data workload, not airport staffing. Ineligible assignments are prohibited rather than silently assigned zero cost. Real scheduling adds time, precedence and resource constraints.

## 9.7 Multiple objectives
If minimizing both cost and delay, a feasible point dominates another when it is no worse in all objectives and strictly better in at least one. A Pareto frontier retains nondominated points. A weighted sum requires declared scaling and weights and need not recover every nondominated point in discrete/nonconvex problems. Report infeasibility and tradeoffs rather than pretending a mathematical optimum establishes approved service.

## 9.8 Empirical and source boundaries
OpenFlights supports adjacency and record multiplicity. Dated BTS T-100 segment records are required for empirical capacity measures; even seat totals are not simultaneous network-flow capacity without an explicit time model. Barrat et al. (2004) distinguish weighted topology and available seats. The existing historical mathematics register identifies candidate primary sources for shortest paths, trees and flow; exact source locators remain pending. This chapter's proofs and fixtures are original teaching derivations.

## 9.9 Codex laboratory (deferred)
Implement and independently validate Dijkstra, Kruskal, max-flow/min-cut and assignment on small exhaustive fixtures and pinned route topology. Report unreachable nodes, negative-cost rejection, disconnected forests, flow conservation, cut certificates, assignment infeasibility and complexity assumptions. Compare costs and capacities only within declared units. Preserve input hashes, commands, outputs and failures. No tests executed in this authoring pass.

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
Instructional draft, mathematical and source review pending; no implementation or execution claims.
