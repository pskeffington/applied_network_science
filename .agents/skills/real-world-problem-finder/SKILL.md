---
name: real-world-problem-finder
description: "Find, acquire, validate and develop real-world aviation and network science problems using reproducible empirical data. Use when replacing synthetic textbook examples, designing applied exercises, identifying public datasets, constructing historical aviation graphs, or researching measurable transportation, communications, observation and processing problems for Applied Network Science. Coordinate with publication, proof, laboratory and citation reviewers; do not invent empirical results or replace synthetic mathematical counterexamples and test oracles that serve distinct purposes."
---

# Real World Problem Finder

Prefer real-world problems with observed, licensed, reproducible data over invented textbook scenarios. Treat real airport names alone as insufficient evidence of a real problem. Deliver a solved student-facing problem, its dataset and reproducible evidence rather than a list of suggested websites.

## Workflow

1. Read the target chapter at current main, book/outline.md, book/data/README.md, book/model-alignment.tsv, book/aviation-example-standard.md and the relevant source and proof registers. Identify the exact synthetic exercise, mathematical objective, variables, assumptions and expected student skill.
2. Search existing repository data and authorized user-provided sources first; then search primary agency data portals, official documentation, open scientific repositories and peer-reviewed datasets. Verify the actual release, access, license, schema, coverage, dates, units and join keys. A portal description is not an acquired dataset.
3. State a specific empirical question, its observation unit, graph vertices and edges, direction, window, weight semantics, denominator, missingness and estimand. Compare alternatives and select a small reproducible case that teaches the same mathematical principle. Use the chapter mapping in references/chapter-opportunities.md as a starting queue, not as verified availability.
4. Acquire permitted data, preserve immutable raw snapshots or download manifests with SHA-256 and attribution, and implement deterministic cleaning and graph construction. Record exclusions, deduplication, conversions, missing endpoints and selection bias. Store redistributable teaching subsets only when terms permit; otherwise supply authorized acquisition instructions and a reproducible manifest. Never fabricate observations, fill blanks with invented values, or substitute an incompatible measure.
5. Solve the problem using the chapter's method. Provide worked arithmetic for a small real-data subset and an executable larger-data exercise when appropriate. Independently recompute expected results; compare invariants and known totals. Distinguish observed values, derived statistics, fitted estimates, scenario parameters and counterfactual results.
6. Prepare the student-facing question, exact dataset citation and time scope, variable definitions, mathematical steps, solution, interpretation, assumptions and limitations. Keep acquisition logs, source IDs, scripts, review notes and unresolved requests in internal evidence. No internal pointers or agent instructions in published prose.
7. Hand off to the proof reviewer for mathematical changes and test expectations, reference crosswalker for provenance and citations, publication editor for chapter integration and typesetting reviewer for figures and equations. Preserve the original synthetic example in Git history or instructor/test resources. Retain synthetic counterexamples, exact unit-test fixtures, null simulations and deliberately hypothetical scenarios when replacing them would undermine proof, experimental control or interpretability. Record why.
8. Reconcile latest main before commit, update affected proof records only after documented review, refresh machine indexes and run relevant tests and release checks. Never claim empirical acceptance without actual independent reproduction.

## Evidence and exclusions

Use historical or aggregated civil aviation and authorized scientific datasets. Do not collect private communication payloads, infer sensitive live tracking or operational surveillance coverage, or design operational flight/navigation decisions. Treat OpenFlights as historical route topology and record multiplicity, not flight frequency or passenger volume. Treat BTS aggregate fuel prices as contextual or scenario inputs, not per-flight burn. FAA fuel database access and linkage require separate verification. Keep communication, observation, transportation and processing relations distinct.

Classify each candidate as DISCOVERED, ACCESS VERIFIED, ACQUIRED, REPRODUCED, REVIEWED, or ACCEPTED. An accessible source is not automatically suitable; a clean calculation is not an empirical validation. Block unsupported replacements rather than making the exercise appear empirical.

Use references/case-record.md for the acceptance record. Save candidate records and decisions in book/data/ or the existing laboratory evidence directory, not in reader-facing chapters. Report source, snapshot, question, methods, observed outputs, revision, acceptance evidence, remaining gaps and the next ready case. Do not publish without author approval.

## Mission-oriented acquisition priority

Prioritize publicly documented historical humanitarian rescue, Pararescue-related retrospective patient-care research, civilian freight and space-enabled emergency services. Read book/data/empirical/acquisition-targets.json. Acquire actual permissible data before writing problems; record restrictions and do not infer patient outcomes from aggregate rescue counts. Use conceptual care and scientific communication diagrams, not operational military networks. Require graph definitions, normalization semantics and reproducibility before teaching-case acceptance.

## Public-only acquisition rule (supersedes earlier request-based acquisition language)

Use directly accessible public datasets and public dictionaries only. Defer application-based and restricted records. When suitable observations cannot be acquired, construct a clearly labeled schema-inspired teaching dataset using the contract at book/data/empirical/PUBLIC-SCHEMA-CONTRACT.md. Verify field definitions first; deterministic generator and invariants required. Preserve empirical/synthetic separation and never claim clinical or operational validation from simulation.
