# Cover artwork

[Project home](../README.md) · [Production artwork](production/README.md) · [Geographic control](geography/README.md) · [Authoritative SVG proof 11](production/cover-proof11.svg) · [Proof disposition and layer manifest](design/manifest.json)

## Author decision — 2026-12-01

**Proof 11 is the sole authoritative working master. Every subsequent cover proof (12–17) is IN ERROR.** These rejected files are preserved as historical evidence, not alternatives, candidates, or bases for future artwork. Do not delete or overwrite the selected SVG or its raster. Any new cover revision must begin from proof 11, maintain independent editable layers, and receive explicit author review before selection.

The [original rendering](references/Signals%20Over%20California.png) is a visual reference, not a master. The authoritative 1800 × 2700 (2:3) cover consists of the self-contained SVG with 16 named Inkscape layers. The California outline and BEALE AFB annotation remain locked together. The aircraft, atmospheric elements, analytical insets, decorative synthetic networks, and typography remain separate groups. Numeric layer IDs (including 10 and 11) are independent of cover proof numbers.

## Proof status

| Proof | Disposition |
|---|---|
| 06–10 | Historical raster proofs; not selected |
| 11 | AUTHORITATIVE WORKING BASELINE; selected SVG and raster; print approval pending |
| 12 | **IN ERROR** — rejected, historical only |
| 13 | **IN ERROR** — rejected, historical only |
| 14 | **IN ERROR** — rejected, historical only |
| 15 | **IN ERROR** — rejected, historical only |
| 16 | **IN ERROR** — rejected, historical only |
| 17 | **IN ERROR** — rejected, historical only |

[Design manifest](design/manifest.json) records each rejected proof's SVG, builder, evidence blob and rejected layer sources, as well as the exact selected proof 11 stack. The old loose-layer composition is not a reconstruction of proof 11. Rejected assets remain byte-preserved, and historical evidence describes development work only; it confers no acceptance.

## Source and modeling boundary

The source history, design provenance and geographic controls remain recorded in [reference layout](design/reference-layout.md) and [production evidence](production/proof11-evidence.json). Beale/U-2 context: https://www.beale.af.mil/Information/Fact-Sheets/Display/Article/279933/beales-history-past-to-present/ and https://www.beale.af.mil/Information/Fact-Sheets/Display/Article/279932/9th-reconnaissance-wing/. Public U-2S proportions: https://www.af.mil/About-Us/Fact-Sheets/Display/Article/104560/u-2stu-2s/ (105 ft span, 63 ft length). California geographic source: https://www.census.gov/geographies/mapping-files/2024/geo/carto-boundary-file.html. Use public city-scale geography only. Network links and analytical models are illustrative, not operational or empirical. No specific flight or airframe is depicted.

Next acceptance gate: inspect the proof 11 layer stack and render from that master, check typography, geographic lock and raster output, then request author approval. No new print acceptance or artwork change is claimed by this disposition correction.

## README motion edition

The [display-only motion candidate](display/cover-proof11-motion.svg) is derived directly from the pinned proof 11 master. Six restrained signal packets travel on existing illustrative weighted-graph edges, the synthetic trace, valley curves and foreground mesh. The original master remains byte-preserved. Both display derivatives replace the visible map callout with GOLDEN COAST FLIGHTS at the unchanged marker and text anchor. Removing motion groups and style and reversing the three label substitutions reconstructs the original source. The 24-second common loop does not move the aircraft, map, title or analytical values. No live data, external resources, geographic links or rejected proofs are introduced. The README uses the [corrected static derivative](display/cover-proof11-static.svg) for reduced-motion preference and fallback. Historical proof 11 and provenance remain unchanged. Regenerate with `node artwork/display/generate.mjs` or verify with `node artwork/display/generate.mjs --check`. This is not a new numbered proof or print master. The composition received author approval subject to the label correction on 2026-12-04. Recheck the corrected display before publication.
