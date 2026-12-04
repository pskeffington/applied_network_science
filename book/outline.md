# Applied Network Science — reader outline

[Project home](../README.md) · [Book resources](README.md) · [Laboratories](../laboratories/README.md) · [Book references](references.md) · [Research source register](../research/README.md)

**Author:** Paul Skeffington, with assistance from OpenAI

**Edition:** Ten-chapter instructional draft

This outline is the book's contents page and reader map. Read the chapters in order: later chapters use graph definitions, edge semantics, and methods introduced earlier. Use this contents page to navigate between chapters. Development-only navigation is removed from chapters as they undergo publication editing.

## Teaching schedules

[Five-week intensive](teaching/five-week.md) · [Ten-week course](teaching/ten-week.md) · [Shared learning outcomes and assessment](teaching/README.md)

## Five-part learning spine

The five parts describe connected themes, not separate volumes. Applications recur throughout the book.

| Part | Main ideas | Chapters |
| :--- | :--- | :--- |
| I. Concepts and representation | Sets and relations; directed, undirected, weighted, bipartite, temporal, and multilayer graphs; matrices and walk counts | 1–3, 5–6, 8, 10 |
| II. Subnetwork analysis | Reachability, components, graph reduction, projections, cohesion, communities, and null models | 2, 7 |
| III. Centralities | Degree and strength, distance, betweenness, spectral measures, and ranking assumptions | 3–4 |
| IV. Optimization | Weight semantics, costs, paths, spanning trees, flow, assignment, scheduling, and trade-offs | 5, 9 |
| V. Aviation applications | Historical route records; observation and communication systems; spatial and temporal models; satellite and avionics examples | 1–10, especially 8–10 |

The instructional examples distinguish observed records, synthetic fixtures, hypothetical scenarios, and source-supported system descriptions. A mathematical analogy is not evidence that an aviation operator deploys that method.

## Chapter contents and practice map

| Chapter | Subject | Data and practice |
| :---: | :--- | :--- |
| 1 | [Graph theory and aviation network representation](chapters/01-graph-theory.md) | Core7 route fixture; graph and matrix fundamentals; [data guide](data/README.md) |
| 2 | [Connectivity, graph reduction, and aviation network models](chapters/02-connectivity-and-reduction.md) | Reachability and reduction; [CG-04 evidence](../laboratories/communication_graphs/CG-04.md) |
| 3 | [Degree, strength, and aviation traffic](chapters/03-degree-and-strength.md) | Core7 route records and weighted teaching examples; [route laboratory](../laboratories/flight_routes/route_labs.py) |
| 4 | [Centrality and aviation hubs](chapters/04-centrality-and-aviation-hubs.md) | Regional17 routes; path-based measures; [route laboratory](../laboratories/flight_routes/route_labs.py) |
| 5 | [Weighted aviation networks](chapters/05-weighted-networks.md) | Record multiplicity, weight semantics, and costs; [weighted/null laboratory](../laboratories/flight_routes/weighted_null_labs.py) |
| 6 | [Probability and random aviation networks](chapters/06-probability-and-random-networks.md) | Counterfactual random graph models; [weighted/null laboratory](../laboratories/flight_routes/weighted_null_labs.py) |
| 7 | [Community structure in aviation networks](chapters/07-community-structure.md) | Geographic comparison partitions and modularity; [weighted/null laboratory](../laboratories/flight_routes/weighted_null_labs.py) |
| 8 | [Spatial and temporal aviation networks](chapters/08-spatial-and-temporal-networks.md) | Synthetic timetables, distance, and event order; [spatial/temporal laboratory](../laboratories/flight_routes/spatial_temporal_labs.py) |
| 9 | [Optimization of aviation networks](chapters/09-network-optimization.md) | Synthetic path, forest, flow, and assignment problems; [optimization laboratory](../laboratories/flight_routes/optimization_labs.py) |
| 10 | [Multilayer aviation and satellite communication networks](chapters/10-multilayer-aviation-and-satellite-networks.md) | Typed observation, processing, communication, and time layers; [multilayer laboratory](../laboratories/flight_routes/multilayer_labs.py) |

## Supplementary applied laboratory

[Emergency medical information continuity](teaching/case-studies/ems-record-continuity.md) — schema-inspired fictional event records, graph construction, normalization, temporal reasoning and loss-aware representation.

## Reading the examples

- **Historical route records** describe a pinned OpenFlights snapshot. They are not current schedules, actual performed flights, passenger counts, or capacity measures.
- **FAA and BTS sources** have distinct agencies, data grains, and coverage. The [data guide](data/README.md) distinguishes the FAA Fuel Burn database description from the supplied aggregate BTS fuel report.
- **Synthetic or hypothetical examples** illustrate a method where suitable real flight-level data are absent. Their values do not describe an actual service or communication link.
- **Observation edges** mean that a receiver recorded a transmission under a declared window and data rule. They do not prove that aircraft communicated with each other.
- **Communication and transportation layers** remain separate unless an explicit, sourced transition connects them.

## Shared chapter standards

Each chapter should state its objectives, prerequisites, notation, assumptions, worked example, limitations, and exercises. Report algorithmic complexity for implemented methods. For every edge or weight, declare its meaning, direction, time scope, units, provenance, and uncertainty where applicable. A standard describing a system does not show that the system uses a particular graph algorithm.

Examples use synthetic data, permitted aggregate data, or documented public descriptions. The book is for education and research; it is not operational flight guidance, a navigation aid, a live tracking service, or an authorization to collect private communications.

## Development and review

The chapter texts remain instructional drafts. The [laboratory register](../laboratories/flight_routes/BOOK-R06.md) records implemented code, local regression results, finite fixture scope, and blocked empirical inputs. The [mathematical crosswalk](../research/mathematical-crosswalk.tsv), [historical mathematics register](../research/historical-mathematics.tsv), and [sector literature matrix](../research/sector-sources.tsv) track evidence and citation work. The [roadmap](../ROADMAP.md) records review and production gates.

The current flight-route laboratory suite has a recorded combined run of 43 passing tests. This does not complete source-data acquisition, independent mathematical or software review, empirical replication, or print acceptance. The production builder's `--check --all` option validates chapter headings and local Markdown links; the PDF is a development proof until page-by-page review is complete. See [production instructions](production/README.md).
