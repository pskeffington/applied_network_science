# RSNR-05.14 — Conservative cubic corner rounding and smooth SVG export

Status: REVIEW for executed synthetic fixtures; general visual acceptance remains IN PROGRESS.

## Mathematical construction
For a polyline corner B between A and C, trim both adjacent segments by a distance at most 20% of the shorter segment and at most 12 drawing units. Let X and Y be the trimmed points. The quadratic curve with control points X,B,Y is represented exactly as a cubic with controls X, X+2(B-X)/3, Y+2(B-Y)/3, Y. The endpoint tangents align with the remaining line segments (geometric G1 continuity at each accepted corner; not a claim of globally C1 parameterization or curvature continuity). Try smaller trim fractions 0.1 and 0.05 when certification fails; leave rejected corners unchanged. Collinear and reversal corners are skipped.

For each cubic subcurve, the maximum distance of its interior control points to the closed endpoint chord is an upper bound on the distance of any curve point to that chord: the chord capsule is convex and contains all controls, hence contains the Bezier convex hull. Subdivide at t=1/2 via de Casteljau until this bound is <=0.05 drawing units (depth limit 18). For a disc of radius R centered at P, require distance(P,chord) - bound >= R + 1e-8. R includes the existing four-unit clearance. Check all marker discs including endpoints for cubic sections and unrelated group envelopes; original endpoint line stubs are shortened but preserve direction and attachment. Convex internal-container containment is checked on all controls. For reciprocal pairs, require every pair of chords to have separation at least the required gap plus both tube bounds and numerical margin; revert both routes to baseline when the test fails. A reversion does not itself prove the baseline pair is resolved. Floating-point conservative geometric criterion, not interval-arithmetic proof or stroke-wide clearance.

SVG path commands use native cubic C segments; original metadata, labels and arrowheads are inherited, with endpoint directions unchanged. The return structure distinguishes original mathematical/geometry metadata and curve parts. Metric audit uses subdivided chords, not exact continuous length, intersections, or proximity. Existing local-bend and vector-overlap implementations unchanged.

## Actual execution
Local /mnt/data/rsnr0514: python -m unittest -v test_smooth_curves, 3 methods in 26.232s, OK. Local hashes checked for baseline local_bends.py b45fa9c6c5ecd119142378bf238cf079b52371b3 and polygon_render.py 00d5cedaf40bad573e1c4c4ed03c137ccfbe5538. Tests cover a cubic with an interior obstacle collision that endpoint-only checks miss, a clear cubic, tangent-preserving isolated corner, and mixed-hub regression. All 21 arc keys and original cost/witness/derived metadata retained, 121/121 independent Floyd-Warshall distance comparisons. 180 corners rounded across 21 routes; no reciprocal pair reverted; reciprocal gap certified for fixture. Minimum unrelated-envelope centerline clearance lower bound 5.000 (floating result 4.999999999999986), required 4; maximum chord tube bound 0.0496707244.

| Metric | RSNR-05.13 polyline | RSNR-05.14 chord approximation |
|---|---:|---:|
| Shared proxy | 0 | 0 |
| Near-parallel overlap | 11.621719 | 9.477644 |
| Angle-independent proximity | 464.917582 | 460.167844 |
| Proper segment intersections | 67 | 67 |
| Route length | 6697.254082 | 6665.022157 |
| Attachment conflicts | 4 | 4 |

Near-parallel overlap decreases approximately 18.45% from prior pass, 93.98% from RSNR-05.11. The number of paths implicated in near-overlap increases from four to eight even as total measured length declines; no universal overlap improvement or topology preservation claim. SVG rasterized with CairoSVG and visually inspected: smoother corners, but visible hub congestion remains. Existing font audit 45 text items, zero text bounding-box overlaps and zero clipped. Labels not relocated or tested against actual curves. Prior full suite not rerun. No curvature energy optimization, exact continuous intersection counting, general self-intersection certification, dense randomized stress or layout-stability testing. No independent review, real records, or Arch Notebook edits.

Exact local and fetched Git blob matches:
smooth_curves.py 606006e5f9a88cc0ff18fc75ce6a4068aa68a646 (36ab1c6a0b60609cf581a3d0bc74e33718055564)
test_smooth_curves.py 2065e57862657d3b0ae2234932503205578dcb69 (55e6507f5873a617ea5be375b5ab03038555f6a8)

Next RSNR-05.15: joint hub port assignment and corridor ordering to reduce the remaining four port conflicts and 67 approximate proper intersections; preserve conservative curve clearance and record controlled proximity, crossing, curvature and length trade-offs. Separate curve smoothness from crossing topology. RSNR-06 pending.
