# PUB-04 — Abstract event-record graph

This graph represents adjacent documented event categories in the fictional teaching fixture. An arc is a pair of recorded adjacent event types within one episode, not a communication channel or an actual transfer route. Missing intermediate events do not create shortcuts.

## Conceptual drawing

```mermaid
flowchart LR
 A[Call record] -->|102| B[Notification record]
 B -->|105| C[Contact record]
 C -->|85| D[Departure record]
 D -->|80| E[Arrival record]
```

## Mathematical representation

Order vertices A through E as shown. Define C_ij as the number of fictional episodes in which both consecutive events i and j are recorded. The adjacency A_ij is 1 when C_ij is positive and 0 otherwise. All other entries are zero.

| Pair | Count | Complete-episode count | Incomplete-episode count | Sum of fictional intervals (s) |
|---|---:|---:|---:|---:|
| A to B | 102 | 62 | 40 | 529 |
| B to C | 105 | 62 | 43 | 532 |
| C to D | 85 | 62 | 23 | 445 |
| D to E | 80 | 62 | 18 | 358 |

Normalize each positive count row by its row sum; leave zero rows zero. This yields four unit entries, because each nonterminal vertex has only one allowed successor. The last row is zero and the matrix is not a full stochastic matrix. This normalization describes the distribution of counted adjacent pairs conditional on an outgoing pair, not probability of care completion. Pair coverage is C_ij/120, which retains the difference between observed pair counts. Neither measure is a survival probability. Sum of intervals and mean interval (sum/count when count is positive) are distinct weights; no absent edge has an estimated mean.

## Reproduction

From repository root:
```sh
python book/data/synthetic/generators/event_graph.py book/data/synthetic/datasets/ems-events-fictional.csv
python -m unittest discover -s book/data/synthetic/generators -p 'test_*.py' -v
```

JavaScript regenerated all 600 committed rows exactly as parsed, calculated the matrices, and checked count decomposition. Python runtime and independent reviewer remain pending. No empirical calibration, actual care outcomes, clinical timing targets, or military operational network data are represented. The diagram is a conceptual data-record sequence only.
