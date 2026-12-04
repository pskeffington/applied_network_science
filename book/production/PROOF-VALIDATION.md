# Proof dossier validation and revision protocol

Internal maintainer document. The canonical proof narrative remains [the mathematical validation record](../mathematical-validation.md). The [proof register](proof-register.json) maps reviewed result families to exact chapter blobs and section headings. It does not establish that every numbered theorem has an individual test.

## PV-01 — Pin and inventory (validator regression passed; full-repository execution pending)
Run from repository root: `python -m unittest discover -s book/production -p test_validate_release.py -v` and `python book/production/validate_release.py --proof`. The regression suite requires Git on PATH and uses isolated fixtures. See [BOOK-R09.1](publication-review.md#book-r091--release-validator-repair-2026-12-04) for the tested source and scope. Verify dossier and chapter blobs, unique stable IDs, section anchors, candidate test paths and all ten chapters. Never refresh a stale hash merely to silence a failure. Inspect the diff, classify formatting-only versus mathematical change, record reviewer, revision and justification; rederive changed results before updating status. For a changed dossier inspect all impacted entries. Keep historical evidence in Git.

## PV-02 — Independent proof and source crosswalk (ready)
Split result families into individual definitions, propositions, theorems, identities and numerical examples. Keep existing IDs stable; allocate new IDs for subdivisions. Record exact assumptions, conclusion, proof method, source ID and verified page/equation locator where applicable. Distinguish proof, dimensional check, numerical example, cited theorem and empirical assertion. Resolve strict versus weak Pareto dominance in Chapter 9. Clarify that the Chapter 2 serialized vertex-variable issue and the Warshall rendering issue are separate. For Chapter 10 Shannon/free-space/Little results distinguish theorem attribution from unit/arithmetic checks. Require independent reviewer and exact reviewed blob; leave unresolved items open.

## PV-03 — Computational crosswalk (ready, concurrent with PV-02)
For each candidate test file, inspect test methods and match actual assertions to the mathematical conclusion. Record exact test method, implementation and test blob, independent oracle or expected value, input fixture, command, Python version, exit code, counts and output evidence path. Do not infer proof from finite enumeration or a file link. Mark analytical-only results explicitly with rationale. Add adversarial/domain-boundary tests where missing. Keep existing regression outputs immutable. Run the existing suite from laboratories/flight_routes:
```sh
python -m unittest -v test_enriched test_route_labs test_weighted_null_labs test_spatial_temporal_labs test_optimization_labs test_multilayer_labs
```
A failed test reopens the affected proof/implementation review. Never update expected values simply to pass.

## PV-04 — Empirical and citation acceptance (dependent on data and source access)
Reproduce pinned dataset totals, identifiers, weights, rankings, and reported measures independently. Verify license and exact source locators. Publish only verified empirical results, or explicitly teach using labeled synthetic fixtures instead. Preserve acquisition gaps and limitations in the internal dossier; reader-facing uncertainty and assumptions remain in the text.

## PV-05 — Acceptance
Author approves after mathematical, source, computational and empirical gates are individually recorded. No single green static check substitutes for these gates. The validator is an integrity check only; it cannot prove equations or certify cited sources. Maintain concurrent-work safety: reread main, compare touched files, never force push, refresh machine indexes from the final tree.
