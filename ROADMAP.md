# Applied Network Science — Aviation sector roadmap

[Project home](README.md) · [Book contents](book/outline.md) · [Laboratories](laboratories/README.md) · [Research registers](research/README.md)
Author: Paul Skeffington, with assistance from OpenAI.
Status: planning baseline, 2026-11-30; documentation reconciliation, 2026-12-01. Formal teaching textbook, not research manuscript. The detailed workstream records below distinguish source implementation, finite tests, empirical acceptance and publication.

## Instructional spine
Five stages aligned conceptually to Carlos Andre Reis Pinheiro, Network Science: Analysis and Optimization Algorithms for Real-World Applications. Independent original teaching material; verify exact source sections before attribution. The older 19-chapter outline in instruction_manuals is historical and must be crosswalked, not silently discarded.

1. Concepts and mathematical representation: sets, directed/weighted graphs, adjacency, incidence, probability, temporal and multilayer distinctions.
2. Subnetwork analysis: components, communities, bipartite projections, similarity and cohesion.
3. Centralities: degree, closeness, betweenness, eigenvector methods and assumptions.
4. Optimization: path, flow, assignment, spanning tree, scheduling and complexity.
5. Applications: reproducible integrated aviation case studies.

## Sector register
P1 foundational; P2 specialized; P3 extension. All source candidates require version, license and provenance checks.
| ID | Sector | Graph vertices / edges | Teaching stages | Candidate data / exercise | Priority |
|---|---|---|---|---|---|
| AV01 | Flight routes | airports / scheduled legs | 1–5 | BTS T-100 aggregate legs; route adjacency and path comparison | P1 |
| AV02 | Airport hubs | airports / passenger or flight volume | 1–5 | BTS aggregate traffic; centrality versus volume | P1 |
| AV03 | ADS-B | aircraft and receivers / observed broadcasts | 1–5 | authorized recordings or permitted OpenSky samples; temporal bipartite graph | P1 |
| AV04 | Mode S | synthetic aircraft and sensors / observations | 1,2,5 | synthetic message counts; sampling bias | P1 |
| AV05 | ACARS | synthetic endpoints / authorized message events | 1–5 | fabricated message metadata; directed temporal graph, no private message interception | P1 |
| AV06 | SDR collection | receivers and processing services / observation and data transport | 1–5 | synthetic or authorized recordings; deduplication and provenance | P1 |
| AV07 | ADS-C | synthetic aircraft and service endpoints / reporting events | 1,2,5 | fabricated reporting events; distinguish contract reporting from broadcast | P2 |
| AV08 | CPDLC | simulated endpoints / message exchanges | 1,2,4,5 | fictional sessions; state transitions and latency | P2 |
| AV09 | VHF data links | simulated endpoints / logical channels | 1,3,4,5 | synthetic capacity and queue models | P2 |
| AV10 | TIS-B FIS-B ADS-R | service and simulated recipients / dissemination | 1,2,5 | public FAA descriptions, synthetic events; distinguish each service | P2 |
| AV11 | GNSS | satellites and receivers / modeled observations | 1,2,5 | public orbit products or synthetic geometry; uncertainty | P2 |
| AV12 | Radar | synthetic sensors and objects / observation relations | 1,2,5 | simulated detection records; distinguish reflection from communications | P2 |
| AV13 | SATCOM | simulated aircraft, satellite, ground gateways / logical links | 1,3,4,5 | fictional multilayer capacity graph | P2 |
| AV14 | Air traffic management | fictional sectors and flows / aggregate transitions | 1–5 | simulated demand; constrained scheduling, no operational recommendations | P2 |
| AV15 | Onboard avionics | simulated subsystems / data dependencies | 1–5 | public architecture descriptions; synthetic dependency DAG | P2 |
| AV16 | Weather | grid cells and time steps / spatial-temporal neighbors | 1,2,5 | NOAA public observations; graph interpolation and uncertainty | P3 |
| AV17 | Airport ground operations | tasks and resources / assignments | 1,4,5 | synthetic turnaround schedule | P3 |
| AV18 | Maintenance logistics | facilities and parts / supply and precedence | 1,2,4,5 | synthetic inventory and maintenance dependencies | P3 |
| AV19 | Human coordination | fictional roles / information exchanges | 1,2,3,5 | synthetic organizational graph; no personal profiling | P3 |
| AV20 | Reliability | simulated components / dependencies | 1–5 | synthetic missingness and failure models; sensitivity analysis | P1 |

## Shared model
Keep physical movement, communication, navigation, surveillance, sensor observation and data-processing edges distinct. Each record carries layer, direction, timestamp/window, weight meaning and units, provenance, uncertainty and permitted use. No inference of a communication link solely from proximity or reception. Use civil aggregate, synthetic or authorized datasets; no operational aviation transmissions, private communications interception, operational navigation reliance, or sensitive live tracking. 

## Pass queue
| Pass | Deliverable | Dependency | Acceptance | Status |
|---|---|---|---|---|
| ANS-R01 | ROADMAP.md sector register and instructional crosswalk | user direction | 20 unique IDs, all five stages represented, explicit data boundaries | REVIEW |
| ANS-R02 | research/migration-manifest.tsv and imported legacy research/cover | source access | byte/hash verification, original intact, old-to-new chapter ID mapping | BLOCKED: cover present; legacy text transfer unconfirmed |
| ANS-R03 | research/sector-sources.tsv and historical-mathematics.tsv | R01 | authoritative standard/source version, license, citation locator and status per sector; no guessed fields | IN PROGRESS (104 sector-register records; full-text and edition review pending) |
| ANS-R04 | book/outline.md, model-alignment.tsv, Chapters 1–2 and chapter-template.tex | R01, R03 | objectives, definitions, proofs, worked example, exercises, citations per stage | IN PROGRESS (ten draft chapters and 20-sector model alignment present; exact source mapping and review pending) |
| ANS-R05 | laboratories/flight_routes and laboratories/adsb | R03,R04 | deterministic synthetic fixtures, hand-calculated expected values, executable tests, data manifest | IN PROGRESS (flight-route fixture suite recorded; dedicated ADS-B laboratory and empirical acceptance pending) |
| ANS-R06 | laboratories/acars and laboratories/sdr | R05 | fictional or authorized data, directed graph and deduplication checks, no private payloads | NOT STARTED |
| ANS-R07 | book/chapters and figures | R04–R06 | mathematical reviewer checks each derivation, figure and exercise answer | NOT STARTED |
| ANS-R08 | integrated case studies and instructor resources | R07 | reproducible results, cross-layer semantics, uncertainty analysis | NOT STARTED |
| ANS-R09 | print-ready textbook PDF and build log | R08 | clean compile, no unresolved references, visual page review and author acceptance | NOT STARTED |

Accountable approval: author. Execution roles (not independently deployed): roadmap coordinator, aviation subject reviewer, mathematical reviewer, citation crosswalker, computational laboratory developer, textbook editor and production reviewer. One active pass per workstream; preserve accepted files; record failures and return to prior gate rather than claiming completion. No dates or page counts imposed. Next independent pass R03; R02 remains a parallel migration prerequisite for reconciling the legacy literature matrix.

## Communication graph research workstream
The sector-attributed notation is an original teaching convention, not an ICAO symbol standard. Local computational gates do not constitute independent or operational validation.

| Pass | Deliverable | Gate | Status |
|---|---|---|---|
| CG-01 | Role classification and quotient identity | Existing test and proof record | REVIEW (local pass recorded) |
| CG-02 | Sparse aggregation | Dense comparison over all four-vertex partitions | REVIEW (local pass recorded) |
| CG-03 | Classification and permutation invariance | Exhaustive role oracle and relabeling comparisons; weighted fixtures; exact tested Git blob | REVIEW (local 5/5 tests passed, CG-03.md) |
| CG-04 | Reachability-preserving abstraction | Exact comparison with original graph reachability; distinguish sector-existential and endpoint reachability | REVIEW (5/5 local tests passed; exact tested blobs; independent review pending) |
| CG-05 | Automated geometric node rendering | Six roles plus independent processing marker, visual and legend checks | IN PROGRESS (CG-05.1 and CG-05.2 prototypes tested; routing quality gate not passed) |
| CG-06 | Hierarchical layout optimization | Preserve all edges; zero wrong-side approaches and unrelated-node envelope intersections on CG-05.2 fixture; compare crossings, length and bends | READY |
| CG-07 | Scaling benchmarks | Seeded synthetic graphs, measured time/memory and environment | NOT STARTED |
| CG-08 | Aviation teaching cases | Synthetic or permitted aggregate data, clear edge semantics and uncertainty | NOT STARTED |
| CG-09 | Textbook integration | Original derivations, exercises, solutions and independent mathematical review | NOT STARTED |

CG-03 evidence: laboratories/communication_graphs/CG-03.md and test_invariance.py. Sector taxonomy is a substantive modeling choice; changing partition membership is not a relabeling. CG-04 was the next independent mathematical pass after CG-03. Preserve the graph quotient counterexample from CG-01. No operational flight or communications use.

CG-05.1 degree-adaptive prototype: see laboratories/communication_graphs/CG-05.1.md for exact tested blobs, 245760 vertex-profile comparisons, spacing threshold and rational sector perimeter encoding. CG-05.2 graph-wide rendering and metrics subsequently executed; see CG-05.2.md. CG-04 was subsequently executed independently; geometry validation alone did not satisfy its gate.

CG-04 evidence: laboratories/communication_graphs/CG-04.md; implementation and test blobs hash-matched to local execution. Chapter 2 integrates proofs and examples. book/model-alignment.tsv maps all 20 sector IDs; source references checked for existence, not full claim/locator validity. CG-05.2 fixed-center comparison recorded; CG-06 is the next ready pass, followed by CG-07. No independent review, GitHub CI, print-ready compilation or empirical aviation validation yet.

CG-05.2 evidence: laboratories/communication_graphs/CG-05.2.md. All five local test methods passed; exact implementation/test blobs verified. Nine vertices, ten distinct edges, three crossings in both representations. Adaptive spacing improves, but four wrong-side port approaches and one unrelated-node envelope intersection remain. Chapter 2 section 2.8.1 records the geometric constraint and teaching exercise. Do not treat the prototype as an accepted routing solution.

## Weighted reduction research
| Pass | Gate | Status |
|---|---|---|
| RED-02 | Retained endpoint distance preservation | REVIEW; local tests recorded |
| RED-03 | Nested reduction equality and single-call witness integrity | REVIEW; 3/3 local tests, RED-03.md |
| RED-04 | Persistent witness DAG and ordering optimality comparison | REVIEW; 3/3 local tests; greedy joint optimality disproved |
| RED-05 | Heuristic comparison, measured scaling and approximation bounds | IN PROGRESS; structural comparison executed, memory/time and bounds pending |

Preserve CG-06 as a separate visualization workstream. Independent proof review remains pending.

RED-04: see laboratories/communication_graphs/RED-04.md. In-memory multilevel provenance tested; cross-process serialization and external IDs pending. Greedy joint optimum counterexample recorded; peak-only optimality remains unresolved.

RED-05 structural evidence: laboratories/communication_graphs/RED-05.md; minimum candidate relaxations matched joint optimum in 245/300 cases. RED-05.2: exact subset-state optimization and adversarial testing; resource benchmarks pending.

RED-05.2: exact two-pass subset-state DP implemented and tested (65,536 exhaustive graph/retention cases plus 100 seeded graphs; 3/3 tests). See laboratories/communication_graphs/RED-05.2.md. RED-05.3 READY: adversarial heuristic gaps, approximation bounds and measured time/memory. Witness-storage optimization remains separate; independent review pending.

RED-05.3 literature alignment: 15 records H025–H039 added; identity/abstract review only, exact locators pending. See laboratories/communication_graphs/RED-05.3-literature.md. RED-06.1 separator composition proof drafted; computational gate READY. RED-05.3 adversarial search, approximation guarantees and measured resource benchmarks remain open. Published treewidth/minimum-fill bounds must not be assigned to the custom peak/work objective without proof.

## RSNR integrated research workstream
Primary integration initiative: research/RSNR-research-program.md. Established RED and CG algorithms remain foundations; no novelty claim or independent acceptance.

| Pass | Acceptance gate | Status |
|---|---|---|
| RSNR-01 | Formal integrated model, invariant and provenance contract | REVIEW |
| RSNR-02 | Independent cluster reduction and exact minimum-cost merge | REVIEW; 3/3 local tests passed, 29,160 exhaustive cases |
| RSNR-03 | Immutable archive, stable evidence IDs, serialization and reconstruction | IN PROGRESS; synthetic archive tests 3/3; access-control and durability pending |
| RSNR-04 | Multilevel query and selective expansion | REVIEW; 3/3 synthetic tests, 33,057 queries |
| RSNR-05 | Degree-adaptive sector glyph semantics and routing | IN PROGRESS; RSNR-05.2 adapter tested; routing open |
| RSNR-06 | Comparative correctness, workload and task benchmarks | NOT STARTED |
| RSNR-07 | Full-text novelty and competing-method audit | NOT STARTED |
| RSNR-08 | Aviation textbook and Arch Notebook integration | NOT STARTED |

RSNR-02 implements the ready RED-06.1 separator proof as the first integration experiment. Preserve RED-05.3 approximation/benchmark and CG-06 routing gates; none is superseded by this contract. Arch Notebook remains unmodified. Author and independent reviewer acceptance pending.

RSNR-02 / RED-06.1: exact boundary shortcut support/cost equality and original record witness integrity tested; see laboratories/communication_graphs/RSNR-02.md. RSNR-03 is next; complete archive recovery and persistent DAG integration remain untested. No speedup or empirical aviation claim.

RSNR-03: canonical snapshot and serialized witness DAG prototype tested on 500 seeded cases and six corruption classes; see laboratories/communication_graphs/RSNR-03.md. Actual immutable storage, access controls, completeness-on-load and cross-process durability remain open. RSNR-04 synthetic multilevel query work may proceed; real-record integration blocked until access and integrity gates pass.

RSNR-04: nested view refinement, collapse and exact query preservation tested against original Floyd-Warshall distances; see laboratories/communication_graphs/RSNR-04.md. Views rebuild from the original archive, not incremental. RSNR-05 synthetic glyph profiles next; real-record access and visual routing acceptance remain blocked.

RSNR-05.1: original-source union and boundary profiles tested, 65,536 graph/label cases, 3/3 local tests; exact Git blobs matched. See laboratories/communication_graphs/RSNR-05.1.md. RSNR-05.2 READY: hierarchy adapter, explicit view identity, polygon semantics and routing; RSNR-06 remains pending.

RSNR-05.2: descriptor integration passed 3/3 local tests, 1,600 hierarchy states; exact tested blobs matched. See laboratories/communication_graphs/RSNR-05.2.md. RSNR-05.3 READY: actual retained-port placement, obstacle-aware routing, internal-arc display and visual QA. RSNR-06 remains pending; real-record gates unchanged.

RSNR-05.4: fixed circular-envelope visibility router passed 3/3 local tests including CG-05.2 coordinates and ten directed arcs; minimum unrelated-envelope clearance 6.713 units (required 4). See laboratories/communication_graphs/RSNR-05.4.md. RSNR-05.5 READY: integrated polygon/retained-state port connectors, variable envelopes, crossings and visual QA. Prior dedicated-port geometry remains open; RSNR-06 pending.

RSNR-05.5: integrated polygon renderer executed locally; 3/3 tests, 85/85 retained-endpoint distance checks, zero proper nonincident crossings on the two synthetic views, minimum unrelated-envelope clearance 5.013/33.915 units (required 4). Both raster previews visually inspected after revision. Exact tested source blobs match Git. See laboratories/communication_graphs/RSNR-05.5.md. RSNR-05 remains IN PROGRESS; RSNR-05.6 READY: integrated nine-node regression, multicluster stress, reciprocal/port separation, layout stability and visual QA. RSNR-06 pending; authorization/durability gates unchanged.

RSNR-05.6: original nine-vertex integrated regression 81/81 distance comparisons, ten arcs, 5.000 units minimum unrelated-envelope clearance and three proper nonincident crossings. Direct reciprocal-route helper improved endpoint separation from 0 to 8.369 units; three new test methods passed, bent reciprocal pair reported unresolved. See laboratories/communication_graphs/RSNR-05.6.md. RSNR-05.7 READY: documented pipeline integration, bent reciprocal routes and incident port/label conflict metrics; high-degree/multicluster stress and layout stability still outstanding. RSNR-06 pending.

RSNR-05.7: integrated render_pipeline.render repairs the obstacle-bent reciprocal fixture with 8.369 units pair gap and 4.381 clearance; 9/9 combined local tests passed. Nine-node audit identifies three remaining incident port conflicts. See laboratories/communication_graphs/RSNR-05.7.md. RSNR-05.8 READY: constrained angular port assignment, infeasibility reporting, high-degree and multicluster tests. RSNR-06 pending; no real-record or Arch Notebook changes.

RSNR-05.8: guarded angular allocation resolves all three nine-node attachment conflicts; min gap 8.069 units, clearance unchanged 5.000, 12/12 combined tests passed. Eleven-attachment fixed-radius hub correctly reported infeasible in capacity-only fixture. See laboratories/communication_graphs/RSNR-05.8.md. RSNR-05.9 READY: edge-label placement and high-degree/multicluster stress; adaptive sizing, crossing optimization and layout stability open. RSNR-06 pending.

RSNR-05.9: 2/2 new stress test methods, 761/761 ordered distance comparisons across three synthetic views; 25-source hub correctly reported infeasible (143 port conflicts), 3-cluster collapsed and mixed views have zero port conflicts. Font-bounds audit detected three cost-label overlaps at hub and clipped collapsed-view legend. See laboratories/communication_graphs/RSNR-05.9.md. RSNR-05.10 READY: adaptive marker radius and port allocation, legend/label bounds fixes; dense/randomized stress and stable layout remain open. RSNR-06 pending.

RSNR-05.10: opt-in radial incoming-star layout resolves all 143 fixed-radius attachment conflicts on 25-source fixture; 8.501 min gap, 97.754 min unrelated-envelope clearance, 676/676 query comparisons. Viewport fit eliminates collapsed legend clipping; 17/17 combined regression tests passed. See laboratories/communication_graphs/RSNR-05.10.md. RSNR-05.11 READY: general per-marker radius integration, dense/mixed hub layouts, compactness, text-to-path checks and stability. Visual gate still open; RSNR-06 pending.

RSNR-05.11: general per-marker radius integration and unequal-radius mixed-hub fixture, 19/19 combined tests, 121/121 new distance comparisons, 21 arcs preserved, 5.000 minimum unrelated-envelope clearance, four residual port conflicts. See laboratories/communication_graphs/RSNR-05.11.md. RSNR-05.12 READY: joint angular placement, bounded radius inflation and deterministic dense stress; visual gate remains open, RSNR-06 pending.

RSNR-05.12: vector-overlap audit and guarded local rerouting; shared-trunk overlap 87 -> 0 units, mixed-hub near-overlap 157.367 -> 147.777 units, 21 arcs/121 distances preserved, clearance 5.000, 67 proper segment intersections and four port conflicts unchanged. Three new tests and five combined tests passed. See laboratories/communication_graphs/RSNR-05.12.md. RSNR-05.13 READY: joint angular assignment and corridor/lane optimization, crossing trade-offs, radius inflation, label placement and dense stress. Visual acceptance remains open; RSNR-06 pending.

RSNR-05.13: local compact-support normal deformation, sampled smoothstep ramps and angle-independent capsule proximity. Three tests passed; controlled corridor shared overlap 90 -> 0; mixed-hub near overlap 147.777 -> 11.622 and proximity 761.984 -> 464.918, 121 distances/21 arcs preserved, clearance 5.000, 67 proper segment intersections and four attachment conflicts unchanged. See laboratories/communication_graphs/RSNR-05.13.md. RSNR-05.14 READY: certified smooth curve export, curvature/length trade-offs and joint port/crossing optimization. Visual gate remains open; RSNR-06 pending.

RSNR-05.14: conservative cubic corner rounding and native SVG curves; 180 corners across 21 routes, 3/3 tests, 121/121 distances preserved, clearance lower bound 5.000, no reciprocal reversion. Chord-approximate near overlap 11.622 -> 9.478 and proximity 464.918 -> 460.168; 67 approximate proper segment intersections and four attachment conflicts remain. See laboratories/communication_graphs/RSNR-05.14.md. RSNR-05.15 READY: joint port/corridor assignment and crossing trade-offs with curve clearance preserved. Visual acceptance open; RSNR-06 pending.

## Scope decision — 2026-11-30
Author directed scope/target realignment following RSNR-05.15 and the graphical route-length increase. The authoritative target remains the RSNR research question in research/RSNR-research-program.md and the aviation teaching spine. Rendering is a subordinate workstream, not the research endpoint. Preserve RSNR-05 implementations and evidence; do not promote them to general visual acceptance. RSNR-05.15 source and test files are present on main (joint_ports.py, length_recovery.py, test_joint_ports.py, test_length_recovery.py); prior conversation reports local fixture results, but the dedicated evidence record and independent verification are outstanding. Do not extrapolate fixture results.

Priority order (proposed execution gates):
1. RSNR-06.1 READY — compare raw directed multigraph/min-cost projection, simple sector quotient, exact boundary reduction and recoverable hierarchy on identical synthetic inputs. Report exact retained-pair distance errors including unreachable pairs, witness integrity, original archive recovery, visible vertex/edge counts and shortcut fill. Quotient is an aggregation baseline, not assumed distance-preserving.
2. RSNR-06.2 — measure preprocessing/query/expansion time, peak memory and archive bytes versus graph size, density, partition and retained-boundary fraction. Separate numerical query cost from rendered path length. No assumed speedup.
3. RSNR-03 completion — durability, completeness-on-load and authorization before real-record deployment; synthetic experiments independent of these gates may proceed.
4. RSNR-07 — primary-source crosswalk and competing-method/novelty review; no novelty claim before evidence.
5. ANS-R05 / RSNR-08 — synthetic aviation observation and communication case studies, separately modeled layers, then textbook exercises and prospective Arch Notebook integration after acceptance.

RSNR-05 further aesthetic optimization DEFERRED except for defects blocking correct interpretation or reproducible comparative display. Retain obstacle clearance, edge identity, direction, shortcut distinction, port spacing and overlap as separate graphical QA measures. For any future layout comparison report route length against a matched baseline and explicit congestion trade-offs; no unconditional shortest graphical path claim. No change to mathematical weights from geometry. Author review of scope and independent mathematical/software review pending. No real aviation records or downstream repository edits authorized by this scope decision.


## Textbook production refinement track

| Pass | Gate | Status |
|---|---|---|
| BOOK-R01 | Early chapter coherence and dataset links | REVIEW; source committed |
| BOOK-R02 | Numbered statements, exercises and SVG figures | REVIEW; render inspection pending |
| BOOK-R03 | Markdown-to-LaTeX production scaffold, notation, build and handoff | BLOCKED; static check passed, full build failed; see R03 handoff |
| BOOK-R04 | Chapters 4–6 instructional refinement | REVIEW; definitions, proofs, worked clustering example and chapter synthesis committed |
| BOOK-R05 | Chapters 7–10 instructional refinement | REVIEW; numbered definitions, derivations, exercises and synthesis committed |
| BOOK-R06 | Laboratory integration and solutions | IN PROGRESS; enriched ingestion implemented; empirical execution blocked by empty upload |
| BOOK-R07 | Primary-source and mathematical crosswalk | IN PROGRESS; Chapter 9 optimization locators checked; broader chapter audit open |
| BOOK-R08 | Full compilation and editorial acceptance | BLOCKED; full-build attempt failed; editorial and visual acceptance pending |

R03 production files: [build instructions](book/production/README.md), [notation](book/production/notation.md), [acceptance handoff](book/production/R03-HANDOFF.md). Canonical chapter Markdown remains the source of truth; the builder stages it without maintaining duplicate manuscripts. Native theorem migration, full citation conversion, cover print acceptance and independent mathematical verification remain open. The production track does not supersede RSNR research gates or the earlier ANS research numbering.

BOOK-R04: Chapter 4 centrality definitions and tree betweenness exercise; Chapter 5 weighted walk theorem and worked Barrat clustering; Chapter 6 Bernoulli/binomial, fixed-edge hypergeometric and geometric reception derivations. Source commits 96290e9, a0b4fd4 and 876461d. Independent calculation, source-locator review, original figure integration and PDF acceptance remain pending.

BOOK-R05: Chapters 7–10 refined; source commits a021c72, 8a5325a, 2a2a37e, 00a0331. First instructional refinement cycle covers ten drafts. BOOK-R06 may integrate laboratory manifests and solution cross-references; computational execution, source validation, committed figures for later chapters, and PDF acceptance remain open.

BOOK-R06 enriched OpenFlights: 44-field schema, sparse network exporter, upload audit and ten-chapter acceptance register committed. Actual upload contains ten headers and 117 blank data rows; SHA-256 d4e6782d0da9a6f3d77d7d3b4127fba91cfb962fcad7227185de1e76115c5a9d. Full populated export and upstream join provenance required. See laboratories/flight_routes/BOOK-R06.md. Do not replace pinned historical data or claim enriched empirical results.

BOOK-R06.1: enriched validation fixes and eight synthetic regression methods committed (c5f0f17, d739407); synthetic regression methods passed in the 43-test combined run. BOOK-R06.2: historical Chapters 1–4 algorithms and five regression methods committed (a96ecec, 08df640); exhaustive 4096 four-vertex graph comparison passed. See laboratories/flight_routes/BOOK-R06.md. Enriched empirical gate remains BLOCKED; PDF and independent review gates unchanged.

BOOK-R06.3: weighted walks, clustering, seeded random graph models, degree-preserving swaps, exact modularity and greedy merge source committed (bf75a2e, c1820be). Seven test methods passed in the combined regression, including 1008 modularity comparisons. The separate historical-data demonstration and empirical validation remain distinct. R06.4 subsequently implemented and tested on synthetic inputs; enriched coordinate input remains blocked. All computational and publication acceptance gates remain separate.

BOOK-R06.4: spatial distance, independent spherical oracle, chronological timetable scan, event-state DAG, contact slices and observation windows committed (16c200f, 46f88a8). Eight test methods passed in the combined regression, including 3600 seeded query comparisons. R06.5 optimization and R06.6 multilayer test methods also passed in the same 43-test run; see laboratories/flight_routes/BOOK-R06.md. Empirical coordinate acquisition and earlier acceptance gates remain open.

BOOK-R07 pass: primary-paper locators checked for Dijkstra, Kruskal, Ford–Fulkerson, Kuhn, and Edmonds–Karp; see [optimization source audit](research/optimization-source-audit.md) and [historical mathematics register](research/historical-mathematics.tsv). The Edmonds–Karp augmentation theorem is distinguished from the derived O(nm²) BFS implementation bound. This is a focused Chapter 9 pass, not completion of R07; other chapter equations, citations, standards, empirical papers, and independent reviews remain open.

Combined textbook laboratory regression: six flight-route test modules passed 43 tests in 1.880 s on 2026-11-30; command and scope limits are recorded in [BOOK-R06](laboratories/flight_routes/BOOK-R06.md). The top-level README reports this recorded status and the remaining data, independent-review, and production gates. This regression does not change the blocked enriched-data or publication acceptance states.

Reader-navigation pass: refreshed the [chapter outline](book/outline.md), added previous/contents/next links across all ten chapters, and rewrote the [data guide](book/data/README.md) to distinguish pinned OpenFlights routes, the FAA Fuel Burn database candidate, the user-supplied aggregate BTS fuel report, and the rejected enriched CSV. The production link checker now preserves section fragments; `python book/production/build.py --check --all` passes. A ten-chapter PDF build was attempted but is blocked by missing local `xelatex.fmt` and `rsvg-convert`; exact versions, command, and staged source hash are in the R03 handoff. No PDF acceptance claim.

## Proof dossier and production editorial acceptance

See [proof validation protocol](book/production/PROOF-VALIDATION.md) and [editorial release protocol](book/production/EDITORIAL-RELEASE.md). PV-01 register and static validator implemented, execution acceptance pending; PV-02 independent proof/source crosswalk and PV-03 exact test crosswalk READY; PV-04 empirical/source acceptance dependent on inputs; PV-05 author acceptance pending. EP-01/02 chapter polishing READY; EP-03 static and mathematical regression, EP-04 rendered inspection, EP-05 release acceptance depend on preceding gates. No internal evidence is to be deleted or distributed as textbook prose.

## Empirical teaching-case replacement track

Owner: Real World Problem Finder; author approves acceptance. EMP-01 inventory synthetic examples and prioritize reusable real-data cases; EMP-02 verify source access, license and schema; EMP-03 acquire and independently reproduce graph inputs and results; EMP-04 integrate reviewed student-facing questions and solutions; EMP-05 rerun proof, citation, code and rendered acceptance gates. EMP-01 READY; later passes depend on accepted evidence. Candidate chapter opportunities and case-record contract are in `.agents/skills/real-world-problem-finder/references/`. No empirical replacement is claimed by this skill creation.

## Mission-oriented empirical acquisition stage

Stage 1 is acquisition-first: obtain historical aggregate rescue, humanitarian airlift, civilian cargo and authorized medical evidence before constructing textbook problems. See book/data/empirical/acquisition-targets.json. Four aggregate CSV extracts committed; full freight downloads and restricted clinical requests remain open. No live military topology or operational logistics planning. Stage 2 begins after source, schema and independent reproduction gates; then develop conceptual drawings, mathematical normalization, graph representation and student-facing problems.

## Public-only acquisition decision

Supersedes request-based clinical acquisition. Prioritize no-login public observations and public schemas; defer NEMSIS research-data requests, DoDTR and unverified FAA Fuel Burn access. Implement schema-inspired synthetic teaching datasets only after inspecting public field definitions. See book/data/empirical/PUBLIC-SCHEMA-CONTRACT.md and acquisition-targets.json. New links verified at catalog level; files not yet downloaded. PUB-01 ready; PUB-02 through PUB-05 depend on evidence.

PUB-01 partial: direct CDC archive link verified; actual download blocked by DNS. Five NEMSIS 3.5.0 field labels inspected and mapped; NHCS/FAF6 archive listings verified, bytes pending. PUB-02 remains incomplete; no synthetic generator acceptance.

PUB-02 partial: five-field EMS teaching contract and 17 parent-element cardinalities recorded; numeric missing codes, raw XSD and full archives outstanding. PUB-03 bounded fictional event-record integrity exercise READY; no patient outcome simulation or empirical claims.

PUB-03 implementation: fictional event fixture, deterministic generator, eight test methods and provenance manifest committed. 120 episodes / 600 rows; JS generation and row checks observed; Python execution and independent review pending. PUB-04 not accepted until reproduction gate. Public archive acquisition remains open in parallel.

PUB-04 implementation: abstract adjacent-event graph, count and normalization matrices, conceptual Mermaid drawing and three additional Python tests committed. JS reproduction matched 600 parsed records, 372 adjacent recorded pairs (248 complete, 124 incomplete). Python runtime and independent review pending; PUB-05 instructional drafting may use this scoped fictional fixture but publication acceptance remains blocked.

PUB-05 supplementary laboratory and instructor solutions implemented; committed CSV calculations independently recomputed in JavaScript against PUB-04 manifest. Canonical chapters unchanged. Python execution, independent review, rendered acceptance and outstanding public archives remain open. Next: runtime and source acquisition gates, then integrate only accepted cases.

## Cover artwork correction — 2026-12-01

Author directed that all cover proofs after 11 be marked IN ERROR. Proof 11 is the sole working master; preserve its 16 named layers, locked California/Beale geography and selected raster. Proofs 12–17 and their derivative artwork are rejected history only; no further work from that chain. See [cover status and layer manifest](artwork/design/manifest.json) and [production workflow](artwork/production/README.md). Next gate: render and review proof 11 from its existing self-contained master; publisher specification and author print approval remain open. No new render or print acceptance claimed.
