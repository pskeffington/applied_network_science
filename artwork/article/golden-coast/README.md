# Applied Network Science — article cover

Separate 1920 x 1080 LinkedIn article-cover candidate, not a new numbered textbook proof. The authoritative portrait proof 11 remains untouched and every rejected post-11 asset remains excluded.

The SVG contains twelve independently named Inkscape groups. The original selected master contributes only its exact embedded landscape/aircraft bytes and California outline geometry. Typography, grading, city links, points and marker are independent editable SVG layers. **Golden Coast Flights** is the only highlighted regional marker label. The retained map anchor is not moved within the outline. No new image generation occurred.

## Geographic data

The original 398-city coordinate table could not be located in the inspected repository/library. This candidate uses a smaller 27-city sample from the published Plotly 2014 US cities CSV, not a verified reconstruction or Census point list. The source CSV URL and exact selected rows are recorded in the manifest and city-points.csv. The selected coordinates were transformed with pyproj to EPSG:3310 and registered to the source master's retained regional anchor and scale. See city-points.csv for the projected coordinates in the original map coordinate frame. The network joins the union of two nearest neighbors and a minimum spanning tree among city points solely for visual illustration; it is not an observed route, military link or traffic network. The golden regional marker is independent of those edges.

## Render and inspect

From repository root, install the reviewed dependencies in an isolated environment, then run:

~~~sh
python artwork/article/golden-coast/render_layers.py artwork/article/golden-coast/cover.svg --out /tmp/golden-coast-export
~~~

Inspect composite.png and layer-review.png. Verify title/callout text, crop, contrast and geographic layout. Source and layer images should remain individually editable. Use composite.png as the export candidate only after visual and rights review. The existing social_media LinkedIn article-cover SOP applies. No final approval or publication is implied by successful rendering.

## Editorial revision 2

Author requested removal of the visible city-reference/illustrative-links footer only. Title, subtitle, author, map labels, gold marker and all nontext geometry are unchanged. The explanatory context remains in the metadata/alt text; accompanying article caption should identify the links as illustrative rather than actual flights. Local 1920 × 1080 render and all 12 independent layer exports passed recomposition (mean channel error 0.3481); pixel differences are confined to the former footer. Local preview inspected; author/rights approval remains pending.
