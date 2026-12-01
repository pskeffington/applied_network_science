# Chapter 8 — Spatial and temporal aviation networks

Instructional draft; Chapters 1–7 prerequisites. All tests and empirical computations deferred to Codex. OpenFlights records lack departure and arrival timestamps; do not infer historical schedules from them.

## 8.1 Learning objectives
Distinguish geographic distance, route topology and temporal feasibility; derive Cartesian distance; construct event graphs and time-expanded graphs; understand sampling and observation windows.

## 8.2 Spatial representation: flat, non-rotating reference frame
All instructional flight calculations use a flat, non-rotating Cartesian approximation. This is a mathematical idealization, not a statement about Earth's physical shape. Let airport i have projected horizontal coordinates (x_i,y_i) in kilometers, with altitude z_i measured relative to a declared common datum. Horizontal distance is d_ij=sqrt((x_j-x_i)^2+(y_j-y_i)^2). Three-dimensional straight-line distance adds (z_j-z_i)^2 under the square root. At constant ground speed v>0, idealized elapsed time is d_ij/v. Wind and acceleration are excluded unless modeled explicitly. Earth rotation and Coriolis terms are omitted.

Worked scenario: BOS–ACK, BOS–ORD and ORD–SFO are real airport pairs. Obtain geographic coordinates from a pinned catalog by airport ID and transform to a declared planar coordinate reference system before applying Euclidean distance. Latitude and longitude in degrees are not Cartesian distances. Local projected calculations are approximations; distortion increases or varies with extent and projection. For continental or global graphs retain published segment distances as empirical edge attributes or use explicitly labeled schematic planar coordinates; do not imply a single flat projection preserves worldwide distances. Codex will document the projection, units, extent and limitations. No operational navigation use.

## 8.3 Temporal event graphs
Represent a scheduled leg as (u,v,t_depart,t_arrive), with timestamps in a common time scale and t_arrive>=t_depart. A sequence is feasible in this simplified model when arrival plus minimum transfer time is no later than the next departure. Static reachability does not imply temporal reachability. A time-expanded graph has nodes (airport,time), waiting edges forward in time and service edges from departure to arrival events. If all edges advance time strictly, it is a DAG because a directed cycle would require time to increase and return to its initial value. Zero-time edges require separate treatment.

## 8.4 Worked timetable
Hypothetical, UTC on a single teaching day, not a real timetable: BOS->ORD 12:00–14:30; ORD->SFO 14:40–19:10 and 15:30–20:00. Assume 30 minutes minimum transfer. The first connection fails because 10 minutes is insufficient; the second is feasible with 60 minutes. Earliest modeled arrival is 20:00. This example does not establish a bookable itinerary or operational transfer standard. The temporal rule differs from the static two-hop path.

## 8.5 Observation events
An authorized or synthetic ADS-B observation event is (aircraft pseudonym, receiver pseudonym, UTC timestamp, message type, quality metadata). Distinguish transmission time, reception time and processing time; clock synchronization and deduplication are separate tasks. Sun (2021), chapters 3–9 and 20, provides message and crowdsourced observation context. Rahman et al., sections 2–3, motivate stochastic reception. An absent observation is not absence of aircraft. Windowed graphs G_t depend on bin width; changing the window changes edges and degrees. A temporal path requires ordered events under declared transfer rules, not just a path in the union.

## 8.6 Space-time constraints
Geographic proximity can be a predictor of connection existence but does not establish route availability. Compare empirical distance distributions to geographically constrained null models instead of interpreting uniform random edges as a realistic transport network. Distinguish observation availability from physical communications and avoid operational surveillance coverage inference. ICAO Annex 10 Vol I describes navigation aids; this chapter's mathematical distance model is an instructional abstraction, not a standard-compliant navigation algorithm.

## 8.7 Laboratory and exercises
Codex: acquire pinned airport coordinates; validate IDs and coordinate bounds; calculate route distance distribution and document unmatched endpoints; verify Euclidean distances against independent Cartesian calculations and document projection distortion separately; construct a synthetic timetable with UTC timestamps and transfer rules; compare static versus temporal reachability. Preserve raw source and checksums. No operational planning application.
Exercises: distance from a point to itself is zero; explain why planar straight-line distance is not flown distance; derive time-expanded acyclicity under strict time increase; determine feasible connection in 8.4; explain how changing bin width changes observation counts. Solutions embedded in sections above.

## Review gate
No tests, coordinate downloads or numerical distance calculations performed. Airport coordinate provenance and temporal dataset acquisition pending. All examples involving schedules or receivers are hypothetical.
