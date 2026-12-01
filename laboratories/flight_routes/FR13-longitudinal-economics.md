# FR13 — Longitudinal passenger network economics
Design only; Codex execution pending. Sources ANS-S003 and ANS-S093–099. Initial scope: US scheduled domestic passenger segments, 2019–2025; 2019 baseline, 2020 shock, 2022 fuel-price regime, 2025 comparison. Verify service and geography codes before filtering. Use 2026 only as separate partial-period extension.

## Data contract
Pin raw T-100 and fuel snapshots with URLs, retrieval dates, coverage, hashes and dictionaries. Preserve original reporting grain (month, carrier/entity, origin/destination airport IDs, aircraft type, service class, additional source dimensions). Audit duplicates before aggregation. Retain seats, carried segment passengers, performed/scheduled departures, distance miles and ramp-to-ramp minutes. Distinguish missing and zero. Aggregate additive measures before ratios. Fuel price is a monthly scope-matched scenario covariate, not route expenditure; retain preliminary flags. Keep O&D itinerary data separate and respect DB1B/DB1C sampling transition. Carried traffic is not latent demand.

## Original teaching mathematics
For complete consecutive monthly snapshots, define route entry and exit by set differences of edges with performed departures >0; Jaccard overlap = intersection size / union size when union nonempty. Missing coverage does not establish closure. Seat strength = sum outgoing seats. For positive departures F in both periods, S=F*m, m=seats/departure; delta S=m0*delta F+F0*delta m+delta F*delta m. Entry/exit treated separately. Average seating mix changes do not prove physical reconfiguration.

Extend FR12 with two-stage scenario optimization: departures f fixed before scenario revelation; itinerary allocations y(w), unmet demand u(w) adapt afterward. Maximize sum_w pi_w [sum_hp r_hp(w)y_hp(w)-sum_ek(c_ek+p_w*q_ek)f_ek]. Each scenario enforces demand conservation and shared leg capacities; first-stage fleet hours and balance remain binding. Scenario probabilities explicitly assumed. Compare deterministic policy evaluated across same scenarios and perfect-information upper bound. Optional minimum served-demand fraction in designated markets; report infeasibility and modeled margin versus service tradeoff. No actual airline scheduling claim.

## Codex gates
1. Acquire actual snapshots, validate keys, scope, hashes, completeness and units.
2. Reconcile source aggregates; output monthly route panel and dictionary.
3. Plot seats, passengers, departures, distance-weighted load factor, edge turnover and fuel price. No causal attribution from historical co-movement.
4. Enumerate small fictional fixtures and validate deterministic and scenario MILPs, constraints, objective and integrality.
5. Evaluate service-cost frontier and demand/fuel sensitivity; report assumptions, solver status and evidence.
6. Forecast carried traffic only using chronological holdout, as-of data, seasonal naive baseline, MAE and uncertainty. Do not infer unconstrained demand.
No computational tests or solver runs executed.
