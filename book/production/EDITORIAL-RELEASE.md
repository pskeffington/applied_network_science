# Production editorial protocol

Internal instructions, not textbook content. Objective: deliver a formal ten-chapter teaching book, with a reproducible manuscript, clean reader-facing narrative, and separate internal evidence. The author approves release. Do not delete proof records, source registers, tests, provenance, caveats or historical Git evidence.

## EP-01 — Classify and relocate internal material (ready)
Review each canonical chapter sentence by sentence. Move review status/gate sections, draft labels, Codex/agent assignments, future work tickets, implementation status, test-run commentary, register identifiers and repository navigation into the internal production ledger or appropriate instructor resources. Preserve the original text and section origin in a revision-linked change log before removal. Remove repetitive engineering disclaimers only when the substantive scientific qualification is retained. Do not remove model domains, units, synthetic labels, provenance, uncertainty, citations, safety limitations, exercises or answers. Rewrite actionable laboratory work as student-facing exercises with inputs and deliverables. If a promised empirical example is not validated, hold it back or use a clearly labeled synthetic exercise; never present a planned result as measured.

## EP-02 — Polish instructional sequence (depends on EP-01)
Keep chapter and theorem numbering stable unless a cross-reference migration is explicitly approved. Place supplementary sections before chapter synthesis; align objectives, definitions, proofs, worked examples, exercises and solutions. Replace development-oriented wording with formal instructional prose. Convert internal source IDs to verified reader-facing author-year references without deleting attribution. Keep citations and bibliography consistent. Replace links to internal logs and raw work queues with conventional citations or reader-accessible supplementary material. Retain legitimate external source URLs and student-facing code resources where pedagogically useful.

## EP-03 — Validate mathematical and editorial changes (depends on PV-02/03 and EP-02)
Run `python book/production/validate_release.py --proof --editorial`. The editorial scanner is deliberately conservative and reports candidate residue, not automatic deletion. Review every flag and document any justified exception. Verify equation delimiters, no raw renderer-rejected macros, notation consistency, cross-references, figure captions, alt text, chapter headings and references. Review all chapter changes against the pinned proof register; update pins only after documented review. Run `python machine/validate_index.py` and `python book/production/build.py --check --all`. Refresh chapter-map section/ID fields when headings or source identifiers change. Record actual command output.

## EP-04 — Typeset and inspect (depends on EP-03)
Use the existing Pandoc/XeLaTeX pipeline with a working TeX format and SVG conversion dependencies. Build all chapters; record commit, tool versions, exit status, PDF hash and page count. Verify actual GitHub rendering, title and author credit, cover, table of contents, citations, equations, figures, tables, typography, page breaks and accessibility. Resolve missing references and unacceptable overflow. Do not call a development PDF print-ready. Keep build artifacts separate from canonical sources.

## EP-05 — Release acceptance
Require author approval, independent proof review, relevant test evidence, source/data acceptance for included claims, clean editorial scan (or reviewed exceptions), and page-by-page PDF inspection. Publish a versioned release with a reproducibility manifest. Do not distribute internal notes as textbook chapters. Archive the internal dossier separately from the reader-facing edition. No release until all required gates pass.

## Decision record
The current chapters remain the canonical draft until EP-01/02 are executed. No bulk regex deletion is authorized by this protocol. The first implementation provides a static reporting gate and proof register; substantive editing and rendered acceptance remain distinct tasks.

## Empirical replacement workstream (parallel with EP-01/02)

Use the [Real World Problem Finder](../../.agents/skills/real-world-problem-finder/SKILL.md) to inventory synthetic teaching examples and replace them with suitable acquired, licensed and independently reproduced empirical cases. Verify the same learning objective, data grain, units, time scope, provenance, solution and student reproducibility. Preserve synthetic mathematical counterexamples, test oracles and counterfactual models where they serve a separate purpose. Unverified candidates remain internal; no invented empirical result may enter the manuscript.
