# Stage 1 empirical acquisition record

Four small CSV extracts are committed from official aggregate tables. These are transcriptions of published observations, not raw mission records, patient records or original database downloads. The full acquisition register is acquisition-targets.json. Source retrieval date: 2026-12-01.

- AFRCC 2024 Annual Report, printed p. 6: https://www.1af.acc.af.mil/Portals/93/documents/afrcc/annual_reports/2024%20AFRCC%20ANNUAL%20REPORT.pdf?ver=jitZJ7ScmqxTI0WEoZGRBg%3D%3D
  Eleven annual rows (2014–2024), incidents, missions and saves as reported. Missions are a subset of incidents; saves count rescued objectives/persons according to the report, not a count of successful missions. Text extraction inspected; PDF visual screenshot failed HTTP 403. Recheck against original before publication.
- NOAA SARSAT U.S. Rescues: https://www.sarsat.noaa.gov/sarsat-us-rescues/
  Twenty-five calendar-year totals, 2001–2025, and three 2025 categories. Exclude incomplete 2026 reporting. Category people rescued sum to 300; incident counts sum to 142. These are aggregate counts, not survival probabilities or communication edge records.
- USCG Office of Search and Rescue: https://www.dco.uscg.mil/Our-Organization/Assistant-Commandant-for-Response-Policy-CG-5R/Office-of-Incident-Management-Preparedness-CG-5RI/US-Coast-Guard-Office-of-Search-and-Rescue-CG-SAR/quot/
  One FY2025 row, 6,705 cases and 2,242 lives saved. Fiscal-year counts are not comparable without scope alignment to calendar-year NOAA and AFRCC series.

Source numbers are attributed to the issuing federal agencies. These small factual table extracts contain no patient identifiers or mission-level details. Full source documents and redistribution terms still require review before publication. Do not merge the datasets as if independent rescue populations; overlap and reporting definitions differ.

## Acquisition gate

Next acquire the official FAF6 state CSV (2022; agency lists approximately 7 MB archive) and metadata, then select dated T-100 cargo segments. Record actual download URL, checksum, archive members, units, license and row counts. Public links are not evidence of downloaded bytes. Restricted NEMSIS record requests and DoDTR access are deferred. Acquire the publicly posted NEMSIS dictionaries/XSD and CDC NHAMCS/NHCS public-use files and codebooks instead. See [public-data and synthetic contract](PUBLIC-SCHEMA-CONTRACT.md).

## Teaching gate

After acquisition and independent reproduction, use these observations for workload and count normalization, civilian cargo graphs and historical care-process research. Annual rescue totals alone cannot identify edges, individual treatment timelines, denominators of all persons at risk or survival. Do not claim a link between graph optimization and mortality without suitable clinical data and study design. Build conceptual diagrams from documented abstract relationships, then attach only measures supported by the dataset. Keep military historical examples non-operational and avoid current personnel, equipment or communications network reconstruction.

See [PUB-01 evidence](PUB-01.md) and [download manifest](public-download-manifest.json) for the first file-level acquisition attempt and public EMS field crosswalk.

See [PUB-02 schema review](PUB-02.md) for the constrained teaching subset and parent-cardinality comparison. Full archive acquisition is still outstanding.

The bounded fictional teaching fixture is separate under [synthetic data](../synthetic/README.md); no clinical observations were generated or acquired.
