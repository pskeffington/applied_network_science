"""Proof 18: add only the registered California network to proof 11."""
from pathlib import Path
from copy import deepcopy
import hashlib
import json
import re
import subprocess
from lxml import etree as E
from PIL import Image

P = Path(__file__).resolve().parent
SOURCE = P / "cover-proof11.svg"
CITY = P.parent / "layers" / "09_california_micro_network.svg"
OUT = P / "cover-proof18.svg"
S = "http://www.w3.org/2000/svg"
I = "http://www.inkscape.org/namespaces/inkscape"
q = lambda n: f"{{{S}}}{n}"
tree = E.parse(str(SOURCE))
root = tree.getroot()
def find(ident):
    matches = root.xpath("//*[@id=$i]", i=ident)
    assert len(matches) == 1, ident
    return matches[0]

original = list(root)
before = [E.tostring(e) for e in original]
geo = find("04_07_locked_geography")
aircraft = find("03_aircraft")
texture = find("09_cartographic_texture")
assert geo.getparent() is root and aircraft.getparent() is root
assert texture.getparent() is root
assert root.index(geo) < root.index(texture) < root.index(aircraft)
city = E.parse(str(CITY)).getroot()
group = deepcopy(city.xpath('//*[@id="california-micro-city-network"]')[0])
assert len(group.xpath('.//*[local-name()="circle"]')) == 399
assert len(group.xpath('.//*[local-name()="path"]')) == 780
assert not group.xpath('.//*[local-name()="text"]')
assert group.get("clip-path") == "url(#proof09-state-clip)"
find("proof09-state-clip")
# The existing city geometry is registered in cover coordinates. Do not
# inherit any transform from the geography group or change the map frame.
layer = E.Element(q("g"), {
    "id": "18_california_geo_background",
    f"{{{I}}}groupmode": "layer",
    f"{{{I}}}label": "California geographic city network",
})
# Subordinate to existing cover artwork; preserve every coordinate.
layer.set("opacity", "0.72")
layer.append(group)
root.insert(root.index(texture), layer)
assert root.index(layer) < root.index(aircraft)
assert [E.tostring(e) for e in root if e is not layer] == before
ids = root.xpath("//@id")
assert len(ids) == len(set(ids))
for value in group.xpath(".//@*"):
    for ref in re.findall(r"url\\(#([^)]*)\\)", value):
        find(ref)
tree.write(str(OUT), encoding="UTF-8", xml_declaration=True)
exports = []
for suffix, width, height in (("",1800,2700),("-preview",800,1200),("-thumbnail",240,360)):
    path = P.parent / "exports" / f"cover-proof18{suffix}.png"
    path.parent.mkdir(exist_ok=True)
    subprocess.run(["inkscape",str(OUT),f"--export-filename={path}",
                    f"--export-width={width}",f"--export-height={height}"],check=True)
    with Image.open(path) as im:
        assert im.size == (width,height)
    exports.append({"file":path.name,"pixels":[width,height],
                    "sha256":hashlib.sha256(path.read_bytes()).hexdigest()})
evidence = {"proof":18,"source":SOURCE.name,
            "source_sha256":hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
            "city_layer_sha256":hashlib.sha256(CITY.read_bytes()).hexdigest(),
            "original_elements_unchanged":True,"city_nodes":398,
            "anchor_nodes":1,"schematic_edges":780,
            "layer_opacity":0.72,"behind_aircraft":True,
            "registration":"Existing EPSG:3310 approximate cover registration; not independently recalibrated",
            "exports":exports,"visual_acceptance":False,"print_acceptance":False}
(P / "proof18-evidence.json").write_text(json.dumps(evidence,indent=2)+"\n")
