# Shared notation and authoring contract

| Symbol | Meaning |
|---|---|
| $G=(V,E)$ | Finite graph with declared edge semantics |
| $n,m$ | Vertex and edge counts |
| $\mathbf A$, $A_{ij}$ | Binary adjacency matrix and entry; rows are sources |
| $w_{ij}$ | Edge weight, with explicit units and interpretation |
| $\mathbf W$ | Weighted adjacency, entries $A_{ij}w_{ij}$ |
| $k_{\mathrm{in}},k_{\mathrm{out}}$ | Directed degree |
| $s_{\mathrm{in}},s_{\mathrm{out}}$ | Directed strength |
| $\mathbf D$ | Oriented vertex-by-edge incidence matrix |
| $\mathbf L$ | Undirected Laplacian |
| $\mathbf B$ | Rectangular binary observation incidence |
| $\mathbf M$ | Rectangular additive observation counts |
| $\rho$ | Density, denominator declared |
| $u\leadsto v$ | Reflexive directed reachability |
| $\phi$ | Vertex-to-component map |

Use bold uppercase matrices, scalar indexed entries, and roman descriptive subscripts. Distinguish airport aliases from matrix symbols. State finite/simple/directed/weighted assumptions before each result. Use Markdown inline dollar math and standalone double-dollar displays. Preserve manually numbered definitions and results until a dedicated migration verifies all cross-references. Do not mix physical capacity, path costs and observation counts. Keep original figure SVGs, captions and alt text. Use chapter-relative paths; production resolves them to repository-root paths. Every empirical example records provenance and scope.

The notation register is prospective: legacy expressions remain until chapter-level review.

GitHub renderer compatibility: avoid the rejected `\operatorname` and `\operatorname*` macros in equations. Use `\mathrm{diag}`, `\mathrm{Var}` and similar upright labels, or supported built-in operators. This is a rendering convention, not a change to the mathematical definitions. Use paired standalone `$$` lines for display equations.

Exercise and solution compatibility: use ordinary text for simple numerical fractions and isolated vertex names when mathematical typesetting adds no clarity. Keep display delimiters at column one, outside numbered-list indentation, with blank lines before and after each block. Use explicit bold solution numbers where a standalone equation is needed. Avoid raw less-than signs in display subscripts when an equivalent bounded summation is clearer. Preserve mathematical meaning and verify the rendered page separately.

For staged matrix recurrences, prefer a single entry subscript followed by a parenthesized stage argument, such as `R_{ij}(k)`, when adjacent superscripts and subscripts are corrupted by the Markdown renderer. Define the stage argument explicitly. Separate every display equation from following prose with a blank line.
