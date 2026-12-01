# Chapter 7 — Community structure in aviation networks

Instructional draft; Chapters 1–6 prerequisites. Empirical basis: pinned OpenFlights regional17 and worldwide datasets in ../data/. All computations and tests deferred to Codex.

## 7.1 Learning objectives
Distinguish connected components from communities; derive clustering and modularity; interpret geographic and institutional grouping; compare partitions under appropriate null models.

## 7.2 Local cohesion
For a simple undirected graph, let t_i count triangles containing vertex i. For k_i>=2 the local clustering coefficient is C_i=2t_i/[k_i(k_i-1)], with zero for smaller degree by declared convention. The denominator counts unordered neighbor pairs, each triangle closes one pair. Mean local clustering and global transitivity are distinct: transitivity is 3 times total triangles divided by the number of centered connected triples. Symmetrize directed route edges by union only when explicitly studying undirected connectivity. Preserve the original digraph separately.

The historical core7 airport graph is complete, so its undirected clustering is one at every vertex. This is a hand-verifiable consequence of the previously recorded complete topology, not a new test. Such a deliberately selected hub sample cannot establish worldwide small-world structure.

## 7.3 Communities and modularity
For a simple undirected graph with m>0 edges and community labels g_i, define Q=(1/(2m)) sum_ij [A_ij-k_i k_j/(2m)] I(g_i=g_j). The reference term is the expected adjacency under a degree-based stub pairing model (allowing loops and multiplicity in the reference). Writing l_c for within-community edges and d_c for summed degree, Q=sum_c [l_c/m-(d_c/(2m))^2]. Derive by summing each term within blocks; internal adjacency contributes 2l_c. A single block gives Q=0. Positive Q indicates greater within-block connectivity than this reference, not necessarily geographic or causal explanation.

For directed graphs use Q=(1/m) sum_ij [A_ij-k_i^out k_j^in/m] I(g_i=g_j); the row-source convention is retained. For nonnegative weights replace degrees with strengths and m with total weight, with the correct directed/undirected normalization.

## 7.4 Worked real-airport scenario
Consider a deliberately restricted, hypothetical undirected service graph on BOS, ACK, MVY, HYA, HNL, OGG, LIH, KOA. In each four-airport region use a triangle plus a pendant link: BOS-ACK, ACK-MVY, MVY-BOS, ACK-HYA; HNL-OGG, OGG-LIH, LIH-HNL, HNL-KOA. Add a single hypothetical BOS-HNL link. These are model edges, not an assertion of historical or current nonstop service. Each region has four internal edges, degree sum 9, and m=9. The two-region partition has Q=2[4/9-(9/18)^2]=7/18. This illustrates the modularity calculation only. For the empirical exercise replace this graph with actual regional17 rows, including the mainland airports; do not transplant the hypothetical partition score.

## 7.5 Empirical aviation interpretation
Guimera et al. (2005), pp. 7794–7795, report that community structure is not reducible to geography and that high degree does not necessarily imply high betweenness. Their vertices are cities, not individual airports. Our regional17 includes a New England group, mainland hubs and Hawaiian airports; these are geographic labels for comparison, not detected communities. The worldwide source is a separate historical dataset.

For each vertex, define participation P_i=1-sum_c(k_ic/k_i)^2 for k_i>0, where k_ic counts incident connections to community c. P_i=0 when all connections remain in one community. Direction and weighting must be stated. For within-module degree z_i=(k_i,g_i-mean_c)/sd_c, declare zero-variance handling. A role score is not operational authority or passenger flow.

## 7.6 Algorithms and limitations
Explain greedy modularity optimization as repeated selection of a move or merge that increases Q. Louvain alternates local improvement and aggregation; heuristic results depend on ordering and resolution. Compare multiple seeds and a degree-preserving null; report modularity, partition agreement and sensitivity to resolution. High modularity is not proof of a unique or objectively correct partition. The resolution limit and disconnected community issues motivate alternative methods; exact primary-source locators pending.

## 7.7 Laboratory and exercises
Codex: derive union graph from regional17, compare geographic labels with algorithmic partitions, reproduce hand example, compare directed and undirected modularity with independent implementations, document seeds and null models. Extend to worldwide graph only after provenance checks.
Exercises: prove single-block Q=0; compute clustering of a triangle and a pendant vertex (1 and 0); explain why a connected graph may contain multiple communities; explain why high participation differs from degree; explain why geographic groups are not empirical algorithm outputs. Answers follow from sections 7.2–7.6.

## Review gate
Draft only. No tests or community detection executed. Empirical partition values and historical source locators pending.
