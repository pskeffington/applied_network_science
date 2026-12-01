# Production artwork

Proof 12 is the current editable review candidate; proof 11 remains its source and historical version. The new SVG integrates the Beale-specific runway schematic into the upper-left inset and removes visible titles, tick marks, and captions from the analytical panels. The Beale map callout and book typography remain unchanged. The inset and analytical panels contain no visible text labels.

The inset follows the broad layout and northwest-to-southeast Runway 15/33 alignment in the FAA Beale AFB airport diagram. It is a simplified cover illustration, not a navigation chart or surveyed drawing. The public airport diagram is cross-referenced in artwork/design/reference-layout.md.

From the repository root, run `python artwork/production/build_proof12.py`. The builder reads proof 11 and artwork/layers/06b_beale_airfield.svg, then writes artwork/production/cover-proof12.svg, the full-size root cover-proof12.png, preview and thumbnail PNGs, and proof12-evidence.json. It uses lxml, Pillow and Inkscape. The checked render is 1800 × 2700; evidence records the preview dimensions and SHA-256 values. Proof 12 is a review candidate; no print acceptance is implied.
