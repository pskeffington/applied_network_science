# Chapter 1 — Graph theory and aviation network representation

**Reader navigation:** [Contents](../outline.md) · [Next chapter →](./02-connectivity-and-reduction.md)

### Aviation scenario and airport key
Airport identities follow the [FAA Core 30 register](https://aspmhelp.faa.gov/index/Core_30.html). A = BOS (Boston Logan), B = JFK (New York Kennedy), C = ORD (Chicago O'Hare), D = DEN (Denver). Consider a selected domestic carrier service sample, not the entire airport network. All edges and numerical values are hypothetical unless explicitly sourced; excluded edges are outside the sample, not proof of absent service. Letters remain algebraic aliases to preserve the derivations and laboratory ordering. See [aviation example standard](../aviation-example-standard.md).

## Learning objectives
Define a graph with explicit semantics, distinguish directed and undirected relations, construct adjacency and incidence matrices, prove degree identities and walk-counting results, and interpret an aviation observation graph without confusing observations with communication links.

## 1.1 From aviation systems to mathematical objects
**Definition 1.1 (Graph).** A graph $G=(V,E)$ represents a finite collection of objects and relationships. For a simple undirected graph, E is a subset of the two-element subsets of V. For a loopless directed graph, E is a subset of ordered pairs (u,v), u != v. A multigraph permits parallel edges; a temporal event graph retains occurrence times instead of collapsing repeated events. An airport route graph has airports as vertices and scheduled nonstop legs as edges. A surveillance observation graph instead has aircraft and receivers as disjoint vertex classes; an edge denotes a recorded observation during an explicitly declared time window. These graphs answer different questions. A route graph describes connectivity between airports, whereas an observation graph describes which receivers recorded signals from which aircraft. Before constructing either graph, specify the vertex classes, edge relation, direction, observation or service window, and treatment of missing records. The hypothetical route example below represents one illustrative week; it does not describe an actual historical week.

Barrat et al. (2004), pp. 3747–3748, use airports and direct connections with available seat capacity as edge weights; their analysis uses a symmetric representation. Guimerà et al. (2005), pp. 7794–7795, aggregate airports into cities and symmetrize their adjacency matrix. Neither result establishes current routes or reception performance. See ANS-S001, ANS-S002 and MX001–MX004.

## 1.2 Adjacency and degree
For vertex order (A,B,C,D), take a hypothetical selected directed scheduled-leg graph E={(A,B),(A,C),(B,C),(C,A),(C,D)}. Use the bold mathematical symbol $\mathbf{A}$ for the adjacency matrix, distinct from airport alias A. Define A_ij=1 when (i,j) belongs to E and 0 otherwise, with rows as sources.
    
**Definition 1.2 (Adjacency matrix).** For the declared vertex order,

$
\mathbf A=\begin{pmatrix}
0&1&1&0\\
0&0&1&0\\
1&0&0&1\\
0&0&0&0
\end{pmatrix}.
$

![Four-airport directed teaching graph](../figures/ch01-directed-routes.svg)

*Figure 1.1. Synthetic weekly route topology. Arrows represent selected directed legs, not a geographical flight map.*

Out-degree is the row sum; in-degree is the column sum. The respective vectors are (2,1,2,0) and (1,1,2,1).
**Proposition 1.1 (Directed degree conservation).**

$
\sum_i k_{\mathrm{out}}(i)=\sum_i k_{\mathrm{in}}(i)=|E|.
$
Proof: each ordered edge contributes exactly one to its source out-degree and exactly one to its destination in-degree. Summing counts each edge once in either sum.
For an undirected simple graph each edge contributes one to each of its two endpoints, so sum_i k_i=2|E|.

## 1.3 Walks and matrix multiplication
**Definition 1.3 (Walk, trail and path).** A walk is a sequence of vertices with adjacent successive vertices. A trail repeats no edge; a path here repeats no vertex. A cycle is a closed walk with no repeated vertices except endpoints (in a simple undirected graph require length >=3). Reachability means that a directed path exists, permitting a length-zero path from a vertex to itself.
**Theorem 1.2 (Walk enumeration).** For a binary adjacency matrix, $(\mathbf A^r)_{ij}$ counts directed walks of exactly $r$ edges, for nonnegative integers $r$.
Proof: r=0 follows from A^0=I. Assuming the statement at r, matrix multiplication gives (A^(r+1))_ij=sum_h (A^r)_ih A_hj. Every length-(r+1) walk has a unique penultimate vertex h, and each summand counts precisely the corresponding walks. Induction completes the proof.
Example: (A^2)_AD=1, from A to C to D. This is a graph walk, not a guarantee of a feasible airline itinerary: schedules, transfer times and other constraints are absent.

## 1.4 Weighted graphs
Assign synthetic seat capacities w_AB=100, w_AC=200, w_BC=80, w_CA=150, w_CD=50 per illustrative week. Out-strength of A is 300 seats per period, versus out-degree 2. In-strength of C is 280 seats per illustrative week. The total directed out-strength and total directed in-strength each equal the sum of edge weights, 580 seats per week. A weight representing capacity is not automatically a shortest-path cost. Zero-weight edges must remain distinguishable from absent edges when zero is valid. Barrat et al. equation 2 is a symmetric weighted-network definition; the directed sums here are an original teaching extension.

## 1.5 Bipartite observation graphs
Let fictional aircraft X,Y,Z and receivers R,S have binary observation matrix B=[[1,1],[1,0],[0,1]] over one synthetic interval. BB^T=[[2,1,1],[1,1,0],[1,0,1]] counts shared receivers off diagonal; B^TB=[[2,1],[1,2]] counts shared aircraft off diagonal. Neither projection demonstrates aircraft-to-aircraft or receiver-to-receiver communication. A missing observation is not proof of absence. The diagonal gives observation degree, not self-communication.

## 1.6 Incidence and Laplacian
**Definition 1.4 (Oriented incidence matrix).** For a simple undirected graph choose an arbitrary orientation and let D be the vertex-by-edge matrix with -1 at the tail and +1 at the head. 

**Theorem 1.3 (Undirected Laplacian).**

$
\mathbf L=\mathbf D\mathbf D^{\mathsf T}=\operatorname{diag}(k)-\mathbf A.
$

**Proof.** diagonal entries count incident edges; off-diagonal entries are -1 for adjacent distinct vertices and 0 otherwise. For any real vector x, x^TLx=||D^Tx||^2=sum_{ {u,v} in E }(x_u-x_v)^2 >=0. Thus L is positive semidefinite. L times the all-ones vector is zero. This identity is for undirected graphs; do not directly substitute a nonsymmetric directed adjacency. Spectral clustering and component structure follow in later chapters.

## 1.7 Where the science is applied
Transportation research: Barrat et al. measured weighted topology; Guimerà et al. analyzed communities and degree versus betweenness empirically. Surveillance research: Sun (2021), section 1.5, distinguishes broadcast surveillance from interrogation, and Rahman et al. model reception probabilistically (MX011). Communication engineering: ICAO Annex 10 Vol III Part I chapters 3–6 identify ATN, satellite service, Mode S data link and VDL; Vol II chapter 8 covers data-link procedures. Graph representations of these architectures are teaching abstractions, not claims that ICAO prescribes graph algorithms. Use fictional or authorized metadata for ACARS examples. Historical ICAO Vol IV 2002 is not current operational authority.

## 1.8 Exercises
1. **Foundation.** Verify both degree sums for the directed example.
2. **Calculation.** Compute (A^2)_AA and (A^2)_AC; enumerate the walks.
3. **Calculation.** Compute all out-strengths and their sum.
4. **Application.** Remove the observation X-R and recompute BB^T. Explain why it is not a communication graph.
5. **Proof.** For the undirected path U-V-W, construct D and L and prove the nullspace consists of constant vectors.
6. **Interpretation.** Give two different reasons a recorded observation can be missing; explain why zero and unknown must be distinguished.

Selected answers: 1: both 5. 2: 1 and 1 (A-C-A and A-B-C). 3: (300,80,200,0), sum 580. 4: [[1,0,1],[0,1,0],[1,0,1]]. 5: L=[[1,-1,0],[-1,2,-1],[0,-1,1]], zero quadratic form forces x_U=x_V=x_W. 6: no emission or no successful observation; neither is established from missing data alone.

**Extension 7 (Proof).** For the complete loopless directed graph on $n$ vertices, derive the diagonal and off-diagonal entries of $\mathbf A^2$. Solution: each return walk has $n-1$ possible intermediate vertices; each walk between distinct endpoints has $n-2$.

## 1.9 Historical route-data exercise

See [dataset provenance and filters](../data/README.md). Construct the adjacency matrix from [openflights-core7-counts.csv](../data/openflights-core7-counts.csv). The pinned historical sample contains all 42 ordered distinct airport pairs: A=J-I, where J is the all-ones matrix of order seven. Each in-degree and out-degree is 6, and density is 1. For r=2, diagonal entries are 6 and off-diagonal entries are 5. Compare with the regional17 graph to see why sample selection matters. These are route-record relationships, not current schedules or guaranteed transfers.

## Chapter synthesis

Adjacency represents the declared edge relation; degree counts its incidences, and matrix powers count walks. The next chapter uses those walks to determine which vertices can reach one another and when a smaller graph preserves that information.

## Review status
Original teaching draft. Finite route-laboratory checks are recorded in [BOOK-R06](../../laboratories/flight_routes/BOOK-R06.md); independent worldwide-source reproduction, primary graph-theory textbook acquisition, exact Pinheiro section mapping, editing, and LaTeX production remain open. No live operational use.

---

**Reader navigation:** [Contents](../outline.md) · [Next chapter →](./02-connectivity-and-reduction.md)
