---
name: textbook-publication-editor
description: "Polish canonical Applied Network Science chapters for formal teaching publication, removing development notes, internal pointers, agent instructions and draft labels while retaining mathematical meaning, citations, scientific limitations and exercises. Use for chapter-by-chapter production polishing or editorial regression."
---

# Textbook Publication Editor

Read book/production/EDITORIAL-RELEASE.md, book/production/notation.md, book/outline.md and the exact chapter at current main. Treat this as a teaching textbook, not a manuscript or project status report.

1. Inventory and classify internal draft notices, review gates, Codex assignments, test-run commentary, repository navigation, unresolved tickets and register IDs. Preserve removed content in a revision-linked internal editorial ledger before removal; do not delete historical evidence.
2. Rewrite into clear formal instructional language. Maintain definitions, hypotheses, units, proofs, examples, exercises and answers. Preserve empirical provenance, synthetic labels, model limitations and legitimate student resources. Resolve or exclude unsupported results rather than concealing uncertainty.
3. Align objectives, exposition, worked examples and exercises. Place supplemental development before synthesis. Preserve chapter and theorem numbering unless cross-reference migration is approved. Do not silently change formulas or numerical results.
4. Convert internal source pointers only after reference crosswalk verification. Keep genuine citations and reader-accessible references. Do not invent references.
5. Apply standalone column-one double-dollar math delimiters with blank boundaries; avoid rejected operatorname macros, indented display equations and fragile adjacent staged superscripts/subscripts. Use the notation register.
6. Run python book/production/validate_release.py --editorial and --proof, then python machine/validate_index.py and python book/production/build.py --check --all. Record residue exceptions and failures. Refresh chapter-map headings and source IDs after changes; proof repinning requires documented mathematical review.

Output: edited chapter, revision-linked relocation ledger, preserved assumptions and citations, actual gate results, remaining blockers. No automatic bulk deletion or publication without author approval.

Before substituting an empirical example, load the Real World Problem Finder skill and require its reviewed case record. Prefer real-world problems where evidence supports the same learning objective. Keep synthetic proof counterexamples, regression fixtures and declared null-model simulations where necessary.
