# Chapter 2 — Connectivity, graph reduction and aviation network models

Prerequisite: Chapter 1. Unless stated otherwise, the connectivity results concern finite static directed presence graphs. Undirected Laplacian results use finite simple undirected graphs. Neither representation establishes physical availability, scheduled feasibility or operational flight guidance.

### Aviation scenario and airport key
Airport identities follow the Federal Aviation Administration (FAA, n.d.) Core 30 list. A = BOS (Boston Logan), B = JFK (New York Kennedy), C = ORD (Chicago O'Hare), D = DEN (Denver). Consider a selected domestic carrier service sample, not the entire airport network. All edges and numerical values are hypothetical unless explicitly sourced; excluded edges are outside the sample, not proof of absent service. Letters remain algebraic aliases to preserve the derivations and laboratory ordering.

## 2.1 Learning objectives
Distinguish walks and reachability from temporal feasibility; construct connected and strongly connected components; prove the reachability invariant of component contraction; distinguish aggregate weight from connectivity; derive boundary-state reduction; select a representation by its estimand; execute and interpret an independent computational oracle.

## 2.2 Reachability and components

Chapter 1 counted walks of a specified length. Connectivity asks whether at least one walk exists, regardless of its length. This distinction motivates Boolean reachability rather than arithmetic walk counts.

**Definition 2.1 (Reachability).** Write $u\leadsto v$ when a directed walk connects $u$ to $v$, including the length-zero walk. Reachability is reflexive and transitive, not necessarily symmetric. A directed walk can be shortened to a path by removing cycles. Weak connectedness ignores edge direction. Strong connectedness requires $u\leadsto v$ and $v\leadsto u$.

**Proposition 2.1 (Mutual reachability).** Mutual reachability is an equivalence relation: reflexivity follows from the empty walk, symmetry from the two directions, and transitivity from concatenation in each direction. Its equivalence classes are strongly connected components (SCCs).

**Worked aviation example.** In the directed four-airport fixture of Chapter 1, BOS, JFK and ORD form one SCC: each can reach the other two. DEN forms a singleton SCC because it has no outgoing edge in the selected sample. The condensation contains one arc from the three-airport component to DEN. All four airports belong to one weakly connected component. These statements describe the illustrative weekly topology only, not actual route availability.

![Two strongly connected components: BOS, JFK and ORD in one component, with a directed arrow to the singleton DEN component](../figures/ch02-condensation.svg)

*Figure 2.1. The strongly connected component of three airports and its outgoing relation to the singleton DEN component. The intercomponent arrow preserves reachability, not distance or capacity.*

Depth-first search (DFS) and breadth-first search (BFS) each determine the vertices reachable from a selected source in O(n+m) time with adjacency lists, marking vertices when discovered and scanning each adjacency list once. DFS uses a stack and BFS a queue; BFS additionally finds minimum hop count in an unweighted graph by visiting successive distance layers. These bounds assume constant-cost vertex lookup and no per-vertex neighbor sorting. The route laboratory sorts neighbors for reproducibility, which adds sorting cost. Tarjan (1972, Section 4, Lemma 9 and Theorem 13) establishes a linear-time DFS-based SCC method. Sharir (1981, abstract) describes a linear SCC algorithm and its application to data-flow analysis. The laboratory uses the two-pass Kosaraju–Sharir method, not Tarjan's stack and lowlink procedure. It records DFS finishing order on the original graph and then searches the reverse graph in decreasing finishing order (Sedgewick & Wayne, n.d., Section 4.2, Exercise 5).

**Theorem 2.2 (Laplacian nullity).** For finite simple undirected graphs, Chapter 1 established

$$
\mathbf x^{\mathsf T}\mathbf L\mathbf x
=\sum_{\{u,v\}\in E}(x_u-x_v)^2.
$$

This vanishes exactly when $\mathbf x$ is constant on each connected component. Since $\mathbf L=\mathbf D\mathbf D^{\mathsf T}$, the kernel equals that of $\mathbf D^{\mathsf T}$, so its dimension is the number of connected components. This is a spectral characterization of undirected connectivity, not a general directed SCC algorithm.

## 2.3 Boolean reachability and an independent oracle

Let P be a binary presence matrix, independent of numerical edge weights. Initialize the Boolean reachability matrix by taking the entrywise logical OR of the identity and presence matrices:

$$
\mathbf R(0)=\mathbf I\lor\mathbf P.
$$

Number the vertices from 1 through n. Let the entry in row i and column j after step k be denoted by

$$
R_{ij}(k).
$$

For each successive step, from 1 through n, apply the Boolean Warshall recurrence (Warshall, 1962, p. 11, footnote 3):

$$
R_{ij}(k)=R_{ij}(k-1)\lor
\bigl(R_{ik}(k-1)\land R_{kj}(k-1)\bigr).
$$

**Induction.** At step 0, the identity represents length-zero walks and the presence matrix represents single-edge walks. After step k, an entry is true exactly when there is a walk whose internal vertices belong to the first k vertices. A walk can be shortened to a path by removing cycles. If the new vertex k is needed, it divides that path into two subpaths whose internal vertices belong to the earlier steps.

After n steps, the matrix represents the reflexive transitive closure:

$$
R_{ij}(n)=1\iff i\leadsto j.
$$

Warshall's original initialization uses the input presence matrix. The identity term in this chapter explicitly permits length-zero walks. The dense implementation uses cubic time and quadratic space, making it useful as an independent small-graph oracle rather than an assumed scalable production method.

## 2.4 Component condensation
Let $\phi$ map each vertex to its SCC. Construct a reduced graph with an arc $C\to D$ whenever an original arc joins distinct components $C$ and $D$.

**Theorem 2.3 (Condensation preserves reachability).** For every $u,v\in V$,

$$
u\leadsto v\quad\Longleftrightarrow\quad\phi(u)\leadsto\phi(v).
$$

**Proof.** Map an original path to a component walk, deleting repeated consecutive component labels. Conversely choose a witnessing original edge for each reduced arc. Within each component, strong connectivity joins the incoming and outgoing witnesses and connects the original endpoints. Concatenation is an original walk. A cycle of distinct components would make them mutually reachable and thus a single SCC, contradicting maximality. Global condensation is therefore acyclic.

If a declared sector partition must be preserved, compute SCCs of the sector-induced subgraphs and contract those blocks instead, retaining the presence of every original interblock relation and the original-to-block map. Multiple arcs between the same blocks can collapse to one reduced arc. The same lifting proof applies because each contracted block is strongly connected in the original graph. Cross-sector cycles can remain; the sector-preserving quotient is not necessarily a DAG.

## 2.5 Sector aggregation is not reachability
Let $\mathbf H$ be the $n\times s$ sector membership matrix, with $H_{ic}=1$ if vertex $i$ belongs to sector $c$ and $0$ otherwise. Each vertex belongs to exactly one sector. For weighted adjacency $\mathbf W$ with finite additive weights in compatible units and the same time window, the aggregate matrix is

$$
\mathbf Q=\mathbf H^{\mathsf T}\mathbf W\mathbf H.
$$

Its entry $Q_{cd}$ sums all weights from sector $c$ to sector $d$. Since H times the s-dimensional all-ones vector equals the n-dimensional all-ones vector, summing Q over both indices preserves the total weight in W, including diagonal entries. For undirected symmetric adjacency this matrix total counts each non-loop edge twice. The reduced topology must use edge presence rather than positive weight when zero is a legitimate value. Example: vertices a,b1,b2,c with labels A,B,B,C and arcs a->b1 and b2->c. The sector graph shows A->B->C but a cannot reach c. Even the exact existential sector relation (there exists some endpoint pair with a path) contains A->B and B->C but not A->C; it need not be transitive. Do not take its transitive closure as exact sector reachability.

## 2.6 Boundary-state reduction
Let B be the set consisting of every endpoint of an intersector edge plus designated query terminals. Preserve the presence of each intersector edge. For every distinct x,y in B in the same sector, add a shortcut x->y if y is reachable from x entirely within that induced sector.

**Theorem 2.4 (Boundary-state preservation).** For retained vertices $u,v\in B$, reachability in the original graph is equivalent to reachability in the boundary graph.

**Proof.** Split any original path at cross-sector edges. Each maximal within-sector segment starts and ends at retained vertices, including the query endpoints, and can be replaced by its shortcut or omitted if empty. Conversely, replace every shortcut with its witnessing within-sector path, and keep each original intersector edge. This produces an original walk. The construction promises nothing about endpoints that were not retained.

**Example.** three input boundary nodes and three output boundary nodes have arcs through one internal hub. Removing the hub replaces six internal arcs with nine shortcuts. The original laboratory fixture also has six external nodes and six cross-sector arcs: n=13,m=12 become n'=12,m'=15. Compression can increase edge count. Neither method preserves hop counts, shortest-path cost, capacity, timing or probabilities without additional modeling.

With hash-based adjacency lists, the implemented two-pass SCC construction takes expected O(n+m) time and space (assuming constant-cost hash operations). Boundary reduction performs a within-sector search for each retained vertex; under the same hash-lookup assumption, an upper bound is expected O(n+m+b(n+m)) time and O(n+m+b^2) space, b=|B|, including possible shortcut fill-in. These are analytic bounds, not measured speedups.

## 2.7 Aviation model selection
The graph is defined by the scientific question, not by the equipment name. A scheduled-route edge describes a movement opportunity; an ADS-B observation edge describes successful recorded observation; an authorized logical message edge describes an information relationship; a processing dependency edge describes a modeled data dependency. They cannot be interchanged. The aeronautical telecommunication network (ATN), aeronautical mobile-satellite (route) service, SSR Mode S air-ground data link, and VHF air-ground digital link (VDL) motivate separate architectural layers (International Civil Aviation Organization [ICAO], 2007, Volume III, Part I, Chapters 3–6; consulted copy with amendment record through No. 93). Data-link communication procedures are treated separately (ICAO, 2016, Volume II, Chapter 8; consulted copy with amendment record through No. 94). These edition-specific representations are teaching abstractions, not evidence of deployed SCC algorithms or current operational requirements.

Guimerà et al. (2005, pp. 7794–7795) and Barrat et al. (2004, pp. 3747–3748) provide historical empirical transportation research. Rahman et al. (2025, Section 3, pp. 4–5) model reception probability; recorded observations may omit transmitted messages. Graph contraction on an observation graph cannot establish an unobserved communication path.

Time matters: events B->C at time 1 and A->B at time 2 imply static A->C reachability but not a time-respecting path when times must increase. Thus static condensation does not certify a temporal communication chain. Separate time-respecting reachability, permitted transfers, layer transitions and uncertainty in later chapters.

## 2.8 Communication glyphs as separate visual encodings
In the loopless glyph model, incoming vertex degree counts distinct source vertices and incoming sector degree counts distinct source-sector labels. The six-role visual encoding is invariant under bijective vertex and sector relabeling, but need not be invariant under repartitioning. The degree-adaptive polygon glyph encodes distinct non-self source degree d using d sides (where legible). For a regular polygon with positive circumradius $R$ and integer d, adjacent side-midpoint port spacing is

$$
R\sin\left(\frac{2\pi}{d}\right),\qquad d\ge 3.
$$

For sector counts $c_s$ of distinct incoming non-self sources, display perimeter fractions $c_s/\sum_t c_t$ when the total count is positive. When no such source exists, omit the proportions rather than divide by zero. Role labels, geometric ports, proportions, processing capability and observation uncertainty are different channels. The threshold for displaying individual ports is a design choice, not an established human-readability standard. Changing glyphs does not reduce the underlying mathematical graph.

### 2.8.1 A geometric drawing is not an adjacency relation

Let $\mathbf x_v$ be the fixed display center of vertex $v$, and let $\mathbf p_{uv}$ be the displacement from that center to the designated attachment point for an incoming edge from $u$. The absolute port position is

$$
\mathbf q_{uv}=\mathbf x_v+\mathbf p_{uv}.
$$

At a regular polygon side midpoint or a circular boundary port, the nonzero displacement $\mathbf p_{uv}$ points in the outward normal direction. Let $\mathbf a$ denote the vector from the port toward the preceding point on the drawn incoming segment. The condition

$$
\mathbf a\cdot\mathbf p_{uv}<0
$$

means that the segment approaches from the interior side of the supporting line. At the specified port types on a convex glyph, this is incompatible with an exterior-only straight approach. The corresponding local exterior-approach condition is

$$
\mathbf a\cdot\mathbf p_{uv}\ge 0.
$$

For a nonzero incoming segment, a positive dot product places its preceding point strictly on the exterior side of the supporting line. Equality is tangential to that line and may coincide with part of a polygon side, so the nonnegative test alone does not ensure strictly exterior clearance. Neither condition ensures avoidance of other vertices.

At fixed polygon orientation, evaluating every cyclic shift of the bearing-ordered sources over the ports and selecting the least squared displacement from radial attachment points minimizes that objective among the evaluated cyclic shifts. This does not establish optimality over arbitrary assignments or orientations, and it need not satisfy the exterior-approach constraints. A graph drawing optimizer must preserve every edge while treating port assignment, crossings, obstacle clearance, bends and length as separate objectives or constraints. The visualization is a representation of the defined graph, not proof of physical signal direction, delivery, or processing.

**Worked example.** a synthetic logical-message graph has nine vertices and ten distinct directed edges (eleven additive records). At identical centers, fixed-role and adaptive drawings both have three proper nonincident crossings and one edge/other-envelope intersection. Minimum incoming attachment chord increases from 17.789 to 41.569 display units, while segment length increases from 2464.785 to 2720.073. The adaptive drawing has four far-side dedicated-port approaches. Hence greater local separation does not imply better global routing. Conservative envelope measurements exclude labels; the fixture is not a real aviation system. To reproduce the comparison, use the [graph-rendering laboratory](../../laboratories/communication_graphs/graph_renderer.py). From the `laboratories/communication_graphs` directory, run `python graph_renderer.py` and `python -m unittest -v test_graph_renderer`. Report the two drawing modes' crossing counts, attachment spacing, segment lengths and incorrect-side approaches. Explain why improving one measure does not guarantee improvement in another.

**Exercise.** Explain why a larger minimum chord does not establish global clearance, and formulate an optimization problem with hard constraints on exterior port approach and obstacle avoidance.

**Answer.** The chord concerns only pairs of attachment points on the same vertex. Constrain every original edge to be represented, its final segment to approach from the exterior, and its path to avoid unrelated glyph interiors; then minimize crossing count, total length and bends under a declared priority or weighting. If constraints cannot be satisfied, report infeasibility rather than invent or remove edges.

## 2.9 Laboratory and exercises
Use the [reachability laboratory](../../laboratories/communication_graphs/reachability.py) and its [test cases](../../laboratories/communication_graphs/test_reachability.py). From the `laboratories/communication_graphs` directory, run `python -m unittest -v test_reachability`. Compare the original and reduced reachability matrices using the Boolean closure oracle. Reproduce the false quotient and fill-in cases, report the retained endpoints and arc counts, and complete the following exercises.

1. **Foundation.** Show mutual reachability is an equivalence relation.
2. **Calculation.** Find SCCs for A->B, B->A, B->C, C->D, D->C. Find the condensation and determine whether D reaches A.
3. **Application.** Assign A,C to sector X and B,D to sector Y in exercise 2. Explain why the within-sector SCC reduction may still contain cycles.
4. **Interpretation.** Show why A->B at time 2 cannot precede B->C at time 1.
5. **Proof.** Derive the undirected Laplacian nullity result in section 2.2.
6. **Extension.** For p input and q output boundary vertices linked only through an internal hub, derive the original internal edge count and shortcut count. Identify when fill-in occurs.
**Selected answers**

**1.** See Section 2.2.

**2.** The components are {A,B} and {C,D}. The condensation contains one arc from the first component to the second. D cannot reach A.

**3.** Each vertex is a singleton component within its own sector, so the original two-way cycles remain.

**4.** The timestamps decrease from 2 to 1, violating the increasing-time condition.

**5.** Zero quadratic form forces equality along every edge and hence constancy on each component.

**6.** There are p+q original arcs and pq shortcuts. Fill-in occurs when pq>p+q.

## 2.10 Historical route-data exercise

Use the [Regional17 raw records](../data/openflights-regional17-raw.csv), derived from the historical OpenFlights/Airline Route Mapper database (OpenFlights, n.d.). The [data guide](../data/README.md) documents the pinned source, filters and attribution. Deduplicate directed airport pairs and reproduce the recorded result that all 272 ordered distinct pairs are reachable. The 17 airports constitute one SCC in this induced graph. Contrast this historical static result with the hypothetical reduction counterexamples. No timing inference is possible.

## Spectral connectivity: supplementary mathematical development
Fiedler (1973, Sections 1–2, pp. 298–299) defines algebraic connectivity for a finite simple undirected graph with at least two vertices. Using Chapter 1's notation, with $\mathbf D$ the oriented incidence matrix and $k$ the degree vector,

$$
\mathbf L=\mathrm{diag}(k)-\mathbf A=\mathbf D\mathbf D^{\mathsf T}.
$$

Algebraic connectivity is the second smallest eigenvalue $\lambda_2(\mathbf L)$. The original paper denotes the Laplacian by A(G), not the binary adjacency matrix. The Rayleigh characterization is

$$
\lambda_2(\mathbf L)=
\min_{\substack{\|\mathbf x\|_2=1\\
\mathbf x^{\mathsf T}\mathbf 1=0}}
\mathbf x^{\mathsf T}\mathbf L\mathbf x.
$$

Since

$$
\mathbf x^{\mathsf T}\mathbf L\mathbf x
=\sum_{\{i,j\}\in E}(x_i-x_j)^2,
$$

null vectors are constant on each connected component. Consequently, $\lambda_2(\mathbf L)=0$ exactly when the graph is disconnected. The complete undirected Core7 airport projection has $\mathbf L=7\mathbf I-\mathbf J$, with eigenvalues $0$ and $7$ (multiplicity $6$), so $\lambda_2(\mathbf L)=7$ by direct algebra. This is an analytical teaching result for the complete historical Core7 topology, not a measurement of present-day air traffic. Do not apply this undirected criterion to directed strong connectivity, or infer traffic, communication reliability or safety from it.

## Chapter synthesis

Reachability describes whether connections can be chained. Component contraction preserves that relation under the stated conditions, but does not preserve traffic volumes or travel costs. Chapter 3 returns to individual vertices and edges to quantify how many connections exist and how much weight they carry.
