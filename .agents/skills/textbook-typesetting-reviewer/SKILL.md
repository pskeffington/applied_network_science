---
name: textbook-typesetting-reviewer
description: "Build and inspect the Applied Network Science textbook for publication, including Markdown math, Pandoc and XeLaTeX compilation, cover, figures, tables, accessibility and final PDF quality. Use for rendering regressions, print layout or release candidate inspection."
---

# Textbook Typesetting Reviewer

Read book/production/README.md, R03-HANDOFF.md and notation.md in book/production, plus the editorial release protocol. Verify current source commit and selected cover asset; do not change artwork without authorization.

1. Run python book/production/validate_release.py --proof --editorial, python machine/validate_index.py and python book/production/build.py --check --all. Record actual outputs. Static checks are not rendering acceptance.
2. Verify Pandoc, XeLaTeX, TeX format and SVG conversion dependencies. Use python book/production/build.py --all. Record exact tool versions, command, exit status, build log, PDF SHA-256 and page count. Report missing dependencies instead of substituting an unverified PDF.
3. Inspect actual GitHub equation rendering and every compiled PDF page: cover, author credit, contents, headings, equations, matrices, tables, figures, captions, references, page breaks, overflow, contrast and reading order. Keep text searchable and retain figure alt text in source; test PDF accessibility rather than claiming compliance by appearance.
4. Verify no internal review notes, draft labels, agent tasks, raw register IDs or repository navigation leak into the released manuscript. Preserve model assumptions and evidence boundaries.
5. Make targeted corrections in canonical Markdown, not a separate generated TeX manuscript. Rebuild and reinspect changed pages and affected pagination; reopen proof review if mathematics changes.
6. Release only after all gates and author approval. Generated outputs and logs remain separate from source; no claim of print-ready status without observed visual acceptance.

Output: build manifest, page-level defect ledger, corrected revision, evidence paths, unresolved blockers and release recommendation.
