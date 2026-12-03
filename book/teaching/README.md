# Teaching plans

[Project home](../../README.md) · [Book contents](../outline.md) · [Book resources](../README.md) · [Laboratories](../../laboratories/README.md) · [Instructor resources](instructor-resources.md)

Two proposed formats teach the same ten-chapter development edition of *Applied Network Science: Aviation Networks, Aeronautical Communications, and Network Mathematics*. Neither schedule assumes that the book has passed independent review or publication acceptance.

| Format | Sequence | Suggested weekly effort |
| :--- | :--- | :--- |
| [Five-week intensive](five-week.md) | Two chapters per week | 10–12 hours |
| [Ten-week course](ten-week.md) | One chapter per week | 5–6 hours |

Effort estimates include reading, worked mathematics, coding and assessment. These are planning assumptions, not approved credit hours or institutional requirements.

## Audience and prerequisites

Students of applied mathematics, data science, engineering or aviation systems. Familiarity with algebra, elementary matrix operations, introductory probability and basic Python is recommended. Introduce directed graphs, matrix indexing and probability notation with a short ungraded readiness exercise if needed.

Use Python 3, the repository's standard-library laboratories and the included historical fixtures. No live receiver, flight service, radio transmission or private message access is required.

## Shared learning outcomes

By the end of either course, students should be able to:

1. Translate an aviation problem into a directed, weighted or bipartite graph, declaring vertices, edges, time window, units and assumptions.
2. Construct adjacency and incidence representations; derive degree, walk counts, reachability and strongly connected components; identify limitations of quotient graphs.
3. Compute and interpret degree, strength, centrality, clustering and modularity using clearly defined graph semantics.
4. Construct and critique seeded null models and distinguish observation probability from true connectivity.
5. Analyze spatial embedding, event order and time-respecting paths, including counterexamples to static reachability.
6. Formulate and verify small shortest-path, spanning-forest, flow/cut and assignment problems with explicit costs and constraints.
7. Construct a typed multilayer observation, processing and delivery graph; evaluate modeled latency and reliability without conflating relations.
8. Deliver a reproducible analysis with mathematical justification, source provenance, test evidence, uncertainty and limits.

## Common teaching cycle

Before class: read the assigned chapters and identify assumptions. During instruction: derive the principal definitions and results, then solve a small worked aviation example. During laboratory: implement or reproduce the method, compare against an independent hand calculation or oracle, and record the command and outputs. After laboratory: explain what the graph and result do not establish.

## Proposed assessment

| Component | Weight | Evidence |
| :--- | ---: | :--- |
| Mathematical exercises | 25% | Correct definitions, derivations and hand-worked checks |
| Computational laboratories | 35% | Reproducible commands, data contract, tests and interpretation |
| Mid-course synthesis | 15% | Independent comparison of measures, assumptions and null models |
| Final integrated case | 25% | Typed graph, validated computation, source-grounded explanation and limitations |

These weights are editable teaching recommendations. The five-week plan groups laboratory submissions; the ten-week plan distributes the same outcomes across individual chapters. The mid-course synthesis is due after Chapter 6 in the intensive format and Week 6 in the standard format.

### Final case acceptance

Submit a concise technical report, executable source or reproducible notebook, graph figure, and evidence record. Include a historical airport-route analysis, a synthetic time or communication extension, an optimization problem with a verifiable small-instance certificate, and a discussion of missing data and uncertainty. Explicitly separate the layers and distinguish any modeled costs or probabilities from observations. Assess mathematical correctness, reproducibility, interpretation and source integrity; visual polish cannot substitute for correctness.

## Data and evidence rules

Read the [data guide](../data/README.md), [model alignment](../model-alignment.tsv) and [example standard](../aviation-example-standard.md). OpenFlights records are historical route listings, not actual departures, passenger counts, seat capacities or current schedules. The aggregate BTS fuel report is contextual, not a flight-level fuel measure; FAA flight-level fuel access and a populated enriched route export remain unverified. Use synthetic cost, timetable and communications fixtures unless compatible, permitted empirical records have been acquired and reconciled.

The [laboratory register](../../laboratories/flight_routes/BOOK-R06.md) contains a recorded 43-test historical local regression. Students must record their own run rather than reproduce its status claim. Full PDF compilation, independent mathematical review and empirical validation remain open. The Markdown chapters are the assigned readings.

[Five-week intensive](five-week.md) · [Ten-week course](ten-week.md)

## Supplementary case study

[Emergency medical information continuity](case-studies/ems-record-continuity.md) and [instructor solutions](case-studies/ems-record-continuity-solutions.md) provide an optional integrated laboratory. The dataset is entirely fictional and does not replace the historical aviation laboratories.
