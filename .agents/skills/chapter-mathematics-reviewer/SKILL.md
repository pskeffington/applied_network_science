---
name: chapter-mathematics-reviewer
description: "Validate every mathematical result in one Applied Network Science textbook chapter, section by section, with explicit assumptions, independent derivations or counterexamples, and reproducible computational cross-checks. Use for chapter-by-chapter mathematical validation, proof dossiers, mathematical publication gates, or review of equations, examples, algorithms and claims in the book."
---

# Chapter Mathematics Reviewer

Review one canonical chapter per pass. Read root `AGENTS.md`, `book/mathematical-validation.md`, `book/production/proof-register.json`, `book/production/PROOF-VALIDATION.md`, the exact chapter, its mapped laboratory and tests, and relevant model/data contracts and source registers. Pin the chapter and evidence to the current commit before analysis.

## Section-by-section review

1. Follow the chapter's actual section order. Inventory every definition, assumption, proposition, theorem, proof, identity, algorithm, displayed equation, worked calculation, exercise answer, dimensional claim and empirical/statistical assertion. Include equations embedded in prose and captions. Do not treat a proof-register family or a passing test as an exhaustive inventory.
2. For each item, record its exact section and source lines or stable heading, result type, symbols and domains, units, graph/edge semantics, hypotheses, conclusion, and dependencies on earlier definitions. Flag undefined symbols, unstated restrictions, ambiguous quantifiers, inconsistent notation, and claims that exceed the assumptions.
3. Independently re-derive each mathematical conclusion from its stated hypotheses. Show enough intermediate steps for a reader to audit the result. Check algebra, combinatorial counting, directionality, normalization, dimensions, boundary and degenerate cases, existence, uniqueness, and strict-versus-weak inequalities where relevant. Construct a minimal counterexample for any suspected false or overbroad claim.
4. Recompute every numerical example independently from its stated inputs, preserving units and rounding. For algorithms, trace a small input by hand and check invariants, termination conditions, and edge cases. Keep empirical observations, estimates, hypothetical values, simulations, and synthetic fixtures distinct.
5. Cross-check computational evidence by reading the actual assertions and fixtures. Map each test to exactly the conclusion it checks; record implementation/test paths and blob IDs, command, runtime, exit code, counts and output evidence. State explicitly that finite tests support examples or implementation behavior but do not establish a universal theorem.
6. Check citations for claims that depend on an external theorem, definition or empirical source. Hand off source locator and bibliography work to `textbook-reference-crosswalker`; do not substitute citation matching for a proof.

## Git evidence and acceptance

- Write results to the internal mathematical validation dossier and proof register, not reader-facing chapter text. Preserve prior evidence and stable proof IDs; add specific result IDs where a family entry is too broad. Never repin a stale record without inspecting and documenting the source change.
- For each item record: result ID or provisional ID, chapter/section, exact source revision, assumptions, independent derivation or counterexample, computational cross-check (if applicable), severity, correction or action, reviewer independence, status, and unresolved gaps.
- Use `PROVED` only for a complete derivation under explicit hypotheses; use `COUNTEREXAMPLE` for a demonstrated false claim; use `CHECKED` only for arithmetic, dimensions, structural consistency or bounded computational evidence; use `SOURCE-PENDING`, `DATA-PENDING` or `REVIEW-PENDING` for unresolved dependencies. A successful validator is an integrity check, not proof.
- Make targeted corrections only when the derivation supports them. Reopen editorial review when mathematical wording changes. Preserve historical tests and rejected evidence; do not alter expected values merely to obtain a pass.
- Run relevant existing tests and the repository proof validator when the pass changes or validates those artifacts. Record exact observed output, including failures. Refresh machine indexes after path, heading or citation-ID changes; run `python machine/validate_index.py` and `python book/production/build.py --check --all` for affected publication changes. Keep full PDF rendering acceptance separate.
- Hand off an accepted mathematical pass to the publication editor, reference crosswalker and typesetting reviewer as applicable. A mathematical pass alone does not establish empirical validity, citation completeness, editorial readiness, typesetting quality or release approval.

## Pass report

Report the single chapter and revision reviewed, sections covered, results inventoried, proofs/counterexamples completed, exact commands and outputs, files changed, unresolved blockers, acceptance status and next ready chapter/pass. Do not imply independent review unless another reviewer actually performed it.
