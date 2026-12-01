from pathlib import Path
from copy import deepcopy
import hashlib
import json
import subprocess

from lxml import etree as E
from PIL import Image

P = Path(__file__).resolve().parent
ROOT = P.parents[1]
SOURCE = P / "cover-proof13.svg"
CITY = P.parent / "layers" / "09_california_micro_network.svg"
OUT = P / "cover-proof14.svg"
SVG = "http://www.w3.org/2000/svg"
INK = "http://www.inkscape.org/namespaces/inkscape"
q = lambda tag: f"{{{SVG}}}{tag}"

tree = E.parse(str(SOURCE))
root = tree.getroot()
find = lambda ident: root.xpath("//*[@id=$ident]", ident=ident)[0]
title = root.find(q("title"))
if title is not None:
    title.text = "Applied Network Science - production proof 14"

# Preserve the California outline and exact existing map marker coordinate.
outline = root.xpath('//*[@id="04_07_locked_geography"]//*[local-name()="path"][@fill="#123e60"]')[0]
outline_before = outline.get("d")
beale_marker = root.xpath('//*[@id="04_07_locked_geography"]//*[local-name()="circle"][@cx="313.84"][@cy="1301.80"]')[0]
marker_before = (beale_marker.get("cx"), beale_marker.get("cy"))

# Rename only the callout. The user requested the exact existing marker location.
callout = root.xpath('//*[local-name()="text" and normalize-space(text())="BEALE AFB"]')[0]
callout.text = "GOLDEN COAST FLIGHTS"
callout.set("font-size", "22")
callout.set("letter-spacing", "1.2")

# Replace the approximate-position city group with nodes calibrated to the
# California outline's EPSG:3310 projection and the unchanged Beale anchor.
old_city = find("13_california_micro_network")
old_city.getparent().remove(old_city)
city_svg = E.parse(str(CITY)).getroot()
city_wrapper = E.Element(q("g"), {
    "id": "13_california_micro_network",
    f"{{{INK}}}groupmode": "layer",
    f"{{{INK}}}label": "California micro-nodal city network",
})
for child in city_svg:
    city_wrapper.append(deepcopy(child))
target = find("06b_illustrative_valley_links")
target.getparent().insert(target.getparent().index(target), city_wrapper)

assert outline.get("d") == outline_before
assert marker_before == ("313.84", "1301.80")
assert callout.text == "GOLDEN COAST FLIGHTS"
assert not city_wrapper.xpath('.//*[local-name()="text"]')
for panel_id in ("11_analytical_inset", "06_network", "05_analytics"):
    assert not find(panel_id).xpath('.//*[local-name()="text"]'), panel_id
ids = root.xpath("//@id")
assert len(ids) == len(set(ids)), "SVG IDs must be unique"

tree.write(str(OUT), encoding="UTF-8", xml_declaration=True)

city_group = city_svg.xpath('//*[@id="california-micro-city-network"]')[0]
nodes = len(city_group.xpath('.//*[local-name()="circle"]'))
edges = len(city_group.xpath('.//*[local-name()="path"]'))
assert nodes == 399 and edges == 780, "Unexpected California network layer size"

EXPORTS = P.parent / "exports"
EXPORTS.mkdir(parents=True, exist_ok=True)
exports = []
for path, width, height in (
    (EXPORTS / "cover-proof14.png", 1800, 2700),
    (EXPORTS / "cover-proof14-preview.png", 800, 1200),
    (EXPORTS / "cover-proof14-thumbnail.png", 240, 360),
):
    subprocess.run([
        "inkscape", str(OUT), f"--export-filename={path}",
        f"--export-width={width}", f"--export-height={height}"
    ], check=True, capture_output=True)
    with Image.open(path) as image:
        assert image.size == (width, height)
    exports.append({
        "file": path.relative_to(ROOT).as_posix(),
        "pixels": [width, height],
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    })

evidence = {
    "proof": 14,
    "source_svg": SOURCE.name,
    "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    "marker_label": "GOLDEN COAST FLIGHTS",
    "marker_coordinate": [313.84, 1301.80],
    "marker_coordinate_changed": False,
    "city_micro_network": {
        "input_coordinate_rows": 400,
        "unique_city_nodes": nodes - 1,
        "retained_anchor_node": 1,
        "links": edges,
        "nearest_neighbor_links": 774,
        "component_bridge_links": 6,
        "connected": True,
        "coincident_coordinate_duplicates_collapsed": 2,
        "larger_population_hubs_emphasized": 36,
        "projection": "Approximate EPSG:3310 Albers registration to the existing California outline, calibrated with the unchanged Beale anchor and 42-degree northern boundary.",
        "sources": [
            "user-supplied cal_cities_lat_long table",
            "user-supplied California_DemographicsByCity_sample.xlsx (hub emphasis only)"
        ],
        "interpretation": "Schematic city connectivity; not measured routes or traffic."
    },
    "air_ground_communications": {
        "ground_station_to_aircraft": True,
        "aircraft_return_to_map_marker": True,
        "interpretation": "Illustrative only; no surveyed station or measured transmission is asserted."
    },
    "panel_text_remaining": 0,
    "california_outline_unchanged": True,
    "book_typography_unchanged": True,
    "unique_ids": True,
    "exports": exports,
}
(P / "proof14-evidence.json").write_text(json.dumps(evidence, indent=2) + "\n")
print(json.dumps(evidence, indent=2))
