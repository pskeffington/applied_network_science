# RSNR-05.10 — Capacity-aware incoming-star layout and viewport correction

Status: REVIEW for the tested incoming-star and legend fixtures; general renderer remains IN PROGRESS.

Implemented an opt-in adaptive_star renderer for one retained incoming-star hub with separate source-only circular/aggregate containers. Mathematical graph, source membership, costs and witness references are not altered. Hub radius is max(13, g/(2*sin(pi/n))) + 2 for n>=2 (13+2 for one attachment). Sources sorted by group then vertex ID, assigned evenly spaced radial bearings, source container centered on mean of its retained marker positions and sized to contain those markers plus margin. Six candidate ring radii; accept first satisfying disjoint conservative envelopes and unrelated marker/envelope centerline clearance. All arc endpoints clipped radially using individual marker radii. Unsupported topology or exhausted candidate search raises rather than dropping arcs. Uses existing SVG renderer and replaces only the hub marker's serialized radius; this compatibility adapter is not general variable-radius routing. New fit_labels.fit expands viewBox and background using Pillow text bounds with margin, retaining original graph coordinates; does not relocate labels or certify text-to-edge clearance.

Observed local execution in /mnt/data/rsnr0510:
- python -m unittest -v test_adaptive_star: 3 tests, 0.108 s, OK.
- Combined python -m unittest -v test_polygon_render.Tests test_reciprocal_routes.Tests test_render_pipeline.Tests test_port_spacing.Tests test_stress.Tests test_adaptive_star.Tests: 17 tests, 27.303 s, OK. The fixed-radius high-degree regression passes by reporting expected infeasibility, not by eliminating its conflicts.
- Same 25-source, six-container fixture as RSNR-05.9: 25 arc keys and 26 retained IDs, all 676 ordered query distances checked against direct star distance oracle; arc cost/witness/derived flags checked, marker containment, outward endpoint tangents, minimum marker and envelope clearance verified. Hub radius 33.914919; minimum attachment gap 8.501333 (required 8); no attachment conflicts by minimum gap; unrelated marker clearance 210.820898, unrelated envelope clearance 97.753508 (required 4). Text audit observed 65 text items, zero bounding-box overlaps, zero clipped. Text audit counts are observed, not asserted in the hub test. Radial layout changes centers and substantially expands canvas; no controlled compactness/speed comparison. Labels are very small in a fit-to-width view, so zoom/readability remains an issue.
- Three-cluster collapsed fixture regenerated in test_legend, one clipped legend before fit, zero after; zero text-box overlaps before/after. Underlying 36 query distances checked by existing stress verifier. SVGs rasterized and inspected; legend fits, but one cost label near a line remains crowded. No exact text-to-path/arrowhead clearance check.
- Invalid empty graph and nonpositive gap rejected; broader unsupported topologies and exhausted search not exercised in new tests.

Verified exact local git hash-object matches fetched Git blobs:
adaptive_star.py f52df7dd944683fc4fe098e6fe60274308cfd718 (6e71aee891f0da930966d5511413edede1315f4c)
fit_labels.py ada4474e04fb72b05b1be535ed59195e208d1841 (ccf91bda1352b3a9ac1ba80cf4b8bead8f198f9e)
test_adaptive_star.py b529caf6986113b5502c7297216d2a68b69dbc46 (d0b5b9c15765fb8a3f5a092460b28141848c4c96)
Prior polygon_render.py, port_spacing.py, test_stress.py and label_audit.py verified unchanged.

Next RSNR-05.11: integrate per-marker radii into general renderer and safety predicates instead of string replacement; test multiple high-degree vertices, mixed reciprocal arcs and dense/randomized multicluster views; quantify compactness, route crossings, text-to-path clearance and expansion stability. RSNR-06 pending. No real records, independent review, CI or Arch Notebook modifications.
