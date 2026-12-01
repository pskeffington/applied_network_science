# PUB-02 — EMS schema review

Reviewed the committed five-field NEMSIS 3.5.0 crosswalk against the public eTimes documentation and compared element presence with the publicly displayed 3.5.1 parent content model. The 3.5.1 individual eTimes page subsequently failed to fetch. Do not infer full version equivalence.

## Deliverables
- public-schema/ems-times-contract.json: five teaching fields, explicit missing-value semantics, transformation rules, and all 17 parent-element cardinalities from the 3.5.1 content model.
- public-schema/ems-times-constraints.tsv: five field constraints for the teaching subset.

Required presence differs from value availability. The notification timestamp is nonnullable in the inspected 3.5.0 element; the remaining four allow the named NotApplicable and NotRecorded symbols. Numeric enumeration values are not pinned. Use explicit fictional missing-status strings, not purported NEMSIS codes. Relative elapsed seconds are a teaching transformation, not the original XML timestamp. Use notification as origin so call times can be negative. No real patient data or clinical outcomes are generated.

The full archives and raw XSD checksums are still outstanding from PUB-01. This bounded subset can support a fictional event-record integrity exercise without waiting for restricted data. It cannot support clinical effectiveness claims. PUB-03 may implement a deterministic abstract event generator against this teaching contract; independent review remains pending.

Sources:
- https://nemsis.org/media/nemsis_v3/release-3.5.0/DataDictionary/APIs/EMSDataSetAPI/eTimes_v3_xsd.html
- https://nemsis.org/media/nemsis_v3/release-3.5.1/DataDictionary/APIs/EMSDataSetAPI/EMSDataSet_v3_xsd.html
