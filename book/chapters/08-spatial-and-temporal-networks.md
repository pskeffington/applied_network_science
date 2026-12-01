# Chapter 8 — Spatial and temporal aviation networks

**Reader navigation:** [← Previous chapter](./07-community-structure.md) · [Contents](../outline.md) · [Next chapter →](./09-network-optimization.md)

Instructional draft; Chapters 1–7 prerequisites. Finite synthetic spatial/temporal regression checks are recorded in [BOOK-R06](../../laboratories/flight_routes/BOOK-R06.md). OpenFlights records lack departure and arrival timestamps; do not infer historical schedules from them.

## 8.1 Learning objectives
Distinguish geographic distance, route topology and temporal feasibility; derive Cartesian distance; construct event graphs and time-expanded graphs; understand sampling and observation windows.

## 8.2 Spatial representation: flat, non-rotating reference frame
Chapter 7 showed that geographic grouping and graph structure are different descriptions. Spatial and temporal networks add coordinates and event times without treating them as substitutes for adjacency.

All instructional flight calculations use a flat, non-rotating Cartesian approximation. This is a mathematical idealization, not a statement about Earth's physical shape. Let airport $i$ have projected horizontal coordinates $(x_i,y_i)$ in kilometers, with altitude $z_i$ measured relative to a declared common datum.

**Definition 8.1 (Planar distance).**

$$
d_{ij}=\sqrt{(x_j-x_i)^2+(y_j-y_i)^2}.
$$

Three-dimensional straight-line distance adds the squared altitude difference, expressed in the same distance units:

$$
d_{ij}^{(3)}=
\sqrt{(x_j-x_i)^2+(y_j-y_i)^2+(z_j-z_i)^2}.
$$

At constant horizontal ground speed $v>0$, idealized elapsed time for the planar segment is

$$
\Delta t_{ij}=\frac{d_{ij}}{v}.
$$

Wind and acceleration are excluded unless modeled explicitly. Earth rotation and Coriolis terms are omitted.

Worked scenario: BOS–ACK, BOS–ORD and ORD–SFO are real airport pairs. Obtain geographic coordinates from a pinned catalog by airport ID and transform to a declared planar coordinate reference system before applying Euclidean distance. Latitude and longitude in degrees are not Cartesian distances. Local projected calculations are approximations; distortion increases or varies with extent and projection. For continental or global graphs retain published segment distances as empirical edge attributes or use explicitly labeled schematic planar coordinates; do not imply a single flat projection preserves worldwide distances. Codex will document the projection, units, extent and limitations. No operational navigation use.

## 8.3 Temporal event graphs
**Definition 8.2 (Temporal leg).** Represent a scheduled leg as $(u,v,t_{\mathrm{dep}},t_{\mathrm{arr}})$, with timestamps in a common time scale and $t_{\mathrm{arr}}\ge t_{\mathrm{dep}}$. A sequence is feasible in this simplified model when each arrival plus minimum transfer time $\tau\ge0$ is no later than the next departure:

$$
t_{\mathrm{arr},i}+\tau\le t_{\mathrm{dep},i+1}.
$$

Consecutive legs must also meet at the same airport. Static reachability does not imply temporal reachability. A time-expanded graph has nodes of the form $(u,t)$, where $u$ denotes the airport and $t$ the event time, waiting edges forward in time and service edges from departure to arrival events.

**Theorem 8.1 (Strict temporal acyclicity).** If every edge in the time-expanded graph advances time strictly, the graph is a DAG.

**Proof.** Following a directed cycle would strictly increase time at each step, yet return to the initial vertex and its original timestamp. This is impossible. Zero-time edges require separate treatment.

## 8.4 Worked timetable
Hypothetical, UTC on a single teaching day, not a real timetable: BOS to ORD, 12:00–14:30; ORD to SFO, 14:40–19:10 and 15:30–20:00. Assume 30 minutes minimum transfer. The first connection fails because 10 minutes is insufficient; the second is feasible with 60 minutes. Earliest modeled arrival is 20:00. This example does not establish a bookable itinerary or operational transfer standard. The temporal rule differs from the static two-hop path.

## 8.5 Observation events
An authorized or synthetic ADS-B observation event is (aircraft pseudonym, receiver pseudonym, UTC timestamp, message type, quality metadata). Distinguish transmission time, reception time and processing time; clock synchronization and deduplication are separate tasks. Sun (2021), chapters 3–9 and 20, provides message and crowdsourced observation context. Rahman et al., sections 2–3, motivate stochastic reception. An absent observation is not absence of aircraft. Windowed graphs $G_t$ depend on bin width; changing the window changes edges and degrees. A temporal path requires ordered events under declared transfer rules, not just a path in the union.

## 8.6 Space-time constraints
Geographic proximity can be a predictor of connection existence but does not establish route availability. Compare empirical distance distributions to geographically constrained null models instead of interpreting uniform random edges as a realistic transport network. Distinguish observation availability from physical communications and avoid operational surveillance coverage inference. ICAO Annex 10 Vol I describes navigation aids; this chapter's mathematical distance model is an instructional abstraction, not a standard-compliant navigation algorithm.

## 8.7 Laboratory and exercises
Codex: acquire pinned airport coordinates; validate IDs and coordinate bounds; calculate route distance distribution and document unmatched endpoints; verify Euclidean distances against independent Cartesian calculations and document projection distortion separately; construct a synthetic timetable with UTC timestamps and transfer rules; compare static versus temporal reachability. Preserve raw source and checksums. No operational planning application.
### Exercises
1. **Foundation.** Show that planar distance from a point to itself is zero.
2. **Calculation.** For a schematic displacement of 300 km east and 400 km north, calculate distance and idealized elapsed time at 500 km/h.
3. **Application.** Determine the feasible connection in section 8.4, then repeat with a 10-minute minimum transfer.
4. **Proof.** Derive time-expanded acyclicity under strict time increase.
5. **Interpretation.** Explain how aggregating observation windows affects the number of distinct recorded edges.

### Solutions
**1.** Both coordinate differences vanish, so the planar distance from a point to itself is zero.

**2.** Apply the planar distance and constant-speed formulas:

$$
\begin{aligned}
d&=\sqrt{300^2+400^2}=500\,\mathrm{km},\\
\Delta t&=\frac{500\,\mathrm{km}}{500\,\mathrm{km/h}}
=1\,\mathrm{h}.
\end{aligned}
$$

These are schematic coordinates, not measured airport positions.

**3.** At 30 minutes only the second connection is feasible; at 10 minutes both are feasible, with earliest arrival 19:10.

**4.** See Theorem 8.1.

**5.** For nested windows with fixed identities and record inclusion, the union of observed edges cannot shrink as the window grows. Degree and record counts are distinct summaries.

## Chapter synthesis

A path in a static graph is a structural possibility. Adding explicit coordinates and event times permits different questions about modeled distances and feasible sequences. Chapter 9 uses these distinctions to formulate objectives and constraints rather than equating every graph path with an optimum.

## 8.8 Temporal reachability and chronological order

Holme and Saramäki (2012), sections 4.2–4.3, printed p. 105, Figure 5 (ANS-S088; MX027), review time-respecting paths and empirical airline connectivity under waiting-time constraints. Their instantaneous-contact convention allows nondecreasing contact times. For finite-duration flight and data-transfer events, require arrival plus any declared processing or transfer delay to precede the next departure. A static union can contain a path that cannot occur in chronological order.

For a synthetic data-delivery scenario, a storm-research instrument reports to a field archive at time 2. The archive's earlier contact with a downstream scientific repository at time 1 cannot forward that report. A later contact at time 3 can do so if the report is retained and all modeled transfer constraints hold. The same logical distinction appears in delay-tolerant networks. These times are fictional event indices, not actual campaign logs.

For a discrete instantaneous-contact model permitting at most one traversal per time slice and unlimited waiting, define the Boolean matrix

$$
\mathbf B_t=\mathbf I\lor\mathbf A_t,
$$

where $\mathbf A_t$ is the binary adjacency matrix for time slice $t$. Under the row-source convention, the chronological Boolean matrix product is

$$
\mathbf R=\mathbf B_1\mathbf B_2\cdots\mathbf B_T.
$$

The identity permits waiting; the product describes the existence of an eligible walk. It is an original instructional derivation, not a quoted source equation. Other within-slice semantics require a different construction. Neither OpenFlights nor the Starling abstracts supply actual contact schedules.

## Review gate
Finite synthetic regression checks, including seeded timetable/query comparisons, passed in the combined run recorded in [BOOK-R06](../../laboratories/flight_routes/BOOK-R06.md). Airport coordinate provenance, measured temporal data, projection analysis, and empirical replication remain pending. All schedules and receiver examples are hypothetical.

---

**Reader navigation:** [← Previous chapter](./07-community-structure.md) · [Contents](../outline.md) · [Next chapter →](./09-network-optimization.md)
