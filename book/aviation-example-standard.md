# Aviation example standard

Use verified real airport identities for all applied teaching examples. Abstract variables may remain in proofs and minimal counterexamples; map them to a named aviation scenario where appropriate. Use airport codes consistently and distinguish city aggregation from airport nodes.

Identity reference: FAA Core 30, https://aspmhelp.faa.gov/index/Core_30.html (reviewed 2026-11-30).
Empirical segment data: BTS T-100 Domestic Segment, https://www.bts.gov/browse-statistical-products-and-data/bts-publications/data-bank-28ds-t-100-domestic-segment-data-us and https://transtats.bts.gov/DL_SelectFields.aspx?QO_fu146_anzr=Nv4+Pn44vr45&gnoyr_VQ=FIM.

Each example must state whether topology is a selected hypothetical subset, historically observed, or measured; date/window; edge direction and units; missing-data rules; and source. Real airport names do not make modeled routes or weights observed facts. Use realistic magnitudes when possible, or explicitly scale a toy sample. Validate actual route existence for any example presented as observed. Use fictional flight identifiers, hypothetical off-site teaching receivers, and authorized or synthetic communication metadata. Do not assert real receiver infrastructure, actual message exchanges, operational availability or current schedules from a teaching fixture.

Chapter 1–3 shared airport aliases: A=BOS (Boston Logan), B=JFK (New York Kennedy), C=ORD (Chicago O'Hare), D=DEN (Denver). Chapter 4 regional example: A=BOS, B=JFK, C=ORD, D=DEN, E=SFO (San Francisco), F=LAX (Los Angeles), G=SEA (Seattle/Tacoma). These edges are selected hypothetical service subsets, not complete networks.

For empirical exercises acquire dated T-100 rows, retain origin/destination airport IDs, service class, departures, seats and passengers; document filters and distinguish segment counts from journeys. Preserve original data and checksums. Acquisition pending.
