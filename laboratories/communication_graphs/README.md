# Communication graph laboratory

[Project home](../../README.md) · [Laboratory index](../README.md) · [Book contents](../../book/outline.md) · [Research program](../../research/RSNR-research-program.md)

The laboratory studies directed attributed graphs, sector aggregation, exact reachability and distance-preserving reduction, recoverable evidence and geometric presentation. Mathematical graph weights are distinct from rendering geometry.

## Study and evidence index

| Workstream | Records |
| :--- | :--- |
| Sector attribution and aggregation | [CG-01 baseline](#cg-01--sector-attributed-communication-graphs) · [CG-02](CG-02.md) · [CG-03](CG-03.md) · [CG-04](CG-04.md) |
| Geometry and rendering | [CG-05-polygon-proposal](CG-05-polygon-proposal.md) · [CG-05.1](CG-05.1.md) · [CG-05.2](CG-05.2.md) |
| Weighted reduction | [RED-02](RED-02.md) · [RED-03](RED-03.md) · [RED-04](RED-04.md) · [RED-05.2](RED-05.2.md) · [RED-05.3-literature](RED-05.3-literature.md) · [RED-05](RED-05.md) |
| Recoverable hierarchy | [RSNR-02](RSNR-02.md) · [RSNR-03](RSNR-03.md) · [RSNR-04](RSNR-04.md) |
| Display refinement | [RSNR-05.1](RSNR-05.1.md) · [RSNR-05.2](RSNR-05.2.md) · [RSNR-05.3-diagram-audit](RSNR-05.3-diagram-audit.md) · [RSNR-05.3-rectification](RSNR-05.3-rectification.md) · [RSNR-05.4](RSNR-05.4.md) · [RSNR-05.5](RSNR-05.5.md) · [RSNR-05.6](RSNR-05.6.md) · [RSNR-05.7](RSNR-05.7.md) · [RSNR-05.8](RSNR-05.8.md) · [RSNR-05.9](RSNR-05.9.md) · [RSNR-05.10](RSNR-05.10.md) · [RSNR-05.11](RSNR-05.11.md) · [RSNR-05.12](RSNR-05.12.md) · [RSNR-05.13](RSNR-05.13.md) · [RSNR-05.14](RSNR-05.14.md) |

## Run the tests

From the repository root:

```sh
cd laboratories/communication_graphs
python -m unittest discover -v
```

This is a reproduction command, not a reported fresh execution. Historical results and input restrictions are in the linked records. RSNR-05.14 records synthetic corner-rounding tests; general visual acceptance remains open. RSNR-05.15 implementation files exist, but its dedicated acceptance record is outstanding. Follow the [scope decision and next comparison gates](../../ROADMAP.md#scope-decision--2026-11-30) rather than treating rendering as the research endpoint.

## CG-01 — Sector-attributed communication graphs
Status: local computational tests passed; independent review pending.
Define I(v) and O(v) as sets of distinct source and destination sector labels. Classification precedence: both empty=isolated; both cardinalities >1=hexagon; incoming >1=rectangle; outgoing >1=diamond; union cardinality=1=circle; otherwise bridge (triangle). Processing is independent metadata. Shape assignments are textbook conventions, not ICAO standards. Sector means a declared partition, not necessarily ATC airspace.
For one-hot membership H and nonnegative adjacency A, Q=H^T A H. Since H 1=1, total matrix weight is preserved, including diagonal entries. Every original path maps to a quotient walk, but the converse fails: a->b1 and b2->c, with b1,b2 in the same sector and no connecting edge. For equitable outgoing partitions AH=H B where B=(H^T H)^(-1)Q: each row of AH is constant within its sector, hence equals its sector mean. This condition does not imply preservation of every individual endpoint pair.
Local execution: python test_graph.py; four unittest methods passed, 0.545 seconds observed. Exhaustive 4096 loopless directed graphs on four labeled vertices, three selected partitions each, 12288 graph-partition cases; seven classification fixtures, one weighted example and one explicit counterexample. Runtime is test duration, not a benchmark. No live aviation data. Reachability tests use binary positive edges; zero-weight edges need separate presence masks and signed weight cancellation is outside scope. Labels must be contiguous zero-based integers. Empty graphs and malformed matrices are not supported by this fixture. Rendering, layout optimization, performance benchmarks and independent review remain pending.
The original CG-01 follow-on work is documented in CG-02 through CG-05 above; full-scale benchmarking and independent review remain separate gates.
