# RSNR-05.5 — Executed integrated polygon renderer

Status: REVIEW for the two synthetic views; general rendering acceptance remains open. Implements view_profile descriptors and exact archived query arcs with new variable-radius sampled visibility routing (not a direct modification of routing.py). No real records or Arch Notebook edits.

## Model and method
Each collapsed container uses the degree-adaptive descriptor's polygon/circle/aggregate choice. Retained states are distinct radius-13 markers on a 44-unit grid. For a regular d-sided polygon, the inradius R*cos(pi/d) must exceed the maximum marker offset plus marker radius and 18 units of margin. Circle fallback uses the analogous radius constraint. The conservative routing envelope adds 12 units to the circumradius, including the sector ring. Sector shares are original external-source counts, not shortcut counts. Source/target IDs, costs and witness refs are preserved. Solid paths are original arcs; dashed paths are derived shortcuts. Sector colors use the supplied complete original sector order. For each arc, sample 16 points around inflated obstacles (unrelated marker circles and unrelated cluster envelopes); include endpoint markers as obstacles except on their own incident segments. Dijkstra selects the shortest center-to-center path in the sampled visibility graph, then clip the first/last segments to the marker boundaries. Internal routes restrict candidates to the convex container; segment containment follows from convexity. Required unrelated-obstacle clearance is 4 drawing units. This is a fixed-view heuristic, not a continuous optimum or proof of routing completeness. Cluster labels use an approximate bounding-circle avoidance heuristic; not a font-metric collision guarantee.

## Actual container execution
Command: python -m unittest -v test_polygon_render
All three methods passed in 0.461 s (test_collapsed, test_expanded, test_overlap).
Original synthetic graph: A->b1(1), B->b1(1), C->b2(1), b1->h(2), h->b2(3); z is isolated and retained. K={b1,b2,h}. Collapsed centers A=(810,65), B=(110,345), C=(110,545), K=(810,345), z=(445,345); expanded view uses deterministic grid. Independent Floyd-Warshall on original edges checked 36 collapsed and 49 expanded ordered endpoint pairs including diagonal and unreachable pairs. All reduced arcs represented; costs and witness references match query graph; original-vs-derived flag matches witness length; endpoint circle attachment and tangents checked, marker containment, unrelated marker and envelope clearance and internal path containment checked. Overlap rejected.

| Metric | Collapsed | Expanded |
|---|---:|---:|
| Containers | 5 | 7 |
| Retained vertices | 6 | 7 |
| Arcs | 4 | 5 |
| Derived shortcuts | 1 | 0 |
| Ordered endpoint queries | 36 | 49 |
| Minimum unrelated-envelope centerline clearance | 5.013 | 33.915 |
| Route length (drawing units) | 1661.436 | 1353.544 |
| Intermediate route points | 2 | 0 |
| Proper nonincident segment intersections | 0 | 0 |

The two layouts differ; route length is not a controlled comparison of contraction efficiency. Crossing metric excludes incident edge pairs, tangencies, collinear overlaps and shared endpoints. Clearance is centerline to envelope; no stroke-wide or label clearance certification. No independent software reviewer. Initial test run passed but visual inspection revealed label/arrowhead crowding; adjusted fixture A location, approximate label placement and cost-label offsets, and stable sector colors; final tests rerun. Both SVGs rasterized with CairoSVG 2.8.2 and inspected using the container image viewer; no obvious label occlusion in the two final fixtures. Local SVG/PNG and run.log delivered separately.

## Verified source provenance
Container outbound Git clone failed with DNS resolution unavailable. Copied the six required repository modules from previously retrieved source and verified their local git hash-object values: archive.py d3d7d35cae62c2304b017a7b0a9b7c1ca5f8d9e6; cluster_reduce.py 992914e3be4275fe1b374403027c710dc12cc033; multilevel.py a9c3c8598438ef4c65d02b3928f6e0397b4a94cc; cluster_profile.py 5358edbc87e4b39738e88d8f4f3416f7de16cfc2; polygon_glyph.py 8d5231a98fef2f52b7ebb5d7d94a87233ac94e25; view_profile.py 289bb2f9fd92143a6394af093087f3f4fd772e3c. Wrote new code locally, executed, committed through the connector and fetched exact matching blobs:
- polygon_render.py e585e5c6e8205475a575d6ef9825cbc39064e6b9 (b9bcff546cd796d2e6f4e0b0d5627ef18311960b)
- test_polygon_render.py 100c72e180613103bc94c050b06a7ffe22504ed1 (80fc40e925e98c25c037db79facec87602ed69f7)

## Open gates
No full CG-05.2 regression on this renderer, no randomized multicluster layout stress, no guaranteed endpoint angular separation, no crossing optimization or reciprocal arc separation, no exact text layout, no layout stability during expansion (same original IDs, different positions), no high-degree rendering test, no performance/memory scaling or CI. Sector palette has six colors, repeated for larger sector sets; needs distinguishable fallback. No arbitrary graph or production acceptance. Next RSNR-05.6: rerun nine-node regression on integrated renderer, test three or more multisite clusters, reciprocal arcs, high degree, closely spaced ports and stable placement; report route failures and visual conflicts. Real-record authorization/durability remain blocking for real data.
