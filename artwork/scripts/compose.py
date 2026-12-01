import argparse,json,re
from pathlib import Path
import xml.etree.ElementTree as E
root=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument("--draft",action="store_true")
p.add_argument("--hide",action="append",default=[])
p.add_argument("--output",type=Path,default=root/"cover.svg")
a=p.parse_args()
if not a.draft: p.error('IN ERROR for production: loose-layer composition is historical; use artwork/production/cover-proof11.svg. --draft is required for archival review.')
m=json.loads((root/"design/manifest.json").read_text())
order=m["composition_order"]
if len(order)!=len(set(order)) or set(order)!={x["id"] for x in m["layers"]}: p.error("Invalid order")
if set(a.hide)-set(order): p.error("Unknown layer")
missing=[i for i in order if not (root/"layers"/(i+".svg")).is_file()]
if missing and not a.draft: p.error("Missing: "+", ".join(missing))
ns="http://www.w3.org/2000/svg"
ink="http://www.inkscape.org/namespaces/inkscape"
E.register_namespace("",ns)
E.register_namespace("inkscape",ink)
w,h=m["canvas"]["width"],m["canvas"]["height"]
view=f"0 0 {w} {h}"
out=E.Element("{"+ns+"}svg",width=str(w),height=str(h),viewBox=view)
for i in order:
    if i in missing: continue
    src=E.parse(root/"layers"/(i+".svg")).getroot()
    if src.tag!="{"+ns+"}svg" or src.get("viewBox")!=view: p.error("Invalid canvas "+i)
    ids={e.get("id"):i+"-"+e.get("id") for e in src.iter() if e.get("id")}
    for e in src.iter():
        for k,v in list(e.attrib.items()):
            if k=="id": v=ids[v]
            else:
                v=re.sub(r"url\(#([^)]*)\)",lambda q:"url(#"+ids.get(q[1],q[1])+")",v)
                if k.endswith("href") and v.startswith("#"): v="#"+ids.get(v[1:],v[1:])
            e.set(k,v)
    g=E.SubElement(out,"{"+ns+"}g",{"id":"layer-"+i,"{"+ink+"}groupmode":"layer","{"+ink+"}label":i})
    if i in a.hide: g.set("display","none")
    g.extend(list(src))
if a.draft:
    E.SubElement(out,"{"+ns+"}text",{"x":str(w/2),"y":str(h-40),"text-anchor":"middle","fill":"#f2efe8","font-size":"28"}).text="IN ERROR - HISTORICAL DRAFT - "+("MISSING "+", ".join(missing) if missing else "REVIEW PENDING")
a.output.parent.mkdir(parents=True,exist_ok=True)
E.ElementTree(out).write(a.output,encoding="utf-8",xml_declaration=True)
print(json.dumps({"missing":missing,"hidden":a.hide,"draft":a.draft}))
