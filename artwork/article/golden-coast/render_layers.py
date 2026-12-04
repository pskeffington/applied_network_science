#!/usr/bin/env python3
"""Render a self-contained, named-layer SVG and verify normal-alpha recomposition."""
import argparse
import copy
import io
import json
import re
from pathlib import Path

import cairosvg
from lxml import etree
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageStat

SVG = 'http://www.w3.org/2000/svg'
INK = 'http://www.inkscape.org/namespaces/inkscape'
Q = lambda name: f'{{{SVG}}}{name}'
ID = re.compile(r'^[A-Za-z][A-Za-z0-9_-]*$')
URL = re.compile(r'url\(\s*[\'\"]?([^\)\'\"]+)[\'\"]?\s*\)', re.I)


def render(root, size):
    data = cairosvg.svg2png(bytestring=etree.tostring(root), output_width=size[0],
                           output_height=size[1], unsafe=False)
    return Image.open(io.BytesIO(data)).convert('RGBA')


def load(path):
    parser = etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False)
    tree = etree.parse(str(path), parser)
    if tree.docinfo.doctype:
        raise ValueError('DOCTYPE is not supported')
    root = tree.getroot()
    if root.tag != Q('svg'):
        raise ValueError('Expected SVG root')
    size = tuple(int(root.get(k, '0')) for k in ('width', 'height'))
    if min(size) < 1 or max(size) > 8192 or size[0] * size[1] > 32_000_000:
        raise ValueError('Use positive integer pixel dimensions within the renderer budget')
    vb = [float(x) for x in re.split(r'[ ,]+', root.get('viewBox', '').strip())]
    if vb != [0, 0, *size]:
        raise ValueError('viewBox must match the pixel canvas: 0 0 width height')
    ids = set()
    refs = []
    blocked = {'script', 'foreignObject', 'style', 'animate', 'animateTransform', 'set'}
    for node in root.iter():
        if isinstance(node, etree._ProcessingInstruction):
            raise ValueError('Processing instructions are not allowed')
        if not isinstance(node.tag, str):
            continue
        tag = etree.QName(node.tag).localname
        if tag in blocked:
            raise ValueError(f'Unsupported SVG element: {tag}')
        name = node.get('id')
        if name is not None:
            if not ID.fullmatch(name) or name in ids:
                raise ValueError(f'Invalid or duplicate id: {name}')
            ids.add(name)
        for attr, val in node.attrib.items():
            key = etree.QName(attr).localname
            if key.lower().startswith('on') or '@import' in val.lower():
                raise ValueError('Event attributes and CSS imports are not supported')
            if key == 'href':
                if val.startswith('#'):
                    refs.append(val[1:])
                elif not (tag == 'image' and re.match(r'^data:image/(png|jpeg|webp);base64,', val, re.I)):
                    raise ValueError(f'External or unsupported reference: {val[:80]}')
            for url in URL.findall(val):
                if not url.startswith('#'):
                    raise ValueError(f'External URL is not allowed: {url[:80]}')
                refs.append(url[1:])
    if set(refs) - ids:
        raise ValueError(f'Unresolved references: {sorted(set(refs)-ids)}')
    layers = []
    for child in root:
        if not isinstance(child.tag, str):
            continue
        if child.tag in {Q('defs'), Q('title'), Q('desc'), Q('metadata')}:
            continue
        if child.tag != Q('g') or not child.get('id'):
            raise ValueError('All artwork must be in named top-level groups')
        layers.append((child.get('id'), child.get(f'{{{INK}}}label', child.get('id'))))
    if not layers:
        raise ValueError('No named layers found')
    if len(layers) > 64:
        raise ValueError('Use at most 64 layers per canvas for this renderer')
    return root, size, layers


def make_sheet(items, path):
    cols = min(3, len(items))
    rows = (len(items) + cols - 1) // cols
    cell_w, cell_h = 350, 300
    sheet = Image.new('RGB', (cols * cell_w, rows * cell_h), '#eeeeee')
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype('DejaVuSans.ttf', 15)
    except OSError:
        font = ImageFont.load_default()
    for i, (label, image) in enumerate(items):
        x, y = (i % cols) * cell_w, (i // cols) * cell_h
        tile = image.copy()
        tile.thumbnail((cell_w - 24, cell_h - 45), Image.Resampling.LANCZOS)
        checker = Image.new('RGBA', tile.size, '#ffffff')
        cd = ImageDraw.Draw(checker)
        for yy in range(0, tile.height, 12):
            for xx in range(0, tile.width, 12):
                if (xx // 12 + yy // 12) % 2:
                    cd.rectangle((xx, yy, xx + 11, yy + 11), fill='#cccccc')
        checker.alpha_composite(tile)
        sheet.paste(checker.convert('RGB'), (x + (cell_w-tile.width)//2, y+8))
        draw.text((x+12, y+cell_h-28), label[:38], font=font, fill='#151515')
    sheet.save(path)


def run(path, out):
    root, size, layers = load(path)
    out.mkdir(parents=True, exist_ok=True)
    layerdir = out / 'layers'
    if layerdir.exists() and any(layerdir.iterdir()):
        raise ValueError('Use an empty output layers directory to avoid stale layer exports')
    layerdir.mkdir(exist_ok=True)
    composite = render(root, size)
    composite.save(out / 'composite.png')
    rebuilt = Image.new('RGBA', size)
    records, thumbnails = [], []
    layer_ids = {x[0] for x in layers}
    for i, (lid, label) in enumerate(layers, 1):
        isolated = copy.deepcopy(root)
        for child in list(isolated):
            if child.get('id') in layer_ids and child.get('id') != lid:
                isolated.remove(child)
        img = render(isolated, size)
        bounds = img.getchannel('A').getbbox()
        if bounds is None:
            raise ValueError(f'Layer {lid} is empty or hidden; remove it from the publication source')
        filename = f'{i:02d}-{lid}.png'
        img.save(layerdir / filename)
        rebuilt.alpha_composite(img)
        records.append({'order': i, 'id': lid, 'label': label, 'file': f'layers/{filename}', 'alpha_bounds': list(bounds)})
        thumb = img.copy()
        thumb.thumbnail((326, 255), Image.Resampling.LANCZOS)
        thumbnails.append((f'{i:02d} {label}', thumb))
    # Compare on black and white to measure visible differences independent of RGB in transparent pixels.
    errors = []
    for color in ('black', 'white'):
        base = Image.new('RGBA', size, color)
        a = Image.alpha_composite(base, composite).convert('RGB')
        b = Image.alpha_composite(base, rebuilt).convert('RGB')
        errors.append(max(ImageStat.Stat(ImageChops.difference(a, b)).mean))
    error = max(errors)
    make_sheet([('Composite', composite)] + thumbnails, out / 'layer-review.png')
    manifest = {'source': path.name, 'canvas_px': list(size), 'order': 'back-to-front',
                'layers': records, 'mean_channel_error_0_to_255': round(error, 6),
                'recomposition_pass': error <= 1.0,
                'note': 'Structural and raster check; visually inspect composite and layer review.'}
    (out / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    if error > 1.0:
        raise ValueError(f'Layer recomposition mismatch: mean channel error {error:.3f} > 1.0')
    print(f'PASS: {len(layers)} layers, {size[0]}x{size[1]}, recomposition error {error:.4f}; {out}')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('svg', type=Path)
    p.add_argument('--out', type=Path, required=True)
    args = p.parse_args()
    try:
        run(args.svg, args.out)
    except (ValueError, OSError, etree.XMLSyntaxError) as exc:
        p.exit(1, f'ERROR: {exc}\n')
