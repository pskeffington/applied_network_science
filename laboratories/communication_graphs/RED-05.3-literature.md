# RED-05.3 — Literature alignment and separator reduction

Status: literature identity/abstract pass and analytical derivation; no new computational execution. Bibliography H025–H039 in research/historical-mathematics.tsv. Full-text locators and correction/retraction review pending. No claim of mathematical novelty.

## Crosswalk
- RED-02 min-plus recurrence: H025 Floyd; H033 contraction hierarchies. Full unpruned terminal elimination differs from witness-pruned CH.
- RED-03 composition and RED-04 witness DAG: H033/H036 hierarchy and customization are related; exact source-level witness comparison pending.
- RED-05 ordering: H027/H028/H030 elimination/minimum fill; H031 approximate minimum degree. Directed minimum fill is not automatically identical to peak live edge count or lexicographic peak/work. No complexity transfer without reduction proof.
- RED-05.2 subset DP: H032/H034 exact treewidth and minimum-fill algorithms provide relevant alternatives. H032 O(1.8899^n) and H034 polynomial-space O*(2.9512^n) apply to their stated problems, not our objective.
- RED-06 separator hierarchy: H026/H029/H036 nested dissection. H035/H037 terminal-preserving minors impose different graph constraints from arbitrary shortcut insertion. H038 directed preservers/hopsets and H039 CCH survey (arXiv version, publication status pending) extend contemporary research.

## Separator proposition
Let V=A disjoint-union S disjoint-union B, with no A-B arcs in either direction. Retain S. For every eliminated vertex in A, all current neighbors lie in A union S, so elimination never creates an A-B arc. Induction proves separation persists. Reduce the induced graphs on A union S and B union S independently to S and merge their off-diagonal costs by minimum (including original S-S edges). Every resulting finite shortcut is a path in the original graph whose interior is outside S; conversely any simple path between distinct S endpoints with interior outside S must remain in A or B (or be a direct arc). Thus the merged support and costs equal direct unpruned R_S(G). Reflexive distance zero is implicit. Preserve witness namespaces and original record IDs when merging. Nonnegative additive costs, finite graph, fixed presence, no pruning. This is an original instructional derivation of an established style of decomposition, not a novelty claim. No bound on separator selection, total fill or runtime follows automatically.

## Next gate
RED-06.1: implement independent induced-subgraph reductions with minimum merge and persistent witnesses; verify exact shortcut support, costs and witnesses against direct elimination and independent restricted-path oracle. Test empty separators, disconnected graphs, directed one-way arcs, zero costs, ties, and invalid separators. Compare nested dissection, minimum-relaxations and exact subset DP on seeded fixtures. Measure wall time, peak memory and witness storage separately. RED-05.3 adversarial ratios and peak-only counterexample search remain pending. Do not infer aviation deployment from published road routing or sparse matrix experiments.
