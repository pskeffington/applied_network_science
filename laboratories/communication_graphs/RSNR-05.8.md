# RSNR-05.8 — Constrained angular attachment adjustment
Status: REVIEW for nine-node fixture and capacity audit; general renderer remains IN PROGRESS.

For n>=2 points on a circle of radius r, at least one adjacent angular gap is <=2*pi/n. Its chord length is <=2*r*sin(pi/n). Equal angular spacing attains this bound. Thus for 0<g<=2*r the maximum feasible number is floor(pi/asin(g/(2*r))); if g>2*r at most one point is possible. This is a geometric capacity bound, not a guarantee of obstacle-free routing. For r=13 and g=8 capacity is 10.

Implemented port_spacing.render as a new opt-in entry point composing baseline build, reciprocal repair, angular attachment adjustment and SVG export. Candidate moves shift one endpoint angle by signed offsets 10..90 degrees and add a radial stub of length 22, 30 or 40 from the marker center. The finite search accepts a move only when endpoint tangents, radial attachment, obstacle clearance, internal convex containment and any reciprocal pair separation pass and the lexicographic objective (number of conflicts, summed positive spacing deficits) strictly decreases. Four sweeps maximum. Report all remaining conflicts and vertices above theoretical capacity; no silent dropping of arcs. Existing baseline and prior pipeline unchanged. Candidate search is not globally optimal or complete. Capacity computation uses floating point tolerance; mathematical bound exact in real arithmetic.

Actual local execution in /mnt/data/rsnr058:
- python -m unittest -v test_port_spacing: 3 tests in 3.090s, OK.
- python -m unittest -v test_polygon_render.Tests test_reciprocal_routes.Tests test_render_pipeline.Tests test_port_spacing.Tests: 12 tests in 8.033s, OK.
- Nine-node fixture: all 10 arc keys and nongeometry metadata identical to baseline. Conflicts 3 -> 0. Minimum attachment gap 3.164160 -> 8.068569 units. Minimum unrelated-envelope clearance remains 5.000 (required 4). Proper nonincident crossings remain 3; length 3069.971 -> 3076.228. Baseline combined tests include 166 ordered distance comparisons (36+49+81); no new independent distance oracle in angular adjustment, but exact arc metadata preserved. SVG rasterized and visually inspected: clearer arrowhead spacing, crowded cost labels at crossings remain. Centerline clearance only; no stroke-wide clearance certification.
- Capacity fixture: 11 equally spaced radial attachments at fixed marker radius 13; 11 conflicts, hub reported infeasible, routes unchanged. This is a capacity-only fixture, not full high-degree graph rendering.
- Bent reciprocal fixture remains repaired without unresolved pair or incident conflicts. No new test of infeasible reciprocal candidate search or dense multicluster routing.

Local git hash-object and fetched Git blobs match:
port_spacing.py 3e972e80021f53749b369449f7b9820134f94034 (f703c875818738896b1ea57bc7dea4b33c883017)
test_port_spacing.py 062f86eac62d767bf6769e2bc29b6c34dcd1a567 (fb0c7bf81c9a6fa2aca275b12234c39778b05542)
Baseline local polygon_render.py and render_pipeline.py hashes matched prior committed blobs e585e5c6e8205475a575d6ef9825cbc39064e6b9 and f32a8253b723c85fca3c91dcff8e5efcefc605d0.

Next RSNR-05.9: explicit edge-label placement with measured bounding boxes, high-degree full renderer and multicluster stress tests; compare crossing and length metrics before/after. Investigate adaptive marker sizing when capacity fails; cannot infer feasibility from capacity alone. Layout stability and independent review open. RSNR-06 pending. No real records or Arch Notebook modifications.
