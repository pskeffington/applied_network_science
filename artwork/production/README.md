# Production artwork

Proof 17 is the current editable review candidate; proof 16 remains its historical source. The upper-right graph, California city network, U-2, Golden Coast Flights callout, and unlabeled analytical panels remain.

The communications shack, antenna mast, ground-to-air beam, and aircraft return path have been removed from the current composition. The Golden Coast Flights marker remains at the retained map coordinate. The former proof 16 layer files remain in the repository so that its historical builder can still reproduce that version; they are excluded from the proof 17 manifest and composition.

The city micro-network uses the supplied coordinates (398 unique city locations plus the retained anchor; 780 schematic links). Population hubs are lightly emphasized from the supplied 2024 ACS sample workbook. Links are illustrative, not measured traffic. The Beale source coordinate is regionally rounded to 0.1 degree.

From the repository root, run `python artwork/production/build_proof17.py`. The builder reads proof 16 and removes the communications shack and signal layers, then writes `artwork/production/cover-proof17.svg`, the full-size root PNG, preview and thumbnail PNGs, and `proof17-evidence.json`. Requirements: lxml, Pillow, and Inkscape. Proof 17 is a review candidate; no print acceptance is implied.
