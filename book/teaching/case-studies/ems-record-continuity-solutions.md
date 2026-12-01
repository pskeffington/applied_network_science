# Instructor solutions: emergency medical information continuity

[Student laboratory](ems-record-continuity.md)

## Worked solutions

**1.** In vertex order A, B, C, D, E, the binary and count matrices are

$$
\mathbf A=
\begin{pmatrix}
0&1&0&0&0\\
0&0&1&0&0\\
0&0&0&1&0\\
0&0&0&0&1\\
0&0&0&0&0
\end{pmatrix}.
$$

$$
\mathbf C=
\begin{pmatrix}
0&102&0&0&0\\
0&0&105&0&0\\
0&0&0&85&0\\
0&0&0&0&80\\
0&0&0&0&0
\end{pmatrix}.
$$

**2.** Four directed arcs, density 4/20 = 0.2, and 10 reachable ordered distinct pairs: every earlier vertex reaches every later vertex. All five strongly connected components are singletons. The graph is acyclic.

**3.** An aggregate arc can be contributed by a different episode from another arc. Reachability in the union is not a guarantee of reachability in every member graph. Only 62 of 120 episodes contain all five recorded values.

**4.** Outgoing strengths are (102, 105, 85, 80, 0), incoming strengths (0, 102, 105, 85, 80). Both sum to 372. The row-normalized matrix equals the binary adjacency matrix, because there is only one possible positive entry in each nonterminal row. The last row is zero; the result is not a full stochastic matrix. Pair coverage retains the values 0.85, 0.875, 85/120 and 80/120 on the corresponding arcs. Other entries are zero.

**5.** Mean intervals are 529/102, 532/105, 445/85 and 358/80 seconds, approximately 5.186, 5.067, 5.235 and 4.475. Each has a different available-pair denominator. A sum of these means is not in general the complete-episode mean. The complete-episode endpoint difference is calculated separately from the 62 complete histories.

**6.** Complete-episode coverage is 62/120 = 51.67%. Pair coverage over all possible adjacent pairs is 372/480 = 77.5%. Incomplete episodes contribute 124 pairs and complete episodes 248. These are properties of simulated documentation, not clinical success or survival.

**7.** The original complete record graph has four consecutive interval weights: 6, 7, 3 and 6 seconds. Their sum is 22, equal to 16 minus (-6).

**8.** An acceptable answer identifies an actual fictional row group, shows its missing event explicitly, and does not create a shortcut. Recorded endpoints allow an endpoint difference but not allocation of that difference to missing adjacent intervals.

**9.** A summary vertex S stores B, C and D in order. The visible incoming and outgoing differences are 6 and 6 seconds, with the internal contribution 7+3 = 10 seconds stored separately. The original total is recovered as 6+10+6 = 22. The quotient drawing alone does not preserve the original vertex count or all individual edge weights. Metadata preserves the record evidence. This is loss-aware visual representation, not removal of services.

**10.** The declared constraints require two distinct endpoints and one internal summary vertex, so any feasible representation has at least three vertices. The construction A, S, E attains three; it is optimal for this representation problem only.

**11.** A conceptual service diagram must explicitly distinguish a service category from an event timestamp and a hypothetical information relation from a recorded temporal pair. The data provide no measured communications edges.

## Assessment (100 points)

| Criterion | Points |
|---|---:|
| Vertex definitions, original drawings and edge semantics | 15 |
| Binary/count matrices, reachability and density | 15 |
| Strength, conservation and normalization | 20 |
| Coverage, missingness and interval denominators | 15 |
| Episode-level temporal reasoning | 10 |
| Reduction, preservation and optimality argument | 15 |
| Typed relations, reproducibility and limitations | 10 |

Award credit for mathematically equivalent reasoning with explicitly stated conventions. Do not award interpretation credit for treating a missing record as a failed service or a synthetic count as clinical evidence. Require a clear record of any executed computational checks.

## Additional verified fixture calculations

Complete-episode endpoint differences sum to 1245 seconds across 62 fictional episodes (mean 20.080645). Example incomplete episode SYN-00008: [-4,0,2,null,9] seconds in vertex order, statuses ["recorded","recorded","recorded","not_applicable","recorded"]. These values were recalculated from the committed CSV.
