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

Keep California and the original BEALE AFB label registered together in `04_07_locked_geography` of the pinned master. The README-only derivatives use GOLDEN COAST FLIGHTS at the unchanged anchor, as documented in the [artwork index](../README.md#readme-motion-edition). Do not import the rejected post-11 city network, airfield schematic, station or communication beams. Keep the original analytical labels and title typography. The master contains embedded raster artwork alongside editable SVG overlays; the whole composition is not a fully vector reconstruction. The legacy SVG internal title is stale (proof 04); the pinned filename and blob identify proof 11. This administrative correction leaves the master bytes intact.

## Reproduction

From repository root, use the self-contained master renderer:

```sh
python artwork/production/render_master.py --output artwork/exports/cover-proof11-review.png
```

Dependencies: CairoSVG, lxml, Pillow and suitable serif fonts. The renderer checks the locked geography digest, embedded image references and 1800 × 2700 output. Inspect the review raster separately; do not overwrite the selected committed raster until explicitly approved. The original proof 11 builder requires an unavailable historical `cover-proof10.svg`; the self-contained master avoids that dependency. No fresh render or print approval is claimed by the status update.

## Rejected proof register

| Proof | Recorded revision | Source and evidence | Disposition |
|---|---|---|---|
| 12 | Airfield schematic; analytical panel labels removed. | [SVG](cover-proof12.svg) · [Builder](build_proof12.py) · [Evidence](proof12-evidence.json) | **IN ERROR** |
| 13 | Graph repositioned; schematic California city network and communication paths added. | [SVG](cover-proof13.svg) · [Builder](build_proof13.py) · [Evidence](proof13-evidence.json) | **IN ERROR** |
| 14 | Map registration revised; GOLDEN COAST FLIGHTS substituted at retained anchor. | [SVG](cover-proof14.svg) · [Builder](build_proof14.py) · [Evidence](proof14-evidence.json) | **IN ERROR** |
| 15 | Ground station repositioned; illustrative links retained. | [SVG](cover-proof15.svg) · [Builder](build_proof15.py) · [Evidence](proof15-evidence.json) | **IN ERROR** |
| 16 | Shack and antenna added; beams placed behind aircraft. | [SVG](cover-proof16.svg) · [Builder](build_proof16.py) · [Evidence](proof16-evidence.json) | **IN ERROR** |
| 17 | Shack, antenna and both signal paths removed; inherited city network and panel changes retained. | [SVG](cover-proof17.svg) · [Builder](build_proof17.py) · [Evidence](proof17-evidence.json) | **IN ERROR** |

These descriptions summarize the original evidence records; they do not establish individual defect causes or reverse the rejection. Proof 17 removes the communications elements but does not restore proof 11. Proofs 13–17 inherit the rejected development chain. All exports of the rejected proofs, including local rasters, remain IN ERROR. Rejected layer sources are enumerated in the [manifest](../design/manifest.json); historical relocations are recorded in [relocations.json](../relocations.json). The legacy loose-layer composer cannot produce the selected master.

**Unapproved successor:** [build_proof18.py](build_proof18.py) remains a historical development script. It imports `09_california_micro_network.svg`, explicitly rejected for cover use in the manifest. No Proof 18 master or evidence record is tracked at `fb612da`. Do not execute or publish this successor under the existing author decision. Its presence does not create a new accepted proof.

## Final cover gates

1. Reproduce and visually compare proof 11 against the committed raster and supplied reference, without editing the selected source.
2. Check independent layer visibility, typography, edges, contrast, geographic registration and thumbnail readability.
3. Confirm trim size, bleed, color profile and resolution requirements with the intended publisher before print export.
4. Record exact render commands, tool versions, output hashes and review results; author approval is required for any new selected proof.
