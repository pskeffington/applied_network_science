# RSNR-05.13 — Local continuous congestion-responsive deformation

Status: REVIEW for executed fixtures; integrated visual acceptance remains IN PROGRESS.

## Model
An edge is a directed curve gamma:[0,1]->R^2. On a straight component parameterized by arc length s, replace gamma(s) by gamma(s)+h(s)n, with fixed unit normal n. For each congested interval use a compactly supported displacement with cubic smoothstep ramps f(t)=3t^2-2t^3, constant plateau and zero displacement outside support. The proposed continuous ramp joins its neighbors with matching tangent because f'(0)=f'(1)=0. Current implementation samples four subsegments per ramp and validates the resulting polyline, not the continuous cubic or a spline. Leaves at least six units unchanged at each end of the edited segment; preserves original attachment points, tangent directions and all untouched segments. No change to mathematical arc keys, costs or witnesses.

## Congestion measurement
For straight segments AB and CD, find all intervals of arc length on AB within distance w=3 of CD by intersecting AB with CD's capsule (rectangle plus endpoint discs). Merge intervals before measuring their length, then average directed lengths for each unordered pair of polylines and sum. This angle-independent proximity measure includes crossing neighborhoods and may count the same region more than once across different edge pairs; it is not a union area or unique congestion count. Invariant under subdivision of unchanged straight segments in exact arithmetic; unit test checks an example. Continue reporting the prior angular overlap proxy and strict proper segment intersections separately.

## Search
After variable-radius rendering and RSNR-05.12 optimization, select up to two longest congested intervals per edge in one sweep, requiring length >=8. Test signed offsets 6,12,20 and padding 12,24. Accept only candidates passing existing safety and reciprocal pair separation, nonincreasing numerical shared/near-overlap proxies and proper segment intersection counts, strictly improving angle-independent proximity (six-decimal rounded scores) and adding at most 40 drawing units per accepted edge. This is bounded sequential search; not joint optimization or a complete continuous solver. Endpoints fixed, so port conflicts cannot be solved by this pass. No general self-intersection, stroke-clearance, label-to-edge or continuous curvature certification.

## Actual execution
Local /mnt/data/rsnr0513, python -m unittest -v test_local_bends: 3 methods, 24.011 s, OK. Baseline local git hash-object verified vector_overlap.py fe6c5bc27eb259203b75d91c1636e481a4c3715e, variable_render.py c154cb69f1ad7fb95f15a1a1a8d2bf5a2ac11b4c, port_spacing.py 948278bc8161f665b8eb4fb96235cf5bf1bd267d, polygon_render.py 00d5cedaf40bad573e1c4c4ed03c137ccfbe5538.
- Capsule unit checks: collinear interval, perpendicular crossing, outside-width interval, subdivision invariance, untouched stubs.
- Controlled shared corridor: shared proxy 90 -> 0, angle-independent proximity 96 -> 0, zero proper crossings, length 418 -> 421.134657, one route changed, attachment points and metadata preserved.
- Mixed-hub fixture, same graph/centers as RSNR-05.12: 21 arcs, 121/121 independent Floyd-Warshall comparisons, 18 route edits, min unrelated-envelope clearance 5.000 (required 4), all arc metadata and safety checks pass. Shared proxy 0 -> 0, near overlap 147.776633 -> 11.621719 (-92.14%), angle-independent proximity 761.983825 -> 464.917582 (-38.99%), proper segment intersections 67 -> 67, port conflicts 4 -> 4, length 6385.710501 -> 6697.254082 (+4.88%). SVG rasterized and visually inspected; the resulting paths are visibly bent in congestion neighborhoods, still crowded, angular and not publication-quality. Label audit: 45 text items, 0 pair overlaps, 0 clipped; prior measured one cost-label overlap. Text-to-edge collisions not tested. Prior full suite not rerun. No real records or Arch Notebook changes.

Exact local git hash-object matches fetched commits:
- local_bends.py b45fa9c6c5ecd119142378bf238cf079b52371b3 (9b3c3525d6937a5f0f22c4137aaa27902bf8ea20)
- test_local_bends.py 5404bf000c11a8b9c5320f79ea071253d8c1224e (806ff3571581a1b428f543eefd26635400b7fe46)

Next RSNR-05.14: smooth cubic/SVG Bezier representation with certified clearance via adaptive subdivision or convex hull bounds; compare bend/curvature and proximity/length trade-offs; separately address joint port assignment and crossing topology. A crossing cannot generally be removed by a local bend preserving alternating boundary endpoints. RSNR-06 remains pending; independent review and real-record gates unchanged.
