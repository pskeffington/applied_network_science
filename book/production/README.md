# Textbook production (R03)

Canonical text remains in ../chapters/. Generated TeX and PDF are build outputs, not separately maintained chapter manuscripts.

## Build
Install Python 3, Pandoc 3.x, and a TeX Live distribution with XeLaTeX, latexmk, the standard recommended/extra packages, and Inkscape (SVG conversion). From repository root:

```sh
python book/production/build.py --check
python book/production/build.py
```

The builder stages the first three chapters by default. Use --all for the ten-chapter development proof. Output: book/production/build/applied-network-science.pdf. The build directory is ignored. The authoring contract and notation register apply to subsequent chapters.

The existing numbered Markdown statements are preserved as authored. Native theorem environments are provided for future controlled migration; do not automatically renumber or duplicate existing labels. The cover proof is a development asset, not print-approved artwork. Source citations remain as authored until the bibliography crosswalk is reviewed. No claim of a successful build until a local execution record exists.

## Acceptance
Record source commit, tool versions, exact command, exit status, PDF SHA-256, page count, unresolved references, overfull boxes and visual review of cover, equations, tables and figures. Computational laboratory tests remain a separate gate. See [R03 handoff](R03-HANDOFF.md).
