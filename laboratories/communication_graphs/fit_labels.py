"""Expand the SVG viewport to contain measured text bounds without moving graph geometry."""
import xml.etree.ElementTree as ET
from PIL import ImageFont
from label_audit import FONT, NS


def fit(image, font_path=FONT, margin=12):
    root=ET.fromstring(image)
    left,top,width,height=map(float,root.attrib['viewBox'].split())
    right,bottom=left+width,top+height
    for t in root.iter(NS+'text'):
        if t.get('transform') or t.get('text-anchor')!='middle':
            raise ValueError('unsupported text placement')
        x,y=float(t.get('x')),float(t.get('y'))
        f=ImageFont.truetype(font_path,round(4*float(t.get('font-size'))))
        l,u,r,b=f.getbbox(t.text or '',anchor='ms')
        left=min(left,x+l/4-margin); top=min(top,y+u/4-margin)
        right=max(right,x+r/4+margin); bottom=max(bottom,y+b/4+margin)
    box=dict(x=str(left),y=str(top),width=str(right-left),height=str(bottom-top))
    root.set('viewBox',f'{left} {top} {right-left} {bottom-top}')
    root.set('width',box['width']); root.set('height',box['height'])
    bg=root.find(NS+'rect')
    if bg is None or bg.get('fill')!='#fff': raise ValueError('missing background')
    bg.attrib.update(box)
    ET.register_namespace('',NS[1:-1]); return ET.tostring(root,encoding='unicode')+'\n'
