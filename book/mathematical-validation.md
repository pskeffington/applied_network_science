# Mathematical validation record

**Review date:** 2026-12-01  
**Scope:** Mathematical statements, derivations, worked arithmetic, and proof sketches in the ten canonical chapters listed in [the book outline](outline.md). This checks internal mathematical validity under each chapter's stated assumptions. It is not an independent source-citation audit, empirical data reproduction, code audit, or publication review.

**Method:** Re-derive identities from definitions, check domains and units, recompute finite examples, and check implications against their hypotheses. Data-derived observations and software behavior retain separate evidence gates.

**Overall result:** Reviewed derivations and displayed synthetic examples are valid under their stated assumptions, The apparent Chapter 2 notation issue was checked against the raw source and is not an error. Empirical totals, literature attributions, and implementations are not certified by this mathematical pass.

| Chapter | Sectors reviewed | Result |
|---|---|---|
| 1 | Degree/strength sums, walk counts, bipartite projection, incidence Laplacian, examples | Verified |
| 2 | Reachability, SCCs/condensation, Boolean closure, sector and boundary reduction, spectral test, port geometry | Verified; source notation confirmed |
| 3 | Directed/undirected degree, density, strength, observation matrix | Verified |
| 4 | Degree, distance, betweenness, Perron/PageRank, finite example | Verified |
| 5 | Weighted walks, strengths, Barrat clustering, cost semantics | Verified mathematically |
| 6 | Bernoulli/fixed-edge models, Poisson limit, degree swaps, geometric reception | Verified |
| 7 | Clustering, modularity, participation, finite example | Verified |
| 8 | Euclidean distance, temporal feasibility, DAG, Boolean temporal product | Verified |
| 9 | Minimization, Dijkstra, MST, max-flow/min-cut, assignment, passenger model algebra | Verified under stated model conditions |
| 10 | Typed/supra-adjacency, latency/throughput, reliability, information and queue equations | Verified under stated model conditions |

## Chapter 1 — Graph theory and aviation network representation

**Degree and strength conservation.** With rows as sources, summing row sums of a directed adjacency matrix gives the sum of all entries, counting each arc once; summing column sums gives the same double sum. Thus total in-degree and out-degree both equal |E|. For an undirected graph, each edge appears at both endpoints, so total degree is 2|E|. The same argument with weights gives equal directed in/out-strength totals and twice the undirected edge-weight total. In the displayed directed fixture, the degree vectors are (2,1,2,0) and (1,1,2,1); both total 5. Its weights total 580, and both total directed strengths equal 580.

**Walk theorem.** A^0=I counts length-zero walks. If (A^r)_ih counts length-r walks, then (A^(r+1))_ij = sum_h (A^r)_ih A_hj partitions all walks by their unique penultimate vertex. Induction proves the result. The displayed A-to-D two-step walk A-C-D is unique. The complete loopless digraph has n-1 intermediate choices for a return walk and n-2 for distinct endpoints.

**Bipartite projections.** (BB^T)_xy sums products over receivers and counts shared receivers; (B^TB)_rs counts shared aircraft. Diagonals are degrees, not self-communication. The displayed products and the recomputed aircraft projection after deleting (X,R) match the stated matrices.

**Incidence Laplacian.** With one -1/+1 pair per edge, DD^T has degrees on its diagonal and -1 at adjacent off-diagonal entries, hence L=diag(k)-A. For any x, x^T L x = ||D^T x||^2 = sum_{edges {u,v}}(x_u-x_v)^2 >= 0. Therefore L is positive semidefinite and L1=0. On the U-V-W path, zero energy forces all three coordinates equal, proving the stated nullspace.

## Chapter 2 — Connectivity, reduction, and aviation models

**Reachability and SCCs.** Reachability is reflexive by the empty walk and transitive by concatenation. Mutual reachability is an equivalence relation (both directions are part of the relation); its classes are SCCs. In the Chapter 1 fixture A, B, C form one SCC and D a singleton. For an undirected graph, zero Laplacian energy is equivalent to equality across every edge, hence constancy on each component. Since ker(L)=ker(D^T), nullity equals component count.

**Boolean closure.** At iteration k, the recurrence preserves all relations already found and adds paths routed through k, concatenating an i-to-k and k-to-j path with earlier internal vertices. Any walk can have cycles removed to become a path. After all vertices are allowed, this is reflexive transitive closure. The n-stage triple loop is O(n^3) time and O(n^2) space.

**Condensation theorem.** An original path maps to a component walk. Conversely, choose an original edge witnessing each quotient arc and connect successive witnesses inside each SCC using strong connectivity; this lifts the quotient path to an original walk. A cycle among distinct quotient components would make them mutually reachable, contradicting maximal SCCs. Thus global SCC condensation is acyclic. A sector-preserving quotient need not be acyclic because cross-sector cycles may remain.

**Sector and boundary reduction.** Q=H^T A H sums all weights from each source sector to each destination sector. Since H1_s=1_n, the sum of all Q entries equals the sum of all A entries, including diagonal weights. This does not preserve vertex-level reachability: a->b1 and b2->c yield sector arcs A->B->C while a cannot reach c. For boundary reduction, split an original path at inter-sector edges and replace each within-sector segment with its retained endpoint shortcut. Conversely, expand each shortcut to its witness path. This proves reachability equivalence for retained endpoints only. With p inputs and q outputs linked only through a hub, p+q original arcs become pq shortcuts; fill-in occurs when pq>p+q. No distance, cost, timing, capacity, or probability preservation is implied.

**Port geometry and spectral connectivity.** For regular-polygon side midpoints, radial distance is R cos(pi/d), with adjacent angles 2pi/d, giving chord spacing 2R cos(pi/d) sin(pi/d)=R sin(2pi/d), as stated. The dot-product inequality is only a local supporting-half-plane condition; the chapter properly does not claim global obstacle clearance. For an undirected graph, the Rayleigh minimum on vectors orthogonal to 1 is zero exactly when a nonzero vector can be constant on each component while orthogonal to 1, which requires disconnection. For K7, L=7I-J has eigenvalues 0 and 7 (multiplicity 6), so lambda_2=7.

**Notation check.** The fetched excerpt initially displayed a newline escape adjacent to the following vertex variable, which looked like Greek nu in serialized output. Inspection of the raw Markdown confirms that the source uses the vertex variable u in the reachability relation. No Chapter 2 source edit was needed.

## Chapter 3 — Degree, strength, and traffic

For n>=2, a loopless directed simple graph has n(n-1) possible arcs and an undirected graph has n(n-1)/2 possible edges; the density denominators follow. In the four-airport undirected fixture, degrees (2,2,3,1), strengths (300,150,550,300), mean degree 2, density 2/3, distinct-edge weight total 650, and total vertex strength 1300 are correct. Removing BC leaves degrees (2,1,2,1), strengths (300,100,500,300), and density 3/6=1/2. For any rectangular additive-count matrix, summing all row totals and all column totals are the same finite double sum.

## Chapter 4 — Centrality and hubs

In the two-triangle fixture, D's distances sum to 10, giving closeness 6/10=3/5; A's sum is 15 and C's is 11, giving the table values. Nine cross-cluster unordered pairs pass through D, so its raw betweenness is 9 and normalized value 9/15. C and E each broker eight pairs. Two equal shortest paths split a pair's contribution as 1/2 each. In a tree, a pair's unique path uses v exactly when endpoints lie in different components after deleting v, so b(v)=sum_{i<j} n_i n_j.

BFS path counts add only from the preceding distance layer; every shortest path has exactly one final predecessor. For an internal v, shortest-path decomposition gives contribution sigma_sv sigma_vt/sigma_st exactly when d_st=d_sv+d_vt. The listed fixture outputs and complexity bounds follow from all-source BFS plus the explicit pair/vertex loop.

For connected undirected nonnegative adjacency, Perron–Frobenius yields a positive principal eigenvector unique up to scale. PageRank's transition matrix is T=alpha P+(1-alpha)1q^T; q_i>0 makes T strictly positive. A positive stochastic matrix has a unique stationary distribution, and summing the fixed-point equation preserves unit mass. The chapter's domain and model caveats are appropriate.

## Chapter 5 — Weighted networks

Expanding matrix products shows (W^r)_ij is the sum over all length-r vertex sequences of the product of edge weights; induction establishes the identity. The BOS-JFK-LAX contribution 4*8=32 is correct and is not itself an itinerary count.

For equal positive weights w, s_i=k_iw. Every triangle at i appears as two ordered neighbor pairs, contributing w each, so Barrat's numerator is 2wt_i. Dividing by k_iw(k_i-1) recovers 2t_i/[k_i(k_i-1)], ordinary clustering. In the fixture BOS's coefficient is 1; ORD's numerator 250 and denominator 1100 give 5/22. Zero strength lies outside the formula's domain, correctly identified. Worldwide source counts and airport rankings are data-derived and remain pending independent reproduction.

## Chapter 6 — Probability and random networks

There are N=n(n-1) independent Bernoulli arcs, so M is Binomial(N,p); each outgoing degree is Binomial(n-1,p). Their means and variances follow by summing independent Bernoulli moments. In G(n,m), each possible arc has inclusion probability m/N, so E[K_i]=(n-1)m/N=m/n; the stated hypergeometric law has n-1 marked outgoing arcs among N possible arcs.

For p=lambda/(n-1) and fixed k, the binomial coefficient term converges to lambda^k/k!, while (1-p)^(n-1-k) converges to exp(-lambda), proving the Poisson limit. The calibrated expected degree is 37273/3330 approximately 11.19, and density approximately 0.0033623.

A directed double-edge swap preserves the multiset of sources and destinations, hence each in/out-degree. It does not imply mixing or uniform sampling. Under independent constant-p reception trials, P(X=i)=p(1-p)^(i-1) and E[X]=sum_{j>=0}P(X>j)=1/p. At p=.8, P(X=3)=.032 and three misses have probability .008.

## Chapter 7 — Community structure

There are choose(k_i,2) unordered neighbor pairs, and each triangle closes one, yielding C_i=2t_i/[k_i(k_i-1)]. In modularity, each internal undirected edge appears twice; summing the degree-product block gives d_c^2. Thus Q=sum_c[l_c/m-(d_c/(2m))^2]. A single block has l=m,d=2m and Q=0. The two-region fixture has each term 4/9-(9/18)^2=7/36, total 7/18. BOS's participation is 1-(2/3)^2-(1/3)^2=4/9; ACK's is zero. Clustering values BOS=1, ACK=1/3, HYA=0 by convention are correct.

## Chapter 8 — Spatial and temporal networks

Planar distance is the Euclidean norm of horizontal coordinate differences; adding altitude adds its squared difference. Distance/speed has units of time. The 300-400-500 example yields 500 km and one hour at 500 km/h. If every time-expanded edge strictly increases time, a cycle would imply t0<t1<...<tr=t0, impossible. The strict-time condition matters; zero-time edges need separate treatment.

With 30-minute transfer, the 14:40 connection is infeasible and 15:30 feasible, arriving 20:00. With 10 minutes, both are feasible and earliest arrival is 19:10. Boolean products of I OR A_t allow waiting and compose one transition per time slice under the stated semantics. Nested observation windows with fixed record inclusion have monotone union edge sets.

## Chapter 9 — Optimization

A real objective on a nonempty finite feasible set attains its minimum. For Dijkstra, if a shorter path to a supposedly settled vertex existed, its first unsettled vertex would have a tentative label no greater than that path prefix; nonnegative remaining costs contradict selection of the smallest tentative label. The fixture costs are 9 direct, 8 via ORD, and 9 via DEN.

Leaf deletion and induction prove a finite tree has n-1 edges. Kruskal's exchange argument replaces a heavier cut-crossing edge with a minimum crossing edge without increasing cost; ties can yield multiple trees. Fixture cost is 1+2+3=6.

For any feasible flow and cut S, conservation cancels internal flows; net crossing flow equals value and cannot exceed outgoing cut capacity. If no residual s-to-t path exists, residual-reachable S has all outgoing original arcs saturated and incoming original arcs at zero flow (otherwise a reverse residual arc would expand S). Thus flow value equals cut capacity, certifying maximum flow. The fixture sends 7 and matches cut 4+3. Removing ORD->DEN limits the two branches to 3+3=6, matching the stated cut.

The assignment row minima sum to 2+2+1=5, a lower bound; the feasible diagonal assignment attains 5 and is optimal. Pareto dominance is the componentwise partial order; weighted sums can miss nondominated points in discrete/nonconvex feasible sets.

In the passenger example, large-minus-small incremental contribution is 20*120-1000-300p=1400-1000-300p. Thus incremental break-even passengers are (1000+300p)/120: 11.9083... at p=1.43, requiring 12 integer passengers; 16.7333... at p=3.36, requiring 17. Expanding (F0+deltaF)(m0+deltam)-F0m0 proves the longitudinal decomposition. These derivations do not validate data inputs or solver output.

## Chapter 10 — Multilayer networks and communication mathematics

The restricted four-node chain has one length-three walk from ISS to mission control and no length-four walk, so (A^3)_1,4=1 and A^4=0. Supra-adjacency blocks have dimensions nO-by-nO, nO-by-nP, nP-by-nO, nP-by-nP; the full matrix is square and off-diagonal blocks encode only declared transitions.

For each store-and-forward link, d/c, S/R, queue, and processing terms have units of seconds when rates are positive. Serialization is .10+.05+.01=.16 s; propagation .12+.12+.01=.25 s; plus .02 s gives .43 s. Doubling message size adds .16 s, giving .59 s. Steady pipeline throughput cannot exceed the minimum link rate, 10 Mbit/s; it is distinct from single-message latency.

Series delivery is the intersection of link-success events; only independence licenses multiplying marginal probabilities. .99*.98*.995=.965349. For two independent alternative paths, at least one succeeds with probability 1-(1-p1)(1-p2); shared components may break independence.

Discrete entropy H=-sum_i p_i log2(p_i) is in bits, with the p_i=0 term defined by its limit 0. Shannon capacity B log2(1+P/N) has units bit/s when B is Hz and P/N is a dimensionless linear ratio. Free-space loss 20 log10(4 pi d/lambda) has a dimensionless logarithm argument when d and lambda use matching units and yields dB. Little's law L=lambda W is dimensionally records = records/s times seconds; with the stated example it gives 20*.25=5 records, subject to stable long-run population, boundary, and finite-mean conditions. These are model checks, not measured performance.

## Executed repository checks

The 43 flight-route tests and 95 communication-graph tests ran from clean checkout 6acbdb22b97597b73cfd9220102b5689a2482334 on Python 3.12.14. The structural checks ran on commit eb46d00096435f865bfc16aa24460b90e2ff836f. The expanded Chapter 10 mathematics was additionally reviewed at blob 65904ac81d4d8549f058b9db66b138942add9613; that update changed chapter prose/formulas and indexes, not laboratory code.

| Command | Result |
|---|---|
| python machine/validate_index.py | Passed: 223 inventory files, 225 indexed paths, 10 chapters |
| python book/production/build.py --check --all | Passed: chapter headings, relative Markdown links, and cover path |
| From laboratories/flight_routes: python -m unittest -v test_enriched test_route_labs test_weighted_null_labs test_spatial_temporal_labs test_optimization_labs test_multilayer_labs | Passed: 43 tests in 1.201 s |
| From laboratories/communication_graphs: set -o pipefail; python -m unittest discover -v 2>&1 \| tail -n 50 | Passed: 95 tests in 194.498 s |

The laboratory tests provide finite computational cross-checks; they do not replace the proofs above or establish empirical aviation/communication claims. The communication renderer tests generated local SVG previews, which were removed after the run; the checkout was clean afterward.

## Open validation boundaries

This mathematical review does not independently certify OpenFlights counts/checksums, airport rankings, reachability or centrality previously computed; source metadata and equation/page attributions; implemented algorithms, runtimes or laboratory outputs; passenger-allocation inputs or solver results; or claims about current operational aviation/communications systems. Those require the source and code/test gates recorded elsewhere in the repository.

## Review record

This dossier is committed alongside the canonical chapters to preserve the reasoning. Update the affected proof entry and record the new chapter revision if the mathematics changes.


## BOOK-R09.2 — Chapter 1 theorem-level review (2026-12-04)

Baseline commit: `b269a9f7a86cb1c8ab07df82756c97e83ef547f8`; original Chapter 1 blob `9a9d387899e9b3ceedfdae24d5b24756725f8127`. One reviewer performed the derivations, counterexample analysis and numerical checks; independent reviewer approval remains pending. The following addendum refines the original family-level record rather than replacing it.

| Result | Section and mathematical review | Disposition and exact test |
|---|---|---|
| CH01-D01 | 1.1–1.2 graph and adjacency domains: binary entries encode unique ordered pairs, not repeated events. For two parallel arcs u→v, the binary entry is 1 but two edge-distinct one-edge walks exist. The multigraph multiplicity matrix has entry 2. | COUNTEREXAMPLE to an unrestricted binary-matrix reading; corrected domain. test_multigraph_counterexample |
| ANS-PRF-0101 | 1.2 directed degree: sum_i sum_j A_ij counts each ordered pair once; interchange summation for in-degree. Row sums (2,1,2,0), column sums (1,1,2,1), both 5. Isolated vertices contribute zero. | PROVED for finite simple digraphs; test_directed_degree_and_walks, test_chapter_route_fixture |
| ANS-PRF-0106 | 1.2 undirected degree: summing incident endpoints counts each nonloop unordered edge twice. Empty graph gives zero. | PROVED; test_undirected_laplacian |
| CH01-D02 | 1.3 walk/trail/path/cycle: distinguish edge instances in multigraphs; require positive length and no repeated edge instance for cycles. The length-zero walk is valid for reflexive reachability but is not a cycle. | Corrected definitions; analytical review |
| ANS-PRF-0102 | 1.3 walk count: A^0=I. Partition length-(r+1) walks by penultimate vertex h; multiply counts for the prefix by A_hj and sum h. Multiplicity entries count the possible final edge instances. Chapter A^2 rows (1,0,1,1), (1,0,0,1), (0,1,1,0), (0,0,0,0). Thus A→C→D, A→C→A and A→B→C are unique for the stated endpoints. | PROVED with domain correction; test_directed_degree_and_walks, test_chapter_route_fixture, test_multigraph_counterexample |
| ANS-PRF-0103 | 1.4 additive directed strengths: interchange finite sums of weights over ordered pairs. Out (300,80,200,0), in (150,100,280,50), totals 580 seats per illustrative week. Preserve a presence indicator for genuine zero-weight edges; record counts, seats and costs are distinct. | PROVED; test_chapter_route_fixture |
| ANS-PRF-0104 | 1.5 and exercise 4: (BB^T)_ij is the cardinality of the intersection of receiver sets, because each binary product equals 1 iff both observations occur. B^TB similarly intersects aircraft sets. On the diagonal B_ik^2=B_ik. Products are [[2,1,1],[1,1,0],[1,0,1]] and [[2,1],[1,2]]. Deleting X,R gives [[1,0,1],[0,1,0],[1,0,1]]. No direct communication is implied. | PROVED; test_bipartite_projections |
| ANS-PRF-0105 | 1.6 incidence identity: a column has two nonzero entries -1,+1, so DD^T diagonal counts degree and off-diagonal is -1 exactly at adjacent pairs. Flipping an orientation negates a column and leaves its outer product unchanged. | PROVED; test_undirected_laplacian |
| ANS-PRF-0107 | 1.6 Laplacian PSD and constant kernel vector: x^T DD^T x=||D^T x||²=sum_edges(x_u-x_v)²≥0; every column sums to zero, so D^T1=0 and L1=0. | PROVED; test_undirected_laplacian |
| ANS-PRF-0108 | 1.8 exercise 5: orient U→V→W, columns (-1,1,0)^T and (0,-1,1)^T. DD^T=[[1,-1,0],[-1,2,-1],[0,-1,1]]. Zero energy forces x_U=x_V=x_W; conversely constant vectors annihilate L. | PROVED; test_path_and_complete_graph |
| CH01-D03 | 1.5 and 1.8 exercise 6: a recorded zero is not an unknown count or proof of no transmission. No-emission and missed-observation explanations are observationally indistinguishable from the binary record alone. | CHECKED interpretation; no empirical inference |
| ANS-PRF-0109 | 1.8 extension 7: for n≥1 the diagonal counts n-1 intermediate vertices; for n≥2 distinct endpoints exclude two vertices and yield n-2. Equivalently (J-I)^2=(n-2)J+I. | PROVED; test_path_and_complete_graph |
| ANS-PRF-0110 | 1.9 Core7: committed raw rows independently grouped by ordered distinct airport pair and compared to all 42 recorded counts. Seven distinct airport IDs, 210 records, 42 arcs, density 1, all row/column sums 6. A² has 6 on diagonal, 5 off-diagonal. Regional17: 17 vertices, 112 arcs, 358 records, density 112/272. | CHECKED pinned subsets; upstream full-data reproduction remains DATA-PENDING; RouteLabsTests.test_core7 historically exercised related assertions |

Section 1.7 and the airport key contain empirical and source claims, not new mathematical theorems. Barrat, Guimera, Sun, Rahman and ICAO references remain in the citation-review queue (BOOK-R09.3). The historical dataset comparison does not establish current route availability. Learning objectives and synthesis remain consistent with the reviewed mathematics.

### Executed computational checks and coverage

- Python 3.13.5, isolated local copy of `laboratories/flight_routes/test_chapter01.py`, Git blob `627f4e5f9fc55f51d5d283173d7958e51706daeb`: `python -m unittest -v test_chapter01` from its directory, exit 0, six methods passed in 2.473 s. Checks include 4096 loopless four-vertex digraphs, 327680 scalar walk-count comparisons across lengths 0–4, 64 four-vertex undirected supports with 5184 integer-vector energy checks, all 64 binary 3×2 observation matrices, path nullspace on 27 vectors, complete digraphs n=1–8 and the parallel-arc counterexample. These tests implement finite mathematical fixture checks, not production graph algorithms or universal proofs.
- Separate connector-side JavaScript recomputation used explicit walk enumeration against matrix products and checked the same 4096 directed supports, 327680 scalar walk comparisons, 64 undirected and 64 bipartite supports, all chapter matrix examples, and actual CSV contents. Raw Core7 blob `d614f723d1703999da3b4d6068810ca4f25f2dc1`; counts blob `df2de84288660185958e3d01910ca97b9690f924`; raw Regional17 blob `a9efa8444cdabaccbc6c1ed478418a83f5853eff`. All 42 Core7 pair counts and 49 squared-adjacency entries matched.
- Existing `laboratories/flight_routes/route_labs.py` blob `01189e1d5d85c51e553397495c84d016c28db2bb` implements sparse degrees/strengths and checks their conservation when called. `test_route_labs.py` blob `12b5495a167fdc541f481256e6eac6f17cbf59fe`: test_core7 checks 7/42/210/42 totals, in/out degree 6, exact pair counts; test_disconnected checks the out-strength of a; test_exhaustive_four_vertices checks shortest-path centrality/reachability, not all-length walk counts or projection/Laplacian identities. The prior combined 43-test run is historical. New Chapter 1 tests fill the mathematical fixture gaps without altering historical implementation or expected values.
- `test_weighted_null_labs.py` blob `18ef9651d7a4d5fb930d01a5cf3908dd10fe31d0`, test_walks checks weighted 2-hop product 32 and length-zero initialization, not the entire Chapter 1 walk theorem.

Full local checkout remains unavailable (git ls-remote failed with DNS resolution for github.com). Repository-wide Python proof/editorial, index, static build and laboratory regression gates must be executed on a full checkout. Source revisions of the ten chapters, proof and dossier pins will be checked structurally before committing the repair. The original mathematical dossier text and all other chapters remain unchanged; this append records the reasons for the new dossier pin. Chapter 1 revisions clarify the simple/multigraph domain, cycle and zero/unknown definitions, unit consistency, missing incidence answer, and small-n domain. No numeric result changed. Publication and independent review remain pending.


## BOOK-R09.4 — Chapter 2 theorem-level review (2026-12-04)

Baseline commit `63c42179fec9e4d84a72d4d2e2de980ecf97671e`; original chapter blob `29e7f1d3f0b77a415dbf09194a90ccde54465c1b`; revised chapter blob `2b3ad217602696d05e4f1c769e53aa5031402070`. One reviewer performed derivations and counterexample checks; independent reviewer approval remains pending. Retain the previous seven family IDs and add ten specific result records.

| Result | Mathematical review and scope | Disposition |
|---|---|---|
| ANS-PRF-0201 | §2.2: length-zero walks give reflexivity, concatenation gives transitivity. Mutual reachability is reflexive, symmetric and transitive; its equivalence classes are maximal strongly connected sets. Chapter 1 fixture gives SCCs {A,B,C}, {D}, one forward arc and one weak component. | PROVED |
| ANS-PRF-0202 | §2.3: R(0)=I OR P represents zero/one-edge walks. At stage k a simple path either excludes k internally or splits at k. Reverse implication concatenates subpaths; removing cycles introduces no new internal vertices. Final stage is reflexive closure. In-place Boolean update agrees with two-buffer recurrence because pivot row and column are unchanged by the reflexive update. | PROVED |
| ANS-PRF-0203 | §2.4: original paths map to component walks; lift each quotient arc by selecting a witnessing original edge and joining endpoints within SCCs. A cycle of distinct global SCCs would make them mutually reachable, contradicting maximality. | PROVED |
| ANS-PRF-0204 | §2.5: Q_cd=sum_ij H_ic W_ij H_jd; H1=1, so 1^T Q1=1^T W1, including within-sector diagonal weights. Separate presence from zero or signed sums; symmetric undirected nonloop weights count twice. The algebra permits finite additive real weights, the implementation supports nonnegative integer records. | PROVED |
| ANS-PRF-0205 | §2.6: split retained-endpoint paths at sector crossings; all segment endpoints are retained. Substitute shortcuts for nonempty within-sector segments; conversely expand shortcut witnesses. Empty paths handled reflexively. Nothing is guaranteed for unretained endpoints, hops, distance, cost, capacity, time or probability. | PROVED |
| ANS-PRF-0206 | §2.8.1: q=x+p. For a regular-polygon side midpoint or circular port, radial p is an outward normal. a·p<0 approaches the interior side locally, positive gives strict exterior approach, equality is tangent to the supporting line and may overlap a polygon side. Neither establishes global clearance. | PROVED with scope correction |
| ANS-PRF-0207 | Spectral supplement: L is symmetric PSD and 1 is a null vector. On unit vectors orthogonal to 1 the spectral theorem gives the second eigenvalue; disconnected components permit a nonzero mean-zero null vector, connected graphs do not. K7 has L=7I-J, L1=0, L(e_i-e_0)=7(e_i-e_0) for i=1..6, six independent eigenvectors. | PROVED; primary Fiedler locator pending |
| ANS-PRF-0208 | §2.2: x^T Lx=||D^T x||²; zero iff constant on components, whose disjoint indicator vectors span the kernel. Includes isolates. | PROVED |
| ANS-PRF-0209 | §2.4: same lifting argument holds for any partition into strongly connected blocks, including sector-induced SCCs. Preserve cross-block presence, not multiplicity or weights. Exercise 3: A↔B, B→C, C↔D and sectors X={A,C}, Y={B,D} leave four singleton within-sector SCCs and cross-sector cycles. | PROVED |
| ANS-PRF-0210 | §2.5: a→b1, b2→c with sectors A,B,B,C gives apparent A→B→C but no a-to-c path. Existential sector reachability includes (A,B),(B,C) but not (A,C). | COUNTEREXAMPLE to transitivity |
| ANS-PRF-0211 | §2.6: disjoint p inputs and q outputs connected only through internal hub have p+q internal arcs and pq shortcuts. Fill-in iff pq>p+q, equivalently (p-1)(q-1)>1. Fixture 13 vertices/12 arcs becomes 12/15. | PROVED |
| ANS-PRF-0212 | §2.8: positive circumradius R, integer d≥3; side midpoints have radius R cos(π/d) and angle 2π/d, giving chord 2R cos(π/d)sin(π/d)=R sin(2π/d). | PROVED |
| ANS-PRF-0213 | §2.8: incoming distinct nonself sources partition by sector; sum c_s=d, fractions sum to one for d>0, empty profile otherwise. Vertex/sector bijections preserve incidence cardinalities and role labels. Repartitioning two sources from a shared sector to different sectors changes circle to rectangle without changing edges. | PROVED |
| ANS-PRF-0214 | §2.7: A→B at t=2, B→C at t=1 provides static reachability but no strictly increasing-time path from A to C. | COUNTEREXAMPLE |
| ANS-PRF-0215 | §2.10: deduplicated Regional17 historical nonloop directed pairs give 17 vertices, 112 arcs, 358 records and 272 reachable ordered distinct pairs, one SCC. | CHECKED pinned subset |
| ANS-PRF-0216 | §2.8.1: enumerating cyclic shifts at fixed orientation yields a minimum over that finite set only, not arbitrary assignments or orientations. Renderer source implements this search. CG-05.2 historical fixture: 9 vertices, 10 edges/11 records, crossings 3/3, unrelated-envelope hits 1/1, gaps 17.789→41.569, lengths 2464.785→2720.073, four far-side approaches. These known defects remain. | PROVED bounded optimization claim; historical metrics source-checked |
| ANS-PRF-0217 | §§2.2–2.6: DFS/BFS mark discovered vertices and scan adjacency once; BFS explores hop layers in order, so first discovery is shortest. Expected O(n+m) with constant-cost hash lookup and no sorting; route_labs.bfs sorts adjacency lists, adding sum_v O(d_v log d_v) comparisons. Boolean closure O(n³) time/O(n²) space. Two-pass SCC and reverse adjacency expected O(n+m) time/space; boundary searches expected O(n+m+b(n+m)) time and O(n+m+b²) space. Bounds, not measured speedups. | PROVED under stated representation assumptions |

### Fresh connector-side mathematical evidence

Separate JavaScript bitset Warshall and vertex-search procedures checked 4,096 loopless four-vertex digraphs and 15 set partitions. Global SCC equivalence, acyclicity and 65,536 ordered-pair comparisons passed. Sector SCC reachability: 983,040 ordered-pair comparisons. Fixed terminals {0,3}: 866,640 retained pairs, matching CG-04. Every one of the 16 terminal subsets, including empty, for all 61,440 graph/partition cases: 983,040 configurations and 13,945,728 retained ordered-pair comparisons, all passed. Also checked 61,440 weighted matrix/block-sum cases with signed/zero weights, 64 undirected supports with integer-elimination rank and 5,184 quadratic-form evaluations, 2,077 adjacent regular-polygon chords (d=3..64, R=48, chord tolerance 1e-10, support half-plane tolerance 1e-9). Recounted Regional17 and Core7 from actual committed raw CSVs; Regional17 17/112/358, 272 reachable distinct pairs; Core7 7/42/210, 42 reachable distinct pairs and exact K7 eigenspace identities. Raw blobs a9efa8444cdabaccbc6c1ed478418a83f5853eff and d614f723d1703999da3b4d6068810ca4f25f2dc1. These executed mathematical checks do not rerun the repository Python implementation or certify universal theorems.

### Exact test crosswalk and pending execution

- reachability.py f1a69d29c5d4f5f7f68a2645da2da6a7b3252ae9; test_reachability.py 7f6faca1cf38a435025bf59846ae36f7d6e3062e. ReductionTests.test_exhaustive compares global/sector SCC and boundary endpoint reachability to closure; test_random seeded comparisons; test_false_quotient nontransitive relation; test_boundary_fill_in vertex/arc inequalities; test_edge_cases empty/loop/invalid/chain. Historical CG-04: 5 methods, 2.431 s, Python 3.13.5.
- sparse_graph.py b196ab3730dceed6d9e127add686942012ef41a8; test_sparse.py 2520f33904906a32c7017d158a2178a2a1b0b580: SparseTests.test_all_four_vertex_partitions, test_zero_duplicate_and_isolated. test_invariance.py a667a48d4166c3649327df20ea62b9f0500539b0: InvarianceTests.test_all_roles, test_all_vertex_permutations, test_all_sector_permutations, test_seeded_weighted_records, test_repartition_counterexample. Historical CG-03: 5 methods, 13.207 s, Python 3.13.5.
- polygon_glyph.py 8d5231a98fef2f52b7ebb5d7d94a87233ac94e25; test_polygon_glyph.py 5d2f5169f52c6c40efa52f65b93938bdbd7d6ab8: PolygonTests.test_exhaustive_profiles, test_geometry, test_fractions_and_closure, test_order_and_relabel, test_semantics_and_limits.
- graph_renderer.py 3740558bf931eb6cdb78d468893445b4e7ee4f00; test_graph_renderer.py 33b32127088377d2b20e4b6e74113416f52c2344: RendererTests.test_fixture_semantics, test_metrics_and_failure_regression, test_geometry, test_high_degree, test_render_and_invalid_input. Historical CG-05.2: 5 methods, 0.010 s, Python 3.13.5; historical renderer lengths and cyclic objective are not all asserted by those methods.
- route_labs.py 01189e1d5d85c51e553397495c84d016c28db2bb; test_route_labs.py 12b5495a167fdc541f481256e6eac6f17cbf59fe: RouteLabsTests.test_regional17 checks metrics and SCC; test_disconnected checks reachability and SCC sizes; test_exhaustive_four_vertices compares BFS reachability to closure; test_diamond shortest-path multiplicities. Prior full-checkout run 47329315423 passed.
- New laboratories/communication_graphs/test_chapter02.py blob b1a08c5a592783673fdb6ddb541e06ccefa25743 adds nine methods and the textbook workflow now includes all five existing communication-graph test modules above. Python execution of the new tests and fresh communication-graph regression must be observed before claiming PASS. No implementation, old expected values or dataset altered.

The Chapter 2 changes clarify domains, W notation, Warshall base case, interblock presence, complexity assumptions, zero-count fractions, tangent versus strict exterior approach, and the bounded cyclic objective. The original condensation vertex-u notation was correct; the staged Warshall expression is retained. Source locators, citation conversion, substantive material after synthesis, editorial residue and rendering remain for BOOK-R09.5. No independent review or PDF acceptance.


## BOOK-R09.6 — Chapter 3 theorem-level review (2026-12-04)

Baseline `f381635a83af14326eb6c1503c1c553c3b808142`; original chapter blob `8a114b77c6931a0594068c4d534d29da2263a5f0`; revised blob `7ee8c09351cb03d9a007b5ae628df67d39837ca8`. One reviewer performed the mathematical derivations and numerical checks. Independent reviewer approval remains pending. Preserve the three original family IDs and add eight specific results.

| Result | Derivation, scope and evidence |
|---|---|
| ANS-PRF-0301 | §3.1: for n≥2, there are n(n−1) ordered distinct vertex pairs and half that many unordered pairs. A simple loopless graph occupies a subset; density m/capacity lies in [0,1]. With n=0 or 1 the denominator vanishes, so the stated density is undefined. Parallel records must be collapsed to distinct pairs. PROVED. |
| ANS-PRF-0302 | §3.2: in a finite simple directed graph with additive same-unit, same-window weights, each W_ij=A_ij w_ij is summed once by source and once by destination. Undirected symmetric weights on distinct nonloop edges enter both endpoint strengths, hence sum_i s_i=2 sum_e w_e. PROVED. |
| ANS-PRF-0303 | §3.3 and exercise 5: for a rectangular known additive-count matrix M, sum_i(sum_j M_ij)=sum_j(sum_i M_ij) by finite summation. Both sides count receiver records, not deduplicated transmissions. PROVED. |
| ANS-PRF-0304 | §3.1: binary adjacency for a simple directed graph gives row and column degrees; summing either counts each arc once. Symmetric undirected nonloop adjacency counts both endpoints per edge. PROVED. Loops require a separately defined degree convention; parallel events are not additional distinct neighbors. |
| ANS-PRF-0305 | §3.1: for n>0 define p_d=N_d/n, N_d number of vertices of degree d. The sets partition vertices, including isolates, so sum p_d=1; grouping sum_i k_i by degree proves mean k=sum_d d p_d. Directed mean in/out=m/n; undirected mean=2m/n. For n≥2 each corresponding mean divided by n−1 equals density. This new instructional identity connects to Chapter 4 normalized degree; no empirical claim. PROVED. |
| ANS-PRF-0306 | §3.2 and exercise 1: if every present weight is c, s_i=sum_j A_ij c=c k_i; scaling by factor a multiplies strengths by a while degree/density are unchanged only for fixed presence. Zero-weight present edge A_ij=1,w_ij=0 and absent edge A_ij=0 give same W_ij=0 but different topology. PROVED; explicit zero-support counterexample. |
| ANS-PRF-0307 | §3.2, Figure 3.1, exercises 1–2: AB=100, AC=200, BC=50, CD=300 combined-direction seats per illustrative week. Degrees (2,2,3,1), strengths (300,150,550,300), mean 2, density 4/6, edge total 650, strength sum 1300; p_1=1/4,p_2=1/2,p_3=1/4. Doubling weights gives (600,300,1100,600), same topology. Removing BC leaves (2,1,2,1), (300,100,500,300), density 3/6, edge total 600. Figure source labels and proportional widths 3,6,1.5,9 agree. CHECKED. Barrat historical reported inputs 3880,18810 imply 2*18810/3880=9.695876..., rounded 9.70; original empirical source locator will be rechecked in R09.7, not replicated here. |
| ANS-PRF-0308 | §3.3: for known nonnegative counts, B_ij=1[M_ij>0] defines an observed support, not all transmitted events. With nonempty parts a,r there are ar possible pairs and density=sum B/(ar). M=[[8,4],[0,6],[2,0]] yields row/column degrees (2,1,1)/(2,2), strengths (12,6,2)/(10,10), total 20, density 4/6. BB^T_ij=sum_l B_il B_jl counts intersection of receiver sets; diagonal counts own receivers. Product [[2,1,1],[1,1,0],[1,0,1]]. PROVED and fixture CHECKED. |
| ANS-PRF-0309 | §3.3 and exercise 3: equal received counts 10 can arise from 10/20 versus 10/100 eligible transmissions, observed fractions 1/2 versus 1/10. Missing denominators, heterogeneous opportunities, and observation conditions prevent inference of equal reception reliability. Receiver records can overlap across receivers; count conservation does not deduplicate transmissions. Recorded zero and unknown count are distinct, neither establishes no emission. COUNTEREXAMPLE to equal-count inference, not an empirical reliability estimate. |
| ANS-PRF-0310 | §3.5: independently grouped actual Core7 raw records by distinct ordered airport ID pairs; all 42 counts reconcile to the pinned count table. Out-strength BOS 25, JFK 31, ORD 29, DEN 24, SFO 32, LAX 41, SEA 28; in-strength BOS 25, JFK 31, ORD 30, DEN 26, SFO 30, LAX 40, SEA 28. Each directional degree=6, both strength totals=210, density=1. CHECKED pinned historical subset, not current service or capacity. |
| ANS-PRF-0311 | §3.4: initializing two dictionaries over n declared vertices and processing each of m unique undirected edge records with two constant-cost endpoint updates gives expected O(n+m) time and O(n) additional storage (edge input excluded). Repeated records must first be combined by unordered pair; general aggregation needs storage for distinct pairs and input-record work. Dense bipartite support and row/column sums scan ar cells, O(ar) time, with O(ar) support storage if materialized. PROVED under representation assumptions; no timing claim. |

### Fresh computational checks

Connector-side JavaScript independently constructed matrix sums and endpoint counts for all 4096 loopless four-vertex directed supports, including zero-weight present edges; compared degree and strength conservation, distribution totals and mean-density identity. Checked all 64 four-vertex undirected supports with zero/nonzero weights, constant-weight case, distribution and density. Enumerated all 4^6=4096 rectangular 3-by-2 matrices with entries 0..3; row/column count and support totals, bipartite density bounds, and 36,864 projection entries compared against explicit receiver-set intersections. Recomputed original, removed-edge and doubled-weight fixtures; all assertions passed. Recounted actual pinned Core7 raw CSV (blob d614f723d1703999da3b4d6068810ca4f25f2dc1), enforcing distinct endpoints, nonstop and one-to-one airport code/ID consistency, reconciled every pair against count CSV (blob df2de84288660185958e3d01910ca97b9690f924). These are bounded mathematical checks and data-subset recomputation, not independent reviewer approval or fresh repository Python execution.

### Exact implementation and test crosswalk

- laboratories/flight_routes/route_labs.py blob 01189e1d5d85c51e553397495c84d016c28db2bb: load_routes validates historical positive count inputs; adjacency enforces positive integer weights and no loops; degrees calculates four degree/strength dictionaries with conservation assertions, assumes support and weights are consistent. It does not implement general zero-weight presence semantics. test_route_labs.py blob 12b5495a167fdc541f481256e6eac6f17cbf59fe: RouteLabsTests.test_core7 checks topology, total records, degree and all exact pair counts but not explicit airport-strength vector assertions; test_disconnected checks isolates/SCC and one strength. Both passed in prior full-checkout CI 47333033664.
- test_chapter01.py blob 627f4e5f9fc55f51d5d283173d7958e51706daeb: Chapter01Tests.test_directed_degree_and_walks, test_undirected_laplacian, test_chapter_route_fixture, test_bipartite_projections cover related degree/strength and projection assertions; passed in prior CI.
- New laboratories/flight_routes/test_chapter03.py blob 8f987fd537e7234270c5d55ce32c5453b0c8924f: seven methods covering directed implementation (4096 positive-weight supports), all 64 undirected supports with zero weights and constant-weight cases, density boundary n<2/empty/complete and explicit zero presence, weighted worked exercises, all 4096 rectangular count matrices, observation example and denominator counterexample, and actual Core7 in/out strengths. Fixture profile and density helpers are teaching oracles, not new production algorithms. The new suite is added to CI; execution pending until observed.

Chapter changes: explicitly restrict degree and strength to finite simple loopless domains; add density boundaries, empirical degree distributions and mean-density identity (new instructional content); require compatible additive weights and fixed presence; define recorded observation support and positive bipartite denominators; clarify missingness, reliability and capacity estimands; bound endpoint accumulation separately from deduplication and dense matrix scanning. Existing numerical examples unchanged. Primary Barrat/Guimera/Sun/Rahman and T-100 locators, source-year formatting, editorial cleanup and PDF acceptance deferred to R09.7. Historical-register ID collisions H028/H029 remain open and are not modified here.
