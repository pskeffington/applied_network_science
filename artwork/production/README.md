# Production artwork

Proof 13 is the current editable review candidate; proof 12 remains its source and historical version. The weighted graph is compressed into the upper-right inset. A denser, unlabeled California city network is imprinted over the map and integrated with the Beale AFB anchor. An illustrative ground communications station links to the aircraft, with a return path to Beale. Analytical panels remain unlabeled.

The city micro-network uses the 400 coordinate rows available in the supplied California city table, collapses two coincident coordinates, and adds the Beale anchor (398 unique city nodes plus Beale). Larger population hubs are emphasized using the supplied 2024 ACS sample workbook. City-to-city links are schematic. The coordinates are placed with an approximate EPSG:3310 projection registered to the existing Beale marker; inspect their fit against the source boundary during the next geographic validation pass.

The ground station and signal paths are illustrative vector artwork. They do not identify a surveyed communications facility, specific aircraft sortie, actual RF path, or measured data. The Beale airfield inset remains a simplified cover illustration, not a navigation chart.

From the repository root, run `python artwork/production/build_proof13.py`. The builder reads proof 12 and the editable layers `09_california_micro_network.svg` and `10_air_ground_comms.svg`, then writes `artwork/production/cover-proof13.svg`, the full-size root PNG, preview and thumbnail PNGs, and `proof13-evidence.json`. Requirements: lxml, Pillow, and Inkscape. Proof 13 is a review candidate; no print acceptance is implied.
