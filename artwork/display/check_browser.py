"""Verify README image-mode animation against the pinned static master."""
from pathlib import Path
from xml.etree import ElementTree as ET
import hashlib
import os
import re
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
MASTER = "artwork/production/cover-proof11.svg"
STATIC = "artwork/display/cover-proof11-static.svg"
MOTION = "artwork/display/cover-proof11-motion.svg"
assets = {path: (ROOT / path).read_bytes() for path in (MASTER, STATIC, MOTION)}
ns = {"s": "http://www.w3.org/2000/svg"}
doc = ET.fromstring(assets[MOTION])
assert len(doc.findall(".//s:animateMotion", ns)) == 6
assert len(doc.findall(".//s:animate", ns)) == 6
assert not doc.findall(".//s:script", ns)
assert doc.attrib["viewBox"] == "0 0 1800 2700"
assert hashlib.sha1(("blob " + str(len(assets[MASTER])) + "\0").encode() + assets[MASTER]).hexdigest() == "872e579ea224ffc4ff9535c506e5676327e24959"
for path in (STATIC, MOTION):
    layer = ET.fromstring(assets[path]).find(".//s:g[@id='04_07_locked_geography']", ns)
    label = layer.find("s:text", ns)
    assert label.text == "GOLDEN COAST FLIGHTS"
    assert label.attrib["x"] == "425.84" and label.attrib["y"] == "1285.80"
    assert b">BEALE AFB</text>" not in assets[path]
picture = re.search(r"<picture>[\s\S]*?</picture>", (ROOT / "README.md").read_text()).group()
html = '<!doctype html><meta name="viewport" content="width=device-width, initial-scale=1"><style>body{margin:0;padding:8px}img{display:block;max-width:100%;height:auto}</style>' + picture

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None, args=["--no-sandbox"])
    for width in (375, 1280):
        for reduced in ("reduce", "no-preference"):
            context = browser.new_context(viewport={"width": width, "height": 720}, reduced_motion=reduced)
            page = context.new_page()
            def route(req):
                path = req.request.url.removeprefix("http://cover.test/")
                if path == "":
                    req.fulfill(content_type="text/html", body=html)
                elif path in assets:
                    req.fulfill(content_type="image/svg+xml", body=assets[path])
                else:
                    req.abort()
            page.route("**/*", route)
            page.goto("http://cover.test/")
            img = page.locator("picture img")
            img.evaluate("(im) => im.decode()")
            expected = STATIC if reduced == "reduce" else MOTION
            assert img.evaluate("(im) => im.currentSrc").endswith(expected)
            box = img.bounding_box()
            assert box["width"] <= min(width - 16, 380) + 1
            assert abs(box["width"] / box["height"] - 2 / 3) < .005
            a = img.screenshot(animations="allow")
            page.wait_for_timeout(1500)
            b = img.screenshot(animations="allow")
            assert (a != b) == (reduced == "no-preference"), (width, reduced)
            if width == 1280:
                out = ROOT / "artwork" / "display" / "qa"
                out.mkdir(exist_ok=True)
                (out / (reduced + "-first.png")).write_bytes(a)
                (out / (reduced + "-second.png")).write_bytes(b)
            print(f"PASS: image mode {width}px {reduced}, {expected}", flush=True)
            context.close()
    page = browser.new_page(reduced_motion="no-preference")
    page.set_content(assets[MOTION].decode())
    state = page.evaluate("""() => {
        const svg=document.querySelector('svg');
        svg.pauseAnimations();
        const groups=[...svg.querySelectorAll('g[id^="readme-motion-"]:not([id^="readme-motion-layer-"])')];
        const sample=t=>{svg.setCurrentTime(t);return groups.map(g=>{
            const m=g.getCTM();return [m.e,m.f,Number(getComputedStyle(g).opacity)];
        });};
        return {start:sample(.125),middle:sample(3.5),end:sample(24.125)};
    }""")
    assert len(state["start"]) == 6
    assert state["start"] != state["middle"]
    assert all(abs(a-b) < .1 for x,y in zip(state["start"],state["end"]) for a,b in zip(x,y)), state
    print("PASS: 24-second animation seam, all six groups", flush=True)
    browser.close()
