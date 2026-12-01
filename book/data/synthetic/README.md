# Fictional EMS event-record dataset (PUB-03)

This teaching fixture is derived from the five-field public NEMSIS schema crosswalk, not from patient records. All identifiers and elapsed values are invented; the offsets are arbitrary arithmetic test values, not clinical or operational timings. The long table contains one row for each of five event types per fictional episode, including explicit missing-status rows. Notification is the origin at zero. No treatment or outcome data exist.

## Reproduce
From repository root:
```sh
python book/data/synthetic/generators/generate_ems.py --output book/data/synthetic/datasets/ems-events-fictional.csv --check
python -m unittest discover -s book/data/synthetic/generators -p 'test_*.py' -v
```

Omit --check only to regenerate intentionally. Use the manifest for seed, algorithm and parameters. Do not replace missing timestamps with zero or infer an edge across a missing event. The exercise is a record-integrity and abstract temporal-graph teaching fixture; it is not a clinical cohort, patient survival model, or military evacuation plan.

## Evidence
120 fictional episodes, 600 records, 62 complete episodes. Status counts: {"recorded":526,"not_applicable":35,"not_recorded":39}. Generation and row checks executed in JavaScript during repository authoring; Python implementation and tests await actual execution. No empirical calibration. PUB-04 depends on successful reproduction and review.

See [PUB-04](PUB-04.md) for the abstract graph, count and normalization matrices. JavaScript reproduction checked all committed parsed records; Python runtime remains pending.

See the [student laboratory](../../teaching/case-studies/ems-record-continuity.md) and [PUB-05 evidence](PUB-05.md).
