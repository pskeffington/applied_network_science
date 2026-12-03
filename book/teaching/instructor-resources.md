# Instructor resources

[Project home](../../README.md) · [Book contents](../outline.md) · [Shared teaching plans](README.md) · [Laboratories](../../laboratories/README.md) · [Data guide](../data/README.md) · [References](../../research/README.md)

This page maps the ten-chapter development edition of *Applied Network Science: Aviation Networks, Aeronautical Communications, and Network Mathematics* to a teachable sequence, classroom work, labs, assessments, and source materials. These are proposed teaching resources, not an approved institutional syllabus.

## Course at a glance

**Audience:** Undergraduate or graduate students in applied mathematics, computer science, data science, engineering, transportation, or aviation systems.

**Prerequisites:** Algebra, elementary matrix operations, introductory probability, and basic Python are recommended. Use a short readiness exercise to identify gaps in graph notation, matrices, and probability.

**Formats:** [Ten-week course](ten-week.md), one chapter per week (5–6 hours/week), or [five-week intensive](five-week.md), two chapters per week (10–12 hours/week). Both cover all chapters and share outcomes and assessment.

**Course spine:** Define the system and edge semantics → analyze connectivity and importance → model weights and uncertainty → add community, space, and time → formulate optimization → integrate distinct aviation and communication layers.

## Syllabus

- Graph representation: directed, undirected, weighted, bipartite, incidence, and Laplacian models.
- Connectivity and reduction: reachability, strongly connected components, condensation, projections, and quotient-graph limitations.
- Degree, strength, and centrality: degree conventions, density, betweenness, spectral measures, costs, and observation graphs.
- Weighted and probabilistic networks: weight definitions, random graph baselines, seeded null models, and missing observations.
- Community and temporal analysis: modularity, geographic comparison, spatial embedding, event ordering, and time-respecting paths.
- Optimization: shortest paths, spanning forests, flow/cut, assignment, scheduling, and multiple objectives.
- Multilayer systems: transportation, aircraft-to-ground observation, ground-to-air communication, processing, satellite links, and typed transitions.

## Learning outcomes

Students completing the course should be able to:

1. Define nodes, edges, direction, weights, time window, units, and assumptions for an aviation network question.
2. Construct adjacency, incidence, and Laplacian representations and verify basic graph identities.
3. Compute and interpret reachability, components, degree, strength, centrality, clustering, and modularity under stated semantics.
4. Compare an observed network with a specified null model and explain what missing observations do and do not imply.
5. Model spatial and temporal constraints and distinguish static from time-respecting paths.
6. Formulate and verify small path, forest, flow/cut, and assignment problems with reproducible evidence.
7. Build typed multilayer graphs without conflating transportation, observation, navigation, communication, and processing.
8. Present reproducible analysis with provenance, mathematical checks, uncertainty, and limitations.

## Lecture sequence (ten-week version)

| Week | Reading and focus | In-class work | Laboratory and deliverable |
| :---: | :--- | :--- | :--- |
| 1 | [Chapter 1](../chapters/01-graph-theory.md): graph theory and aviation representation | Define graph contracts; derive adjacency, degree, two-step walks, bipartite observation, incidence/Laplacian examples. | Core7 fixture; hand-check 42 directed arcs and degree sums. Submit graph contract and checked matrix calculation. |
| 2 | [Chapter 2](../chapters/02-connectivity-and-reduction.md): connectivity and reduction | Compare BFS and Boolean closure; identify SCCs; construct a counterexample to sector aggregation preserving reachability. | Route lab plus [CG-04](../../laboratories/communication_graphs/CG-04.md). Submit a reachability proof/counterexample. |
| 3 | [Chapter 3](../chapters/03-degree-and-strength.md): degree and strength | Distinguish degree from record multiplicity and traffic; examine direction and units. | Compare Core7 and Regional17. Submit degree/strength table with data-grain caveats. |
| 4 | [Chapter 4](../chapters/04-centrality-and-aviation-hubs.md): centrality | Compare local, distance, betweenness, and spectral measures; explain hub versus bridge roles and ties. | Independently verify a small tied-path example. Submit rankings and interpretation. |
| 5 | [Chapter 5](../chapters/05-weighted-networks.md): weighted networks | Contrast strength and cost; derive weighted walks and clustering. | Weighted/null lab. Submit binary-versus-weighted comparison and hand check. |
| 6 | [Chapter 6](../chapters/06-probability-and-random-networks.md): probability and null models | Compare Bernoulli, fixed-edge, degree-preserving, small-world, and preferential-attachment assumptions; discuss missingness. | Seeded comparisons and invariant checks. Submit model rationale and mid-course synthesis. |
| 7 | [Chapter 7](../chapters/07-community-structure.md): communities | Hand-check modularity; compare partitions and geographic baselines; discuss algorithm limits. | Compare predefined and computed partitions. Submit non-causal interpretation. |
| 8 | [Chapter 8](../chapters/08-spatial-and-temporal-networks.md): spatial and temporal networks | Coordinate conventions, event order, transfer delays, temporal reachability. | Reproduce fictional timetable; show static-path counterexample. Submit timeline and time-respecting path. |
| 9 | [Chapter 9](../chapters/09-network-optimization.md): optimization | Formulate path, forest, flow/cut, assignment, and multiobjective problems. | Solve a small synthetic instance with an independent certificate/oracle. |
| 10 | [Chapter 10](../chapters/10-multilayer-aviation-and-satellite-networks.md): multilayer synthesis | Build typed layers and explicit transitions; evaluate modeled latency, capacity, reliability, shared dependencies. | Multilayer lab and final integration; submit report, code, figure, provenance, and limitations. |

## Course materials

- **Text:** [Chapter outline](../outline.md) and canonical [chapters](../chapters/).
- **Schedules:** [Ten-week](ten-week.md) and [five-week intensive](five-week.md).
- **Laboratories:** [Flight-route methods](../../laboratories/flight_routes/README.md) and [communication-graph experiments](../../laboratories/communication_graphs/README.md).
- **Data:** [Data guide](../data/README.md), including provenance, dataset grain, and acquisition limits.
- **References:** [Research index](../../research/README.md), [sector source register](../../research/sector-sources.tsv), and mathematical/historical crosswalks.
- **Supplementary case:** [Fictional emergency medical information continuity](case-studies/ems-record-continuity.md) and [instructor solution](case-studies/ems-record-continuity-solutions.md).

## Assessment plan

| Component | Weight | Evidence |
| :--- | ---: | :--- |
| Mathematical exercises | 25% | Definitions, derivations, hand calculations, counterexamples |
| Computational laboratories | 35% | Reproducible execution, data contract, tests/oracles, interpretation |
| Mid-course synthesis | 15% | Comparison of measures and null-model assumptions |
| Final integrated case | 25% | Typed graph, verified computation, provenance, uncertainty, limitations |

These weights are recommendations. In the five-week format, laboratory submissions are grouped by paired chapters.

### Final case and rubric

Submit a concise report, runnable source or reproducible notebook, legible graph figure, and evidence record. Include a historical airport-route component, a labeled synthetic temporal or communications extension, and a small optimization problem with a checkable certificate. Identify data grain, missingness, uncertainty, and model limits. Live reception, private-message access, radio transmission, and flight-level fuel data are not required.

Suggested final-case rubric: mathematical/model correctness 30%; reproducibility and independent checks 25%; provenance and data-grain fidelity 20%; interpretation and limitations 15%; figure and communication 10%. Visual polish cannot compensate for invalid graph semantics or unsupported claims.

## Optional topics and pacing choices

These may be deferred without breaking the course sequence: Chapter 2 spectral connectivity details; Chapter 4 spectral-centrality derivations; deeper Chapter 6 random-graph proofs; extended Chapter 8 reference-frame mathematics; Chapter 9 multiobjective sensitivity analysis; and Chapter 10 capacity/queue derivations. Retain assumptions needed to interpret each result.

## Advanced seminar or project extensions

1. **Receiver observation model:** study reception probability using synthetic or permitted aggregate inputs; distinguish detection from aircraft communication.
2. **Historical route network:** test robustness under alternative edge definitions and documented sampling; do not treat route listings as performed flights.
3. **Aeronautical communication standards:** map documented roles from ICAO Annex 10; a standard alone does not establish deployment or topology.
4. **SAR coordination:** model public doctrine and fictional events as typed tasks and handoffs, without presenting operational guidance.
5. **Multilayer dependency:** compare modeled failure propagation under explicit synthetic assumptions; separate dependency from communication edges.
6. **Optimization research:** establish small-instance baselines, an independent oracle, complexity analysis, and reproducible scaling before performance claims.

Each project should record its question, source/data version, node/edge definitions, assumptions, method, verification, result, and limits. A roadmap item or passing synthetic test is not empirical validation.

## Data, source, and safety boundaries

- OpenFlights records are historical route listings, not current schedules, actual departures, passenger counts, or seat capacity.
- The supplied BTS fuel report is aggregate context, not flight-level fuel data; a dataset description does not establish acquisition of populated compatible records.
- Label synthetic fixtures, counterfactual models, documented descriptions, and observations distinctly.
- An observation edge means a receiver recorded a transmission during a declared window; it does not prove aircraft-to-aircraft communication.
- Standards describe requirements and procedures; they do not establish an operator's implementation or graph algorithm.
- Use permitted public or synthetic information. This book is for education and research, not operational flight guidance, navigation, live tracking, radio transmission, or private-communication access.

## Instructor workflow

1. Choose a schedule and assign its chapters and laboratory links.
2. Give the readiness exercise and clarify graph/data semantics before the first lab.
3. Pair chapter exercises with labs; require a hand check or independent oracle.
4. Have students record Python version, command, input revision, seed, outputs, and deviations.
5. Review claims against the [data guide](../data/README.md), [model alignment](../model-alignment.tsv), and source registers.
6. Keep development status visible: the recorded 43-test run is historical, not a new run or a guarantee about the current revision.
7. Treat mathematical, empirical, software, editorial, and print acceptance as separate review gates.

## Current status

These are proposed resources for the ten-chapter development edition. A prior 43-test flight-route run and an incomplete PDF gate are historical records, not current validation. Consult [laboratory evidence](../../laboratories/flight_routes/BOOK-R06.md) and [production handoff](../production/R03-HANDOFF.md) before adapting materials.
