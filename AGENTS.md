# Repository instructions for automated readers and coding agents

Read [llms.txt](llms.txt) and [machine/README.md](machine/README.md) before broad scans. This is a ten-chapter teaching book and associated computational research, not a deployed aviation service.

## Source priority

1. Canonical textbook: book/chapters/*.md in numeric order; book/outline.md describes the reading sequence.
2. Curriculum: book/teaching/README.md and its two schedules.
3. Model and data contracts: book/model-alignment.tsv, book/aviation-example-standard.md, book/flight-model-conventions.md, book/data/README.md.
4. Methods: laboratories/flight_routes and laboratories/communication_graphs. Read evidence records before claiming test results.
5. Citation provenance: research/sector-sources.tsv, research/mathematical-crosswalk.tsv and research/historical-mathematics.tsv.
6. Production and planning: book/production/R03-HANDOFF.md and ROADMAP.md.

Use machine/chapter-map.json for chapter-to-code links and machine/repository-map.json for the recorded file inventory. Read large SVG and raster assets only when necessary for the task.

## Editing rules

- Preserve canonical paths, chapter numbering, citation IDs and historical evidence. Do not rename or move files merely for indexing.
- Keep transportation, observation, communication, navigation and processing edges distinct. Historical route records are not current schedules, departures, passenger volume or seat capacity.
- Distinguish synthetic fixtures, proposed models, source descriptions and observed data. No operational flight guidance or private communications interception.
- Never mark a planned or historical test as a new pass. Record exact commands, input revision and outputs. Preserve the rejected enriched-data audit; do not invent FAA fuel data.
- Cover proof 11 is the sole authoritative working baseline for the landing page and PDF builder. Proofs 12–17 and their derivative assets are **IN ERROR** by author direction (2026-12-01), retained only as rejected historical evidence. Never resume from, export for release, or promote a post-11 proof. Use the actual editable proof 11 master and its locked layers; consult `artwork/design/manifest.json`. Numeric layer IDs are not proof numbers. Print acceptance remains open.
- The Chapter 11 research crosswalk is not an eleventh canonical chapter.
- Refresh machine indexes when paths or mappings change. Run the index validator and relevant scoped tests before asserting acceptance.

## Reproduction

From repository root:

```sh
python machine/validate_index.py
python book/production/build.py --check --all
```

See laboratories/README.md for laboratory commands and evidence. Full PDF compilation is a separate acceptance gate.

## Production release instructions

Read `book/production/PROOF-VALIDATION.md` and `book/production/EDITORIAL-RELEASE.md` before textbook polishing. Run `python book/production/validate_release.py --proof --editorial`. Preserve the proof dossier and concurrent evidence; do not repin stale records without documented review. Remove internal editorial material from reader-facing chapters only after relocating it to internal records. No automatic deletion, invented test results or release claims.

## Repository-local publication skills

Load the relevant [publication skill](.agents/skills/README.md) before each pass. Use the coordinator for sequencing; the chapter mathematics reviewer for section-by-section derivations and counterexamples; the proof reviewer for dossier/test crosswalks; the publication editor for chapter polishing; the reference crosswalker for citations; and the typesetting reviewer for rendered acceptance. Keep one chapter's mathematical and publication evidence scoped to its pinned revision before advancing to the next chapter. These instructions are internal, not textbook material.

## Empirical textbook examples

Load `.agents/skills/real-world-problem-finder/SKILL.md` when replacing synthetic examples or designing applied problems. Prefer verified real-world datasets and independently reproduced solutions. Retain exact proof/test fixtures and clearly labeled counterfactuals where pedagogically necessary. Do not misrepresent modeled or historical data as observed current performance.

## Public cover naming — 2026-12-04

Use GOLDEN COAST FLIGHTS for the visible map callout in the README motion and static display derivatives. Preserve the exact existing marker, label anchor, California geometry, artwork layers and animation. Do not reintroduce the historical BEALE AFB label in new public cover artwork. Preserve pinned proof 11, its original geographic provenance and rejected historical assets unchanged. A future print derivative requires separate approval and must carry the corrected display label.
