# CG-05 — Degree-adaptive polygon glyph proposal

Status: PROPOSED, not adopted or computationally validated. This is a rendering alternative, separate from CG-04 reachability-preserving abstraction. Preserve the existing six-role classification and its tests.

## Mathematical encoding

For vertex v, let N^-(v) = {u : (u,v) is present}, d = |N^-(v)| and I(v) = {sigma(u) : u in N^-(v)}. Count distinct source vertices, not edge records, message volume, or distinct sectors. Repeated observations from one vertex do not increase d. A zero-weight present edge counts; an absent edge does not. Declare self-loop policy and observation window. The first prototype excludes self-neighbors from the glyph count and labels that convention explicitly; graph reachability and aggregation remain unchanged.

Variant A (degree geometry): d >= 3 gives a regular d-gon with one incoming attachment port at the midpoint of each side; d = 0,1,2 use a visibly distinct fallback glyph with the corresponding number of ports. If every side length is ell, circumradius R = ell / (2 sin(pi/d)); perimeter P = d ell. Fixed side length therefore causes the radius to grow asymptotically as d ell/(2 pi). At fixed radius, side length tends to zero. Neither strategy alone solves readability at high degree. Keep the existing role glyph or explicit role label as an independent channel. A degree polygon must not be interpreted as an actual receiver, relay or communication sector.

Variant B (sector distribution): group incoming neighbors by sector and let c_s = |{u in N^-(v) : sigma(u)=s}|. Then sum_s c_s = d. Allocate length L_s = P c_s/d along a fixed-perimeter boundary for d>0; label exact counts, use an accessible sector legend, and show d separately. This is a segmented border, not necessarily one straight side per sector. If literal straight sides have lengths proportional to c_s, nondegenerate polygon closure requires max(c_s) < sum of all other c_s; a 6:2:1 triangle cannot close. Use boundary arcs/segments instead. For d=0 no sector segments are defined.

## Aviation teaching use

Synthetic aircraft-receiver or logical message graphs only; distinguish observation from communication. Compare e.g. three sectors with 6,2,1 distinct source vertices to three sectors with 3,3,3 sources. Both have in-degree 9 and incoming-sector degree 3, but concentration differs. A shape cannot prove processing, forwarding, shared capacity, or path reachability. Sector membership and node IDs must be stable across comparable windows.

## Acceptance gate

1. Test d=0,1,2,3 and higher values; repeated edges and zero-weight presence; self-loop convention.
2. Verify exact port count and unique source assignment when individual neighbors are shown; aggregate at high degree and label d.
3. Verify finite coordinates, simple polygon, circumference/side-length identities within declared floating-point tolerance.
4. Verify sector segment lengths sum to P and ratios match c_s/d; avoid divide-by-zero.
5. Test relabeling equivariance of numerical encodings; deterministic drawing order requires a declared layout ordering and is not automatically invariant to identifier changes.
6. Compare fixed-role, regular polygon and segmented-border rendering on the same synthetic fixtures. Measure crossings, overlap, minimum port spacing, glyph area, and readability separately. Do not claim geometric simplification reduces graph algorithm complexity.
7. Render and inspect examples. Human legibility and choice of degree cap require review; no fixed cap selected yet.

CG-04 remains a separate ready pass; do not claim completion from this design record.
