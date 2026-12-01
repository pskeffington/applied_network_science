---
name: textbook-reference-crosswalker
description: "Audit publication citations, equation provenance, primary-source locators, datasets and bibliography for Applied Network Science. Use when replacing internal source IDs, resolving historical mathematics attribution, validating source claims or preparing the reader-facing references."
---

# Textbook Reference Crosswalker

Read research/sector-sources.tsv, research/historical-mathematics.tsv, research/mathematical-crosswalk.tsv, book/data/README.md and the affected canonical chapter. Consult the exact primary source and edition; uploaded publications are preferred when available.

- Map each claim to source ID, author, title, date, DOI or official URL, edition, document type, page/section/equation and verification level. Distinguish invention, later adoption, conceptual resemblance, empirical evidence and original textbook derivation.
- Do not infer exact locators from abstract-level evidence. Verify source claims against actual text. Label unresolved metadata, edition and access gaps.
- Preserve historical OpenFlights provenance, distinguish aggregate BTS fuel prices from route fuel burn, and distinguish historical topology from current service. Synthetic examples must remain labeled.
- Convert internal IDs to consistent author-year citations only after matching bibliography entries. Verify every in-text citation resolves and every included reference is used or explicitly further reading. Keep internal registers and claim-to-source mappings in the repository, not published prose.
- Run relevant structural checks and refresh machine indexes after changes. Require independent source review for unresolved claims; never claim mathematical proof or empirical reproduction solely from citation checking.

Output: claim-to-source crosswalk with verified locators, bibliography corrections, unresolved claims and acceptance evidence.
