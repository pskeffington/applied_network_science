<div align="center">

# Applied Network Science

**Aviation Networks, Aeronautical Communications, and Network Mathematics**

Paul Skeffington · With assistance from OpenAI

<img src="artwork/production/cover-proof17.svg" alt="Applied Network Science cover proof 17: U-2 over California, Beale airfield inset, Golden Coast Flights marker at the retained map point, California city network, California city network; Golden Coast Flights marker; unlabeled analytical panels, unlabeled analytical panels" width="380">

*Teaching book in development · Cover proof 17 · review candidate*

[Book outline](book/outline.md) · [Chapters](#chapters) · [Laboratories](#laboratories) · [Research](#research-and-references) · [Roadmap](ROADMAP.md)

</div>

## About the book

Applied Network Science is a formal teaching book that develops graph theory, network statistics and optimization through aviation applications. It connects mathematical definitions and proofs with historical flight-route data, aircraft-to-ground observation, ground-to-air communications, ADS-B, Mode S, ACARS, and satellite communication architectures.

The instructional progression moves from mathematical foundations to subnetwork analysis, centrality, optimization and integrated aviation applications. Examples distinguish observed networks from underlying systems, and empirical evidence from synthetic teaching models.

## Chapters

| Chapter | Subject |
| :--- | :--- |
| 01 | [Graph theory](book/chapters/01-graph-theory.md) |
| 02 | [Connectivity and graph reduction](book/chapters/02-connectivity-and-reduction.md) |
| 03 | [Degree and strength](book/chapters/03-degree-and-strength.md) |
| 04 | [Centrality and aviation hubs](book/chapters/04-centrality-and-aviation-hubs.md) |
| 05 | [Weighted networks](book/chapters/05-weighted-networks.md) |
| 06 | [Probability and random networks](book/chapters/06-probability-and-random-networks.md) |
| 07 | [Community structure](book/chapters/07-community-structure.md) |
| 08 | [Spatial and temporal networks](book/chapters/08-spatial-and-temporal-networks.md) |
| 09 | [Network optimization](book/chapters/09-network-optimization.md) |
| 10 | [Multilayer aviation and satellite networks](book/chapters/10-multilayer-aviation-and-satellite-networks.md) |

See the [teaching outline](book/outline.md) for the five-part instructional structure and chapter development register.

## Current project status

Ten instructional chapter drafts are present. Chapters 9 and 10 now have standard-library Python laboratories with synthetic fixtures; their primary-source locators and modeling boundaries are documented. The latest combined flight-route laboratory run passed **43 tests** across the enriched-data, route, weighted/null, spatial-temporal, optimization, and multilayer modules. Run it from `laboratories/flight_routes`:

```sh
python -m unittest -v test_enriched test_route_labs test_weighted_null_labs test_spatial_temporal_labs test_optimization_labs test_multilayer_labs
```

These are finite local code checks, not independent mathematical review, populated enriched-data validation, full-scale performance evidence, or operational aviation validation. BOOK-R06 remains in progress because the enriched upload and its source reconciliation are incomplete; BOOK-R07 remains in progress beyond the focused Chapter 9 source audit. Full book compilation, independent review, and print acceptance are open. See the [roadmap](ROADMAP.md) for gate details.

## Laboratories

| Resource | Purpose |
| :--- | :--- |
| [Flight-route laboratory](laboratories/flight_routes/) | Historical route data and graph analysis |
| [Optimization laboratory](laboratories/flight_routes/optimization_labs.py) | Chapter 9 shortest paths, spanning forests, flow/cut and assignment |
| [Multilayer communication laboratory](laboratories/flight_routes/multilayer_labs.py) | Chapter 10 typed observation, processing, communication and time layers |
| [Communication graph laboratory](laboratories/communication_graphs/README.md) | Graph reduction, reachability and network visualization |
| [Teaching datasets](book/data/README.md) | Dataset provenance and interpretation |
| [Aviation example standard](book/aviation-example-standard.md) | Requirements for mathematical and aviation examples |

## Research and references

| Resource | Purpose |
| :--- | :--- |
| [Sector literature matrix](research/sector-sources.tsv) | Aviation literature and technical standards |
| [Mathematical crosswalk](research/mathematical-crosswalk.tsv) | Equation and method provenance |
| [Historical mathematics](research/historical-mathematics.tsv) | Mathematical development and source chronology |
| [Chapter 9 optimization source audit](research/optimization-source-audit.md) | Primary-paper locators and limits for optimization claims |
| [Aviation model alignment](book/model-alignment.tsv) | Network semantics, estimands and validation gates |
| [Flight model conventions](book/flight-model-conventions.md) | Flight-model notation and assumptions |
| [Research program](research/RSNR-research-program.md) | Research questions and experimental scope |

## Project development

[Textbook production](book/production/README.md) · [Development roadmap](ROADMAP.md) · [Cover artwork and design sources](artwork/README.md) · [Laboratory execution handoff](laboratories/flight_routes/CODEX-HANDOFF.md) · [Repository license](LICENSE)

Chapters are instructional drafts. Computational results remain provisional until independently replicated. Aviation examples use synthetic or permitted aggregate data and are intended for education and research, not operational flight guidance.

## Computational laboratories

[Enriched OpenFlights ingestion and chapter laboratory register](laboratories/flight_routes/BOOK-R06.md) · [Dataset provenance](book/data/README.md)
