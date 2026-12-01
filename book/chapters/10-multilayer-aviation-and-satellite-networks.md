# Chapter 10 — Multilayer aviation and satellite communication networks

**Reader navigation:** [← Previous chapter](./09-network-optimization.md) · [Contents](../outline.md)

Instructional draft. Prerequisites: Chapters 1–9. Historical OpenFlights is the transportation baseline; NASA public descriptions establish the reference communication architecture. Hypothetical aircraft, research stations, messages and link weights are not claims of NASA access or current network state. The offline synthetic lab is implemented; independent review and empirical acquisition remain open.

## 10.1 Learning objectives
Distinguish physical, logical, observation, transportation and processing layers; construct a typed directed graph and block adjacency representation; calculate modeled end-to-end latency and throughput; distinguish direct-to-ground and satellite relay communication; explain interlayer dependencies and time-respecting paths.

## 10.2 Documented NASA example
NASA's Near Space Network (NSN) combines terrestrial ground stations with space relays, including Tracking and Data Relay Satellites (TDRS). NASA describes a historical ISS data path from the orbiting laboratory through a TDRS relay to White Sands ground terminal in New Mexico, followed by terrestrial forwarding to mission control at Johnson Space Center, Houston. NASA also describes reverse-direction communication. This is a public architectural example, not a complete topology or a current session trace. Sources ANS-S016–ANS-S018:
- https://www.nasa.gov/communicating-with-missions/nsn/
- https://www.nasa.gov/missions/station/the-space-network-cell-towers-for-astronauts/
- https://www.nasa.gov/directorates/somd/space-communications-navigation-program/nasa-communications-network-to-double-space-station-data-rates/

Logical schematic (not to scale):
    ISS <-> TDRS relay <-> White Sands ground terminal <-> Johnson Space Center
       space segment             ground interface            processing

Direct-to-Earth service removes the intermediate space relay from a particular communication path; it does not imply that every spacecraft can directly reach every station. NASA's source describes actual orbiting spacecraft. The textbook's flat non-rotating flight approximation is limited to instructional aircraft kinematics; satellite positions/orbits and visibility are not calculated by extending that approximation. Treat satellite link availability as a declared input.

## 10.3 Aviation research station scenario
A hypothetical research station in the Boston Logan (BOS) area receives authorized or simulated aircraft position observations. A local decoder and database produce an aggregate research dataset. The station has two modeled delivery options to an authorized research endpoint at NASA Langley: a terrestrial internet service or a commercial satellite communications service through its provider's gateway. No affiliation, actual installation, NASA account, direct TDRS service, or live message exchange is asserted. NASA Langley is a real research institution; the route and service agreement are fictional for teaching.

Logical schematic:
    Aircraft broadcast -> research receiver -> decoder -> local database
    local database -> terrestrial service -> research endpoint
    local database -> authorized commercial satellite terminal -> relay -> provider gateway -> research endpoint

The aircraft broadcast is an observation relation, not an addressed request to NASA. The local station does not transmit on aviation surveillance frequencies. The authorized data-delivery service is a separate logical relation. Only synthetic or permitted aggregate data enter the example.

## 10.4 Typed graph and multilayer representation
Chapter 9 showed that optimization depends on the semantics of edges and their costs or capacities. A multilayer representation makes those semantics explicit before a path, flow or dependency is analyzed.

**Definition 10.1 (Typed multilayer graph).** Let the vertex set be the union of typed node sets:

$$
V=V_T\cup V_O\cup V_C\cup V_P.
$$

Here the subscripts denote transportation (airports), observation (aircraft and receivers), communication endpoints and processing services, respectively. Use the corresponding edge sets and explicitly declared interlayer edges:

$$
E=E_T\cup E_O\cup E_C\cup E_P\cup E_X.
$$

 An edge record contains source, destination, layer, relation, time window, weight type, units and provenance. A physical entity participating in multiple layers may have separate state nodes (v,layer); link them only through meaningful transitions. A route edge between BOS and ORD is not a communication link, and shared receiver observations do not prove that aircraft exchange messages.

For a simplified NASA return-data chain, order the nodes (ISS, relay, ground terminal, mission control). The directed adjacency for this single modeled direction is

$$
\mathbf A=\begin{pmatrix}
0&1&0&0\\
0&0&1&0\\
0&0&0&1\\
0&0&0&0
\end{pmatrix}.
$$

The matrix powers satisfy

$$
(\mathbf A^3)_{1,4}=1,\qquad \mathbf A^4=\mathbf 0.
$$

There is exactly one three-edge walk from ISS to mission control in this restricted graph. This does not imply a single route in the real NSN. Reverse direction requires its own edges and availability.

**Definition 10.2 (Supra-adjacency).** For observation and processing layers with $n_O$ and $n_P$ vertices respectively,

$$
\mathbf A_{\mathrm{sup}}=
\begin{pmatrix}
\mathbf A_O & \mathbf B_{OP}\\
\mathbf B_{PO} & \mathbf A_P
\end{pmatrix}.
$$

The transition blocks have dimensions $n_O\times n_P$ and $n_P\times n_O$ under the row-source convention. Off-diagonal blocks describe specified transitions, not automatically bidirectional coupling. Use binary adjacency or homogeneous units when performing ordinary matrix operations. A sum of seat capacity, message count and probability is meaningless.

## 10.5 End-to-end message latency
For a simplified store-and-forward path of L links, define the following quantities.

| Symbol | Definition | Unit |
|---|---|---|
| $d_e$ | Supplied propagation distance | m |
| $c_e$ | Signal speed | m/s |
| $R_e$ | Effective link rate | bit/s |
| $S$ | Message size | bit |
| $q_e$ | Queue delay | s |
| $h_e$ | Processing delay | s |

**Definition 10.3 (Modeled store-and-forward latency).**

$$
T=\sum_{e=1}^{L}\left(\frac{d_e}{c_e}+\frac{S}{R_e}+q_e+h_e\right).
$$

All terms have units of seconds, provided rates and signal speeds are strictly positive.
The formula assumes whole-message serialization per link, nonoverlapping stages for one message, constant rates and no retransmission. It is a teaching model; real relay protocols can pipeline or otherwise differ. Use separately supplied link distances, not flat-plane orbital predictions.

Worked hypothetical example: a Boston-area station sends a 1,000,000-bit aggregate research record through a modeled satellite service to a research endpoint. Assign three logical segments (station-to-relay, relay-to-gateway, gateway-to-endpoint) effective rates 10, 20 and 100 Mbit/s, supplied propagation delays 0.12, 0.12 and 0.01 s, and aggregate queue/processing delay 0.02 s. The component totals and modeled latency are

$$
\begin{aligned}
T_{\mathrm{ser}}&=0.10+0.05+0.01=0.16\,\mathrm{s},\\
T_{\mathrm{prop}}&=0.12+0.12+0.01=0.25\,\mathrm{s},\\
T&=0.16+0.25+0.02=0.43\,\mathrm{s}.
\end{aligned}
$$

 Values are invented for instruction and are not NASA or commercial service measurements. Under a steady pipelined flow with no competing traffic and compatible framing, the bottleneck rate is at most

$$
\min\{10,20,100\}=10\,\mathrm{Mbit/s}.
$$

Single-message latency is not the reciprocal of steady throughput.

## 10.6 Availability and dependency
**Proposition 10.1 (Series success).** For a series path whose delivery requires all link success events $E_1,\ldots,E_L$,

$$
p_{\mathrm{series}}=\Pr\left(\bigcap_{e=1}^L E_e\right).
$$

Under mutual independence,

$$
p_{\mathrm{series}}=\prod_{e=1}^{L}\Pr(E_e).
$$

Without independence, the joint probability or a conditional model is required. For hypothetical values 0.99, 0.98 and 0.995, the product is 0.965349. These are assumptions, not measured service reliability. Two alternative paths with independent success probabilities have at-least-one success probability

$$
p_{\mathrm{parallel}}=1-(1-p_1)(1-p_2).
$$

A shared gateway, power supply, endpoint or upstream provider can violate independence; do not use the parallel formula without checking event definitions and dependencies. Availability, successful delivery and bit-error probability are different estimands.

## 10.7 Time and layer transitions
A transport leg, observation event and data-transfer event have different clocks and meanings. Store the event timestamp, source clock, processing timestamp, and uncertainty separately. A time-respecting path requires successive eligible transitions in order; matrix powers on an aggregate graph cannot prove timely message delivery. A satellite relay edge is present in a time slice only when the authorized model supplies an available service relation. No live tracking, orbital coverage calculation, frequency assignment, or radio access procedure is implied.

## 10.8 Offline laboratory
The standard-library implementation is in [multilayer_labs.py](../../laboratories/flight_routes/multilayer_labs.py); regression checks are in [test_multilayer_labs.py](../../laboratories/flight_routes/test_multilayer_labs.py). Run from `laboratories/flight_routes` with `python -m unittest -v test_multilayer_labs`. The four-node public NASA architecture is encoded only as a directed logical teaching schematic; the Boston-area observation and delivery network is explicitly fictional. Typed states are entity-layer pairs, and matrices select one relation and one unit at a time. Historical airport topology remains separate from communications edges.

The lab checks block dimensions and direction, exactly one three-hop walk in the restricted chain, incompatible units, the 0.43 s latency example and its 0.59 s doubled-message result, the 10 Mbit/s bottleneck, Little's law arithmetic, series and independent-parallel probability, a shared-dependency counterexample, and time-respecting reachability. It does not calculate satellite orbits, coverage, radio availability, measured service latency, or actual network communication.

## Exercises and answers
1. Remove the relay-to-ground edge in the four-node chain: the represented return-data path is broken; this says nothing about alternate NASA paths omitted from the model.
2. Explain why a BOS-to-ORD route does not imply a data link: transportation and communication have different edge semantics.
3. Double the message size in 10.5: serialization becomes 0.32 s and modeled total becomes 0.59 s, holding all other terms constant.
4. Explain why a 10 Mbit/s bottleneck does not imply a one-megabit message arrives in 0.1 s: propagation and other stages add delay.
5. If two routes share a database, explain why their delivery failures may be correlated.
6. State why satellite orbital dynamics are not derived from the planar aviation model: physical orbit and visibility require different assumptions.

## Chapter synthesis

The ten-chapter instructional sequence begins with graph representation and ends with multiple interacting network layers. An aviation system may generate transportation records, observations, messages and processing dependencies, but the corresponding graphs need not have the same vertices, edges, units or clocks. A defensible analysis declares those relationships first, applies a compatible mathematical method, and reports the limits of the evidence. The laboratory integration pass will connect these concepts to reproducible synthetic and permitted historical datasets.

## 10.9 Communication mathematics: capacity, propagation and queues
The source-pinned mathematical register (../../research/mathematical-crosswalk.tsv, MX022–MX026) separates three quantities that cannot be exchanged as edge weights. Shannon (1948), corrected reprint sec. 6 theorem 2 and sec. 25 theorem 17 (ANS-S049, ANS-S086), defines discrete entropy in bits:

$$
H=-\sum_i p_i\log_2(p_i).
$$

The zero-probability contribution is interpreted by its limiting value of zero. The ideal white-noise channel capacity in bit/s is

$$
C=B\log_2\left(1+\frac PN\right).
$$

Here B is bandwidth in Hz and P/N is a linear power ratio. Entropy is not human comprehension; capacity is not observed application throughput.

ITU-R P.525-5 (2024), Annex sec. 2.3 eqs. 4–6, printed p. 3 (ANS-S008), gives basic free-space loss in decibels:

$$
L_{\mathrm{fs}}=20\log_{10}\left(\frac{4\pi d}{\lambda}\right).
$$

Keep wavelength and distance in identical units. The aviation point-mass model supplies Cartesian distances only within its declared approximation; space links use supplied path lengths rather than planar orbital predictions. Free-space loss alone does not establish reception.

Little (1961), ANS-S087, establishes the relationship

$$
L=\lambda_{\mathrm{arrival}}W
$$

under stated conditions, with mean system occupancy L, arrival rate and mean system sojourn W. In an offline storm-observation processing queue, suppose a stationary admitted stream averages 20 records/s and records spend 0.25 s in the system. The implied mean occupancy is 5 records, subject to the theorem conditions. The numbers are hypothetical; neither the VORTEX2 nor NASA networks are asserted to have these parameters. Use a consistent population and boundary, including service if sojourn includes service.

Exercises: distinguish bits, bit/s, dB, records/s, seconds and occupancy; explain why an ideal channel bound cannot determine observed delivery latency; explain why Little's law does not determine the tail of the delay distribution. The dimensional and arithmetic examples remain offline teaching checks, not measured communications performance.

## 10.10 Formal multilayer networks and scientific data processing

Kivelä et al. (2014), printed p. 210, Figure 2 and accompanying definition (ANS-S089; MX028–MX029), define the multilayer network

$$
M=(V_M,E_M,V,L),
$$

with present node-layer tuples $V_M$ contained in the Cartesian product of entities and layer aspects. The supra-adjacency is the adjacency matrix of the graph on these tuples. A platform absent from a layer is not automatically an isolated vertex in that layer. The book uses one aspect for relation class initially and may add a separate time aspect. Distinguish observational, processing and communication edges; no implicit interlayer transitions.

For a fictional storm-research archive, use (sensor, observation), (archive, processing), (archive, delivery) and (researcher, human). Define only sensor-observation to archive-processing, archive-processing to archive-delivery, and archive-delivery to researcher-human. The logical chain has one three-edge walk, conditional on the modeled transitions; it does not establish actual transmission or comprehension. VORTEX2 and NASA Starling are separately documented research examples (ANS-S019 and ANS-S082–083); no joint deployment is asserted.

Olfati-Saber, Fax and Murray (2007), ANS-S091, survey consensus and distributed sensor fusion. Kalman (1960), ANS-S092, develops recursive linear estimation and estimation-error covariance. Both are registered at abstract level for future mathematical development. Consensus on numerical estimates does not establish their accuracy, and state estimation does not establish communication connectivity. Detailed equation attribution is deferred until primary pages can be inspected. Applications remain offline scientific data aggregation and estimation, not operational aircraft or spacecraft control.

## Review gate
NASA architecture is grounded in public source descriptions; no actual Boston-to-NASA service is asserted. Flight-route data remain historical. The finite synthetic code checks pass; mathematical review, NASA source locator audit, empirical communications evidence, and full-book production remain pending.

---

**Reader navigation:** [← Previous chapter](./09-network-optimization.md) · [Contents](../outline.md)
