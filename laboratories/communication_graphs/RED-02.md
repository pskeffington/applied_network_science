# RED-02 — Weighted shortest-path-preserving vertex elimination

Status: REVIEW; local computational gate passed, independent proof review pending. Extends CG-04. Existing Arch Notebook docs/research/vector-ui-literature-matrix.md (main a1cca830de5324080e15aa06ec8f2dc710eba3c0) motivates hierarchical visualization and stable identities, but does not establish this theorem.

## Theorem
Let G be a finite directed graph with nonnegative real additive costs. Parallel edges can be replaced by their minimum cost and nonnegative self-loops discarded for distance queries. Absent edges have cost infinity; distance is reflexive (zero on diagonal). For any retained set B, eliminate V minus B in any order. At each eliminated h, update distinct remaining i,j with w'(i,j)=min(w(i,j),w(i,h)+w(h,j)), then delete h. For all u,v in B, the reduced distance equals the original distance.

Proof: for each finite original shortest distance there is a simple shortest path (nonnegative cycles can be removed). If it contains h, replace its two incident consecutive arcs with the new shortcut; cost cannot increase. Conversely every finite reduced arc has a witnessing original edge or two-edge walk of equal cost. Lift a reduced shortest path to an original walk of equal cost; original shortest distance is no greater. These arguments also preserve absence of paths, and diagonal distances remain zero. Induct over eliminated vertices. Order independence applies to distances, not the graph's computational workload. In fact, for the full unpruned recurrence, each final off-diagonal arc cost equals the minimum cost of a path whose internal vertices lie in the eliminated set; hence final arc costs and support are also order-independent for fixed B, though intermediate fill-in differs. The stronger arc-cost claim follows by the same decomposition/lifting argument with internal vertices restricted to the eliminated set.

## Fill-in
With disjoint predecessor and successor sets of sizes p,q and no existing shortcuts, edge change = pq-p-q. Generally count distinct missing non-self predecessor-successor arcs, then subtract incident arcs removed. Cost updates on existing arcs do not increase edge count. For p,q>=1, edge count decreases precisely when (p-1)(q-1)<1 in the special disjoint/no-existing-shortcut case. Local 3x3 fixture produces 9 shortcuts from 6 arcs. Reduced graph size and speedups are not guaranteed.

## Executed computational evidence
Run from laboratories/communication_graphs: python -m unittest -v test_weighted_reduce
Observed 4 tests in 1.527s, OK.
4096 loopless three-vertex directed graphs (six possible arcs, each absent or cost 0,1,3). All eight retained subsets and every eliminated-vertex permutation: 65536 reduction comparisons against independent full and reduced Floyd-Warshall distances (includes empty and singleton retained sets). 500 seeded graphs (seed 20261130, up to 14 vertices, random parallel arcs and loops), explicit 3x3 fill-in with zero costs, invalid-input tests. The stronger final-arc order invariance is analytically derived but not explicitly checked by this suite.
Implementation blob edc148ac2bfd9235e434cc791d9560ad50413f5b, commit 849d78ac2ee64894576aa1551475872a24f30c7f.
Test blob 18ca6e82b5bf42e38ddf28961659c189858bd23c, commit a95b59664d4483082a662f0908c5e95f01d32da1.
Both fetched and matched local git hash-object.

## Boundaries and next pass
Implementation uses exact nonnegative integer costs, not floating-point or arbitrary real costs. Does not retain witnesses, path multiplicities, original degree, temporal feasibility, capacities, provenance or centrality. Default order depends on set iteration; supply an explicit order for reproducibility. No independent review, CI, runtime/memory scaling or aviation deployment. Tests use assert in the oracle comparison; run without Python optimization. Next RED-03: prove hierarchical compositional reduction, preserve shortcut witness provenance, compare elimination ordering using peak intermediate edge count and candidate relaxation count. Integrate only after these gates. Floyd 1962 and graph contraction literature are relevant historical foundations; exact source crosswalk pending.
