# Production artwork — proof 11 only

[Project home](../../README.md) · [Artwork index](../README.md) · [Working master](cover-proof11.svg) · [Selected raster](../exports/cover-proof11.png) · [Proof 11 evidence](proof11-evidence.json) · [Proof status and layer manifest](../design/manifest.json)

**Author direction, 2026-12-01: proofs 12 through 17 are IN ERROR.** The sole working baseline is proof 11. Do not extend, export for publication, or promote the rejected chain. All rejected SVGs, builders, evidence JSON and derivative assets remain preserved as rejected history. Earlier evidence reflects only its recorded execution and is not current design acceptance.

## Actual editable proof 11 layer stack

The following named Inkscape layer groups were read directly from the pinned SVG blob, in document order (back to front). Non-layer SVG definitions and nested groups remain in the master.

| Order | Group ID | Role / label |
|---:|---|---|
| 1 | `01_02_landscape_atmosphere` | 01_02_landscape_atmosphere |
| 2 | `10_atmospheric_grade` | Cool atmospheric grade |
| 3 | `10_foreground_haze` | Procedural atmospheric mist |
| 4 | `10_technical_grid` | Decorative technical grid |
| 5 | `09_marker_lighting` | Beale annotation accent |
| 6 | `04_07_locked_geography` | California + Beale (locked geographic pair) |
| 7 | `09_cartographic_texture` | Synthetic cartographic texture |
| 8 | `03_aircraft` | 03_aircraft |
| 9 | `11_analytical_inset` | Analytical inset and synthetic signal |
| 10 | `06_network` | 06_network |
| 11 | `06b_illustrative_valley_links` | Illustrative valley links |
| 12 | `09_valley_lighting` | Synthetic network illumination |
| 13 | `05_analytics` | 05_analytics |
| 14 | `11_valley_highlights` | Valley node highlights |
| 15 | `11_foreground_mesh` | Decorative foreground connectivity |
| 16 | `08_typography` | 08_typography |

Keep California and BEALE AFB registered together in `04_07_locked_geography`. Do not substitute the post-11 city network, revised map callout, airfield schematic, station or communication beams. Keep the original analytical labels and title typography. The master contains embedded raster artwork alongside editable SVG overlays; the whole composition is not a fully vector reconstruction. The legacy SVG internal title is stale (proof 04); the pinned filename and blob identify proof 11. This administrative correction leaves the master bytes intact.

## Reproduction

From repository root, use the self-contained master renderer:

```sh
python artwork/production/render_master.py --output artwork/exports/cover-proof11-review.png
```

Dependencies: CairoSVG, lxml, Pillow and suitable serif fonts. The renderer checks the locked geography digest, embedded image references and 1800 × 2700 output. Inspect the review raster separately; do not overwrite the selected committed raster until explicitly approved. The original proof 11 builder requires an unavailable historical `cover-proof10.svg`; the self-contained master avoids that dependency. No fresh render or print approval is claimed by the status update.

## Rejected proof register

| Proof | Master | Builder | Evidence | Status |
|---|---|---|---|---|
| 12 | [SVG](cover-proof12.svg) | [source](build_proof12.py) | [record](proof12-evidence.json) | **IN ERROR** |
| 13 | [SVG](cover-proof13.svg) | [source](build_proof13.py) | [record](proof13-evidence.json) | **IN ERROR** |
| 14 | [SVG](cover-proof14.svg) | [source](build_proof14.py) | [record](proof14-evidence.json) | **IN ERROR** |
| 15 | [SVG](cover-proof15.svg) | [source](build_proof15.py) | [record](proof15-evidence.json) | **IN ERROR** |
| 16 | [SVG](cover-proof16.svg) | [source](build_proof16.py) | [record](proof16-evidence.json) | **IN ERROR** |
| 17 | [SVG](cover-proof17.svg) | [source](build_proof17.py) | [record](proof17-evidence.json) | **IN ERROR** |

All corresponding future or local raster exports are also IN ERROR. Rejected source layers are enumerated in the [manifest](../design/manifest.json). Historical relocations are recorded in [relocations.json](../relocations.json); evidence JSON has not been altered or reinterpreted. The legacy loose-layer composer is for explicitly marked drafts only and cannot produce the selected master.

## Final cover gates

1. Reproduce and visually compare proof 11 against the committed raster and supplied reference, without editing the selected source.
2. Check independent layer visibility, typography, edges, contrast, geographic registration and thumbnail readability.
3. Confirm trim size, bleed, color profile and resolution requirements with the intended publisher before print export.
4. Record exact render commands, tool versions, output hashes and review results; author approval is required for any new selected proof.
