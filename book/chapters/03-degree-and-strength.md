# Chapter 3 — Degree, strength and aviation traffic

Prerequisites: Chapters 1–2. Numerical worked fixtures are synthetic. The historical OpenFlights exercise is separately identified and uses source-record counts.

### Aviation scenario and airport key

Airport identities follow the Federal Aviation Administration (FAA, n.d.) Core 30 list. A = BOS (Boston Logan), B = JFK (New York Kennedy), C = ORD (Chicago O'Hare), D = DEN (Denver). Consider a selected domestic carrier service sample, not the entire airport network. All edges and numerical values are hypothetical unless explicitly sourced; excluded edges are outside the sample, not proof of absent service. Letters remain algebraic aliases to preserve the derivations and laboratory ordering.

## Learning objectives

Compute degree, degree distributions, density and strength; relate mean degree to density; distinguish directed from undirected incidence; distinguish seat capacity, observed records and unique transmissions.

## 3.1 Degree and density

Chapter 2 established whether a vertex can reach another through a chain of edges. Degree instead measures immediate adjacency. A vertex may have few neighbors yet reach many other vertices through intermediate connections.

**Definition 3.1 (Directed degree).** For a finite simple loopless directed graph, with binary adjacency and rows as sources,

$$
k_{\mathrm{out}}(i)=\sum_j A_{ij},\qquad k_{\mathrm{in}}(i)=\sum_j A_{ji}.
$$

Each directed edge contributes once to each total, so both sums equal $m$. For a finite simple loopless undirected graph,

$$
\sum_i k_i=2m.
$$

**Definition 3.2 (Density).** For $n\ge 2$ vertices and $m$ edges in a loopless simple graph,

$$
\rho_{\mathrm{dir}}=\frac{m}{n(n-1)},\qquad
\rho_{\mathrm{undir}}=\frac{2m}{n(n-1)}.
$$

Parallel events are aggregated into distinct endpoint pairs before calculating density. Both densities lie between zero and one. Density is undefined under these formulas when fewer than two vertices are present.

For a nonempty graph, the empirical degree distribution is the fraction of vertices of each degree. In a directed graph, form separate incoming and outgoing distributions. Writing $p_d$ for the fraction with degree $d$ in the chosen distribution,

$$
\sum_{d=0}^{n-1}p_d=1,\qquad
\overline{k}=\sum_{d=0}^{n-1}d\,p_d=\frac{1}{n}\sum_i k_i.
$$

The degree-conservation identities give mean incoming and outgoing degree $m/n$ for directed graphs and mean degree $2m/n$ for undirected graphs. For $n\ge2$, dividing any of these means by $n-1$ gives the corresponding density. Chapter 4 uses this denominator to normalize individual degrees. A distribution over vertices includes isolated vertices in the denominator.

## 3.2 Weighted transportation graphs

**Definition 3.3 (Directed strength).** For a finite simple loopless weighted directed graph with finite additive weights in compatible units and a common observation or service window,

$$
s_{\mathrm{out}}(i)=\sum_j A_{ij}w_{ij},\qquad
s_{\mathrm{in}}(i)=\sum_j A_{ji}w_{ji}.
$$

Both totals equal the sum of weights over directed edges. For a finite simple loopless undirected graph with symmetric weights,

$$
s_i=\sum_j A_{ij}w_{ij}.
$$

**Proposition 3.1 (Constant-weight case).** If every present edge has weight $c$, strength equals $c$ times the corresponding degree, by factoring $c$ out of the defining sum. In an undirected graph,

$$
\sum_i s_i=2\sum_{e\in E}w_e,
$$

because each edge contributes its weight to both endpoints. An absent edge and a present edge with zero weight must be distinguished using the presence matrix. Scaling every weight by a common factor preserves degree and density if edge presence is held fixed, including when the factor is zero.

For this separate undirected teaching fixture, consider the same four airport identities but a different hypothetical service sample with weekly combined-direction available seats

$$
\begin{aligned}
w_{AB}&=100,&w_{AC}&=200,\\
w_{BC}&=50,&w_{CD}&=300.
\end{aligned}
$$

| Airport | Degree | Strength (seats/week) |
|---|---:|---:|
| BOS (A) | 2 | 300 |
| JFK (B) | 2 | 150 |
| ORD (C) | 3 | 550 |
| DEN (D) | 1 | 300 |

![Undirected weighted graph: BOS–JFK 100, BOS–ORD 200, JFK–ORD 50, and ORD–DEN 300 combined-direction seats per illustrative week; line widths are proportional to weights](../figures/ch03-weighted-routes.svg)

*Figure 3.1. Edge labels give hypothetical combined-direction seat capacity per week. Edge widths encode those same weights.*

Mean degree is $2$ and density is $2/3$. The degree distribution assigns fractions $1/4$, $1/2$ and $1/4$ to degrees 1, 2 and 3, respectively. Its mean is $2$. Total strength is $1300$, twice the $650$ seats counted over distinct edges. Airport $D$ has half the degree of $B$ but twice its strength. Available seats are capacity, not realized passenger flow.

Barrat et al. (2004, p. 3747, Weighted Networks Data) report 3,880 airports and 18,810 direct connections in a historical network derived from 2002 available-seat data. Its mean degree, computed as twice the number of edges divided by the number of vertices, was 9.70. Their symmetric weighted representation and definition of vertex strength (p. 3748, Equation 2) distinguish connectivity from available capacity. The teaching fixture illustrates this distinction without reproducing their dataset or asserting realized passenger flow.

## 3.3 Aircraft–receiver observation graph

Consider a hypothetical observation exercise involving three aircraft on selected BOS/JFK/ORD services and two simulated regional receiving stations in the Boston and New York areas. Let rows represent fictional aircraft $X,Y,Z$ and columns the simulated receivers $R_1,R_2$. No real receiver installation or actual flight is asserted. Recorded message counts in an illustrative 60-second window are represented by $\mathbf M$, a matrix of known nonnegative integer counts. The observed relation has binary incidence $B_{ij}=1$ precisely when $M_{ij}>0$. This is a recorded-observation graph, not a graph of all potential or actual radio transmissions:

$$
\mathbf M=
\begin{pmatrix}
8&4\\
0&6\\
2&0
\end{pmatrix},
\qquad
\mathbf B=
\begin{pmatrix}
1&1\\
0&1\\
1&0
\end{pmatrix}.
$$

Aircraft degrees are $(2,1,1)$, receiver degrees are $(2,2)$, aircraft strengths are $(12,6,2)$ and receiver strengths are $(10,10)$. For nonempty aircraft and receiver sets, bipartite density divides the number of present aircraft–receiver pairs by the product of the two set sizes. Here it is $4/6$.

The projection

$$
\mathbf B\mathbf B^{\mathsf T}=
\begin{pmatrix}
2&1&1\\
1&1&0\\
1&0&1
\end{pmatrix}
$$

counts shared receivers off the diagonal. It does not establish aircraft-to-aircraft communication. Twenty receiver records need not equal twenty unique transmissions, because multiple receivers can record the same transmission. A known zero count is distinct from an unknown or unobserved count; neither establishes that no broadcast occurred. Unknown counts must not be silently converted into recorded zeros.

Sun (2021, Sections 1.5 and 20.2, pp. 19 and 148) describes periodic ADS-B broadcasts and networks of distributed receivers. Rahman et al. (2025, Sections 2–3, pp. 2–5) study reception limitations and model reception probability from received-message intervals. Reception counts depend on the opportunity to observe transmissions and on reception conditions, not solely on traffic. Neither source makes the fictional counts above empirical observations.

## 3.4 Laboratory

Run the following Python example. Report the degrees and strengths of the four airports, the degree distribution, and the directed and undirected counting conventions used. Then report the aircraft and receiver totals, explaining why the observation graph does not establish a direct aircraft-to-aircraft relation.

```python
edges=[('A','B',100),('A','C',200),('B','C',50),('C','D',300)]
k=dict.fromkeys('ABCD',0)
s=dict.fromkeys('ABCD',0)
for u,v,w in edges:
    for x in (u,v):
        k[x]+=1
        s[x]+=w
assert list(k.values())==[2,2,3,1]
assert list(s.values())==[300,150,550,300]
assert sum(k.values())==2*len(edges)
assert sum(s.values())==2*sum(w for _,_,w in edges)
M=[[8,4],[0,6],[2,0]]
B=[[int(x>0) for x in row] for row in M]
assert [sum(row) for row in B]==[2,1,1]
assert [sum(col) for col in zip(*B)]==[2,2]
assert sum(map(sum,M))==20
```
Given the declared vertex list and one record per distinct undirected nonloop edge, the endpoint accumulation uses expected $O(n+m)$ time and $O(n)$ additional space under constant-cost dictionary lookup. If repeated records are present, their compatible weights must first be combined by unordered endpoint pair without incrementing degree for each repetition. The bipartite matrix operations separately scan all entries, including zeros.

## Exercises

1. **Foundation.** Double all seat weights. Which metrics change?
2. **Calculation.** Remove edge $BC$ and recompute degrees, strengths and density.
3. **Interpretation.** Why do equal receiver strengths not imply equal reliability?
4. **Application.** Why distinguish airports and cities?
5. **Proof.** Prove that the sum of aircraft strengths equals the sum of receiver strengths for an arbitrary rectangular matrix of additive observation counts.

### Solutions

**1.** Strength doubles; degree and density remain unchanged when the edge set is held fixed.

**2.** Degrees $(2,1,2,1)$, strengths $(300,100,500,300)$, density $1/2$.

**3.** Equal recorded counts do not establish equal reception probabilities. The numbers of eligible transmissions and the observation conditions may differ. For example, ten recorded successes among twenty eligible transmissions gives a different observed fraction from ten among one hundred; the original exercise does not provide either denominator.

**4.** Guimerà et al. (2005, pp. 7794–7795) aggregate airports into cities. Such a change in vertex definition can change connectivity and centrality.

**5.** Both totals sum every matrix entry exactly once, first by rows and then by columns. Neither total necessarily counts unique transmissions.

## 3.5 Historical route-data exercise

Use the [Core7 count table](../data/openflights-core7-counts.csv), derived from the historical OpenFlights/Airline Route Mapper database (OpenFlights, n.d.). The [data guide](../data/README.md) specifies the source revision, filters and attribution. Compare out-strength in route-record units: BOS 25, JFK 31, ORD 29, DEN 24, SFO 32, LAX 41, SEA 28. Every out-degree is 6. Total directed out-strength is 210 records. Record multiplicity includes codeshares and is not seat capacity. A capacity analysis requires a separate dated source. The U.S. Bureau of Transportation Statistics (BTS, n.d.) T-100 Segment (US Carriers Only) table reports monthly nonstop segment statistics, with separate fields for available seats, transported passengers, scheduled departures and performed departures. For a capacity network, select a declared period, carrier coverage and service class, group by stable origin and destination airport identifiers, and sum the reported available-seat counts over the selected records. Keep direction and the monthly time basis explicit; do not multiply already aggregated seat counts by departures. The combined table omits the latest three months of released domestic data to align domestic and international coverage. This chapter does not include a T-100 extract or estimate seat capacity from OpenFlights record counts.

## Chapter synthesis

In a simple graph, degree counts distinct adjacent vertices (separately by direction in a directed graph), whereas strength measures the additive quantity assigned to their edges. Neither alone measures a vertex's role in connecting otherwise distant parts of a network. Chapter 4 introduces centrality measures that account for paths and brokerage.
