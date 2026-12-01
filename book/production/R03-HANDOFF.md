# R03 — Production acceptance

Status: REVIEW. The ten-chapter static source check passed on 2026-11-30. A full PDF build was attempted and is blocked by the local TeX/SVG toolchain; page review remains pending.

1. Run the static check and build commands from repository root.
2. Record Python, Pandoc, Inkscape and XeLaTeX versions.
3. Confirm all chapter headings occur exactly once (three in the default smoke-test build or ten with `--all`), contents links work, figures render, equation delimiters are interpreted, tables fit, and author/cover appear.
4. Inspect the TeX log for errors, missing references and overfull boxes; render and visually inspect every page.
5. Record PDF checksum, page count and evidence in a dated acceptance record. Do not commit generated PDF unless explicitly selected for release.
6. Repeat with --all after chapter refinement. Keep independent mathematical and computational validation separate.

Static navigation record: `python book/production/build.py --check --all` passed for all ten chapter files after chapter-fragment handling was corrected. This checks one chapter heading per file, relative Markdown link targets, and the cover path. It does not compile TeX or verify that heading fragments resolve in the PDF.

Full-build attempt — 2026-11-30: `python book/production/build.py --all` exited 1. Tool versions: Pandoc 3.1.11.1; XeTeX 3.141592653-2.6-0.999996 (TeX Live 2025/dev/Debian); Inkscape 1.4. Pandoc warned that `rsvg-convert` is missing for the three SVG figures. XeTeX then failed because `xelatex.fmt` is not installed (`I can't find the format file 'xelatex.fmt'`). No PDF was produced or accepted. The staged ten-chapter Markdown has SHA-256 `835cf4d887dd3591f3ba94044f9e3eb351cf4bdf0b1382825f6a2ca063e0588e`.

On failure preserve canonical Markdown, record exact command and error, and repair only the production adapter unless an authoring defect requires a chapter edit.
