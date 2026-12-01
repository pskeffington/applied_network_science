from pathlib import Path
from lxml import etree as E
from copy import deepcopy
import hashlib, json, re, subprocess
from PIL import Image

P = Path(__file__).resolve().parent
source = P / "cover-proof11.svg"
layer_path = P.parent / "layers" / "06b_beale_airfield.svg"
out_svg = P / "cover-proof12.svg"
S = "http://www.w3.org/2000/svg"
I = "http://www.inkscape.org/namespaces/inkscape"
q = lambda name: f"{{{S}}}{name}"
tree = E.parse(str(source))
root = tree.getroot()
by_id = lambda ident: root.xpath("//*[@id=$ident]", ident=ident)[0]
locked_geo = by_id("04_07_locked_geography")
geo_before = E.tostring(locked_geo)
title_before = E.tostring(by_id("08_typography"))

# Remove visible text from the analytical panels so they read as unlabelled artwork.
removed_panel_text = []
for group_id in ("11_analytical_inset", "06_network", "05_analytics"):
    group = by_id(group_id)
    for node in list(group.xpath('.//*[local-name()="text"]')):
        removed_panel_text.append("".join(node.itertext()).strip())
        parent = node.getparent()
        parent.remove(node)

# Import the Beale-specific vector schematic as an independently editable layer.
layer_root = E.parse(str(layer_path)).getroot()
defs = root.find(q("defs"))
id_map = {}
for node in layer_root.iter():
    ident = node.get("id")
    if ident:
        id_map[ident] = "p12-" + ident
for node in layer_root.iter():
    if node.get("id") in id_map:
        node.set("id", id_map[node.get("id")])
    for key, value in list(node.attrib.items()):
        if key != "id":
            value = re.sub(r"url\(#([^)]*)\)", lambda m: "url(#" + id_map.get(m.group(1), m.group(1)) + ")", value)
            if key.endswith("href") and value.startswith("#"):
                value = "#" + id_map.get(value[1:], value[1:])
            node.set(key, value)
layer_group = E.Element(q("g"), {
    "id": "12_beale_airfield_inset",
    f"{{{I}}}groupmode": "layer",
    f"{{{I}}}label": "Beale airfield inset"
})
for child in layer_root:
    clone = deepcopy(child)
    if clone.tag == q("defs"):
        if defs is None:
            defs = E.Element(q("defs"))
            root.insert(0, defs)
        defs.extend(list(clone))
    else:
        layer_group.append(clone)
grid = by_id("10_technical_grid")
root.insert(root.index(grid) + 1, layer_group)

# Keep the verified Beale map/callout and the book typography unchanged.
assert E.tostring(locked_geo) == geo_before
assert E.tostring(by_id("08_typography")) == title_before
assert not layer_group.xpath('.//*[local-name()="text"]')
assert all(not by_id(g).xpath('.//*[local-name()="text"]') for g in ("11_analytical_inset", "06_network", "05_analytics"))
ids = root.xpath("//@id")
assert len(ids) == len(set(ids)), "SVG IDs must be unique"

tree.write(str(out_svg), encoding="UTF-8", xml_declaration=True)
EXPORTS = P.parent / "exports"
EXPORTS.mkdir(parents=True, exist_ok=True)
exports = []
for path, width, height in (
    (EXPORTS / "cover-proof12.png", 1800, 2700),
    (EXPORTS / "cover-proof12-preview.png", 800, 1200),
    (EXPORTS / "cover-proof12-thumbnail.png", 240, 360),
):
    subprocess.run([
        "inkscape", str(out_svg), f"--export-filename={path}",
        f"--export-width={width}", f"--export-height={height}"
    ], check=True, capture_output=True)
    with Image.open(path) as image:
        assert image.size == (width, height)
    exports.append({
        "file": path.relative_to(P.parents[1]).as_posix(),
        "pixels": [width, height],
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest()
    })
evidence = {
    "proof": 12,
    "source": source.name,
    "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    "added_layer": "06b_beale_airfield.svg",
    "added_layer_sha256": hashlib.sha256(layer_path.read_bytes()).hexdigest(),
    "runway_orientation": "northwest-to-southeast, Runway 15/33",
    "panel_labels_removed": removed_panel_text,
    "visible_text_remaining_in_analytical_panels": 0,
    "beale_geography_group_unchanged": True,
    "book_typography_unchanged": True,
    "unique_ids": True,
    "exports": exports,
    "scope": "Unlabelled schematic inset follows the broad public FAA diagram layout; panel titles and chart text removed; Beale map callout retained."
}
(P / "proof12-evidence.json").write_text(json.dumps(evidence, indent=2) + "\n")
print(json.dumps(evidence, indent=2))
