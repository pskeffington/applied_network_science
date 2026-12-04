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


## BOOK-R09.5 — Chapter 2 source and editorial review (2026-12-04)

Baseline `e9678d2fd3dadef95b0877ecfdf17c3f4ed99f47`; reviewed chapter blob `2b3ad217602696d05e4f1c769e53aa5031402070`; revised blob `06c4bc3bdae196bb3c6142671e82f472cfcf30f3`.

### Observed execution at baseline

[Textbook validation run 47331991505](https://github.com/pskeffington/applied_network_science/actions/runs/47331991505), job 145037687088, Python 3.14.4. Release validator: 10 tests in 0.109 s PASS; proof integrity: 60 records / 0 findings; index: 282 baseline files / 284 paths / 10 chapters PASS; bibliography, chapter links and cover-path check PASS; flight-route regression: 49 tests in 2.992 s PASS; communication-graph regression: 34 tests in 11.042 s PASS, including all nine Chapter02Tests methods. Existing test_reachability output global=4096, sector=61440, boundary=61440, boundary pairs=866640; test_invariance reported 1474560 relabeling comparisons. Editorial job 145037686599 failed with 94 findings; not a computational regression failure. README cover QA passed. No new-revision execution inferred.

### Claim-to-source crosswalk

| Claim / section | Register and reader citation | Locator and boundary |
|---|---|---|
| CH02-REF-01 airport key | ANS-S101 / FAA (n.d.) | Reuse Chapter 1 reviewed Core 30 identities; identical aliases, no actual-route claim. |
| CH02-REF-02 §2.2 SCC and linear DFS | H023 / Tarjan (1972) | [Original PDF](https://www.cs.cmu.edu/~cdm/resources/Tarjan1972-sccs.pdf), printed p. 155 / PDF p. 10, Section 4 Definition 4 and Lemma 9; printed pp. 157–158 / PDF pp. 12–13, STRONGCONNECT and Theorem 13. Rendered pages inspected; [SIAM DOI](https://doi.org/10.1137/0201010) confirms identity. Distinct from implemented two-pass code. |
| CH02-REF-03 §2.2 linear SCC/data-flow | H024 / Sharir (1981, abstract) | [Publisher abstract](https://www.sciencedirect.com/science/article/pii/0898122181900080) and [TAU metadata](https://cris.tau.ac.il/en/publications/a-strong-connectivity-algorithm-and-its-applications-in-data-flow/) confirm identity and linear SCC/data-flow application; full text not retrieved; no exact original proof locator claimed. |
| CH02-REF-04 §2.2 two-pass name and order | ANS-S104 / Sedgewick & Wayne (n.d.) | [Algorithms companion, Section 4.2](https://algs4.cs.princeton.edu/42digraph/), Strong connectivity proposition and Exercise 5 explicitly allow switching graph/reverse-graph traversal order. [Reference list](https://algs4.cs.princeton.edu/references/) links Sharir to Kosaraju's algorithm. Secondary teaching source, not historical-priority proof. |
| CH02-REF-05 §2.3 recurrence | H022 / Warshall (1962) | [Original PDF](https://deltadbu.github.io/UCAS_algorithm_course/Lectures/Warshall1962.pdf), printed pp. 11–12 (PDF pp. 1–2), theorem and p. 11 footnote 3; rendered pages inspected. [DBLP](https://dblp.org/rec/journals/jacm/Warshall62.html) and [CiNii/Crossref](https://cir.nii.ac.jp/crid/1361699994548282496) confirm bibliographic identity. Original initializes M, not I OR M; textbook reflexive convention explicit. Dense cubic-time claim is implementation analysis. |
| CH02-REF-06 §2.7 aviation architecture | ANS-S011, ANS-S010 / ICAO (2007, 2016) | Reuse Chapter 1 verified edition-specific headings and amendment records (III through 93, II through 94); no new clause or current-standards claim. |
| CH02-REF-07 §2.7 historical networks | ANS-S001, ANS-S002 / Guimerà et al. (2005), Barrat et al. (2004) | Reuse Chapter 1 inspected printed pp. 7794–7795 and 3747–3748; historical transportation representations only. |
| CH02-REF-08 §2.7 reception | ANS-AV004, MX011 / Rahman et al. (2025) | Reuse Chapter 1 verified Section 3, pp. 4–5, eq. 4; observed reception need not include all transmissions. Prior PDF/publisher date discrepancy retained. |
| CH02-REF-09 §2.10 historical exercise | ANS-S102 / OpenFlights (n.d.) | Same pinned source, licensing and filters as Chapter 1. Regional17 recomputed in R09.4 and baseline CI; full upstream reproduction pending. |
| CH02-REF-10 spectral supplement | ANS-S090, MX030–031 / Fiedler (1973) | [DML-CZ original PDF](https://www.dml.cz/bitstream/handle/10338.dmlcz/101168/CzechMathJ_23-1973-2_11.pdf), PDF pp. 2–3, printed pp. 298–299, Sections 1–2. Rendered pages inspected; source A(G), U and a(G) correspond to textbook L, D and lambda_2. Variational principle for symmetric PSD Laplacian confirmed, source invokes Courant. K7 example textbook derivation, not a source measurement. |

### Relocation and editorial decisions

Removed duplicated navigation: **Reader navigation:** [← Previous chapter](./01-graph-theory.md) · [Contents](../outline.md) · [Next chapter →](./03-degree-and-strength.md)

Removed initial label "Draft for independent mathematical review." Retained prerequisites and graph domains. The original review paragraph is preserved here:

## Review status
The mathematical proofs are original instructional derivations; independent review, exact primary-source proof locators, typesetting, full model empirical validation and instructor acceptance remain pending. The local implementation passed exhaustive small-graph and seeded tests; neither actual aviation deployment nor performance gain is claimed. Exercises use synthetic relations and abstract vertex aliases; the airport scenario key supplies real-world context.

Converted internal citation IDs, model pointers and CG labels to author-year citations or descriptive terms. Existing internal source records and model contract remain available. Recast renderer and reachability commands as student laboratory activities with explicit deliverables; historical evidence remains [CG-04](../../laboratories/communication_graphs/CG-04.md) and [CG-05.2](../../laboratories/communication_graphs/CG-05.2.md). All original renderer metric values and failure conditions retained. Separated six selected answers; improved Figure 2.1 alt text; SVG unchanged. Moved spectral supplement before synthesis without renaming its heading. Removed stale "No spectral software test is claimed" sentence: exact eigenvector/nullity fixtures now passed, not eigensolver certification. Added missing equation boundary and consistent proof labels. All 56 inline/display mathematical expressions match after whitespace normalization, numbered headings, assumptions and numerical examples retained. Repin only Chapter 2's 17 records; mathematical dossier and other 43 proof records unchanged. Recorded verified execution in Chapter 2's proof records, independent approval remains pending.

Added five reader references (Fiedler, Sedgewick & Wayne, Sharir, Tarjan, Warshall), total 14. Updated H022–H024 and ANS-S090; new ANS-S104 secondary companion entry. No external PDF copied into repository. The Chapter 1 reference verification is reused for the same scope, not newly certified. Connector-side reproduction of editorial scanner reports zero Chapter 2 findings; final full-checkout Python run and PDF acceptance separate.

Disposition: Chapter 2 citation/editorial pass complete within documented evidence limits. Sharir full text and historical priority, primary graph-theory textbook acquisition and exact Pinheiro mapping, independent review, full upstream data reproduction and PDF/print acceptance remain open. Next BOOK-R09.6: Chapter 3 mathematical review after reconciling current CI.

### Additional register-integrity finding

Precommit structural check found pre-existing duplicate historical identifiers H028 and H029 in both baseline and prepared revision (41 records, 39 unique IDs). The four rows are H028: Kuhn (1955), The Hungarian method for the assignment problem; H029: Edmonds; Karp (1972), Theoretical Improvements in Algorithmic Efficiency for Network Flow Problems; H028: Rose, D. J.; Tarjan, R. E. (1978), Algorithmic Aspects of Vertex Elimination on Directed Graphs; H029: Lipton, R. J.; Rose, D. J.; Tarjan, R. E. (1979), Generalized Nested Dissection. No new collision was introduced. Neither identifier is cited by Chapter 2. Do not renumber these rows until dependent citations and crosswalks are inventoried. Schedule a dedicated historical-register reconciliation pass before book-wide reference acceptance. The sector register has 108 unique IDs and consistent 13-column rows; historical records retain their existing 12-column format. This finding remains open.


## BOOK-R09.6 — Chapter 3 mathematical review (2026-12-04)

Baseline `f381635a83af14326eb6c1503c1c553c3b808142`. Previous [CI run 47333033664](https://github.com/pskeffington/applied_network_science/actions/runs/47333033664), integrity-and-labs job 145041272862, Python 3.14.4: 10 validator tests in 0.120 s PASS; 60 proof records / 0 findings; 284 indexed paths; bibliography/link check PASS; 49 flight-route tests in 3.375 s PASS; 34 communication-graph tests in 12.114 s PASS. Editorial job 145041272215 reported 83 findings (11 eliminated by Chapter 2 editing). Cover QA passed independently.

See [Chapter 3 theorem-level review](../mathematical-validation.md#book-r096--chapter-3-theorem-level-review-2026-12-04) for eleven results, derivations and mapped assertions. Connector-side mathematical checks passed for all 4,096 directed four-vertex supports, 64 undirected supports, and 4,096 rectangular 3-by-2 count matrices with 36,864 projection-entry comparisons. Recomputed all seven airport strengths and reconciled every one of the 42 Core7 ordered-pair counts to the historical raw subset. All existing numerical examples and exercise values matched. Added the degree-distribution and mean-density identity as a small instructional extension aligned to Chapter 4 normalization; tightened graph domains, zero/unknown semantics, strength units and complexity assumptions. No new empirical claims. Proof register expanded from 60 to 68 records. Seven new Python methods added to the existing full-checkout CI; execution must be observed before claiming PASS. No changes to production laboratory implementations, datasets or other canonical chapters.

Next BOOK-R09.7: reconcile new CI and complete Chapter 3 source, bibliography and editorial review, including Barrat historical totals, Sun/Rahman locators/year and T-100 capacity distinction. Historical-register ID collisions H028/H029 remain open; separate reconciliation needed. Full upstream reproduction, independent review and PDF/print acceptance remain outstanding.


## BOOK-R09.7 — Chapter 3 source and editorial review (2026-12-04)

Baseline `06033f319d600932dc7a77d2ab3481f81e5e41fc`; original Chapter 3 blob `7ee8c09351cb03d9a007b5ae628df67d39837ca8`; revised blob `0a3c40123c3e0a069db5f0c9675159c01dbd7ff3`.

### Observed execution at baseline

[Textbook validation run 47335051702](https://github.com/pskeffington/applied_network_science/actions/runs/47335051702), job 145048167880, Python 3.14.4: 10 validator tests in 0.193 s PASS; 68 proof records, zero findings; 285 indexed paths / 10 chapters; bibliography, links and cover path PASS; flight-route regression 56 tests in 4.911 s PASS including all seven Chapter03Tests methods; communication-graph regression 34 tests in 16.204 s PASS. Total 100 Python methods passed. Editorial job 145048168318 failed with 98 findings (22 in Chapter 3, including cascaded delimiter flags); cover QA passed. These are baseline results, not a new-revision run.

### Claim-to-source crosswalk

| Claim / section | Source ID and citation | Verified locator and scope |
|---|---|---|
| CH03-REF-01 airport key | ANS-S101 / FAA (n.d.) | Same previously verified Core 30 identities; no route existence inference. |
| CH03-REF-02 §3.2 historical network counts | ANS-S002 / Barrat et al. (2004) | Supplied PDF p. 1, printed p. 3747, Weighted Networks Data, WAN paragraph: 2002 IATA available-seat data, 3880 vertices, 18810 edges, average degree 9.70. Rendered page inspected; independent arithmetic 2*18810/3880=9.695876...; not upstream empirical reproduction. |
| CH03-REF-03 §3.2 strength | ANS-S002, MX001–002 / Barrat et al. (2004) | Supplied PDF p. 2, printed p. 3748, Centrality and Weights, equation 2; rendered page inspected. Original symmetric graph and available-seat weight distinct from realized passengers. Directed and constant-weight teaching derivations are not claims of empirical source replication. |
| CH03-REF-04 §3.3 observation architecture | ANS-S004 / Sun (2021) | Supplied PDF p. 21, printed p. 19, sec. 1.5; p. 150, printed p. 148, sec. 20.2 Crowd-sourced networks. Rendered p. 148 inspected; prior reviewed p. 19 reused. DOI and edition from R09.3. Replace broad chapter citation with precise locators. No current receiver-count assertion. |
| CH03-REF-05 §3.3 reception | ANS-AV004, MX011 / Rahman et al. (2025) | Supplied PDF sections 2–3, pp. 2–5; sec. 3 eq. 4 and reception intervals as checked in R09.3, text re-extracted. [Publisher record](https://journals.open.tudelft.nl/joas/article/view/7895) rechecked: preferred 2025 citation, issue labeled 2024, published 2025-11-01 vs PDF 2025-10-31. No replication or transfer of estimated reception probabilities. |
| CH03-REF-06 solution 4 | ANS-S001 / Guimerà et al. (2005) | Supplied PDF pp. 1–2, printed pp. 7794–7795, previously inspected; city aggregation and symmetrization. No historical city ranking asserted. |
| CH03-REF-07 §3.5 historical exercise | ANS-S102 / OpenFlights (n.d.) | Provider and pinned source attribution from R09.3; raw subset and all 42 pair counts recomputed in R09.6, baseline Python Core7 exact-strength test passed. Full upstream reproduction remains pending. |
| CH03-REF-08 §3.5 capacity-data distinction | ANS-S098, ANS-S099 / BTS (n.d.) | [Public table profile](https://www.transtats.bts.gov/TableInfo.asp?QO_fu146_anzr=Nv4+Pn44vr45&gnoyr_VQ=GDM), Description/Frequency, and [field definitions](https://www.transtats.bts.gov/Fields.asp?gnoyr_VQ=GDM), rechecked 2026-12-04. Monthly nonstop segment data by aircraft type and service class; Seats, Passengers, DepScheduled, DepPerformed, OriginAirportID, DestAirportID, AirlineID, Year, Month, Class. Combined table omits latest three released domestic months to align domestic/international coverage, excludes foreign-to-foreign flights; latest displayed August 2026. [Submission record description](https://esubmit.rita.dot.gov/T100-Segment.aspx) separately confirms segment available seats vs passengers and departures; displayed OMB expiration 2026-11-30 has passed, not current filing authority. No T-100 raw data acquired, no sample row used as measurement, no seat total inferred from route rows. |

### Editorial and mathematics-preservation record

- Removed the duplicated navigation: **Reader navigation:** [← Previous chapter](./02-connectivity-and-reduction.md) · [Contents](../outline.md) · [Next chapter →](./04-centrality-and-aviation-hubs.md)
- Removed initial label "Instructional draft." Preserved prerequisite, synthetic design, historical sample boundary and scientific caveats. Internal aviation example standard remains canonical.
- Removed original review gate from reader-facing text, preserving it here:

## Review gate
The route-laboratory regression is recorded in [BOOK-R06](../../laboratories/flight_routes/BOOK-R06.md). Independent mathematical review and full-source empirical replication remain pending. Next: centrality, brokerage and hub structure.

- Fixed three standalone single-dollar delimiters at original lines 25, 40, 43. They arose in R09.6's string replacement; restoring the paired display markers fixes cascaded false boundary findings and restores the intended undirected degree and degree-distribution equations. No equation-body changes. Compared the repaired original with the final chapter: all 48 inline/display expressions, including ten display blocks, are identical after whitespace normalization. Laboratory code block byte-identical; exercise answers, headings of all 11 proof records, and numeric examples unchanged. Editorial rule transcription found 22 flags at baseline and zero in revised chapter. This is a connector-side reproduction of the rules, not a new Python scan.
- Improved weighted-graph alt text without changing SVG; recast laboratory introduction as student deliverables, separated solutions, standardized author-year citations, and retained original edge/observation semantics. Added a bounded T-100 data-selection and aggregation explanation based on checked public metadata, not an empirical replacement. Clarified that already aggregated seat counts must not be multiplied by departures.
- Added one reader bibliography entry, total 15, and extended scope to Chapters 1–3. Updated existing source rows ANS-S001/002/004/AV004/098/099; no new source IDs or external PDFs committed. All 11 Chapter 3 pins reconciled after comparison; dossier and other 57 proof records unchanged. Existing historical ID collisions H028/H029 remain open.

Disposition: Chapter 3 citation and editorial review complete within documented evidence scope. New revision Python CI, full-source empirical reproduction, T-100 acquisition, independent reviewer approval and PDF/print acceptance remain open. Next BOOK-R09.8: Chapter 4 mathematical validation (centrality and aviation hubs), after reconciling current CI.


## BOOK-R09.8 — Chapter 4 mathematical review (2026-12-04)

Baseline `d503d16211effd2d9f99ffd081c30debcc55d537`. Previous [CI run 47338882876](https://github.com/pskeffington/applied_network_science/actions/runs/47338882876), integrity-and-labs job 145061241601, Python 3.14.4: 10 validator tests in 0.108 s PASS; 68 proof records / 0 findings; 285 indexed paths; bibliography/link check PASS; 56 flight-route tests in 3.178 s PASS; 34 communication-graph tests in 11.159 s PASS. Editorial job 145061241130 reported 76 findings (22 eliminated by Chapter 3 editing). Cover QA passed independently.

See [Chapter 4 theorem-level review](../mathematical-validation.md#book-r098--chapter-4-theorem-level-review-2026-12-04) for thirteen specific result records and derivations. Independent connector-side checks passed across 4096 directed four-vertex supports: 65536 distance entries, 65536 shortest-path counts, 16384 exact raw betweenness comparisons, 32768 normalized bounds; 125 labeled five-vertex trees with 625 vertex-deletion formula comparisons. All seven synthetic fixture values and all 17 historical Regional17 out-degrees and betweenness values reconcile. Added explicit Brandes recurrence with source text locator, tightened domains and complexity, added bounded PageRank and eigenvector examples, preserved original seven display expressions and original lab code. No production algorithm changed. New eight-method Python suite added to full-checkout CI; execution must be observed before acceptance. Primary Brandes manuscript text checked, p. 6 rendered, remaining screenshots unavailable; complete visual source audit and bibliography deferred.

Next BOOK-R09.9: verify current CI, complete Chapter 4 reference crosswalk (Freeman, Brandes, eigenvector/Perron–Frobenius, PageRank, Guimerà), bibliography, editorial sequencing and typography. Historical-register duplicate IDs H028/H029 remain separately open. Independent mathematical approval, full-source data reproduction, and PDF/print acceptance pending.
