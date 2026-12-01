# Production artwork

Proof 11 is the current self-contained editable master. The original cover and historical PNGs remain at repository root. The three raster images are embedded in the SVG and also retained separately. All scientific network graphics are illustrative. The Census-derived map and marker are locked together.

Pass 12 adds a vector-only schematic aerial inset to the source-layer draft and documents the supplied reference layout. The inset uses invented runway and field geometry and is labeled schematic; it is not an actual aerial image. It is not incorporated into proof 11; render and visually review a new proof before promoting it to the production master.

Install CairoSVG, lxml and Pillow, then run `python artwork/production/render_master.py --output /tmp/cover-proof11.png`. A local rebuild of the corresponding uploaded master on 2026-11-30 produced a pixel-identical and byte-identical 1800 x 2700 PNG, SHA-256 `aa7b99cf8104ba49620e73aca053f61227df38ae5a06b860151855cd317b694f`. Cross-platform font and renderer differences may affect output. The new command has not been executed from a repository checkout. Intermediate masters and their build scripts are not yet archived. No print acceptance is implied.
