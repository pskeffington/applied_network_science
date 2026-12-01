from pathlib import Path
from copy import deepcopy
import hashlib
import json
import subprocess

from lxml import etree as E
from PIL import Image

P = Path(__file__).resolve().parent
ROOT = P.parents[1]
SOURCE = P / "cover-proof12.svg"
CITY = P.parent / "layers" / "09_california_micro_network.svg"
COMMS = P.parent / "layers" / "10_air_ground_comms.svg"
OUT = P / "cover-proof13.svg"
SVG = "http://www.w3.org/2000/svg"
INK = "http://www.inkscape.org/namespaces/inkscape"
q = lambda tag: f"{{{SVG}}}{tag}"

tree = E.parse(str(SOURCE))
root = tree.getroot()
find = lambda ident: root.xpath("//*[@id=$ident]", ident=ident)[0]
title = root.find(q("title"))
if title is not None:
    title.text = "Applied Network Science - production proof 13"
locked_geo = E.tostring(find("04_07_locked_geography"))
typography = E.tostring(find("08_typography"))

# Compress the graph into the upper-right inset, matching the reference's
# graph-above-signal arrangement. X and Y compression are independent.
find("06_network").set("transform", "translate(755 -599) scale(.58 .83)")

def add_layer(path, layer_id, label, before_id):
    layer_svg = E.parse(str(path)).getroot()
    wrapper = E.Element(q("g"), {
        "id": layer_id,
        f"{{{INK}}}groupmode": "layer",
        f"{{{INK}}}label": label,
    })
    for child in layer_svg:
        wrapper.append(deepcopy(child))
    target = find(before_id)
    target.getparent().insert(target.getparent().index(target), wrapper)
    return wrapper

city = add_layer(CITY, "13_california_micro_network",
                 "California micro-nodal city network",
                 "06b_illustrative_valley_links")
comms = add_layer(COMMS, "14_air_ground_comms",
                  "Air-to-ground and return communications",
                  "rf-motif")

# Protect geography and title while checking all relevant labels and IDs.
assert E.tostring(find("04_07_locked_geography")) == locked_geo
assert E.tostring(find("08_typography")) == typography
assert not city.xpath('.//*[local-name()="text"]')
assert not comms.xpath('.//*[local-name()="text"]')
for panel_id in ("11_analytical_inset", "06_network", "05_analytics"):
    assert not find(panel_id).xpath('.//*[local-name()="text"]'), panel_id
ids = root.xpath("//@id")
assert len(ids) == len(set(ids)), "SVG IDs must be unique"

tree.write(str(OUT), encoding="UTF-8", xml_declaration=True)

city_svg = E.parse(str(CITY)).getroot()
city_group = city_svg.xpath('//*[@id="california-micro-city-network"]')[0]
nodes = len(city_group.xpath('.//*[local-name()="circle"]'))
edges = len(city_group.xpath('.//*[local-name()="path"]'))
assert nodes == 399 and edges == 780, "Unexpected California network layer size"
EXPORTS = P.parent / "exports"
EXPORTS.mkdir(parents=True, exist_ok=True)
exports = []
for path, width, height in (
    (EXPORTS / "cover-proof13.png", 1800, 2700),
    (EXPORTS / "cover-proof13-preview.png", 800, 1200),
    (EXPORTS / "cover-proof13-thumbnail.png", 240, 360),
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
    "proof": 13,
    "source_svg": SOURCE.name,
    "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    "graph_transform": "translate(755 -599) scale(.58 .83)",
    "panel_text_remaining": 0,
    "city_micro_network": {
        "input_coordinate_rows": 400,
        "unique_city_nodes": nodes - 1,
        "beale_anchor_node": 1,
        "city_links": edges,
        "network_connected": True,
        "nearest_neighbor_links": 774,
        "component_bridge_links": 6,
        "coincident_coordinate_duplicates_collapsed": 2,
        "larger_population_hubs_emphasized": 36,
        "projection": "Approximate EPSG:3310 Albers, registered to existing Beale AFB point",
        "sources": [
            "user-supplied cal_cities_lat_long table",
            "user-supplied California_DemographicsByCity_sample.xlsx (hub emphasis only)"
        ],
        "interpretation": "Schematic city connectivity; not measured routes or traffic."
    },
    "air_ground_communications": {
        "ground_station_to_aircraft": True,
        "aircraft_return_to_beale": True,
        "interpretation": "Illustrative only; no surveyed station or measured transmission is asserted."
    },
    "beale_geography_group_unchanged": True,
    "book_typography_unchanged": True,
    "unique_ids": True,
    "exports": exports,
}
(P / "proof13-evidence.json").write_text(json.dumps(evidence, indent=2) + "\n")
print(json.dumps(evidence, indent=2))
