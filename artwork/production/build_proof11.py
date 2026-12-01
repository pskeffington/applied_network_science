"""Refine analytical composition and foreground network; keep locked geography unchanged."""
from pathlib import Path
from lxml import etree as E
import hashlib, json, math
import cairosvg
from PIL import Image
P=Path(__file__).resolve().parent
EXPORTS=P.parent/'exports'
EXPORTS.mkdir(parents=True,exist_ok=True)
S='http://www.w3.org/2000/svg'; I='http://www.inkscape.org/namespaces/inkscape'
q=lambda n:f'{{{S}}}{n}'
source=P/'cover-proof10.svg'; root=E.parse(str(source)).getroot()
get=lambda i:root.xpath('//*[@id=$i]',i=i)[0]
old={e.get('id'):E.tostring(e) for e in root if e.get('id')}
def el(parent,tag,**attrs):
    return E.SubElement(parent,q(tag),{k.replace('_','-'):str(v) for k,v in attrs.items()})
def layer(id,label,index):
    g=E.Element(q('g'),{'id':id,f'{{{I}}}groupmode':'layer',f'{{{I}}}label':label});root.insert(index,g);return g
# Reuse the exact weighted graph geometry. Only the top-level layout transform changes.
graph=get('06_network'); graph_children=[E.tostring(e) for e in graph]
frame=layer('11_analytical_inset','Analytical inset and synthetic signal',root.index(graph))
el(frame,'desc').text='Illustrative weighted graph and a synthetic dimensionless signal, not an RF measurement.'
el(frame,'rect',x=1434,y=178,width=310,height=378,rx=5,fill='#092a46',fill_opacity=.24,stroke='#8dd6f5',stroke_opacity=.24,stroke_width=1.5)
# Existing graph has inner translate(0 650); retain that group verbatim.
graph.set('transform','translate(719 -361) scale(.61)')
# Trace is deliberately independent of ADS-B reception and the probability chart.
el(frame,'path',d='M1456 401H1722 M1456 441H1722 M1456 481H1722',fill='none',stroke='#8dd6f5',stroke_opacity=.13,stroke_width=1)
el(frame,'path',d='M1456 396V486H1722',fill='none',stroke='#8dd6f5',stroke_opacity=.32,stroke_width=1)
pts=[]
for i in range(180):
    t=i/179; y=441-27*math.sin(2*math.pi*8*t)*math.exp(-2.6*t)*(0.7+0.3*math.cos(2*math.pi*2*t))
    pts.append(f'{1456+266*t:.2f},{y:.2f}')
el(frame,'polyline',points=' '.join(pts),fill='none',stroke='#a5e3ff',stroke_width=1.7,stroke_opacity=.76)
el(frame,'text',x=1456,y=516,fill='#b9d8e9',font_family='DejaVu Sans, sans-serif',font_size=16,letter_spacing=.7).text='SYNTHETIC SIGNAL'
# Delicate foreground mesh, deliberately separated from geographic map and author.
mesh=layer('11_foreground_mesh','Decorative foreground connectivity',root.index(get('08_typography')))
el(mesh,'desc').text='Screen-space decorative network texture; no geographic or operational meaning.'
nodes=[(0,2200),(78,2245),(176,2222),(284,2300),(390,2320),(0,2320),(110,2352),(215,2395),(350,2412),(480,2455),(45,2435),(160,2460),(280,2480),(1760,2580),(1690,2640),(1798,2695),(1580,2695)]
edges=[(0,1),(0,5),(1,2),(1,5),(1,6),(2,3),(2,6),(2,7),(3,4),(3,7),(3,8),(4,8),(4,9),(5,6),(5,10),(6,7),(6,10),(6,11),(7,8),(7,11),(7,12),(8,9),(8,12),(10,11),(11,12),(13,14),(13,15),(14,15),(14,16),(15,16)]
for a,b in edges:
    x,y=nodes[a];u,v=nodes[b]; strength=.28 if a<9 and b<9 else .16
    el(mesh,'line',x1=x,y1=y,x2=u,y2=v,stroke='#8dd6f5',stroke_width=1.4,stroke_opacity=strength)
for i,(x,y) in enumerate(nodes):
    el(mesh,'circle',cx=x,cy=y,r=9 if i in (1,3,6,8,14) else 5,fill='url(#proof09-node)',opacity=.62)
    el(mesh,'circle',cx=x,cy=y,r=2.5 if i in (1,3,6,8,14) else 1.7,fill='#d6f5ff',opacity=.62)
# Strengthen existing valley glow with non-destructive highlights at the exact existing nodes.
glow=layer('11_valley_highlights','Valley node highlights',root.index(mesh))
points=[(float(c.get('cx')),float(c.get('cy'))) for c in get('09_valley_lighting') if c.get('fill')=='url(#proof09-node)']
for x,y in points:
    el(glow,'circle',cx=x,cy=y,r=32,fill='url(#proof09-node)',opacity=.45)
    el(glow,'circle',cx=x,cy=y,r=4.2,fill='#e1faff',opacity=.78)
assert [E.tostring(e) for e in graph]==graph_children
assert all(E.tostring(get(i))==b for i,b in old.items() if i!='06_network')
ids=root.xpath('//@id'); assert len(ids)==len(set(ids))
out=P/'cover-proof11.svg';E.ElementTree(root).write(str(out),encoding='UTF-8',xml_declaration=True)
exports=[]
for name,w,h in [('cover-proof11.png',1800,2700),('cover-proof11-preview.png',800,1200),('cover-proof11-thumbnail.png',240,360)]:
    path=EXPORTS/name;cairosvg.svg2png(url=str(out),write_to=str(path),output_width=w,output_height=h)
    with Image.open(path) as im:assert im.size==(w,h)
    exports.append({'file':path.relative_to(P.parents[1]).as_posix(),'pixels':[w,h],'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
evidence={'source':source.name,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'unchanged_groups':[i for i in old if i!='06_network'],'weighted_graph_children_unchanged':True,'geography_sha256':hashlib.sha256(E.tostring(get('04_07_locked_geography'))).hexdigest(),'new_foreground_nodes':len(nodes),'new_foreground_edges':len(edges),'existing_valley_nodes_highlighted':len(points),'unique_ids':True,'exports':exports,'scope':'Graph position only; decorative synthetic trace and foreground texture; existing valley nodes highlighted; no operational links or empirical RF data.'}
(P/'proof11-evidence.json').write_text(json.dumps(evidence,indent=2)+'\n');print(json.dumps(evidence,indent=2))
