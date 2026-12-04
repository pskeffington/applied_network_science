<div align="center">

# Applied Network Science

**Aviation Networks, Aeronautical Communications, and Network Mathematics**

Paul Skeffington · With assistance from OpenAI

<picture>
  <source media="(prefers-reduced-motion: no-preference)" srcset="artwork/display/cover-proof11-motion.svg">
  <img src="artwork/display/cover-proof11-static.svg" alt="Applied Network Science cover proof 11: U-2 over California with illustrative network and analytical graphics" width="380">
</picture>

*Development edition · Ten-chapter teaching book*

[Read the book](book/outline.md) · [Instructor resources](book/teaching/instructor-resources.md) · [Teaching plans](book/teaching/README.md) · [Laboratories](laboratories/README.md) · [Data](book/data/README.md) · [References](research/README.md) · [Roadmap](ROADMAP.md)

</div>

## About the book

A formal teaching book on graph theory, network statistics and optimization, developed through aviation applications. Mathematical definitions, proofs, worked problems and executable Python exercises connect airport networks with aircraft-to-ground observation, ground-to-air communication, avionics, ADS-B, Mode S, ACARS and satellite systems.

The instructional progression covers representation, subnetwork analysis, centrality, optimization and integrated applications. Transportation, observation, navigation, communication and processing relationships are modeled as distinct graph layers.

## Read the book

Begin with the [reader outline and practice map](book/outline.md), or open a chapter directly.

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

## Teaching plans

| Format | Coverage |
| :--- | :--- |
| [Five-week intensive](book/teaching/five-week.md) | Two chapters per week; five integrated laboratory assignments |
| [Ten-week course](book/teaching/ten-week.md) | One chapter per week; staged exercises and final synthesis |

Both formats cover all ten chapters, with shared [learning outcomes, assessment guidance and data boundaries](book/teaching/README.md). These are proposed teaching schedules for the development edition.

## Study resources

| Resource | Contents |
| :--- | :--- |
| [Book resources](book/README.md) | Notation, example conventions, figures and production |
| [Computational laboratories](laboratories/README.md) | Chapter exercises, Python commands and graph research |
| [Teaching datasets](book/data/README.md) | Historical route fixtures, provenance, FAA and BTS fuel-source distinctions |
| [Literature and mathematical references](research/README.md) | Sector bibliography, equation locators, historical mathematics and case studies |

## Development status

| Workstream | Recorded state |
| :--- | :--- |
| Textbook | Ten chapter drafts; independent mathematical and editorial review remain open. |
| Python exercises | [Combined regression](laboratories/flight_routes/BOOK-R06.md): 43 tests passed across six flight-route modules, recorded November 30, 2026. |
| Empirical data | [Enriched route upload](book/data/README.md) rejected; populated export, provenance and flight-level fuel acquisition pending. |
| References | [Literature registers](research/README.md) maintained; focused Chapter 9 source audit completed, broader verification open. |
| Publication | [Static chapter check passed; full PDF build failed](book/production/R03-HANDOFF.md) on November 30, 2026. Landing artwork uses proof 11, the sole authoritative working cover. Proofs 12–17 are IN ERROR and retained only for historical traceability. |

## Machine-readable navigation

[Reader entrypoint](llms.txt) · [Machine indexes](machine/README.md) · [Agent instructions](AGENTS.md)

## Build and project development

[Production instructions](book/production/README.md) · [Development roadmap](ROADMAP.md) · [Cover artwork](artwork/README.md) · [License](LICENSE)

The recorded regression is not a new test run at the current revision. Examples use synthetic, permitted aggregate or historical data. The book is intended for education and research, not operational flight guidance, live tracking or authorization to intercept private communications.

