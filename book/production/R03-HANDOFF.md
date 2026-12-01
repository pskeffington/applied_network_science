# R03 — Production acceptance

Status: REVIEW; source scaffold only, execution pending.

1. Run the static check and build commands from repository root.
2. Record Python, Pandoc, Inkscape and XeLaTeX versions.
3. Confirm all three chapter headings occur exactly once, contents links work, figures render, equation delimiters are interpreted, tables fit, and author/cover appear.
4. Inspect the TeX log for errors, missing references and overfull boxes; render and visually inspect every page.
5. Record PDF checksum, page count and evidence in a dated acceptance record. Do not commit generated PDF unless explicitly selected for release.
6. Repeat with --all after chapter refinement. Keep independent mathematical and computational validation separate.

On failure preserve canonical Markdown, record exact command and error, and repair only the production adapter unless an authoring defect requires a chapter edit.
