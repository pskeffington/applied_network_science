# Production artwork

[Project home](../../README.md) · [Artwork index](../README.md) · [Proof 16](cover-proof16.svg) · [Composition evidence](proof16-evidence.json)

Proof 11 is the selected landing-page cover. Proof 16 is an archived editable development alternative; proof 15 remains its source and historical version. The graph remains compact in the upper-right inset. California city nodes are registered to the outline's EPSG:3310 projection, and the Golden Coast Flights callout remains at the exact retained Beale coordinate. Analytical panels remain unlabeled.

The communications dot has been replaced by a small background-layer shack with a visible antenna mast, door, and windows on the valley floor. The city network, signal beams, and shack are all ordered behind the U-2 layer. The aircraft therefore occludes the beams where they meet it. The cyan path shows the shack-to-aircraft uplink; the amber path returns from the aircraft to the Golden Coast Flights map marker.

The city micro-network uses the supplied coordinates (398 unique city locations plus the retained anchor; 780 schematic links). Population hubs are lightly emphasized from the supplied 2024 ACS sample workbook. Links are illustrative, not measured traffic. The Beale coordinate is regionally rounded to 0.1 degree.

The shack and signal paths are illustrative vector artwork, not a surveyed communications facility, specific aircraft sortie, actual RF path, or measured data. The Beale airfield inset remains a simplified cover illustration, not a navigation chart.

From the repository root, run `python artwork/production/build_proof16.py`. The builder reads proof 15 and editable layers `10_air_ground_comms.svg` and `11_ground_comm_shack.svg`, then writes `artwork/production/cover-proof16.svg`, the full-size, preview and thumbnail PNGs in `artwork/exports/`, and `proof16-evidence.json`. Requirements: lxml, Pillow, and Inkscape. Proof 16 is a development alternative; no print acceptance is implied.

## Proof 17 — alternate composition

[Proof 17 SVG](cover-proof17.svg) retains the proof 16 aircraft, city network and marker while removing the shack, antenna and both signal paths. The [design manifest](../design/manifest.json) describes this alternate composition; historical source layers remain available to reproduce proof 16. The [builder](build_proof17.py) reads proof 16 and is intended to export the SVG and three PNG sizes in `artwork/exports/` with evidence. The [committed evidence](proof17-evidence.json) describes the composition; PNG exports and a fresh build/render have not been verified in this consolidation. Proof 17 is not the selected landing-page cover or a print-approved asset.

## Export layout and historical evidence

All raster builders for proofs 11–17 now target `artwork/exports/`. The selected raster cover for the textbook builder is [proof 11](../exports/cover-proof11.png). Earlier proof PNGs were moved without changing bytes. Historical evidence JSON is unchanged: filenames in earlier evidence refer to the paths at the recorded revision, not a new execution. The [relocation register](../relocations.json) records old and new paths. Proof 11's historical builder still requires the untracked `cover-proof10.svg`; use `render_master.py --output artwork/exports/cover-proof11.png` to render from the committed self-contained proof 11 master instead. No fresh render or print acceptance is implied by relocation.
