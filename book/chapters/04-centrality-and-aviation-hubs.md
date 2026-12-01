# Chapter 4 — Centrality and aviation hubs

Instructional draft. Prerequisites: Chapters 1–3. All worked examples are hypothetical civil transportation graphs using real airport identities, not current schedules. The chapter introduces concepts from Part III of the teaching spine; numbering remains provisional.

### Aviation scenario and airport key
Airport identities follow the [FAA Core 30 register](https://aspmhelp.faa.gov/index/Core_30.html). A = BOS (Boston Logan), B = JFK (New York Kennedy), C = ORD (Chicago O'Hare), D = DEN (Denver), E = SFO (San Francisco), F = LAX (Los Angeles), G = SEA (Seattle/Tacoma). Consider a restricted teaching network connecting selected eastern and western services through Denver. All edges and numerical values are hypothetical unless explicitly sourced; excluded edges are outside the sample, not proof of absent service. Letters remain algebraic aliases to preserve the derivations and laboratory ordering. See [aviation example standard](../aviation-example-standard.md).

## 4.1 Learning objectives
Compute degree, strength, closeness, harmonic and betweenness centrality; distinguish spectral centralities; explain why rankings depend on edge semantics, direction and cost; interpret historical aviation research without treating shortest paths as observed passenger itineraries.

## 4.2 Local and distance-based centrality
For a simple graph of n>=2 vertices, normalized degree is C_D(v)=k_v/(n-1). Strength retains the physical units of the weights (Chapter 3). For a connected graph, closeness is C_C(v)=(n-1)/sum_{u != v} d(v,u), where d denotes shortest-path length in hops. For disconnected graphs use normalized harmonic centrality C_H(v)=sum_{u != v} 1/d(v,u)/(n-1), assigning reciprocal infinity zero. State whether directed distances are incoming or outgoing. A time-weighted distance requires nonnegative travel costs and does not by itself account for schedule compatibility.

## 4.3 Betweenness
Let sigma_st be the number of shortest paths between distinct vertices s,t, and sigma_st(v) count those with v as an internal vertex. Unnormalized undirected betweenness is the sum over unordered reachable endpoint pairs excluding v of sigma_st(v)/sigma_st. Divide by (n-1)(n-2)/2 for n>=3 to normalize. Directed graphs use ordered pairs and denominator (n-1)(n-2). Disconnected pairs contribute zero. This is a structural measure, not an estimate of actual traffic unless a separate routing model supports it.

### Worked example: two regional clusters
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

For D, distances to C,E are 1 and to A,B,F,G are 2; their sum is 10. Every pair with one endpoint in ABC and one in EFG passes through D. There are 3*3=9 unordered pairs. Thus normalized betweenness is 9/15=0.6. C and E each have higher degree but lower betweenness (8/15). The fixture isolates the difference between direct connectivity and brokerage.

Guimera, Mossa, Turtschi and Amaral (2005), pp. 7794–7796, analyzed a historical city-level network of nonstop passenger connections. They found that the highest-degree cities were not necessarily those with highest betweenness, and related this discrepancy to community structure. Their source window was November 1–7, 2000, with 3,883 distinct cities; these are not current airport statistics. DOI: 10.1073/pnas.0407994102.

## 4.4 Spectral centrality
For symmetric nonnegative adjacency A, eigenvector centrality satisfies A x=lambda_max x. For a connected graph with at least one edge, Perron–Frobenius theory permits a positive principal eigenvector, unique up to scale. Normalize by an explicitly declared norm. Disconnected graphs may produce zero entries or nonunique principal eigenvectors. For directed adjacency with source rows, incoming eigenvector centrality instead uses A^T x.

PageRank uses a row-stochastic transition matrix P, replacing dangling rows by a probability distribution q^T. With 0<alpha<1 and strictly positive q summing to one, the stationary column vector satisfies pi=alpha P^T pi+(1-alpha)q. The teleportation term makes the transition positive and ensures a unique stationary distribution. Summing the fixed-point equation is consistent with sum_i pi_i=1. PageRank is a modeled random walk, not observed passenger behavior. Choosing weights from seat counts defines a different transition process than choosing unit edges.

## 4.5 Costs, strengths and observation graphs
A large seat weight denotes high capacity, not necessarily high distance. Do not supply capacities directly to a minimum-cost path algorithm unless they are actually defined as costs. A transformation such as reciprocal positive capacity is a modeling choice requiring justification. On an aircraft–receiver incidence graph, receiver degree counts distinct observed sources; centrality depends on sampling, coverage and reception conditions. Projection (Chapter 3) introduces co-observation edges rather than communication links. Historical aviation evidence supports transportation centrality, not claims of deployed centrality algorithms in avionics.

## 4.6 Computational laboratory
Use Python standard library to calculate shortest path distances and multiplicities by BFS. For each source, the BFS recurrence accumulates counts only from predecessors one hop closer. A shortest path through v decomposes into two shortest subpaths, so its count is sigma_sv*sigma_vt when d_st=d_sv+d_vt.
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
All-source BFS takes O(n(n+m)) graph operations and stores O(n^2) distances and path counts. The triple loop takes O(n^3) operations, excluding arbitrary-precision arithmetic costs. This is a small-graph teaching oracle, not the efficient Brandes algorithm, which should be introduced with a primary-source locator and tested against this oracle in a later laboratory.

## 4.7 Exercises and solutions
1. Normalize C and D betweenness: 8/15 and 9/15.
2. Compute D normalized degree: 2/6=1/3. Explain why it differs from betweenness: local adjacency and intermediary position quantify different properties.
3. For an isolated vertex, harmonic centrality is zero. Ordinary connected-graph closeness is undefined under its stated domain.
4. Construct two equal-hop routes between s and t, one via v and one via w, with no other shortest paths. Each intermediary receives 1/2 from this pair.
5. Explain why a historical city-level graph cannot be directly compared to a modern airport-level graph: node aggregation, sample dates, route definitions and weights differ.

## Review gate
Historical source claims checked against supplied Guimera et al. pages 7794–7796. The mathematical fixture is independently authored. Embedded laboratory execution, spectral implementation, historical primary-source crosswalk and independent review remain pending. No operational aviation performance or routing inference is claimed.

## Primary empirical aviation example
See [dataset provenance and filters](../data/README.md). Use regional17-raw.csv and regional17-metrics.json as the primary empirical example. BOS out-degree 10, normalized directed hop betweenness 0.4958333; LAX out-degree 11, betweenness 0.1230556; ACK out-degree 4, betweenness 0.0666667. The ordered-pair denominator is 240. The selected regional nodes drive these results; no global ranking is implied. The original hypothetical example remains a hand-calculation exercise.
