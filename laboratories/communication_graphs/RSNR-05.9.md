# RSNR-05.9 — Full renderer stress and measured text audit

Status: REVIEW for the executed synthetic stress checks; visual gate FAIL on high-degree hub and collapsed legend clipping. RSNR-05 remains IN PROGRESS.

Local execution in /mnt/data/rsnr059: python -m unittest -v test_stress; 2 methods in 19.858s, OK. Baseline local Git hashes matched e585e5c6e8205475a575d6ef9825cbc39064e6b9 (polygon_render.py), 3e972e80021f53749b369449f7b9820134f94034 (port_spacing.py) and 100c72e180613103bc94c050b06a7ffe22504ed1 (test_polygon_render.py). Tests use existing render pipeline and independent Floyd-Warshall on original records; validate arc coverage, exact cost/witness metadata, geometry safe predicate and unrelated-envelope clearance. No modification of renderer.

| Fixture | Groups | Retained | Arcs | Derived | Ordered distance comparisons | Min unrelated-envelope clearance | Attachment conflicts |
|---|---:|---:|---:|---:|---:|---:|---:|
| 25 distinct sources in five groups, hub in sixth | 6 | 26 | 25 | 0 | 676 | 4.715693 | 143 |
| Three clusters collapsed | 3 | 6 | 6 | 3 | 36 | 89.924625 | 0 |
| Three clusters, B expanded | 5 | 7 | 7 | 2 | 49 | 33.386991 | 0 |

Total 761 ordered comparisons and 38 arc instances. High-degree hub is aggregate circle (d=25), flagged infeasible at marker radius 13 and gap 8; no arcs removed. Test passes because expected infeasibility is reported, not because geometry is accepted. All fixtures rendered with CairoSVG and PNG inspected locally. Dense hub arrowheads/paths/cost labels overlap; collapsed three-cluster legend clips horizontally. Mixed expansion visually readable but not independent reviewer acceptance. The 3-cluster fixture is a sparse cyclic topology (three groups of three original vertices each), not dense randomized stress.

Text audit: Pillow DejaVu Sans font bounding boxes at 4x sampling, SVG text-anchor middle and baseline coordinates; positive area pair overlaps and viewBox clipping. python label_audit.py spaced.svg high_degree.svg multi_collapsed.svg multi_mixed.svg:
- spaced.svg (previous pass): 34 text items, zero box overlaps, zero clipped.
- high_degree.svg: 65 text items, three pair overlaps involving cost labels, zero clipped.
- multi_collapsed.svg: 21 text items, zero pair overlaps, one clipped legend.
- multi_mixed.svg: 25 text items, zero overlaps, zero clipped.
Bounding boxes are approximate; no text-to-edge or arrowhead collision check, no label relocation or font portability validation. Cost text recognized by current renderer colors; not general SVG auditor. Previous nine-node crowding can occur even with disjoint text boxes.

Local Git hashes match fetched committed blobs: test_stress.py 35e298516cf3cd4f5104f17ce24080d7540ef170 (4d8ef40b22806cf250588925c619a2d4e8f7d0e6), label_audit.py c2f2b5c3a9efef93b5e6d2f432fdcdad68a5a627 (7b1a790d70aa1dca2470d956daeb349761495c3f). New tests executed separately; prior 12-test suite not rerun this pass. Next RSNR-05.10: adaptive marker radius and angular placement with hub fixture, fix legend bounds, measure text-to-path and label placement, then dense/randomized layouts and stability. The theoretical radius lower bound for n=25 at g=8 is 4/sin(pi/25), about 31.9 drawing units; obstacle-feasible routing is not guaranteed by this bound. No real data, Arch Notebook changes or general rendering acceptance.
