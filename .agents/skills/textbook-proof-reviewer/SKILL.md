---
name: textbook-proof-reviewer
description: "Review and validate mathematical statements, proofs, numerical examples and computational oracles in the Applied Network Science textbook. Use for dossier findings, theorem-to-test crosswalks, stale proof pins, mathematical regressions and proof corrections."
---

# Textbook Proof Reviewer

Read book/mathematical-validation.md, book/production/proof-register.json and book/production/PROOF-VALIDATION.md. Pin current source and compare each affected result with its actual chapter section.

- Separate definitions, analytical proofs, cited theorem applications, dimensional checks, numerical fixtures and empirical claims. State domain, units, hypotheses and conclusion. Split result-family entries into stable theorem-level IDs where necessary; never silently replace existing IDs.
- Re-derive or construct counterexamples independently. Check edge direction, weight meaning, normalizations, zero denominators, degenerate cases, independence, temporal ordering and feasible-set conditions. Resolve strict versus weak Pareto dominance; distinguish the two Chapter 2 notation issues; keep Chapter 10 dimensional checks separate from source-theorem proof.
- Inspect actual test assertions before mapping a test method. Record implementation/test blob, fixture, independent oracle, exact command, Python version, exit status, counts and evidence path. Finite tests do not prove a universal theorem.
- Run from repository root: python book/production/validate_release.py --proof. Run relevant laboratory tests from their own directories; consult the protocol for the full flight-route command. Record failures instead of changing expected values to hide defects.
- Never repin stale records without inspecting changes and documenting justification. Preserve concurrent test evidence; do not certify literature, empirical data or rendering from a proof check.

Output: proof ID, source revision, assumptions, derivation or counterexample, severity, test evidence, correction and acceptance decision. Mark independent review pending if independence was not established.
