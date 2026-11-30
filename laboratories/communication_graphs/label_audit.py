"""Measure SVG text bounds for the current untransformed text renderer."""
from itertools import combinations
from pathlib import Path
import json
import xml.etree.ElementTree as ET
from PIL import ImageFont

FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
NS='{http://www.w3.org/2000/svg}'


def audit(path, font_path=FONT):
    root=ET.parse(path).getroot()
    left,top,width,height=map(float,root.attrib['viewBox'].split())
    boxes=[]
    for t in root.iter(NS+'text'):
        if t.get('transform') or t.get('text-anchor')!='middle':
            raise ValueError('unsupported text placement')
        x,y=float(t.get('x')),float(t.get('y'))
        f=ImageFont.truetype(font_path,round(4*float(t.get('font-size'))))
        l,u,r,b=f.getbbox(t.text or '',anchor='ms')
        box=(x+l/4,y+u/4,x+r/4,y+b/4)
        boxes.append((t.text,box,t.get('fill') in ('#42647c','#ad7023')))
    def overlaps(a,b):
        return min(a[2],b[2])>max(a[0],b[0]) and min(a[3],b[3])>max(a[1],b[1])
    hits=[(a[0],b[0]) for a,b in combinations(boxes,2) if overlaps(a[1],b[1])]
    cost_hits=[(a[0],b[0]) for a,b in combinations(boxes,2) if (a[2] or b[2]) and overlaps(a[1],b[1])]
    clipped=[s for s,(x,y,r,b),_ in boxes if x<left or y<top or r>left+width or b>top+height]
    return dict(text_count=len(boxes),overlap_pairs=len(hits),cost_overlap_pairs=len(cost_hits),clipped=clipped)


if __name__=='__main__':
    import sys
    for name in sys.argv[1:]: print(Path(name).name,json.dumps(audit(name),sort_keys=True))
