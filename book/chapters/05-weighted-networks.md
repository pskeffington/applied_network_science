# Chapter 5 — Weighted aviation networks

**Reader navigation:** [← Previous chapter](./04-centrality-and-aviation-hubs.md) · [Contents](../outline.md) · [Next chapter →](./06-probability-and-random-networks.md)

Prerequisites: Chapters 1–4. Chapter 4 established that centrality rankings depend on the chosen distance and edge semantics. This chapter separates additive weights from path costs before introducing weighted measures.

## Learning objectives
Construct weighted adjacency matrices, distinguish strength from degree, derive weighted graph identities, distinguish capacity from cost, and interpret route-record multiplicity without inferring traffic.

## 5.1 Empirical basis
Use the pinned OpenFlights historical source described in [dataset provenance](../data/README.md). The worldwide analysis accepts nine-field rows with stops=0, numeric origin and destination airport IDs, and distinct endpoints. Of 67,663 source rows, 67,228 qualify; 435 are excluded. The directed graph contains 3,330 vertices and 37,273 distinct arcs. Codeshare records are retained. The source is historical, not a current schedule.

## 5.2 Weighted adjacency
**Definition 5.1 (Weighted adjacency).** Let $w_{ij}$ count accepted source records from airport $i$ to $j$. In this count-based model, the binary adjacency entry is

$$
A_{ij}=
\begin{cases}
1,&w_{ij}>0,\\
0,&w_{ij}=0,
\end{cases}
\qquad W_{ij}=w_{ij}.
$$

 This threshold defines presence for positive record counts only; in general a present edge may have zero weight.

$$
k_{\mathrm{out}}(i)=\sum_j A_{ij},\qquad
s_{\mathrm{out}}(i)=\sum_j W_{ij}.
$$

Each accepted record contributes once to outgoing and incoming strength, so both network totals equal 67,228. Mean record multiplicity per distinct arc is 67,228 / 37,273 (approximately 1.804). This is a record count, not departures, unique operators, seats or passengers.

| Airport | Out-degree | Out-strength (records) |
|---|---:|---:|
| FRA | 239 | 497 |
| CDG | 237 | 524 |
| AMS | 232 | 453 |
| IST | 225 | 356 |
| ATL | 217 | 915 |
| ORD | 206 | 558 |

Frankfurt has more distinct destinations than Atlanta in this dataset, whereas Atlanta has greater record multiplicity. Barrat et al. (2004), p. 3748, Eq. (2), use available seats instead of record multiplicity. Their empirical measure is not reproduced by OpenFlights. DOI: 10.1073/pnas.0400087101.

## 5.3 Weighted walks and costs
**Theorem 5.1 (Weighted walk enumeration).** For a nonnegative weighted adjacency matrix, with zero entries for absent edges,

$$
(\mathbf W^r)_{ij}=
\sum_{v_0=i,\ v_r=j}\prod_{\ell=1}^{r}W_{v_{\ell-1},v_\ell},
\qquad r\ge1.
$$

The sum runs over all intermediate vertex sequences; nonedges contribute zero. The induction follows Chapter 1 by replacing each binary adjacency entry with its weight. These products count combinations of records across successive legs, not valid itineraries. For the empirical seven-airport subset, BOS to JFK has weight 4 and JFK to LAX has weight 8. The corresponding intermediate-vertex contribution to the weighted two-hop sum is

$$
W_{\mathrm{BOS},\mathrm{JFK}}
W_{\mathrm{JFK},\mathrm{LAX}}=4\times 8=32.
$$

Other intermediates contribute separately to $(\mathbf W^2)_{\mathrm{BOS},\mathrm{LAX}}$.

A shortest path minimizes the sum of edge costs $c_{ij}$, not necessarily the sum of strengths. Dijkstra's algorithm is appropriate for nonnegative additive costs. A reciprocal record weight $c_{ij}=1/w_{ij}$ for positive weights defines an illustrative preference for densely represented links, not travel time, fare or operational routing. Actual capacity weights require dated BTS T-100 segment data.

## 5.4 Weighted clustering
**Definition 5.2 (Barrat weighted clustering).** For a simple undirected graph with nonnegative symmetric weights, positive strength $s_i$ and degree $k_i\ge2$, Barrat et al. (2004) define

$$
C_i^w=\frac{1}{s_i(k_i-1)}
\sum_{j,h}\frac{w_{ij}+w_{ih}}{2}
A_{ij}A_{ih}A_{jh}.
$$

The sum is over ordered neighbor pairs. If all present weights are equal, the numerator reduces to the constant weight times twice the triangle count, yielding ordinary clustering. For degree below two, define $C_i^w=0$ by convention. For directed data an explicit symmetrization is required: use $w_{ij}+w_{ji}$ for a declared combined-direction count, not an implicit assumption of reciprocity. When degree is at least two but strength is zero, the formula is undefined; report that case separately. Primary equation locator beyond Eq. (2) remains to be independently checked.

**Worked example 5.1.** Reuse the Chapter 3 undirected fixture at BOS: JFK and ORD are its two neighbors and are adjacent to each other. The ordered neighbor pairs contribute (100 + 200)/2 twice. The denominator is 300(2 − 1) = 300, so weighted clustering equals one:

$$
C_{\mathrm{BOS}}^w=\frac{2(100+200)/2}{300(2-1)}=1.
$$

 At ORD, only BOS and JFK are adjacent among its three neighbors. Their incident weights are 200 and 50, giving a numerator of 250 and denominator 550(3 − 1) = 1100.

$$
C_{\mathrm{ORD}}^w=\frac{250}{1100}=\frac{5}{22},
\qquad C_{\mathrm{ORD}}=\frac{1}{3}.
$$

 Both quantify the same triangle structure with different emphasis.

## 5.5 Aviation reception weights
A reception probability $p_{ij}$ is dimensionless and conditional on an eligible transmission and receiver context. It cannot be estimated from observed message counts alone without a denominator or model. Rahman et al., sections 2–3 (DOI 10.59490/joas.2024.7895), provide the reception modeling context. Keep observation, transport and communication layers separate. A probability, capacity, latency and record count are not interchangeable weights.

## 5.6 Laboratory
Run the [route-network laboratory](../../laboratories/flight_routes/README.md) against the pinned historical data. Reproduce vertex and edge totals, strength identities, directed density, and strongly connected components. Compare rankings by degree and record strength. Use the seven-airport subset for hand calculation.

## Exercises and answers
**1.** Find average outgoing records per destination at FRA and ATL: 497/239 and 915/217, respectively. Explain why neither is flight frequency.

**2.** For BOS to JFK to LAX, compute the contribution to the weighted two-hop walk sum: 32.

**3.** Explain why a high capacity should not automatically be treated as a large shortest-path cost.

**4.** Prove that uniform positive weights recover ordinary clustering. Substitute the common weight $w>0$ and the strength identity $s_i=k_iw$ into the weighted clustering formula:

$$
C_i^w=
\frac{w\sum_{j,h}A_{ij}A_{ih}A_{jh}}{k_iw(k_i-1)}
=\frac{\sum_{j,h}A_{ij}A_{ih}A_{jh}}{k_i(k_i-1)}
=C_i.
$$

This applies for degree at least two. Below that threshold, both coefficients are zero by convention.

**5.** Explain why the global graph and regional induced subgraph yield different degrees: only edges whose endpoints are retained count in the induced graph.

## Chapter synthesis

A weighted graph describes an explicitly defined quantity on its edges. Record multiplicity, available seats, costs and reception probabilities have distinct meanings and mathematical roles. Chapter 6 introduces distributions over graph structure and models the uncertainty of recording transmissions.

## Review status
Worldwide results computed in this development pass. Source checksum and independent Python replication pending. Historical route counts are not operational data; no current service or flight feasibility claims. Independent mathematical review pending.

---

**Reader navigation:** [← Previous chapter](./04-centrality-and-aviation-hubs.md) · [Contents](../outline.md) · [Next chapter →](./06-probability-and-random-networks.md)
