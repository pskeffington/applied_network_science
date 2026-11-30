# RSNR-05.7 — Guarded integrated render pipeline

Status: REVIEW for synthetic reciprocal repair and port audit. Main RSNR-05 gate remains IN PROGRESS.

New render_pipeline.render builds the existing view, repairs reciprocal pairs, renders SVG, and returns repaired/unresolved pairs and all incident attachment conflicts below a configurable positive finite gap (default 8). Original baseline API unchanged. For each close reciprocal pair test opposite midpoint waypoints at fractions .17 through 1.5 of endpoint center distance, clip to marker radius, require full pairwise segment separation, unrelated marker/envelope clearance and convex containment for internal arcs. Do not modify paths on failure. Geometry-only edits preserve costs, witness references, directions. Segment distance handles proper crossings, endpoint touches and collinear overlaps; finite candidate search not complete, no global crossing or length optimum. Caller must consume audit; warnings are returned, not drawn on SVG. Existing separated pair is left intact.

Local execution in /mnt/data/rsnr057:
- python -m unittest -v test_render_pipeline: 3 tests, 2.963 s, OK.
- python -m unittest -v test_polygon_render.Tests test_reciprocal_routes.Tests test_render_pipeline.Tests: 9 tests, 4.726 s, OK.
- Bent reciprocal fixture a=(130,180), z=(330,180), b=(530,180): repaired a/b pair, no unresolved or port conflicts; measured full polyline pair gap 8.369 and minimum unrelated-envelope clearance 4.381 (required 4). Costs and witnesses match original build, endpoint markers checked. Rasterized bent.svg and visually inspected bent.png; both arrow directions and cost labels distinct; isolated cluster fallback label uses raw tuple notation.
- Nine-node regression: all 10 paths unchanged, 81/81 ordered distance checks in baseline combined run, 3 proper nonincident crossings. Three incident conflicts under 8 units: C1 outgoing to H/R 4.394471; C2 incoming from B/D 3.164160; H incoming from C1/outgoing to A2 4.394471. No claim these are corrected.
- Segment gap test: proper crossing, collinear overlap, parallel gap.
- Previous helper's blocked-bent test still passes because original helper unchanged; new pipeline resolves that specific fixture. No generalized unresolved-case test in new pipeline, high-degree, multicluster, font-metric label or stability test. Real-record gate unchanged.

Exact local and fetched Git blob matches:
render_pipeline.py f32a8253b723c85fca3c91dcff8e5efcefc605d0 (20e2b393a176893053849332b5edbdb753c37d88)
test_render_pipeline.py 9f81900ade83b26c88c8875fe05b2fcd5c4b0eb2 (29ee1021d0ebd6ac1df1acd5f8567dd3a0ba6fd2)

Next RSNR-05.8: resolve or report all incident attachment conflicts using constrained angular slot allocation; assess geometric feasibility when marker circumference limits capacity; add deterministic high-degree and multicluster fixtures and test failed reciprocal repair. Keep baseline renderer unchanged until pipeline acceptance. No Arch Notebook modifications.
