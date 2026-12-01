# Chapter 7 — Community structure in aviation networks

**Reader navigation:** [← Previous chapter](./06-probability-and-random-networks.md) · [Contents](../outline.md) · [Next chapter →](./08-spatial-and-temporal-networks.md)

Instructional draft; Chapters 1–6 prerequisites. Empirical basis: pinned OpenFlights regional17 and worldwide datasets in [the data register](../data/README.md). Finite local regression checks are recorded in [BOOK-R06](../../laboratories/flight_routes/BOOK-R06.md); they do not constitute a full empirical community-detection study.

## 7.1 Learning objectives
Distinguish connected components from communities; derive clustering and modularity; interpret geographic and institutional grouping; compare partitions under appropriate null models.

## 7.2 Local cohesion
Chapter 6 introduced null models for network structure. Communities ask whether connections concentrate within groups relative to a reference; connected components are defined by reachability alone.

**Definition 7.1 (Local clustering).** For a simple undirected graph, let $t_i$ count triangles containing vertex $i$. For $k_i\ge2$,

$$
C_i=\frac{2t_i}{k_i(k_i-1)}.
$$

Assign zero for smaller degree by declared convention. The denominator counts unordered neighbor pairs, each triangle closes one pair. Mean local clustering and global transitivity are distinct: transitivity is three times the total number of triangles divided by the number of centered connected triples. Symmetrize directed route edges by union only when explicitly studying undirected connectivity. Preserve the original digraph separately.

The historical core7 airport graph is complete, so its undirected clustering is one at every vertex. This is a hand-verifiable consequence of the previously recorded complete topology, not a new test. Such a deliberately selected hub sample cannot establish worldwide small-world structure.

## 7.3 Communities and modularity
**Definition 7.2 (Undirected modularity).** For a simple undirected graph with $m>0$ edges and community labels $g_i$,

$$
Q=\frac{1}{2m}\sum_{i,j}\left(A_{ij}-\frac{k_i k_j}{2m}\right)\mathbf 1\{g_i=g_j\}.
$$

The degree-product term is the conventional modularity null reference, not the exact expectation of every finite uniform simple graph with those degrees.

**Proposition 7.1 (Community-sum form).** Writing $l_c$ for the number of within-community edges and $d_c$ for summed degree,

$$
Q=\sum_c\left[\frac{l_c}{m}-\left(\frac{d_c}{2m}\right)^2\right].
$$

Derive by summing each term within blocks; internal adjacency contributes $2l_c$. A single block gives $Q=0$. Positive modularity indicates greater within-block connectivity than this reference, not necessarily geographic or causal explanation.

**Definition 7.3 (Directed modularity).** For a loopless directed graph with $m>0$ arcs,

$$
Q=\frac1m\sum_{i,j}\left(A_{ij}-\frac{k_{\mathrm{out}}(i)k_{\mathrm{in}}(j)}m\right)\mathbf 1\{g_i=g_j\}.
$$

The row-source convention is retained. For nonnegative weights replace degrees with strengths and $m$ with total weight, with the correct directed/undirected normalization.

## 7.4 Worked real-airport scenario
Consider a deliberately restricted, hypothetical undirected service graph on BOS, ACK, MVY, HYA, HNL, OGG, LIH, KOA. In each four-airport region use a triangle plus a pendant link: BOS-ACK, ACK-MVY, MVY-BOS, ACK-HYA; HNL-OGG, OGG-LIH, LIH-HNL, HNL-KOA. Add a single hypothetical BOS-HNL link. These are model edges, not an assertion of historical or current nonstop service. Each region has four internal edges and a degree sum of 9. The complete fixture has nine edges. The two-region partition therefore has modularity

$$
Q=2\left[\frac49-\left(\frac9{18}\right)^2\right]
=\frac7{18}.
$$

This illustrates the modularity calculation only. For the empirical exercise replace this graph with actual regional17 rows, including the mainland airports; do not transplant the hypothetical partition score.

## 7.5 Empirical aviation interpretation
Guimera et al. (2005), pp. 7794–7795, report that community structure is not reducible to geography and that high degree does not necessarily imply high betweenness. Their vertices are cities, not individual airports. Our regional17 includes a New England group, mainland hubs and Hawaiian airports; these are geographic labels for comparison, not detected communities. The worldwide source is a separate historical dataset.

**Definition 7.4 (Participation and within-module degree).** For an undirected vertex with $k_i>0$, let $k_{ic}$ count its connections to community $c$. Define

$$
P_i=1-\sum_c\left(\frac{k_{ic}}{k_i}\right)^2.
$$

$P_i=0$ when all connections lead to one community, whether or not it is the vertex's own community. For an isolated vertex the formula is undefined. Direction and weighting must be stated for extensions. The within-module degree score is

$$
z_i=\frac{k_{i,g_i}-\mu_{g_i}}{\sigma_{g_i}},
$$

where the mean and standard deviation describe within-module degrees in the vertex's own community. Declare the standard-deviation convention and report zero variance separately. A role score is not operational authority or passenger flow.

## 7.6 Algorithms and limitations
Explain greedy modularity optimization as repeated selection of a move or merge that increases modularity. Louvain alternates local improvement and aggregation; heuristic results depend on ordering and resolution. Compare multiple seeds and a degree-preserving null; report modularity, partition agreement and sensitivity to resolution. High modularity is not proof of a unique or objectively correct partition. The resolution limit and disconnected community issues motivate alternative methods; exact primary-source locators pending.

## 7.7 Laboratory and exercises
Further analysis: derive the declared union graph from regional17, compare geographic labels with algorithmic partitions, compare directed and undirected modularity with independent implementations, and document seeds and null models. Extend to the worldwide graph only after source reproduction and provenance checks.
### Exercises
1. **Foundation.** Prove that a single-block partition has modularity zero.
2. **Calculation.** For the first regional triangle plus pendant in section 7.4 before adding the interregion edge, compute clustering at BOS, ACK and HYA.
3. **Interpretation.** Explain why a connected graph may contain multiple communities.
4. **Calculation.** In the full fixture, compute participation for BOS and ACK using the two regional labels.
5. **Extension.** Explain why geographic groups are not empirical algorithm outputs.

### Solutions
**1.** In a single-block partition, the number of internal edges is the full edge count, and the degree sum is twice that count. Hence

$$
Q=\frac mm-\left(\frac{2m}{2m}\right)^2=0.
$$

**2.** BOS: 1; ACK: 1/3; HYA: 0 under the declared convention.

**3.** Reachability requires a path, not dense internal connections relative to a null model.

**4.** BOS has two internal neighbors and one external neighbor. ACK has three internal neighbors and no external neighbor. Their participation coefficients are

$$
\begin{aligned}
P_{\mathrm{BOS}}&=1-\left(\frac23\right)^2-\left(\frac13\right)^2
=\frac49,\\
P_{\mathrm{ACK}}&=1-1^2=0.
\end{aligned}
$$

**5.** Geographic labels are assigned externally; detection requires an explicit algorithm, objective and comparison.

## Chapter synthesis

Community structure compares observed connectivity with a declared reference. Geographic labels can inform that comparison, but do not determine its result. Chapter 8 introduces spatial distance and event time as additional attributes that constrain network interpretation.

## Review gate
Draft only. Finite synthetic regression checks, including modularity oracles, are recorded in [BOOK-R06](../../laboratories/flight_routes/BOOK-R06.md). Empirical partition values, community detection on the pinned route data, historical source locators, and independent review remain pending.

---

**Reader navigation:** [← Previous chapter](./06-probability-and-random-networks.md) · [Contents](../outline.md) · [Next chapter →](./08-spatial-and-temporal-networks.md)
