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

## BOOK-R09.1 — release-validator repair (2026-12-04)

Baseline: `a36b6f727f1bc71cece21f3a9be5a68c0806961f`. R09-01 corrected the Git blob NUL separator and doubled escapes in the proof-ID pattern, seven editorial residue rules, display-delimiter check and inline-dollar check. Existing theorem records and manuscript content are unchanged. The existing operator-name macro check was already correctly escaped and was preserved.

- Local Python 3.13.5: `python -m unittest discover -s book/production -p test_validate_release.py -v` ran 10 regression methods in 0.189 s, exit 0. Isolated temporary fixtures used Git hash-object as a separate oracle, a ten-chapter proof register, valid and invalid IDs, stale chapter and dossier pins, missing anchors/fields/coverage/test paths, fenced code, escaped currency, all seven residue patterns and malformed equations. Tested validator blob `eb7fe919534f2f23c237748e27df14cb7be3c320`; tested regression blob `a936946cebd15b8ffca70c2c62150985a291cfc1`. Both match the Git objects prepared for this change.
- Independent connector-side structural audit at the baseline: 45 unique proof IDs, 10 covered chapters, zero pin/anchor/dossier-entry/candidate-path/required-field findings. Dossier pin matches. This is not a Python execution of the repository gate and does not certify any theorem.
- Independent JavaScript transcription of the corrected editorial scanner over the ten pinned chapter texts: 105 candidate findings (chapter order: 11, 11, 7, 8, 3, 12, 11, 12, 18, 12). Counts: navigation 20; internal-evidence 27; malformed or indented display delimiter 4; review-heading 12; internal-link 12; development-status 13; display boundary missing blank line 2; draft-label 9; agent-instruction 6. These are flags, not adjudicated defects or a Python scan result.
- Local Git clone failed because github.com could not be resolved; the full checkout Python proof/editorial gate, machine-index validator and flight-route laboratory regression were not executed in this pass. No new PDF or independent mathematical acceptance is claimed. The editorial gate remains open; full proof-integrity execution on a checkout remains required.

Disposition: validator correction and isolated regression PASS; full-repository execution PENDING. Next BOOK-R09.2: execute the corrected gate on a checkout, record its exact output, then complete Chapter 1 theorem-level review and test crosswalk. Do not repin the unchanged dossier or chapters simply to satisfy a check.

## BOOK-R09.2 — Chapter 1 mathematical review (2026-12-04)

Baseline `b269a9f7a86cb1c8ab07df82756c97e83ef547f8`. See the [Chapter 1 theorem-level addendum](../mathematical-validation.md#book-r092--chapter-1-theorem-level-review-2026-12-04) for assumptions, derivations, counterexamples, exact test mappings and execution evidence. R09-03 and R09-04 corrected; CH01-PUB-05 unit wording and missing exercise 5 incidence construction clarified. No numerical result changed. Original five proof-family IDs retained; five specific result IDs added. Chapter 1 and appended dossier repinned after review; Chapters 2–10 unchanged. Six new mathematical fixture tests passed locally on Python 3.13.5 in 2.473 s. Raw historical subsets independently recomputed via connector; full upstream acquisition, independent reviewer acceptance, citation apparatus and publication editing remain open.

GitHub DNS failure prevents a full local checkout. The next pass must execute the repository-wide proof/editorial, index, static build and laboratory gates in a full checkout; the new CI workflow is designed to make those results available on GitHub without local DNS. The editorial job is deliberately separate and fails while residue remains. No full-checkout CI result is claimed by this source record. BOOK-R09.3: verify Chapter 1 source citations, reader bibliography and formal editorial sequence against the corrected chapter.


## BOOK-R09.3 — Chapter 1 source and editorial review (2026-12-04)

Baseline `5ed0fdb6f11ebd3acca2a4403df57beb2c4cce44`; reviewed chapter blob `684c49e12251b5f8edd055d0c62808917c09a6d9`; revised chapter blob `8439fb218456e5540b2cd45abba98e0b88cbbbd2`.

### Previous execution evidence

GitHub Actions [47327925719](https://github.com/pskeffington/applied_network_science/actions/runs/47327925719), baseline commit above, Python 3.14.4: release-validator regression 10 tests in 0.167 s, PASS; proof integrity 50 records / 0 findings; index 280 baseline files / 282 paths / 10 chapters, PASS; chapter-link and cover path check PASS; seven flight-route modules 49 tests in 3.255 s, PASS. Editorial job reported 105 findings and failed as intended. This is new observed full-checkout evidence for the previous revision, not execution at the revised chapter.

### Chapter 1 claim-to-reference crosswalk

| Claim ID / location | Source ID and reader citation | Inspected locator and acceptance boundary |
|---|---|---|
| CH01-REF-01 / airport key | ANS-S101 / FAA (n.d.) | [Official Core 30 list](https://aspmhelp.faa.gov/index/Core_30.html): BOS, JFK, ORD, DEN identities checked on 2026-12-04. No route-existence evidence. |
| CH01-REF-02 / §§1.1, 1.4, 1.7 | ANS-S002 / Barrat et al. (2004); MX001–002 | Supplied PDF pp. 1–2, printed pp. 3747–3748, Weighted Networks Data; Centrality and Weights, eq. 2. Direct connections and 2002 available-seat weights, symmetric undirected treatment; source strength definition distinguished from directed original derivation. [PMID 15007165](https://pubmed.ncbi.nlm.nih.gov/15007165/) confirms DOI and journal metadata. MX003–004 remain in the internal register, not needed for Chapter 1 claims. |
| CH01-REF-03 / §§1.1, 1.7 | ANS-S001 / Guimerà et al. (2005) | Supplied PDF pp. 1–2, printed pp. 7794–7795, Abstract, Data and Large-Scale Structure: city aggregation, symmetrization, centrality/community interpretation. [PMID 15911778](https://pubmed.ncbi.nlm.nih.gov/15911778/) confirms DOI and journal metadata. No replication or present-day inference. |
| CH01-REF-04 / §1.7 | ANS-S004 / Sun (2021) | Supplied PDF p. 4 (imprint), p. 21 (printed p. 19), sec. 1.5; [institutional citation](https://research.tudelft.nl/en/publications/the-1090-megahertz-riddle-a-guide-to-decoding-mode-s-and-ads-b-si/). DOI and edition verified. Periodic broadcast distinguished from interrogation. Uploaded license CC BY-NC-SA 4.0 differs from institutional CC BY metadata; no source redistribution. |
| CH01-REF-05 / §1.7 | ANS-AV004 / Rahman et al. (2025); MX011 | Supplied PDF pp. 1, 4–5, sec. 3 and eq. 4: reception interval model and independent constant-p trials; deviations in tail acknowledged. [Publisher citation](https://journals.open.tudelft.nl/joas/article/view/7895) uses 2025, 2(2), DOI 10.59490/joas.2024.7895. PDF states published Oct 31, 2025; website states Nov 1, 2025; issue labeled 2024. Adopt preferred citation year, preserve exact date discrepancy. No receiver-data reproduction. |
| CH01-REF-06 / §1.7 | ANS-S011 / ICAO (2007) | Supplied Volume III, 2nd ed., July 2007, PDF pp. 1, 5, 7–8; amendment record through No. 93 applicable Nov 27, 2025; TOC printed iii–iv, Part I Chs. 3–6 (ATN, AMS(R)S, SSR Mode S air-ground data link, VDL). Verified headings only; prior catalog Amd 94 is distinct. |
| CH01-REF-07 / §1.7 | ANS-S010 / ICAO (2016) | Supplied Volume II, 7th ed., July 2016, PDF pp. 1, 5, 10, 119; amendment record through No. 94 applicable Nov 27, 2025; TOC printed viii and Chapter 8 heading printed 8-1 (page stamped Amd 91). Prior catalog Amd 95 distinct; not a clause-by-clause procedural or currency audit. |
| CH01-REF-08 / §1.7 | ANS-S103 / ICAO (2002) | Historical Volume IV, third edition July 2002, supplied PDF p. 1. Identified only to distinguish historical material from current authority. ANS-S012 remains a separate record. |
| CH01-REF-09 / §1.9 | ANS-S102 / OpenFlights (n.d.) | [Provider documentation and license](https://openflights.org/data.php) confirms historical directional route records, June 2014 end of updates and attribution/licensing terms. Source revision and filters in data guide; Core7 and Regional17 recalculated in R09.2. Full upstream reproduction and any final-publication licensing review remain pending. |

Seven supplied PDFs were text-extracted and the relevant pages rendered and inspected. Source SHA-256: Barrat 2e53863e8c19a631340dcaa67d65480e324d01835ab01a9d8b480280a381e6e4; Guimerà 150ebe11b7f7852d63fa4b56bff7559d020af3df14ca0e7718510bedeacf01e7; Sun 21c160ae51e89923effeed01eab15788bdf760ddde007c983c7ef13de37e1f9d; Rahman 5fc5bd26fdc91df3d1e1e5867af30efe8115e26cd403bfbf3525e98e78e9c46b; ICAO II 4389e4fd66f65ebdb67402ed14e5b70dbb6638c3c77ab495bae8f561d7600e99; ICAO III 5eef1d769f24d3082b79e580db97f2b58349d834675db57190830c507177b72b; historical ICAO IV ea9b9ad2e5c0d073003320f48d1edbeefc231a5329e40c98d3a5a20090a4558b. No PDFs copied into Git. Primary graph-theory textbook acquisition and exact Pinheiro comparison remain open. All source reviews performed by one reviewer; no independent source reviewer approval claimed.

### Relocation and publication decisions

- Removed duplicated top/bottom repository navigation from the reader-facing chapter, preserving the original text here: **Reader navigation:** [Contents](../outline.md) · [Next chapter →](./02-connectivity-and-reduction.md)
- Removed the internal aviation example standard link from the airport-key paragraph. Contract retained at [aviation-example-standard.md](../aviation-example-standard.md); the modeled scenario and limitations remain in the chapter.
- Removed the original internal Review status paragraph, preserved verbatim here: Original teaching draft. Finite route-laboratory checks are recorded in [BOOK-R06](../../laboratories/flight_routes/BOOK-R06.md); independent worldwide-source reproduction, primary graph-theory textbook acquisition, exact Pinheiro section mapping, editing, and LaTeX production remain open. No live operational use.
- Replaced literal source IDs and register pointers in §§1.1 and 1.7 with verified author-year citations; retain original source IDs in the source registers and above crosswalk. The original text remains available at the pinned baseline.
- Converted numbered solution paragraphs to separate bold-labeled paragraphs and moved the four indented display delimiters to column one. All 89 inline/display math expressions match after whitespace normalization. All numbered theorem, exercise and result anchors preserved; no numerical value or hypothesis changed. Chapter 1 repinned after this comparison. Original mathematical dossier and other 40 proof records unchanged.
- Added complete topology description in Figure 1.1 alt text. Underlying SVG unchanged. Accessibility of final PDF remains untested.
- Established [reader bibliography](../references.md) with nine entries, included once by both the three-chapter and ten-chapter development builders. Remaining chapters have not been converted or fully cited; this is the first installment of a book-wide bibliography, not full bibliography acceptance.
- Connector-side transcription of the editorial rules reports zero candidate findings in the revised Chapter 1; math content and local link targets checked structurally. Actual full-checkout Python regression and render evidence for the new revision remain separate. The other chapters still contain editorial residue.

Disposition: CH01-PUB-02 and -05 corrected in R09.2; CH01-PUB-03 verified for the cited editions and chapter headings; CH01-PUB-04 citation year reconciled, exact day discrepancy retained; CH01-PUB-06 alt text improved. CH01-PUB-01 addressed for Chapter 1 only; book-wide bibliography incomplete. CH01-PUB-07 and independent review remain open. Local Pandoc 3.1.11.1 and XeTeX binaries were observed; xelatex format and rsvg-convert were not found. No new full PDF compilation or rendered acceptance claimed. Next: BOOK-R09.4 Chapter 2 mathematics, with the new revision's integrity/laboratory/production checks and editorial findings reconciled first.


## BOOK-R09.4 — Chapter 2 mathematical review (2026-12-04)

Baseline `63c42179fec9e4d84a72d4d2e2de980ecf97671e`. Previous [CI run 47329315423](https://github.com/pskeffington/applied_network_science/actions/runs/47329315423), Python 3.14.4: 10 validator tests in 0.107 s; 50 proof records / 0 findings; 283 indexed paths; bibliography/link check PASS; 49 flight-route tests in 3.029 s PASS. Editorial job reported 94 findings, 11 fewer after Chapter 1 editing.

See [Chapter 2 theorem-level review](../mathematical-validation.md#book-r094--chapter-2-theorem-level-review-2026-12-04) for 17 records, derivations, counterexamples and test mappings. Fresh connector-side checks: 4,096 directed supports, 65,536 global and 983,040 sector ordered-pair comparisons, all 983,040 graph/partition/terminal configurations with 13,945,728 retained-pair comparisons, 61,440 weighted matrix/block sums, 64 undirected supports and 5,184 energy checks, 2,077 midpoint chords. All assertions passed. Regional17 and Core7 pinned subsets recomputed; no current flight inference. Source changes clarify mathematical domains, W notation, complexity, zero denominator, tangent and cyclic-shift scope. No numerical example changed. Register now 60 records; nine new Python test methods and five existing communication-graph modules included in CI; their execution must be observed separately.

Next BOOK-R09.5: reconcile new CI and conduct Chapter 2 citation, bibliography, instructional sequence and editorial review. Source locators, independent review, full upstream reproduction, PDF and print acceptance remain open. Other canonical chapters and cover assets unchanged.
