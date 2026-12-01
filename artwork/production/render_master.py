"""Render the self-contained production master without prior proof scripts."""
import argparse
import hashlib
import json
from pathlib import Path
import cairosvg
from lxml import etree as E
from PIL import Image

p = argparse.ArgumentParser()
p.add_argument("--output", type=Path, required=True)
a = p.parse_args()
master = Path(__file__).resolve().parent / "cover-proof11.svg"
root = E.parse(str(master)).getroot()
geo = root.xpath('//*[@id="04_07_locked_geography"]')
assert len(geo) == 1
assert hashlib.sha256(E.tostring(geo[0])).hexdigest() == "1c01e85fa72077cc40b8f83ea9b81e773df7d07d9e65699007e0f5b5b4c17edd"
assert all(v.startswith(("data:image/", "#")) for v in root.xpath('//@*[local-name()="href"]'))
a.output.parent.mkdir(parents=True, exist_ok=True)
cairosvg.svg2png(url=str(master), write_to=str(a.output), output_width=1800, output_height=2700)
with Image.open(a.output) as im:
    assert im.size == (1800, 2700)
digest = hashlib.sha256(a.output.read_bytes()).hexdigest()
print(json.dumps({"sha256": digest, "reference_byte_match": digest == "aa7b99cf8104ba49620e73aca053f61227df38ae5a06b860151855cd317b694f"}, indent=2))
