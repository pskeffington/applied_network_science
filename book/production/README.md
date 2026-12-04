# Textbook production (R03)

[Project home](../../README.md) · [Book resources](../README.md) · [Acceptance record](R03-HANDOFF.md) · [Artwork](../../artwork/README.md)

[Chapter-by-chapter publication review](publication-review.md) · [Mathematical validation record](../mathematical-validation.md)

Canonical text remains in ../chapters/. Generated TeX and PDF are build outputs, not separately maintained chapter manuscripts. The builder appends [the reader bibliography](../references.md) once after the selected chapters. It currently covers Chapters 1 and 2; expand it as subsequent chapter references are verified.

## Build
Install Python 3, Pandoc 3.x, and a TeX Live distribution with XeLaTeX, latexmk, the standard recommended/extra packages, and Inkscape (SVG conversion). From repository root:

```sh
python book/production/build.py --check
python book/production/build.py
python book/production/build.py --check --all
python book/production/build.py --all
```

The default commands are a three-chapter smoke check and PDF build. Add `--all` to include all ten chapters. `--check --all` checks one chapter heading per file, the bibliography heading, local Markdown link targets (including links with section fragments), and the cover path; it does not compile the PDF or validate that a section fragment exists. Output: `book/production/build/applied-network-science.pdf`. The build directory is ignored. The authoring contract and notation register apply to subsequent chapters.

The existing numbered Markdown statements are preserved as authored. Native theorem environments are provided for future controlled migration; do not automatically renumber or duplicate existing labels. The cover proof is a development asset, not print-approved artwork. The reviewed Chapter 1 and 2 citations resolve to the reader bibliography. Other chapter citations remain as authored until their individual crosswalks are reviewed. A build is successful only when the recorded command exits zero; see the [acceptance handoff](R03-HANDOFF.md) for the current static-check and PDF-build records.

## Acceptance
Record source commit, tool versions, exact command, exit status, PDF SHA-256, page count, unresolved references, overfull boxes and visual review of cover, equations, tables and figures. Computational laboratory tests remain a separate gate. See [R03 handoff](R03-HANDOFF.md).

The selected PDF cover raster is [`artwork/exports/cover-proof11.png`](../../artwork/exports/cover-proof11.png). Its relocation does not change the selected cover or its bytes. Proof 11 is the sole authoritative working cover; all proofs 12–17 are IN ERROR by author direction and ineligible for release. See [artwork disposition](../../artwork/design/manifest.json). Print acceptance remains open.

## Release workflow

Follow [proof dossier validation](PROOF-VALIDATION.md) and the [production editorial protocol](EDITORIAL-RELEASE.md). Run `python book/production/validate_release.py --proof --editorial` before release. This static gate reports stale proof pins and editorial residue; it does not certify mathematics, test execution or PDF rendering. Development builds remain available while the release gates are open.

Publication roles and execution instructions are in the [repository-local skills](../../.agents/skills/README.md). The author retains final approval.
