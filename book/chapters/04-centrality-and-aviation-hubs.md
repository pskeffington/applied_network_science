# Chapter 4 — Centrality and aviation hubs

**Reader navigation:** [← Previous chapter](./03-degree-and-strength.md) · [Contents](../outline.md) · [Next chapter →](./05-weighted-networks.md)

Instructional draft. Prerequisites: Chapters 1–3. All worked examples are hypothetical civil transportation graphs using real airport identities, not current schedules. The chapter introduces concepts from Part III of the teaching spine.

### Aviation scenario and airport key
Airport identities follow the [FAA Core 30 register](https://aspmhelp.faa.gov/index/Core_30.html). A = BOS (Boston Logan), B = JFK (New York Kennedy), C = ORD (Chicago O'Hare), D = DEN (Denver), E = SFO (San Francisco), F = LAX (Los Angeles), G = SEA (Seattle/Tacoma). Consider a restricted teaching network connecting selected eastern and western services through Denver. All edges and numerical values are hypothetical unless explicitly sourced; excluded edges are outside the sample, not proof of absent service. Letters remain algebraic aliases to preserve the derivations and laboratory ordering. See [aviation example standard](../aviation-example-standard.md).

## 4.1 Learning objectives
Compute degree, strength, closeness, harmonic and betweenness centrality; distinguish spectral centralities; explain why rankings depend on edge semantics, direction and cost; interpret historical aviation research without treating shortest paths as observed passenger itineraries.

## 4.2 Local and distance-based centrality
Chapter 3 distinguished adjacency counts from additive weights. Centrality adds a third question: how does a vertex participate in the structure of the entire graph?

**Definition 4.1 (Normalized degree).** For a finite simple loopless undirected graph on $n\ge2$ vertices,

$$
C_D(v)=\frac{k_v}{n-1}.
$$

For a finite simple loopless directed graph with at least two vertices, normalize in-degree and out-degree separately. Each normalized degree lies between zero and one. Strength retains the physical units of the weights (Chapter 3).

**Definition 4.2 (Distance-based centrality).** For a connected simple undirected graph on $n\ge2$ vertices with unit edge lengths, closeness and normalized harmonic centrality are

$$
C_C(v)=\frac{n-1}{\sum_{u\ne v}d(v,u)},\qquad
C_H(v)=\frac{1}{n-1}\sum_{u\ne v}\frac{1}{d(v,u)}.
$$

Here $d$ denotes shortest-path length in hops. Harmonic centrality extends to disconnected graphs of at least two vertices by assigning reciprocal infinity zero; ordinary closeness above requires finite distances to every other vertex. Both normalized hop-based measures lie between zero and one on their stated domains. For directed graphs, state whether distances are incoming or outgoing. The displayed normalization for either measure is undefined for a one-vertex graph. A travel-cost model may use nonnegative lengths for shortest-distance calculations, but reciprocal distance measures require strictly positive distances between distinct reachable vertices. Strictly positive edge costs suffice and also prevent zero-cost cycles in shortest-path counting. Weighted closeness and harmonic centrality have reciprocal-cost units and need not lie between zero and one. Static costs do not establish schedule compatibility.

## 4.3 Betweenness
For a finite simple loopless graph with unit edge lengths, let $\sigma_{st}$ be the number of shortest paths between distinct vertices $s,t$, and let $\sigma_{st}(v)$ count those with $v$ as an internal vertex.

**Definition 4.3 (Betweenness).** Unnormalized undirected betweenness is

$$
b(v)=\sum_{\substack{\{s,t\}\subseteq V\setminus\{v\}\\s\ne t,\ \sigma_{st}>0}}
\frac{\sigma_{st}(v)}{\sigma_{st}}.
$$

Each unordered reachable pair is counted once. Divide by $(n-1)(n-2)/2$ for $n\ge 3$ to normalize. Directed graphs use ordered pairs and denominator $(n-1)(n-2)$. Disconnected pairs contribute zero. Normalized betweenness lies between zero and one on the stated domain; for fewer than three vertices, raw betweenness is zero and this normalization is undefined. This is a structural measure, not an estimate of actual traffic unless a separate routing model supports it.

### Worked example 4.1 — Two regional clusters
Take triangles ABC and EFG, joined by edges C-D and D-E. All seven vertices represent real airports in the restricted hypothetical service sample. All edges have unit hop cost.

| Airport | Degree | Normalized closeness | Raw betweenness |
|---|---:|---:|---:|
| BOS (A) | 2 | 2/5 | 0 |
| JFK (B) | 2 | 2/5 | 0 |
| ORD (C) | 3 | 6/11 | 8 |
| DEN (D) | 2 | 3/5 | 9 |
| SFO (E) | 3 | 6/11 | 8 |
| LAX (F) | 2 | 2/5 | 0 |
| SEA (G) | 2 | 2/5 | 0 |

For $D$, distances to $C,E$ are $1$ and to $A,B,F,G$ are $2$; their sum is $10$. Every pair with one endpoint in $ABC$ and one in $EFG$ passes through $D$. There are $3\times3=9$ unordered pairs. Thus normalized betweenness is $9/15=0.6$. Airports $C$ and $E$ each have higher degree but lower normalized betweenness ($8/15$). The fixture isolates the difference between direct connectivity and brokerage.

Guimera, Mossa, Turtschi and Amaral (2005), pp. 7794–7796, analyzed a historical city-level network of nonstop passenger connections. They found that the highest-degree cities were not necessarily those with highest betweenness, and related this discrepancy to community structure. Their source window was November 1–7, 2000, with 3,883 distinct cities; these are not current airport statistics. DOI: 10.1073/pnas.0407994102.

## 4.4 Spectral centrality
**Definition 4.4 (Eigenvector centrality).** For a symmetric nonnegative adjacency matrix whose positive-entry support is connected and contains at least one edge,

$$
\mathbf A\mathbf x=\lambda_{\max}\mathbf x.
$$

Perron–Frobenius theory gives a strictly positive principal eigenvector unique up to positive scale on this irreducible support. Normalize by an explicitly declared norm. Disconnected positive-weight supports may produce zero entries or nonunique principal eigenvectors. For directed adjacency with source rows, incoming eigenvector centrality uses the principal eigenvector of $\mathbf A^{\mathsf T}$; strong connectivity of the positive-entry support is sufficient for the same positivity and uniqueness result. Reducible directed graphs require separate treatment. Existence of a positive principal eigenvector does not imply convergence of unshifted power iteration: a connected bipartite star with four leaves has eigenvalue 2 and principal eigenvector proportional to $(2,1,1,1,1)$ in center-first order, but repeated multiplication starting from the all-ones vector alternates between two directions.

For a nonempty finite graph, PageRank uses a row-stochastic transition matrix $\mathbf P$. Construct nondangling rows by normalizing declared nonnegative transition weights by their positive row sums, and replace zero-sum dangling rows by a probability distribution $\mathbf q^{\mathsf T}$. With $0<\alpha<1$ and strictly positive $\mathbf q$ summing to one, the stationary column vector satisfies

$$
\boldsymbol\pi=\alpha\mathbf P^{\mathsf T}\boldsymbol\pi+(1-\alpha)\mathbf q.
$$

The teleportation term makes every transition entry strictly positive and ensures a unique stationary probability distribution. Equivalently, the affine update maps the probability simplex into itself and contracts the distance between any two probability vectors in the 1-norm by a factor at most $\alpha$, since the columns of $\mathbf P^{\mathsf T}$ sum to one. Iteration therefore converges to the unique fixed point. Summing its equation gives $\sum_i\pi_i=1$ because $\alpha<1$. For example, take two vertices A and B, with only A→B, uniform teleportation and damping 1/2. The dangling row at B is uniform, and the stationary probabilities are $(2/5,3/5)$. These probabilities are model outputs. PageRank is a modeled random walk, not observed passenger behavior. Choosing weights from seat counts defines a different transition process than choosing unit edges.

## 4.5 Costs, strengths and observation graphs
A large seat weight denotes high capacity, not necessarily high distance. Do not supply capacities directly to a minimum-cost path algorithm unless they are actually defined as costs. A transformation such as reciprocal positive capacity is a modeling choice requiring justification. On an aircraft–receiver incidence graph, receiver degree counts distinct observed sources; centrality depends on sampling, coverage and reception conditions. Projection (Chapter 3) introduces co-observation edges rather than communication links. Historical aviation evidence supports transportation centrality, not claims of deployed centrality algorithms in avionics.

## 4.6 Computational laboratory
Use Python standard library to calculate shortest path distances and multiplicities by BFS. For each source, the BFS recurrence accumulates counts only from predecessors one hop closer. For distinct endpoints $s,t$ and an internal vertex $v$ with both subpaths reachable, a shortest path through $v$ decomposes into two shortest subpaths. Its count is $\sigma_{sv}\sigma_{vt}$ when

$$
d_{st}=d_{sv}+d_{vt}.
$$

Otherwise the count is zero. With unit costs, any concatenation satisfying this equality is a shortest path and cannot repeat a vertex, since removing a cycle would shorten it.

```python
from collections import deque
from fractions import Fraction
from itertools import combinations
V=list('ABCDEFG')
E=['AB','AC','BC','CD','DE','EF','EG','FG']
adj={v:set() for v in V}
for u,v in E:
    adj[u].add(v)
    adj[v].add(u)
D,S={},{}
for s in V:
    d={s:0}; sigma={s:1}; q=deque([s])
    while q:
        u=q.popleft()
        for v in adj[u]:
            if v not in d:
                d[v]=d[u]+1; sigma[v]=0; q.append(v)
            if d[v]==d[u]+1:
                sigma[v]+=sigma[u]
    D[s],S[s]=d,sigma
b={v:Fraction(0) for v in V}
for s,t in combinations(V,2):
    if t not in D[s]: continue
    for v in V:
        if v in (s,t) or v not in D[s] or t not in D[v]: continue
        if D[s][v]+D[v][t]==D[s][t]:
            b[v]+=Fraction(S[s][v]*S[v][t],S[s][t])
assert list(b.values())==[0,0,8,9,8,0,0]
assert [Fraction(6,sum(D[v].values())) for v in V]==[
    Fraction(2,5),Fraction(2,5),Fraction(6,11),Fraction(3,5),
    Fraction(6,11),Fraction(2,5),Fraction(2,5)]
```
All-source BFS with unsorted adjacency lists takes $O(n(n+m))$ graph operations and stores $O(n^2)$ distances and path counts. The triple loop takes $O(n^3)$ operations, excluding arbitrary-precision arithmetic costs. This is a small-graph teaching oracle.

### Brandes dependency accumulation

For a fixed source $s$, let $P_s(w)$ be the set of predecessors of a reachable vertex $w$ on shortest paths from $s$, and let $\delta_s(v)$ be the sum of the pair contributions over reachable targets distinct from $s$ and $v$. For a reachable nonsource vertex, Brandes (2001, Sections 3–4, Lemma 3 and Theorem 6) gives the recurrence

$$
\delta_s(v)=\sum_{w:\,v\in P_s(w)}
\frac{\sigma_{sv}}{\sigma_{sw}}\bigl(1+\delta_s(w)\bigr).
$$

Partition the paths contributing to the dependency on $v$ by their next vertex $w$. The fraction of shortest paths to $w$ that use the predecessor $v$ is $\sigma_{sv}/\sigma_{sw}$. Target $w$ contributes the unit term, while targets beyond it contribute the corresponding fraction of its dependency. Unit edge lengths imply that predecessor arcs increase the distance from $s$ by one, so reverse BFS order allows each dependency to be finalized after all its successors. Sum dependencies over sources other than the scored vertex. This gives ordered-pair directed betweenness; for an undirected graph represented by symmetric adjacency, divide by two.

The [route laboratory](../../laboratories/flight_routes/route_labs.py) implements this recurrence in its unweighted Brandes method and compares it with an exact-length path-counting oracle. Per source, predecessor lists and vertex arrays require $O(n+m)$ space. With unsorted neighbor traversal and constant-cost arithmetic, the graph-operation bound is $O(n(n+m))$ over all sources, which reduces to $O(nm)$ when $m$ is at least proportional to $n$. The laboratory initializes per-vertex dictionaries and sorts neighbors, so its actual operation count also includes those sorting costs and arbitrary-precision arithmetic. No measured runtime improvement is asserted.

## 4.7 Exercises
1. **Calculation.** Normalize C and D betweenness.
2. **Interpretation.** Compute D normalized degree and explain why it differs from betweenness.
3. **Foundation.** Determine harmonic centrality for an isolated vertex in a graph with at least two vertices.
4. **Application.** Construct two equal-hop routes between $s$ and $t$, one via $v$ and one via $w$, with no other shortest paths. Determine the contribution from this pair.
5. **Interpretation.** Explain why a historical city-level graph cannot be directly compared to a modern airport-level graph.
6. **Proof.** In a connected undirected tree, deleting $v$ produces components of sizes $n_1,\ldots,n_k$. Derive its raw betweenness.

### Solutions

**1.** 8/15 and 9/15.

**2.** 2/6 = 1/3. Local adjacency and intermediary position quantify different properties.

**3.** Zero, since every reciprocal distance to another vertex is zero. Ordinary connected-graph closeness is undefined under its stated domain.

**4.** Each intermediary receives 1/2 from the pair.

**5.** Node aggregation, sample dates, route definitions and weights differ.

**6.** The unique path passes through vertex v exactly when its endpoints lie in distinct components. To count each unordered pair of components once, sum over the earlier component indices for each successive component:

$$
b(v)=\sum_{j=2}^{k}\sum_{i=1}^{j-1}n_i n_j.
$$

## Chapter synthesis

Centrality depends on the graph and the measure selected. The same airport can rank differently under local degree and shortest-path brokerage. Chapter 5 develops the weighted matrices and cost conventions needed when links carry more information than binary adjacency.

## Review gate
Historical source claims checked against supplied Guimera et al. pages 7794–7796. The route-laboratory regression is recorded in [BOOK-R06](../../laboratories/flight_routes/BOOK-R06.md). Spectral implementation, a broader historical primary-source crosswalk, and independent review remain pending. No operational aviation performance or routing inference is claimed.

## Primary empirical aviation example
See [dataset provenance and filters](../data/README.md). Use [openflights-regional17-raw.csv](../data/openflights-regional17-raw.csv) and [openflights-regional17-metrics.json](../data/openflights-regional17-metrics.json) as the primary empirical example. BOS out-degree 10, normalized directed hop betweenness 0.4958333; LAX out-degree 11, betweenness 0.1230556; ACK out-degree 4, betweenness 0.0666667. The ordered-pair denominator is 240, because excluding the scored vertex leaves 16 possible sources and 15 other possible targets. Raw directed betweenness for BOS, LAX and ACK is 119, 443/15 and 16, respectively. The selected regional nodes drive these results; no global ranking is implied. The original hypothetical example remains a hand-calculation exercise.

---

**Reader navigation:** [← Previous chapter](./03-degree-and-strength.md) · [Contents](../outline.md) · [Next chapter →](./05-weighted-networks.md)
