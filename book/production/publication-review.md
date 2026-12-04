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


## BOOK-R09 — coordinated review intake (2026-12-04)

Baseline: `61e00216c5efe72ac7f8e12ece86ced9cb752808`. Review workstreams were applied by one assistant, not independently executed agents. All ten chapter sources were retrieved and screened for section order, draft residue and proof-register pins. Detailed mathematical inspection in this intake is limited to selected Chapter 1, 2, 9 and 10 claims; no chapter is certified. The local publication skills now exist under .agents/skills; the earlier protocol's statement that none exist describes its original review date only.

| ID | Severity | Evidence and action |
|---|---|---|
| R09-01 | Blocker | validate_release.py: blob() uses a two-character backslash-zero byte suffix rather than the Git NUL separator; proof ID and editorial regexes contain doubled escaping. Source inspection confirms literal doubled backslashes. Repair and test the validator against known Git blobs, valid IDs, real residue and malformed equations before trusting its output. No validator execution claimed. |
| R09-02 | Major | All 45 proof-family records have matching chapter blob pins and the dossier blob matches; all 45 still record independent review pending and exact test case unmapped. Split families and map actual assertions chapter by chapter. |
| R09-03 | Major | Chapter 1 §§1.1–1.3: binary adjacency does not count edge-distinct multigraph walks. Two parallel arcs u→v give binary A_uv=1 but two edge-distinct length-one walks. State simple-graph domain or define multiplicity adjacency. Existing CH01-PUB-02 confirmed. |
| R09-04 | Major | Chapter 1 Definition 1.3: the current cycle wording admits the zero-length closed walk unless positive length is required; explicitly require positive length and preserve the undirected simple-graph minimum of three. |
| R09-05 | Major | Chapter 1 §1.7 and Chapter 2 §2.7: uploaded ICAO Annex 10 Vol III second edition, amendment record through 93, contents pp. iii–iv confirms Part I chapters 3–6 (ATN, AMS(R)S, Mode S air-ground data link, VDL). Vol II seventh edition amendment record through 94 needs exact chapter 8 locator checked before closure. Preserve edition-specific attribution. |
| R09-06 | Major | Chapter 9 §9.7 correctly requires no worse in all objectives and strictly better in at least one; dossier calls dominance a componentwise partial order without separating reflexive weak order from strict dominance. Clarify dossier, do not change correct chapter formula. |
| R09-07 | Major | Chapters 2, 4, 8, 9 and 10 contain substantive material after Chapter synthesis. Move instructional extensions before synthesis, with reviewed relocation and map refresh. All ten chapters retain review-status/gate headings; Chapter 8 and 9 contain Codex wording. |
| R09-08 | Blocker | build.py stages only chapter Markdown and has no bibliography processing. Existing CH01-PUB-01 remains open; construct a reader bibliography with claim/source crosswalk before release. |
| R09-09 | Blocker | R03 historical full PDF failure remains unresolved in inspected evidence. No fresh Python regression, release validator or PDF build was executed in this intake. |
| R09-10 | Major | Chapter 10 §10.9: Little's law example arithmetic is correct (20 × .25 = 5), but theorem conditions should be stated rather than referred to generically; source theorem review remains open. |

### Next workstream sequence

1. Repair and exercise the release validator, including regression tests for known blob digest and positive/negative regex fixtures.
2. Chapter 1: complete theorem-level review, verify exact ICAO locators and bibliography, reconcile the multigraph/cycle domains, run mapped tests and record revision-linked editorial changes.
3. Continue Chapters 2–10 individually using the same proof, citation, code and editorial gates; verify real-data examples separately. Prioritize the Chapter 2 reduction assumptions, Chapter 6 observation model, Chapter 9 optimization and Chapter 10 theorem conditions.
4. Repair PDF toolchain, build and inspect every page; author approval remains a separate gate.

No chapter, proof register, artwork, code or data was modified during this review-only intake. Existing historical evidence remains intact.
