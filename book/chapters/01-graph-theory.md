# Chapter 1 — Graph theory and aviation network representation

### Aviation scenario and airport key
Airport identities follow the Federal Aviation Administration (FAA, n.d.) Core 30 list. A = BOS (Boston Logan), B = JFK (New York Kennedy), C = ORD (Chicago O'Hare), D = DEN (Denver). Consider a selected domestic carrier service sample, not the entire airport network. All edges and numerical values are hypothetical unless explicitly sourced; excluded edges are outside the sample, not proof of absent service. Letters remain algebraic aliases to preserve the derivations and laboratory ordering.

## Learning objectives
Define a graph with explicit semantics, distinguish directed and undirected relations, construct adjacency and incidence matrices, prove degree identities and walk-counting results, and interpret an aviation observation graph without confusing observations with communication links.

## 1.1 From aviation systems to mathematical objects
**Definition 1.1 (Graph).** A graph $G=(V,E)$ represents a finite collection of objects and relationships. For a simple undirected graph, $E$ is a subset of the two-element subsets of $V$. For a simple loopless directed graph, $E$ is a subset of ordered pairs $(u,v)$ with $u\ne v$. A multigraph permits parallel edges; a temporal event graph retains occurrence times instead of collapsing repeated events. A simple airport route graph has airports as vertices and one directed edge per ordered airport pair with at least one selected scheduled nonstop leg during the declared window. A multigraph can instead represent distinct legs as separate edge instances. A surveillance observation graph instead has aircraft and receivers as disjoint vertex classes; an edge denotes a recorded observation during an explicitly declared time window. These graphs answer different questions. A route graph describes connectivity between airports, whereas an observation graph describes which receivers recorded signals from which aircraft. Before constructing either graph, specify the vertex classes, edge relation, direction, observation or service window, and treatment of missing records. The hypothetical route example below represents one illustrative week; it does not describe an actual historical week.

Barrat et al. (2004, pp. 3747–3748) study direct airport connections weighted by available seats in 2002, using a symmetric undirected representation. Guimerà et al. (2005, pp. 7794–7795) group airports by city and symmetrize the city-level adjacency matrix. These historical studies address different network representations and do not establish current routes or reception performance.

## 1.2 Adjacency and degree

For vertex order $(A,B,C,D)$, take a hypothetical selected directed scheduled-leg graph with edge set

$$
E=\{(A,B),(A,C),(B,C),(C,A),(C,D)\}.
$$

Use the bold symbol $\mathbf A$ for the adjacency matrix, distinct from airport alias $A$. Define $A_{ij}=1$ when $(i,j)\in E$ and $A_{ij}=0$ otherwise, with rows as sources.

**Definition 1.2 (Adjacency matrix).** For the declared vertex order,

$$
\mathbf A=
\begin{pmatrix}
0&1&1&0\\
0&0&1&0\\
1&0&0&1\\
0&0&0&0
\end{pmatrix}.
$$

![Four airports and five directed edges: BOS to JFK and ORD, JFK to ORD, ORD to BOS and DEN](../figures/ch01-directed-routes.svg)

*Figure 1.1. Synthetic weekly route topology. Arrows represent selected directed legs, not a geographical flight map.*

In this simple directed graph, out-degree is the row sum and in-degree is the column sum. The respective vectors are $(2,1,2,0)$ and $(1,1,2,1)$.

**Proposition 1.1 (Directed degree conservation).** For a finite simple directed graph,

$$
\sum_i k_{\mathrm{out}}(i)=\sum_i k_{\mathrm{in}}(i)=|E|.
$$

**Proof.** Each ordered edge contributes exactly one to its source out-degree and exactly one to its destination in-degree. Summing counts each edge once in either sum.

For an undirected simple graph, each edge contributes one to each endpoint, so

$$
\sum_i k_i=2|E|.
$$

## 1.3 Walks and matrix multiplication

**Definition 1.3 (Walk, trail and path).** In a simple graph, a walk is a sequence of vertices with adjacent successive vertices, following edge direction in a directed graph. In a multigraph, specify the edge instance at each step to distinguish parallel-edge walks. A trail repeats no edge instance; a path here repeats no vertex. A cycle is a positive-length closed walk with no repeated vertices except endpoints and no repeated edge instance (in a simple undirected graph, require length at least $3$). Reachability means that a directed path exists, permitting a length-zero path from a vertex to itself.

**Theorem 1.2 (Walk enumeration).** For the binary adjacency matrix of a finite simple directed graph, $(\mathbf A^r)_{ij}$ counts directed walks of exactly $r$ edges, for nonnegative integers $r$.

**Proof.** The case $r=0$ follows from $\mathbf A^0=\mathbf I$. Assuming the statement at $r$, matrix multiplication gives

$$
(\mathbf A^{r+1})_{ij}
=\sum_{h=1}^{n}(\mathbf A^r)_{ih}A_{hj},
\qquad n=|V|.
$$

Every walk of length $r+1$ has a unique penultimate vertex $h$, and each summand counts precisely the corresponding walks. Induction completes the proof. For a directed multigraph, the same recurrence counts edge-distinct walks if each matrix entry is the number of parallel edge instances. A binary matrix instead counts walks in the collapsed simple graph.

**Example.** $(\mathbf A^2)_{AD}=1$, from $A$ to $C$ to $D$. This is a graph walk, not a guarantee of a feasible airline itinerary: schedules, transfer times and other constraints are absent.

## 1.4 Weighted graphs

Assign synthetic seat capacities, in seats per illustrative week:

$$
\begin{aligned}
w_{AB}&=100,& w_{AC}&=200,& w_{BC}&=80,\\
w_{CA}&=150,& w_{CD}&=50.
\end{aligned}
$$

Out-strength of $A$ is $300$ seats per illustrative week, versus out-degree $2$. In-strength of $C$ is $280$ seats per illustrative week. The total directed out-strength and total directed in-strength each equal the sum of edge weights, $580$ seats per week. A weight representing capacity is not automatically a shortest-path cost. Zero-weight edges must remain distinguishable from absent edges when zero is valid. The strength definition in Barrat et al. (2004, p. 3748, Equation 2) applies to their symmetric weighted network. The directed sums here follow by counting weights at their source and destination vertices.

## 1.5 Bipartite observation graphs

Let fictional aircraft $X,Y,Z$ and receivers $R,S$ have binary observation matrix, over one synthetic interval,

$$
\mathbf B=
\begin{pmatrix}
1&1\\
1&0\\
0&1
\end{pmatrix}.
$$

The aircraft projection

$$
\mathbf B\mathbf B^{\mathsf T}=
\begin{pmatrix}
2&1&1\\
1&1&0\\
1&0&1
\end{pmatrix}
$$

counts shared receivers off the diagonal. The receiver projection

$$
\mathbf B^{\mathsf T}\mathbf B=
\begin{pmatrix}
2&1\\
1&2
\end{pmatrix}
$$

counts shared aircraft off the diagonal. Neither projection demonstrates aircraft-to-aircraft or receiver-to-receiver communication. A missing observation is not proof of absence. The diagonal gives observation degree, not self-communication.

## 1.6 Incidence and Laplacian

**Definition 1.4 (Oriented incidence matrix).** For a simple undirected graph, choose an arbitrary orientation and let $\mathbf D$ be the vertex-by-edge matrix with $-1$ at the tail and $+1$ at the head.

**Theorem 1.3 (Undirected Laplacian).**

$$
\mathbf L=\mathbf D\mathbf D^{\mathsf T}=\mathrm{diag}(k)-\mathbf A.
$$

**Proof.** Diagonal entries count incident edges; off-diagonal entries are $-1$ for adjacent distinct vertices and $0$ otherwise. For any real vector $\mathbf x$,

$$
\begin{aligned}
\mathbf x^{\mathsf T}\mathbf L\mathbf x
&=\|\mathbf D^{\mathsf T}\mathbf x\|_2^2\\
&=\sum_{\{u,v\}\in E}(x_u-x_v)^2\\
&\ge 0.
\end{aligned}
$$

Thus $\mathbf L$ is positive semidefinite. For the all-ones vector $\mathbf 1$, $\mathbf L\mathbf 1=\mathbf 0$. This identity is for undirected graphs; do not directly substitute a nonsymmetric directed adjacency. Spectral clustering and component structure follow in later chapters.

## 1.7 Where the science is applied
Transportation research uses weighted network measures to distinguish connectivity from available capacity (Barrat et al., 2004, pp. 3747–3748). Community structure and betweenness can reveal the roles of cities that degree alone does not describe (Guimerà et al., 2005, pp. 7794–7795).

Surveillance research distinguishes periodic ADS-B broadcasts from interrogated surveillance (Sun, 2021, Section 1.5, p. 19). Rahman et al. (2025, Section 3, pp. 4–5) estimate reception probability from received-message intervals. Their geometric model assumes independent trials with constant success probability and approximates the observations rather than establishing that all transmissions are received.

Communication engineering distinguishes the aeronautical telecommunication network (ATN), aeronautical mobile-satellite (route) service, SSR Mode S air-ground data link, and VHF air-ground digital link (VDL) in the consulted Annex 10, Volume III, Part I, Chapters 3–6 (International Civil Aviation Organization [ICAO], 2007, amendment record through No. 93). Data-link communication procedures are treated separately in Volume II, Chapter 8 (ICAO, 2016, amendment record through No. 94). These edition-specific references motivate graph abstractions, not operational procedures or prescribed graph algorithms. Use fictional or authorized metadata for ACARS examples. The historical Volume IV (ICAO, 2002) is not current operational authority.

## 1.8 Exercises

1. **Foundation.** Verify both degree sums for the directed example.
2. **Calculation.** Compute $(\mathbf A^2)_{AA}$ and $(\mathbf A^2)_{AC}$; enumerate the walks.
3. **Calculation.** Compute all out-strengths and their sum.
4. **Application.** Remove the observation $(X,R)$ and recompute $\mathbf B\mathbf B^{\mathsf T}$. Explain why it is not a communication graph.
5. **Proof.** For the undirected path $U-V-W$, construct $\mathbf D$ and $\mathbf L$ and prove the nullspace consists of constant vectors.
6. **Interpretation.** Give two different reasons a recorded observation can be missing; explain why zero and unknown must be distinguished.

**Selected answers**

**1.** Both sums equal $5$.

**2.** Both entries equal $1$, corresponding to $A\to C\to A$ and $A\to B\to C$.

**3.** The out-strength vector is $(300,80,200,0)$, with sum $580$.

**4.** After removing $(X,R)$, the aircraft projection is

$$
\mathbf B\mathbf B^{\mathsf T}=
\begin{pmatrix}
1&0&1\\
0&1&0\\
1&0&1
\end{pmatrix}.
$$

**5.** Orient $U\to V$ and $V\to W$. For vertex order $(U,V,W)$, the incidence matrix has columns $(-1,1,0)^{\mathsf T}$ and $(0,-1,1)^{\mathsf T}$. The Laplacian is

$$
\mathbf L=
\begin{pmatrix}
1&-1&0\\
-1&2&-1\\
0&-1&1
\end{pmatrix}.
$$

A zero quadratic form forces $x_U=x_V=x_W$.

**6.** No emission or no successful observation; neither is established from missing data alone. A recorded zero indicates no recorded event in a declared observation window, whereas an unknown value indicates insufficient information to determine the recorded count. Neither establishes absence of transmission.

**Extension 7 (Proof).** For the complete loopless directed graph on $n\ge 1$ vertices, derive the diagonal entries of $\mathbf A^2$ and the off-diagonal entries when $n\ge 2$. Solution: each return walk has $n-1$ possible intermediate vertices; each walk between distinct endpoints has $n-2$.

## 1.9 Historical route-data exercise

Construct the adjacency matrix from the [Core7 count table](../data/openflights-core7-counts.csv), derived from the historical OpenFlights/Airline Route Mapper route database (OpenFlights, n.d.). The [data guide](../data/README.md) specifies the pinned source, filters and attribution. The pinned historical sample contains all 42 ordered distinct airport pairs: $\mathbf A=\mathbf J-\mathbf I$, where $\mathbf J$ is the all-ones matrix of order seven. Each in-degree and out-degree is $6$, and density is $1$. For $r=2$, diagonal entries are $6$ and off-diagonal entries are $5$. Compare with the regional17 graph to see why sample selection matters. These are route-record relationships, not current schedules or guaranteed transfers. The provider reports that the route-data updates ceased in June 2014. The examples are for education, not operational flight guidance.

## Chapter synthesis

Adjacency represents the declared edge relation; degree counts its incidences, and matrix powers count walks. The next chapter uses those walks to determine which vertices can reach one another and when a smaller graph preserves that information.

