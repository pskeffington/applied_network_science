# Reference layout notes

The [supplied original rendering](../references/Signals%20Over%20California.png) is a 1024 × 1536 portrait composition. The editable cover uses a 1800 × 2700 canvas, so reference positions map by a uniform factor of 1.7578125. These measurements guide composition only; they do not authorize copying uncertain geographic details from the rendering.

## Visual anchors

| Element | Reference region | Editable canvas guidance |
|---|---:|---:|
| Header network ornament | centered near (512, 70) | centered near (900, 123) |
| Left airfield inset | x 42–214, y 83–270 | x 74–376, y 146–474 |
| Right analytical inset | x 788–1000, y 84–294 | x 1,385–1,758, y 148–517 |
| Main title | x 240–778, y 112–432 | x 422–1,368, y 197–759 |
| U-2 silhouette | x 8–1,013, y 505–714 | x 14–1,781, y 887–1,254 |
| Beale callout in reference | near (240, 820) | use the geographic source contract, not this visual position |
| Author line | centered near y 1,430 | centered near y 2,514 |

## Pass 12 — Beale airfield inset (IN ERROR; rejected history)

Author decision, 2026-12-01: all proofs after 11 are IN ERROR. The following section is retained solely as a historical design record; do not apply its changes to proof 11 or treat it as current source guidance.

The editable layer artwork/layers/06b_beale_airfield.svg now follows the broad layout shown in the FAA Beale AFB airport diagram: the single Runway 15/33 alignment runs northwest to southeast; a parallel taxiway and diagonal connectors lead to a central apron and facility group on the east side; warm-up areas sit near the northwest and southeast runway areas. Runway and facility shapes are simplified for the cover, not a navigation chart or surveyed drawing. The inset contains no visible titles, labels, or legend.

Source: [FAA Airport Diagram, Beale AFB (KBAB)](https://www.faa.gov/aero_docs/dtpp/2612/00771AD.PDF#page=1), effective 26 November–24 December 2026. The chart identifies Runway 15/33 as 12,001 ft by 300 ft, with the runway running northwest to southeast.

## Geographic control

Do not use the original rendering's marker location as a coordinate source. The Beale marker must remain anchored to artwork/geography/landmarks.geojson and be projected with the same Census outline transform in artwork/scripts/geography.py. This keeps the marker attached to the map even when its position or scale changes. The original rendering remains a visual reference, not a geographic record or print-approved master.
