from pathlib import Path
from copy import deepcopy
import hashlib
import json
import subprocess

from lxml import etree as E
from PIL import Image

P = Path(__file__).resolve().parent
ROOT = P.parents[1]
SOURCE = P / "cover-proof15.svg"
COMMS = P.parent / "layers" / "10_air_ground_comms.svg"
SHACK = P.parent / "layers" / "11_ground_comm_shack.svg"
OUT = P / "cover-proof16.svg"
SVG = "http://www.w3.org/2000/svg"
INK = "http://www.inkscape.org/namespaces/inkscape"
q = lambda tag: f"{{{SVG}}}{tag}"

tree = E.parse(str(SOURCE))
root = tree.getroot()
find = lambda ident: root.xpath("//*[@id=$ident]", ident=ident)[0]
title = root.find(q("title"))
if title is not None:
    title.text = "Applied Network Science - production proof 16"

aircraft = find("03_aircraft")
aircraft_before = E.tostring(aircraft)
marker = root.xpath('//*[@id="04_07_locked_geography"]//*[local-name()="circle"][@cx="313.84"][@cy="1301.80"]')[0]
assert (marker.get("cx"), marker.get("cy")) == ("313.84", "1301.80")

# Move the map network to the background stack. Remove the old station/beam
# group, then rebuild beams and shack before the aircraft so the U-2 occludes them.
city = find("13_california_micro_network")
city.getparent().remove(city)
old_comms = find("14_air_ground_comms")
old_comms.getparent().remove(old_comms)
target = find("03_aircraft")
parent = target.getparent()
index = parent.index(target)
parent.insert(index, city)

def imported_layer(path, layer_id, label):
    source_svg = E.parse(str(path)).getroot()
    wrapper = E.Element(q("g"), {
        "id": layer_id,
        f"{{{INK}}}groupmode": "layer",
        f"{{{INK}}}label": label,
    })
    for child in source_svg:
        wrapper.append(deepcopy(child))
    return wrapper

comms = imported_layer(COMMS, "14_air_ground_comms",
                       "Signal paths behind the aircraft")
shack = imported_layer(SHACK, "11_ground_comm_shack",
                       "Communications shack background layer")
parent.insert(parent.index(target), comms)
parent.insert(parent.index(target), shack)

assert E.tostring(find("03_aircraft")) == aircraft_before
assert parent.index(find("13_california_micro_network")) < parent.index(comms) < parent.index(shack) < parent.index(target)
assert shack.xpath('.//*[@id="shack-antenna-mast"]')
assert not comms.xpath('.//*[local-name()="text"]')
assert not shack.xpath('.//*[local-name()="text"]')
for panel_id in ("11_analytical_inset", "06_network", "05_analytics"):
    assert not find(panel_id).xpath('.//*[local-name()="text"]'), panel_id
ids = root.xpath("//@id")
assert len(ids) == len(set(ids)), "SVG IDs must be unique"

tree.write(str(OUT), encoding="UTF-8", xml_declaration=True)
EXPORTS = P.parent / "exports"
EXPORTS.mkdir(parents=True, exist_ok=True)
exports = []
for path, width, height in (
    (EXPORTS / "cover-proof16.png", 1800, 2700),
    (EXPORTS / "cover-proof16-preview.png", 800, 1200),
    (EXPORTS / "cover-proof16-thumbnail.png", 240, 360),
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
    "proof": 16,
    "source_svg": SOURCE.name,
    "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    "background_shack": {
        "position": [850, 1665],
        "antenna_tip": [881, 1541],
        "visible_structure": "Small hut, roof, door, windows, and lattice-style antenna mast.",
    },
    "signal_paths": {
        "uplink": "shack antenna to aircraft",
        "return": "aircraft to Golden Coast Flights marker at the retained Beale coordinate",
        "layer_order": "California network, beams, shack, U-2",
        "beams_behind_aircraft": True,
    },
    "marker_coordinate": [313.84, 1301.80],
    "marker_coordinate_changed": False,
    "aircraft_layer_unchanged": True,
    "analytical_panels_unlabeled": True,
    "unique_ids": True,
    "exports": exports,
    "print_acceptance": False,
}
(P / "proof16-evidence.json").write_text(json.dumps(evidence, indent=2) + "\n")
print(json.dumps(evidence, indent=2))
