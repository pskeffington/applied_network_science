# Chapter 5 — Weighted aviation networks

## Learning objectives
Construct weighted adjacency matrices, distinguish strength from degree, derive weighted graph identities, distinguish capacity from cost, and interpret route-record multiplicity without inferring traffic.

## 5.1 Empirical basis
Use the pinned OpenFlights historical source described in ../data/README.md. The worldwide analysis accepts nine-field rows with stops=0, numeric origin and destination airport IDs, and distinct endpoints. Of 67,663 source rows, 67,228 qualify; 435 are excluded. The directed graph contains 3,330 vertices and 37,273 distinct arcs. Codeshare records are retained. The source is historical, not a current schedule.

## 5.2 Weighted adjacency
Let w_ij count accepted source records from airport i to j and a_ij=1 when w_ij>0. Then W is a nonnegative directed matrix, k_i=sum_j a_ij, s_i=sum_j w_ij. Each accepted record contributes once to outgoing and incoming strength, so both network totals equal 67,228. Mean record multiplicity per distinct arc is 67228/37273 (approximately 1.804). This is a record count, not departures, unique operators, seats or passengers.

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
Matrix powers W^r sum products of edge weights over length-r walks, by the same induction as Chapter 1. These products count combinations of records across successive legs, not valid itineraries. For the empirical seven-airport subset, BOS->JFK has weight 4 and JFK->LAX has weight 8; that intermediate contributes 32 to (W^2)_BOS,LAX. Other intermediates contribute separately.

A shortest path minimizes sum of costs c_ij, not necessarily sum of strengths. Dijkstra's algorithm is appropriate for nonnegative additive costs. A reciprocal record weight c_ij=1/w_ij defines an illustrative preference for densely represented links, not travel time, fare or operational routing. Actual capacity weights require dated BTS T-100 segment data.

## 5.4 Weighted clustering
For a simple undirected weighted graph with positive strengths and degree k_i>=2, Barrat et al. (2004) define C_i^w = [1/(s_i(k_i-1))] sum_{j,h} [(w_ij+w_ih)/2] a_ij a_ih a_jh. The sum is over ordered neighbor pairs. If all present weights are equal, the numerator reduces to the constant weight times twice the triangle count, yielding ordinary clustering. For k_i<2 define zero by convention. For directed data an explicit symmetrization is required: use w_ij+w_ji for a declared combined-direction count, not an implicit assumption of reciprocity. Primary equation locator beyond Eq. (2) remains to be independently checked.

## 5.5 Aviation reception weights
A reception probability p_ij is dimensionless and conditional on an eligible transmission and receiver context. It cannot be estimated from observed message counts alone without a denominator or model. Rahman et al., sections 2–3 (DOI 10.59490/joas.2024.7895), provide the reception modeling context. Keep observation, transport and communication layers separate. A probability, capacity, latency and record count are not interchangeable weights.

## 5.6 Laboratory
Run the route-network laboratory in ../../laboratories/flight_routes/ against the pinned historical data. Reproduce vertex and edge totals, strength identities, directed density, and strongly connected components. Compare rankings by degree and record strength. Use the seven-airport subset for hand calculation.

## Exercises and answers
1. Find average outgoing records per destination at FRA and ATL: 497/239 and 915/217, respectively. Explain why neither is flight frequency.
2. For BOS->JFK->LAX, compute the contribution to the weighted two-hop walk sum: 32.
3. Explain why a high capacity should not automatically be treated as a large shortest-path cost.
4. Prove that uniform positive weights recover ordinary clustering: substitute w into numerator and s_i=k_i w into denominator.
5. Explain why the global graph and regional induced subgraph yield different degrees: only edges whose endpoints are retained count in the induced graph.

## Review status
Worldwide results computed in this development pass. Source checksum and independent Python replication pending. Historical route counts are not operational data; no current service or flight feasibility claims. Independent mathematical review pending.
