from pathlib import Path
from copy import deepcopy
import hashlib
import json
import subprocess

from lxml import etree as E
from PIL import Image

P = Path(__file__).resolve().parent
ROOT = P.parents[1]
SOURCE = P / "cover-proof16.svg"
OUT = P / "cover-proof17.svg"
SVG = "http://www.w3.org/2000/svg"
q = lambda tag: f"{{{SVG}}}{tag}"

tree = E.parse(str(SOURCE))
root = tree.getroot()
find = lambda ident: root.xpath("//*[@id=$ident]", ident=ident)[0]
title = root.find(q("title"))
if title is not None:
    title.text = "Applied Network Science - production proof 17"

aircraft_before = E.tostring(find("03_aircraft"))
city_before = E.tostring(find("13_california_micro_network"))
marker_before = E.tostring(root.xpath(
    '//*[@id="04_07_locked_geography"]//*[local-name()="circle"][@cx="313.84"][@cy="1301.80"]'
)[0])
# Remove the shack, antenna, uplink, and aircraft-return paths from the current proof.
for layer_id in ("14_air_ground_comms", "11_ground_comm_shack"):
    layer = find(layer_id)
    layer.getparent().remove(layer)

assert not root.xpath('//*[@id="14_air_ground_comms" or @id="11_ground_comm_shack"]')
assert E.tostring(find("03_aircraft")) == aircraft_before
assert E.tostring(find("13_california_micro_network")) == city_before
assert E.tostring(root.xpath(
    '//*[@id="04_07_locked_geography"]//*[local-name()="circle"][@cx="313.84"][@cy="1301.80"]'
)[0]) == marker_before
for panel_id in ("11_analytical_inset", "06_network", "05_analytics"):
    assert not find(panel_id).xpath('.//*[local-name()="text"]'), panel_id
ids = root.xpath("//@id")
assert len(ids) == len(set(ids)), "SVG IDs must be unique"

tree.write(str(OUT), encoding="UTF-8", xml_declaration=True)
EXPORTS = P.parent / "exports"
EXPORTS.mkdir(parents=True, exist_ok=True)
exports = []
for path, width, height in (
    (EXPORTS / "cover-proof17.png", 1800, 2700),
    (EXPORTS / "cover-proof17-preview.png", 800, 1200),
    (EXPORTS / "cover-proof17-thumbnail.png", 240, 360),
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
    "proof": 17,
    "source_svg": SOURCE.name,
    "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    "removed_from_current_composition": [
        "communications shack",
        "antenna mast",
        "ground-to-air beam",
        "aircraft-to-marker return path"
    ],
    "golden_coast_flights_marker_retained": True,
    "marker_coordinate": [313.84, 1301.80],
    "marker_coordinate_changed": False,
    "city_network_unchanged": True,
    "aircraft_layer_unchanged": True,
    "analytical_panels_unlabeled": True,
    "historical_proof16_source_layers_retained": [
        "artwork/layers/10_air_ground_comms.svg",
        "artwork/layers/11_ground_comm_shack.svg"
    ],
    "unique_ids": True,
    "exports": exports,
    "print_acceptance": False,
}
(P / "proof17-evidence.json").write_text(json.dumps(evidence, indent=2) + "\n")
print(json.dumps(evidence, indent=2))
