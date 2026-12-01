# Chapter-by-chapter publication review

**Review began:** 2026-12-01
**Purpose:** Track reader-facing editorial, citation, technical-scope, accessibility, and production findings for the ten canonical chapters. Review proceeds in chapter order. Findings are not author-approved chapter edits.

## Review protocol

- Check each chapter against the repository's authoring contracts, evidence registers, linked code/data records, and existing mathematical validation.
- Verify source-backed statements against primary or authoritative sources where access permits; record unresolved edition, locator, and bibliographic details.
- Separate manuscript quality from empirical reproduction, software tests, and PDF/print acceptance.
- Record chapter blob identity and exact findings. Do not rewrite canonical text as part of a review-only pass.
- This repository has an AGENTS.md with workflow and evidence rules, but no additional SKILL.md or local agent-skill files.

## Chapter 1 — Graph theory and aviation network representation

**Status:** Reviewed; revisions required before publication.
**Chapter blob reviewed:** 9a9d387899e9b3ceedfdae24d5b24756725f8127
**Review basis:** Chapter text, figure SVG, aviation-example and notation contracts, data guide, chapter map, source register, mathematical crosswalk, production builder, and current production handoff. The proof review is also recorded in [the mathematical validation dossier](../mathematical-validation.md).

### What is working

- The chapter states that its route example is hypothetical and distinguishes transportation edges from receiver-observation edges.
- The notation is introduced before use, and the directed-degree, walk-counting, and Laplacian results include proofs.
- Worked examples and selected solutions let readers check the small matrices by hand.
- The chapter repeatedly limits historical route data and observation records so they are not mistaken for current schedules, passenger volume, or communication.
- The abstract airport aliases and the four named airports are consistent with the FAA Core 30 list.

### Findings

| ID | Priority | Location | Finding and publication action |
|---|---|---|---|
| CH01-PUB-01 | Blocker | Chapter citations; book production | The chapter uses author-year/page references plus internal IDs such as ANS-S001 and MX001–MX004, but the manuscript build concatenates chapter files only and has no reader-facing bibliography or reference-processing step. The research TSV registers are not part of the compiled book. Add a complete, consistently styled bibliography to the book package and connect every author-year citation and internal evidence ID to it. |
| CH01-PUB-02 | Major | §§1.1–1.3 | Definition 1.1 permits parallel edges, while Proposition 1.1 and Theorem 1.2 use a binary adjacency matrix. For a multigraph, a binary matrix collapses parallel edge instances; its powers count vertex-sequence walks in the collapsed graph, not edge-distinct walks. State that these results concern a simple graph, or define a multiplicity-valued adjacency matrix for multigraph walk counts. Clarify whether the edge relation counts unique airport pairs or event instances. |
| CH01-PUB-03 | Major | §1.7, ICAO paragraph | The claim assigns subjects to particular Annex 10 chapters in Volumes II and III. The source register identifies the editions but says exact clause and amendment review is pending. The public ICAO page confirms Annex 10's volume/part structure, not these chapter-level assignments. Before publication, verify the exact edition/amendment and chapter titles against an authoritative copy and cite that locator, or narrow the prose to the broader architecture supported by the public catalog. |
| CH01-PUB-04 | Major | §1.7 and source apparatus | The Sun section 1.5 locator and the Rahman reception-model claim are supportable, but the final manuscript needs complete references. The journal page lists Rahman's article as a 2025 citation while the issue label and DOI contain 2024; the source register records a 2025-10-31 print date, and the publisher page says 2025-11-01. Reconcile the date using the publisher's preferred citation metadata. |
| CH01-PUB-05 | Minor | §1.4 | The capacity weights are introduced in seats per illustrative week, but the next sentence calls the out-strength 300 seats per period. Use the same unit phrase in both places, or define “period” as that illustrative week. |
| CH01-PUB-06 | Minor | Figure 1.1 | The Markdown alternative text says only “Four-airport directed teaching graph.” It does not expose the topology to a reader who cannot inspect the SVG. Provide concise equivalent text listing the four nodes and five directed edges; retain the caption's statement that the layout is not geographic. |
| CH01-PUB-07 | Production gate | Entire chapter | The static chapter/link check passes, but the full PDF build remains blocked by the missing TeX format file and SVG converter documented in R03. No typeset equations, table fit, figure rendering, page breaks, or accessible PDF output has been accepted. Re-run the complete build and inspect the resulting pages after the toolchain is repaired. |

### Source checks completed

- The FAA ASPM Core 30 page includes BOS, JFK, ORD, and DEN, supporting the identity reference for the example: [FAA Core 30](https://aspmhelp.faa.gov/index/Core_30.html).
- Barrat et al. describe their 2002 airport network using available-seat weights and state that they analyze a symmetric undirected representation because reciprocal seat counts are identical for most edges. The chapter's short historical description is accurate within that scope: [primary article, PNAS/PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC374315/).
- Guimerà et al. analyze locales rather than individual airports, group airports serving the same city, and symmetrize the nearly symmetric adjacency matrix. The cited historical description is accurate: [primary article, PNAS/PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC1142352/).
- Sun's second edition defines ADS-B as periodic broadcast without surveillance interrogation in section 1.5: [publisher PDF, section 1.5](https://books.open.tudelft.nl/home/catalog/download/11/14/69?inline=1#page=21).
- Rahman, Ellerbroek, and Hoekstra's paper models ADS-B reception probability using OpenSky data: [journal article and publisher citation](https://journals.open.tudelft.nl/joas/article/view/7895).
- ICAO's public CNS page confirms Annex 10 Volume III is Communication Systems and Part I is Digital Data Communication Systems; it does not resolve the chapter-by-chapter claim: [ICAO CNS section](https://www.icao.int/communications-navigation-and-surveillance-cns-section).

### Chapter 1 disposition

**Not publication-ready yet.** Resolve CH01-PUB-01 through CH01-PUB-04 before external release. CH01-PUB-05 and CH01-PUB-06 are low-cost editorial/accessibility revisions. CH01-PUB-07 remains a separate production acceptance gate. No canonical chapter text was changed during this review.

## Remaining chapters

Chapters 2–10 have not yet received a publication review in this log. Their mathematical proof review is not a substitute for citation, editorial, accessibility, or print review.
