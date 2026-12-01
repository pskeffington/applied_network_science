# Production artwork

Proof 14 is the current editable review candidate; proof 13 remains its source and historical version. The weighted graph is compressed into the upper-right inset. The unlabeled California city micro-network is recalibrated to the California outline's EPSG:3310 projection. The Golden Coast Flights callout replaces the Beale AFB text at the exact same map coordinate; the underlying anchor is unchanged. Analytical panels remain unlabeled.

The city micro-network uses the 400 coordinate rows available in the supplied California city table, collapses two coincident coordinates, and retains the Beale anchor (398 city nodes plus the anchor; 780 schematic links). Larger population hubs are emphasized using the supplied 2024 ACS sample workbook. Links are illustrative and do not represent measured traffic. The projection is calibrated to the existing Beale point and the California outline's 42-degree northern boundary; Beale's source coordinate is regionally rounded to 0.1 degree.

The ground station and signal paths are illustrative vector artwork. They do not identify a surveyed communications facility, specific aircraft sortie, actual RF path, or measured data. The Beale airfield inset remains a simplified cover illustration, not a navigation chart.

From the repository root, run `python artwork/production/build_proof14.py`. The builder reads proof 13 and the editable layers `09_california_micro_network.svg` and `10_air_ground_comms.svg`, then writes `artwork/production/cover-proof14.svg`, the full-size root PNG, preview and thumbnail PNGs, and `proof14-evidence.json`. Requirements: lxml, Pillow, and Inkscape. Proof 14 is a review candidate; no print acceptance is implied.
