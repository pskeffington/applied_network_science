# Codex execution register

[Laboratory guide](README.md) · [Recorded chapter tests](BOOK-R06.md) · [Data guide](../../book/data/README.md) · [Roadmap](../../ROADMAP.md)

This is an execution and acceptance checklist, not a run log. The finite local regression for the implemented chapter laboratories is recorded in BOOK-R06. FR02–FR06 and FR08 have partial fixture evidence; their full empirical, source and independent-review gates remain open. FR12–FR13 are design/acquisition tasks. Do not treat any checklist entry as a completed gate without its evidence.

| Gate | Scope | Acceptance evidence |
|---|---|---|
| FR01 | Pinned OpenFlights source | Raw-byte SHA-256, revision, licensing and parsing report; airport-ID checks |
| FR02 | Chapters 1–5 | Reproduce core7, regional17 and worldwide counts; independent centrality and SCC oracle; weighted clustering fixture and code assertions |
| FR03 | Chapter 6 | Seeded G(n,p), G(n,m), degree-preserving swaps; exact small-graph invariants, null-model comparisons, log-scale probability computations |
| FR04 | Chapter 7 | Directed and undirected modularity checks; hand-example oracle, community partitions, seed/resolution and null sensitivity |
| FR05 | Chapter 8 | Pinned airport coordinates, join audit, Cartesian distance verification with projection audit, synthetic timetable and time-expanded reachability tests |
| FR06 | Chapter 9 | Shortest-path oracle, spanning forest, max-flow/min-cut certificate, assignment exhaustive fixtures; cost units and infeasibility checks |
| FR07 | Flight dynamics reference | Source identity and equations MX016–MX021; frame/sign/unit audit, zero-offset limit, piecewise rigid-body assumptions; any numerical checks deferred |
| FR08 | Chapter 10 | Offline typed multilayer graph, NASA logical-chain fixture, Boston station simulated delivery, latency/throughput/availability arithmetic, shared-dependency counterexample, unit and time-order validation; no live system connection |
| FR09 | Communication mathematics MX022–MX026 | Offline entropy bounds and zero-probability convention; ideal capacity units and limits; free-space loss equivalent-unit/sign checks; Little's law with consistent admitted population and boundaries; distinguish simulated throughput from ideal capacity; no live link measurements |
| FR10 | Temporal and multilayer mathematics MX027–MX029 | Offline chronological counterexample; Boolean chronological products against event enumeration; explicit waiting, tie and duration semantics; present-node tuple indexing and absent-node checks |
| FR11 | Spectral connectivity MX030–MX031 | Undirected Laplacian symmetry, incidence identity, nullity/component count, core7 spectrum and variational oracle; no inference of directed strong connectivity; consensus and estimation source review before any implementation |
| FR12 | Passenger and fuel economics | Acquire dated T-100 seats/passengers/departures and matching BTS fuel source; verify O&D sampling and keys; validate synthetic itinerary-capacity MILP against exhaustive fixtures; demand/fuel sensitivity, aircraft balance, unmet demand and cost accounting; no operational scheduling claim |
| FR13 | Longitudinal passenger economics | Follow FR13-longitudinal-economics.md: monthly panel, source reconciliation, seat decomposition, stochastic MILP, service frontier and chronological forecast validation |

Record command, environment, input digest, seed, expected/observed output, exit code and commit per gate. Never overwrite historical fixtures or imply a passing result from code existence. Report discrepancies before changing book numerical claims. Keep observed route records distinct from hypothetical schedules, receiver events and costs. Do not introduce live operational aviation guidance. Independent mathematical and source reviews remain separate gates.
