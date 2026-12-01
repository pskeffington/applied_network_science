# Data guide: sources, files, and limits

[Project home](../../README.md) · [Book contents](../outline.md) · [Flight-route laboratories](../../laboratories/flight_routes/README.md)

This folder contains historical route examples, derived teaching fixtures, and an audit of an incomplete enriched-data upload. It does **not** contain a validated FAA flight-level fuel dataset. Keep the transportation network, flight operations, and fuel measures separate unless a source provides compatible records and join keys.

## Source map

| Data role | Source and grain | Repository status | What it can support |
| :--- | :--- | :--- | :--- |
| Historical route topology | Pinned OpenFlights route records; updates reportedly ceased in June 2014. The pinned upstream revision is dated 2017-02-02, which is a repository commit date, not an observation date. | Core7 and regional17 derived CSV fixtures are included. The complete 67,663-row source snapshot is not checked in; a downloader can retrieve the pinned revision. | Historical directed adjacency and source-record multiplicity. Not a current schedule, flight count, seat count, fuel measure, or passenger count. |
| FAA operations and fuel | FAA Performance Databases page describes ASPM flight-level operations and a Fuel Burn database with per-flight fuel consumption for selected city pairs, supplied voluntarily by airlines and cargo operators (ANS-S100). | Source identified; dataset access, release, coverage, fields, terms, and local snapshot have not been established in this repository. | Potential flight-level fuel analysis only after access, schema, coverage, and linkage are verified. |
| Supplemental fuel benchmark | BTS TranStats, [Airline Fuel Cost and Consumption](https://www.transtats.bts.gov/fuel.asp), Form 41 Schedule P12A for U.S. scheduled carriers (ANS-S093). The supplied report covers January 2000–September 2026. | Report notes are recorded in the source register; the report is an aggregate national series, not FAA flight-level data. | Monthly or annual fuel consumption, expenditure, and price context. Cannot allocate gallons or cost to a route or flight. |
| Enriched route table | Author-supplied 44-field dictionary and uploaded CSV. | Rejected: the uploaded CSV has 10 columns rather than 44 and 117 blank data rows. | No empirical graph or fuel analysis. See the [schema](enriched-schema.json) and [upload audit](enriched-upload-audit.json). |

The FAA description is in the official [Performance Databases](https://www.faa.gov/about/office_org/headquarters_offices/ato/service_units/systemops/perf_analysis/perf_data) page. The two fuel sources above are different products and must retain their own agency, reporting unit, and coverage in any analysis. The FAA page describes the database but does not by itself establish public download access.

## Historical OpenFlights fixtures

Pinned source: [OpenFlights `routes.dat`, revision `5d623a6969a1adee7961cf1c9a8a212c4a784713`](https://github.com/jpatokal/openflights/blob/5d623a6969a1adee7961cf1c9a8a212c4a784713/data/routes.dat); provider information is on the [OpenFlights data page](https://openflights.org/data.php). Preserve OpenFlights/Airline Route Mapper attribution and the upstream ODbL terms; the repository code license does not replace data-source terms.

The regional filters retain nonstop source records whose endpoints both occur in the named airport set. Direction and codeshare records are preserved; the regional17 fixture excludes self-loops. Counts describe rows in this historical source, not actual departures or unique operating carriers.

| Fixture | Source records | Directed edges | Interpretation |
| :--- | ---: | ---: | :--- |
| Core7 | 210 | 42 | Complete directed topology over the selected seven airports; each airport has in- and out-degree 6. |
| Regional17 | 358 | 112 | Induced directed subset; density 112/272 and 272 reachable ordered distinct pairs. |

The regional17 directed unweighted Brandes calculation gives BOS 0.4958333, LAX 0.1230556, and ACK 0.0666667 using denominator `(n−1)(n−2)=240`. These values describe this selected historical subset only. They are not global, contemporary, or operational airport rankings. See the preserved [Core7 rows](openflights-core7-raw.csv), [Core7 counts](openflights-core7-counts.csv), [Regional17 rows](openflights-regional17-raw.csv), and [metric records](openflights-regional17-metrics.json).

The worldwide summary accepts nine-field records with `stops=0`, numeric endpoint IDs, and distinct endpoints. It reports 67,228 accepted rows from 67,663, 3,330 vertices, 37,273 directed arcs, 45 strongly connected components, and a largest component of 3,259. These figures are recorded results awaiting independent reproduction from the complete pinned source. The raw source is not committed here.

From the repository root, reproduce the recorded worldwide summary into a temporary file:

```sh
python laboratories/flight_routes/analyze.py \
  --source /tmp/openflights-routes.dat \
  --download \
  --verify-global
```

The command downloads the pinned upstream file only if the temporary path is absent, then computes and checks the recorded counts and prints the raw-byte SHA-256. Save the hash and tool version with any new reproduction record.

## Fuel and economic examples

For a route-level fuel study, the desired source is the FAA Fuel Burn database if access is available and its records support the proposed analysis. The current repository has not acquired or validated that dataset. Do not substitute national BTS totals for flight-level fuel.

The supplied BTS report (Form 41 Schedule P12A, as of 2026-11-30) reports domestic and international consumption in million U.S. gallons, expenditure in million nominal U.S. dollars, and price in dollars per gallon. July–September 2026 is preliminary; carrier detail is unavailable for that period. The report notes hedging and third-party payment caveats, and the printed rightmost total columns are clipped. Treat the published aggregates as context or scenario inputs only. A hypothetical route cost `c_ij(t)=p(t)q_ij` uses published aggregate price `p(t)` and separately declared modeled gallons `q_ij`; it is not an observed route cost. For comparison with the historical OpenFlights topology, label 2014 as the aligned price period. Other periods are counterfactual scenarios.

## Reading and chapter links

- Chapters 1 and 3 use Core7 for hand-checked degree and adjacency examples.
- Chapters 2, 4, and 7 use the declared regional subsets for connectivity, centrality, and community comparisons.
- Chapters 5–7 use route-record multiplicity only where explicitly labeled; it is not seat capacity or fuel consumption.
- Chapter 8 uses synthetic timetables and supplied coordinates; OpenFlights does not provide departure and arrival times.
- Chapter 9 uses synthetic optimization costs and capacities. Its fuel-price extension uses aggregate BTS prices only as scenarios until compatible flight-level fuel data are validated.
- Chapter 10 keeps transportation edges separate from observation, processing, and communication edges.

See the [chapter outline](../outline.md), [aviation model alignment](../model-alignment.tsv), and [flight-route laboratory register](../../laboratories/flight_routes/BOOK-R06.md) for the teaching sequence, model meanings, and test evidence. Finite local tests do not establish complete-source reproduction, independent mathematical review, or operational aviation validity.

## Empirical acquisition stage

See [empirical acquisition register](empirical/README.md) for historical aggregate AFRCC, NOAA SARSAT and USCG extracts, civilian freight targets and controlled clinical data request requirements. Extracted aggregates are not patient-level or mission-level databases.
