# Emergency medical information continuity: a network-science laboratory

[Book contents](../../outline.md) · [Teaching plans](../README.md) · [Fictional event dataset](../../data/synthetic/datasets/ems-events-fictional.csv)

## Learning objectives

Translate a tabular event history into a directed graph, distinguish aggregate from episode-level reachability, compute count-weighted degree and normalized weights, and reduce a representation without losing declared information.

## Context and data

In humanitarian rescue and emergency medicine, clinical information must remain interpretable across service handoffs. A mathematical representation can expose incomplete documentation, but a recorded timestamp alone does not establish that an information exchange or medical intervention occurred.

This laboratory uses 120 entirely fictional episodes, each containing five event categories inspired by the public NEMSIS 3.5.0 eTimes documentation. No actual patient records, treatment outcomes or operational rescue routes are included. All numeric offsets are arbitrary classroom values, not clinical response-time targets. The dataset is a long table keyed by episode ID and event type. Recorded values are integer seconds relative to notification; a blank value has an explicit missing status. The unit of analysis is the fictional episode.

| Vertex | Event category | Public schema element |
|---|---|---|
| A | Emergency call | eTimes.01 |
| B | Notification | eTimes.03 |
| C | Patient contact | eTimes.07 |
| D | Scene departure | eTimes.09 |
| E | Destination arrival | eTimes.11 |

Source: National EMS Information System, version 3.5.0, [eTimes documentation](https://nemsis.org/media/nemsis_v3/release-3.5.0/DataDictionary/APIs/EMSDataSetAPI/eTimes_v3_xsd.html). The teaching schema is an inspired subset, not an XML-compliant implementation.

## Part 1. Construct the graph (Chapters 1–2)

Draw five labeled vertices. Connect consecutive event categories only when both values are recorded within the same episode. Do not connect nonconsecutive events to bridge missing values. Use arrowheads to indicate record order, not communication direction.

| Event pair | Number of recorded pairs | Sum of fictional intervals (seconds) |
|---|---:|---:|
| A to B | 102 | 529 |
| B to C | 105 | 532 |
| C to D | 85 | 445 |
| D to E | 80 | 358 |

1. Construct the binary adjacency matrix and the count matrix in vertex order A, B, C, D, E.
2. Compute the number of distinct directed arcs, directed density and the number of reachable ordered distinct vertex pairs in the aggregate graph.
3. Explain why aggregate A-to-E reachability does not establish complete documentation for every episode.

## Part 2. Weights and normalization (Chapters 3, 5–6)

Let the count matrix be $\mathbf C$, with entry $C_{ij}$ equal to the number of episodes containing a recorded adjacent pair. Compute the outgoing and incoming count strengths. Verify that their sums equal the total number of counted pairs.

Define row normalization by

$$
P_{ij}=\frac{C_{ij}}{\sum_k C_{ik}}
$$

for rows with positive sums. Retain a zero row otherwise. Define pair coverage as $C_{ij}/120$.

4. Calculate both normalized matrices. Explain why row normalization obscures variation in record coverage.
5. Compute mean fictional interval for each existing arc using its own paired-record denominator. Explain why summing these four means does not necessarily estimate the mean duration among complete episodes.
6. Calculate complete-episode coverage and total adjacent-pair coverage out of the 480 possible pairs. Explain why neither is a survival probability.

## Part 3. Episode-level temporal representation (Chapter 8)

For episode SYN-00001 the recorded timestamps are -6, 0, 7, 10, and 16 seconds.

7. Draw its five-node event graph and label each arc with the difference of its endpoints. Verify telescoping: the sum of adjacent differences equals the last timestamp minus the first.
8. Select an incomplete episode with recorded endpoints and a missing internal value. Draw only supported adjacent pairs. Distinguish the endpoint difference from a fully documented sequence of adjacent intervals.

## Part 4. Graph reduction as representation (Chapters 2 and 9)

9. For the complete episode in Part 3, compress the contiguous internal record sequence B, C, D into a single abstract summary vertex S. Retain original timestamps and ordered membership as metadata. Draw the quotient path A, S, E. Declare what is preserved (endpoint reachability and total interval when the internal contribution is retained) and what is not (original internal vertex count and individual event intervals in the drawing alone). Do not apply this compression as a clinical process change.
10. Formulate the smallest number of displayed summary vertices for this specific complete record path while keeping A and E distinct and keeping one summary vertex for the internal record block. Prove optimality under these representation constraints. Explain why this does not optimize actual medical resources.

## Part 5. Typed relations (Chapter 10)

11. Draw a separate conceptual information-service graph with fictional categories for recording, transfer of documentation and receipt of documentation. Label each relation as conceptual, not observed. Contrast its vertices and edge semantics with the event graph. Do not infer communication endpoints, channels, actual service contacts or patient movements from timestamps.

## Submission

Submit original and reduced graph drawings, matrices, calculations, a reproducible analysis of the supplied CSV, and a short interpretation of data limitations. All figures must specify whether the relationship is recorded in the fictional fixture, derived mathematically, or conceptual.

The purpose is to learn graph representation and the limits of incomplete information. No clinical effectiveness or operational inference is warranted.

[Instructor solutions and assessment](ems-record-continuity-solutions.md)
