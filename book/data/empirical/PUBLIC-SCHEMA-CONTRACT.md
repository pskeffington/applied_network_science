# Public-data and schema-inspired synthetic teaching contract

Use public data first. No restricted record requests or credentials are required for textbook acquisition. Public schema documentation is a separate deliverable from public observations.

## Acquisition
1. Pin source URL, version, license/terms, retrieval date, raw checksum, file size, dictionary and record grain. Prefer small public-use files or reproducible subsets; retain manifests for large files.
2. Inspect actual dictionaries and enumerations before mapping variables. Distinguish absent fields from missing values and public-use fields from restricted fields. Do not claim that a field exists merely because it would be useful.
3. Keep observed records under empirical/ and fictional generated records under synthetic/ with separate manifests. Never concatenate them as a single observed cohort.

## Synthetic schema implementation
For each case, record a versioned field map: source element, type, unit, allowed codes, nullability, key relationships, transformation, and any teaching-only extension. Mark exact schema fidelity versus inspired subset explicitly. Pin the generator, random seed, parameters and expected tests. Use fictional identifiers and abstract service categories; no actual military locations, unit assignments, operational routes or communications topology.

For the retrospective patient-care example, use a small educational event table with fictional case ID, event type, relative elapsed time, care service category and record status. Map these teaching fields to verified public dictionary elements where supported; do not claim a linked clinical record. Enforce unique keys, referential integrity, chronological consistency within each completed fictional episode, allowed categories, nonnegative intervals and explicit missingness. A fictional outcome, if needed for statistical instruction, must have a declared simulation mechanism and cannot be interpreted as clinical efficacy or a real survival estimate.

For civilian cargo, use public FAF or BTS fields after dictionary review. Check nonnegative compatible quantities, units, origin/destination keys and aggregation conservation. Distinguish estimated flows from observed shipments. Do not use civilian data to infer operational military movements.

## Acceptance
Verify schema and invariants, deterministic regeneration, missingness and edge semantics. Compare only supported aggregate margins; matching margins does not establish a realistic joint distribution. Report synthetic assumptions, calibration sources, limitations and test outputs. Require independent proof/test review before chapter integration. Do not use simulated data as evidence of actual patient outcomes or operational effectiveness.

## Sequence
PUB-01 public schema/source retrieval; PUB-02 field inventory and checksums; PUB-03 generator and tests; PUB-04 conceptual drawings, graph/matrix representation and normalization; PUB-05 student problem, solution and independent review. Source acquisition and schema inspection precede generation. No generator or new dataset is claimed by this policy.
