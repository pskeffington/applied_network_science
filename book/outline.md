# Applied Network Science — teaching outline
Author: Paul Skeffington, with assistance from OpenAI.
Status: ANS-R04 draft for mathematical and aviation review. Five-part instructional spine; independently authored, not a reproduction of Pinheiro.

## Part I. Concepts and mathematical representation
1. Sets, relations, functions, Cartesian products and equivalence relations.
2. Simple graphs, digraphs, multigraphs, bipartite graphs, induced subgraphs and graph isomorphism.
3. Degree, in-degree, out-degree, strength, handshake identities and density.
4. Walks, trails, paths, cycles, reachability, connectedness, trees and forests.
5. Adjacency, incidence, degree and Laplacian matrices; matrix powers and walk counting; quadratic form and positive semidefiniteness.
6. Weighted graphs, distinguish capacity, cost, latency, count and probability; probability and random graph foundations.
7. Temporal, spatial and multilayer representations; observation versus underlying graph; missingness.
Applications: aggregate airport route graph, synthetic aircraft-receiver incidence, fictional ACARS message events. Sources ANS-S001, ANS-S002, ANS-S004, ANS-AV004; H001,H005,H008,H009.

## Part II. Subnetwork analysis
Components, strongly connected components, BFS/DFS, induced subgraphs, trees, bipartite projection, similarity, clustering, k-core, modularity and null models; partition sensitivity. Aviation: aggregate regional airline networks; synthetic receiver co-observation (not physical communication). Sources MX005,MX006,MX009,MX010,H011,H012.

## Part III. Centralities
Degree and strength, closeness/harmonic centrality, shortest-path multiplicity, betweenness and Brandes, eigenvector centrality, PageRank, spectral methods; disconnected and directed graphs; uncertainty. Aviation: compare airport degree and seat strength; explain historical empirical city-level centrality anomalies. Sources MX001–MX004,MX008,H006,H010.

## Part IV. Optimization
Objectives, constraints, complexity, shortest paths, spanning trees, assignment, flow conservation and max-flow/min-cut, scheduling, simulated annealing and multiobjective tradeoffs. Aviation: synthetic ground-service scheduling and offline data-processing workloads; aggregate transportation planning. No operational flight guidance. Sources H002,H003,H004,H007.

## Part V. Aviation applications
Flight routes, ADS-B observation, Mode S and radar distinction, ACARS metadata, ATN/VDL/SATCOM architecture, GNSS measurement, spectrum as abstract resource constraints, weather dissemination, avionics dependencies, reliability, ground logistics and integrated civil datasets. Statistical observation models, temporal and multilayer graph analysis. Source gates per sector; ICAO historical editions not current operational authority. Synthetic or permitted aggregate data; no private communications interception or sensitive live tracking.

## Chapter requirements
Learning objectives, prerequisites, definitions and notation, propositions and proofs, hand-calculated example, algorithm and complexity where relevant, actual aviation use with cited evidence distinguished from proposed teaching analogy, limitations, exercises, solutions and reproducibility test. Every edge has a meaning, direction, time scope, provenance and units. A standard describing a system is not evidence that a particular graph algorithm is deployed by that system.

## Chapter development register
- Chapter 1: [Graph theory and aviation network representation](chapters/01-graph-theory.md) — instructional draft, independent review pending.
- Chapter 2: [Connectivity, graph reduction and aviation network models](chapters/02-connectivity-and-reduction.md) — instructional draft with executed CG-04 reachability tests. Connects Parts I and II; later chapter numbering remains provisional.
- [Aviation model alignment register](model-alignment.tsv) — all AV01–AV20, with explicit estimands, layer/edge semantics, evidence boundaries and validation gates. Candidate models are not claims of deployed algorithms. No change to the five-part pedagogical spine.

- Chapter 3: [Degree, strength and aviation traffic](chapters/03-degree-and-strength.md) — instructional draft; laboratory execution pending.
- Chapter 4: [Centrality and aviation hubs](chapters/04-centrality-and-aviation-hubs.md) — instructional draft; laboratory execution and spectral implementation pending. Introduces Part III concepts without changing the five-part spine.

- Chapter 5: [Weighted aviation networks](chapters/05-weighted-networks.md) — worldwide empirical route-record weights, weighted walks, clustering and cost semantics; independent replication pending.

- Chapter 6: [Probability and random aviation networks](chapters/06-probability-and-random-networks.md) — instructional draft.
- Chapter 7: [Community structure in aviation networks](chapters/07-community-structure.md) — instructional draft.
- Chapter 8: [Spatial and temporal aviation networks](chapters/08-spatial-and-temporal-networks.md) — instructional draft.

## Execution policy
Author chapters in sequence using historical flight routes as the primary empirical example. Reserve all computational tests, simulations, independent replication and evidence generation for Codex runs. See [Codex handoff](../laboratories/flight_routes/CODEX-HANDOFF.md). Existing analytical results remain provisional until independently replicated.

- Chapter 9: [Optimization of aviation networks](chapters/09-network-optimization.md) — instructional draft, Codex validation pending.
- [Flight model conventions](flight-model-conventions.md) — NASA Langley source ANS-S015, equation crosswalk MX016–MX021.

- Chapter 10: [Multilayer aviation and satellite communication networks](chapters/10-multilayer-aviation-and-satellite-networks.md) — NASA relay architecture, typed multilayer graphs, and hypothetical Boston-area research station data delivery; Codex validation pending.
