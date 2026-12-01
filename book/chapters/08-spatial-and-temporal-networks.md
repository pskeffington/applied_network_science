# Chapter 8 — Spatial and temporal aviation networks

Instructional draft; Chapters 1–7 prerequisites. All tests and empirical computations deferred to Codex. OpenFlights records lack departure and arrival timestamps; do not infer historical schedules from them.

## 8.1 Learning objectives
Distinguish geographic distance, route topology and temporal feasibility; derive spherical distance; construct event graphs and time-expanded graphs; understand sampling and observation windows.

## 8.2 Spatial representation
Associate airport i with latitude phi_i and longitude lambda_i in radians. On a spherical Earth of radius R, the central angle theta satisfies cos(theta)=sin(phi_i)sin(phi_j)+cos(phi_i)cos(phi_j)cos(lambda_j-lambda_i), obtained from the dot product of unit position vectors. Distance is R theta. For numerical stability use h=sin^2((phi_j-phi_i)/2)+cos(phi_i)cos(phi_j)sin^2((lambda_j-lambda_i)/2), theta=2 atan2(sqrt(h),sqrt(1-h)), clamping h to [0,1] against floating-point roundoff. Use a declared radius, e.g. 6371 km. This is a spherical great-circle approximation, not actual flown distance or a navigation solution.

Worked scenario: compare BOS–ACK, BOS–ORD and ORD–SFO using airport coordinates acquired from the pinned airport catalog, joined by database ID. These are real airport pairs; numeric distances await Codex. Preserve coordinate source, version, units and missing values. Do not use city center coordinates as airport coordinates. Compare edge distances and nonedge distances only within a stated sampling frame.

## 8.3 Temporal event graphs
Represent a scheduled leg as (u,v,t_depart,t_arrive), with timestamps in a common time scale and t_arrive>=t_depart. A sequence is feasible in this simplified model when arrival plus minimum transfer time is no later than the next departure. Static reachability does not imply temporal reachability. A time-expanded graph has nodes (airport,time), waiting edges forward in time and service edges from departure to arrival events. If all edges advance time strictly, it is a DAG because a directed cycle would require time to increase and return to its initial value. Zero-time edges require separate treatment.

## 8.4 Worked timetable
Hypothetical, UTC on a single teaching day, not a real timetable: BOS->ORD 12:00–14:30; ORD->SFO 14:40–19:10 and 15:30–20:00. Assume 30 minutes minimum transfer. The first connection fails because 10 minutes is insufficient; the second is feasible with 60 minutes. Earliest modeled arrival is 20:00. This example does not establish a bookable itinerary or operational transfer standard. The temporal rule differs from the static two-hop path.

## 8.5 Observation events
An authorized or synthetic ADS-B observation event is (aircraft pseudonym, receiver pseudonym, UTC timestamp, message type, quality metadata). Distinguish transmission time, reception time and processing time; clock synchronization and deduplication are separate tasks. Sun (2021), chapters 3–9 and 20, provides message and crowdsourced observation context. Rahman et al., sections 2–3, motivate stochastic reception. An absent observation is not absence of aircraft. Windowed graphs G_t depend on bin width; changing the window changes edges and degrees. A temporal path requires ordered events under declared transfer rules, not just a path in the union.

## 8.6 Space-time constraints
Geographic proximity can be a predictor of connection existence but does not establish route availability. Compare empirical distance distributions to geographically constrained null models instead of interpreting uniform random edges as a realistic transport network. Distinguish observation availability from physical communications and avoid operational surveillance coverage inference. ICAO Annex 10 Vol I describes navigation aids; this chapter's mathematical distance model is an instructional abstraction, not a standard-compliant navigation algorithm.

## 8.7 Laboratory and exercises
Codex: acquire pinned airport coordinates; validate IDs and coordinate bounds; calculate route distance distribution and document unmatched endpoints; compare symmetric distances with an independent geodesic implementation allowing spherical/ellipsoidal differences; construct a synthetic timetable with UTC timestamps and transfer rules; compare static versus temporal reachability. Preserve raw source and checksums. No operational planning application.
Exercises: distance from a point to itself is zero; explain why great-circle distance is not flown distance; derive time-expanded acyclicity under strict time increase; determine feasible connection in 8.4; explain how changing bin width changes observation counts. Solutions embedded in sections above.

## Review gate
No tests, coordinate downloads or numerical distance calculations performed. Airport coordinate provenance and temporal dataset acquisition pending. All examples involving schedules or receivers are hypothetical.
