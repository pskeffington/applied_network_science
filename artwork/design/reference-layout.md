# Reference layout notes

The supplied original rendering is a 1024 × 1536 portrait composition. The editable cover uses a 1800 × 2700 canvas, so reference positions map by a uniform factor of 1.7578125. These measurements guide composition only; they do not authorize copying uncertain geographic details from the rendering.

## Visual anchors

| Element | Reference region | Editable canvas guidance |
|---|---:|---:|
| Header network ornament | centered near (512, 70) | centered near (900, 123) |
| Left aerial inset | x 42–214, y 83–270 | x 74–376, y 146–474 |
| Right analytical inset | x 788–1000, y 84–294 | x 1,385–1,758, y 148–517 |
| Main title | x 240–778, y 112–432 | x 422–1,368, y 197–759 |
| U-2 silhouette | x 8–1,013, y 505–714 | x 14–1,781, y 887–1,254 |
| Beale callout in reference | near (240, 820) | use the geographic source contract, not this visual position |
| Author line | centered near y 1,430 | centered near y 2,514 |

## Pass 12 — upper-left inset

Added artwork/layers/06b_reference_aerial_inset.svg, an editable schematic panel placed in the empty upper-left area visible in proof 11. It follows the reference's inset size and framing. Runway and field geometry are invented, and the panel is labeled schematic; it does not depict Beale AFB or a surveyed location. The source image crop is not embedded in this draft.

## Geographic control

Do not use the original rendering's marker location as a coordinate source. The Beale marker must remain anchored to artwork/geography/landmarks.geojson and be projected with the same Census outline transform in artwork/scripts/geography.py. This keeps the marker attached to the map even when its position or scale changes. The original rendering remains a visual reference, not a geographic record or print-approved master.
