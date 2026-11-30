"""Generate original SVG teaching examples from the validated glyph functions."""
from math import pi, sin, cos
from pathlib import Path
from polygon_glyph import glyph, sector_fractions

COLORS = {'A':'#2563a6','B':'#19836e','C':'#8755a5'}


def text(x,y,label,size=14):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle">{label}</text>'


def draw_degree(x,y,d):
    g = glyph(range(d))
    out = []
    if g['corners']:
        pts = ' '.join(f'{x+a:.4f},{y+b:.4f}' for a,b in g['corners'])
        out.append(f'<polygon points="{pts}" fill="#e9eff5" stroke="#355a7c" stroke-width="1.5"/>')
    else:
        out.append(f'<circle cx="{x}" cy="{y}" r="48" fill="#e9eff5" stroke="#355a7c" stroke-width="1.5"/>')
    for i,(a,b) in g['ports']:
        # Radial external endpoints, for this isolated teaching glyph only.
        out.append(f'<line x1="{x+1.35*a:.4f}" y1="{y+1.35*b:.4f}" x2="{x+a:.4f}" y2="{y+b:.4f}" stroke="#8094aa"/>')
        out.append(f'<circle cx="{x+a:.4f}" cy="{y+b:.4f}" r="2.5" fill="#355a7c"/>')
    return ''.join(out)+text(x,y+5,str(d),20)+text(x,y+81,g['mode'])


def draw_ring(x,y,counts):
    out = [f'<circle cx="{x}" cy="{y}" r="48" fill="#f7f9fc" stroke="#dbe2e9" stroke-width="12"/>']
    t = -pi/2
    for s,f in sector_fractions(counts).items():
        dt = 2*pi*float(f)
        if f == 1:
            out.append(f'<circle cx="{x}" cy="{y}" r="48" fill="none" stroke="{COLORS[s]}" stroke-width="12"/>')
        else:
            a,b = x+48*cos(t),y+48*sin(t)
            c,d = x+48*cos(t+dt),y+48*sin(t+dt)
            out.append(f'<path d="M {a:.4f} {b:.4f} A 48 48 0 {int(f>0.5)} 1 {c:.4f} {d:.4f}" fill="none" stroke="{COLORS[s]}" stroke-width="12"/>')
        t += dt
    return ''.join(out)+text(x,y+5,str(sum(counts.values())),20)+text(x,y+81,':'.join(map(str,counts.values())))


def render():
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="490" viewBox="0 0 760 490" font-family="sans-serif" fill="#182b3d">','<rect width="760" height="490" fill="white"/>',text(380,32,'Degree-adaptive communication glyphs',23),text(380,55,'Synthetic observations; self-neighbors excluded',13)]
    out += [text(122,88,'Role glyph',16),text(365,88,'Degree glyph',16),text(620,88,'Sector proportions',16)]
    out += ['<rect x="74" y="125" width="96" height="96" rx="3" fill="#e9eff5" stroke="#355a7c" stroke-width="1.5"/>',text(122,177,'9',20),text(122,254,'rectangle: 3 sectors'),draw_degree(365,173,9),draw_ring(620,173,{'A':6,'B':2,'C':1})]
    for x,s,c in [(567,'A',6),(620,'B',2),(673,'C',1)]:
        out += [f'<rect x="{x-19}" y="263" width="9" height="9" fill="{COLORS[s]}"/>',text(x+4,272,f'{s}: {c}',11)]
    out += [text(380,294,'Spacing threshold: R = 48, minimum gap = 12',16),draw_degree(122,375,2),draw_degree(365,375,24),draw_degree(620,375,25)]
    out += [text(380,480,'One port per distinct incoming vertex when displayed; aggregate count otherwise.',12),'</svg>']
    return '\n'.join(out)+'\n'


if __name__ == '__main__':
    Path('polygon-examples.svg').write_text(render(),encoding='utf-8')
