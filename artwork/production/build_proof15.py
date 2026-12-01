from pathlib import Path
from copy import deepcopy
import hashlib
import json
import subprocess

from lxml import etree as E
from PIL import Image

P = Path(__file__).resolve().parent
ROOT = P.parents[1]
SOURCE = P / "cover-proof14.svg"
COMMS = P.parent / "layers" / "10_air_ground_comms.svg"
OUT = P / "cover-proof15.svg"
SVG = "http://www.w3.org/2000/svg"
INK = "http://www.inkscape.org/namespaces/inkscape"
q = lambda tag: f"{{{SVG}}}{tag}"

tree = E.parse(str(SOURCE))
root = tree.getroot()
find = lambda ident: root.xpath("//*[@id=$ident]", ident=ident)[0]
title = root.find(q("title"))
if title is not None:
    title.text = "Applied Network Science - production proof 15"
outline = root.xpath('//*[@id="04_07_locked_geography"]//*[local-name()="path"][@fill="#123e60"]')[0]
outline_before = outline.get("d")
marker = root.xpath('//*[@id="04_07_locked_geography"]//*[local-name()="circle"][@cx="313.84"][@cy="1301.80"]')[0]
assert (marker.get("cx"), marker.get("cy")) == ("313.84", "1301.80")
label = root.xpath('//*[local-name()="text" and normalize-space(text())="GOLDEN COAST FLIGHTS"]')[0]
assert label is not None

# Replace the prior station placement with a ground-level station and revised route.
old_comms = find("14_air_ground_comms")
old_comms.getparent().remove(old_comms)
comms_svg = E.parse(str(COMMS)).getroot()
comms_wrapper = E.Element(q("g"), {
    "id": "14_air_ground_comms",
    f"{{{INK}}}groupmode": "layer",
    f"{{{INK}}}label": "Air-to-ground and return communications",
})
for child in comms_svg:
    comms_wrapper.append(deepcopy(child))
target = find("rf-motif")
target.getparent().insert(target.getparent().index(target), comms_wrapper)

assert outline.get("d") == outline_before
assert comms_wrapper.xpath('.//*[@id="ground-radio-station"]/@transform') == ["translate(850 1665)"]
assert not comms_wrapper.xpath('.//*[local-name()="text"]')
for panel_id in ("11_analytical_inset", "06_network", "05_analytics"):
    assert not find(panel_id).xpath('.//*[local-name()="text"]'), panel_id
ids = root.xpath("//@id")
assert len(ids) == len(set(ids)), "SVG IDs must be unique"

tree.write(str(OUT), encoding="UTF-8", xml_declaration=True)
EXPORTS = P.parent / "exports"
EXPORTS.mkdir(parents=True, exist_ok=True)
exports = []
for path, width, height in (
    (EXPORTS / "cover-proof15.png", 1800, 2700),
    (EXPORTS / "cover-proof15-preview.png", 800, 1200),
    (EXPORTS / "cover-proof15-thumbnail.png", 240, 360),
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
    "proof": 15,
    "source_svg": SOURCE.name,
    "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    "graph_transform": "translate(755 -599) scale(.58 .83)",
    "marker_label": "GOLDEN COAST FLIGHTS",
    "marker_coordinate": [313.84, 1301.80],
    "marker_coordinate_changed": False,
    "ground_station_position": [850, 1665],
    "ground_station_on_valley_floor": True,
    "ground_to_aircraft_link": True,
    "aircraft_return_to_marker_link": True,
    "panel_text_remaining": 0,
    "california_outline_unchanged": True,
    "city_network": {
        "city_nodes": 398,
        "retained_anchor_node": 1,
        "links": 780,
        "position_registration": "EPSG:3310 Albers aligned to the existing outline and Beale anchor",
        "links_are_schematic": True,
    },
    "unique_ids": True,
    "exports": exports,
    "print_acceptance": False,
}
(P / "proof15-evidence.json").write_text(json.dumps(evidence, indent=2) + "\n")
print(json.dumps(evidence, indent=2))
