"""Generate separate California outline and annotation SVGs from Census state ZIP."""
import argparse
import json
import hashlib
import importlib.metadata
from pathlib import Path
import geopandas as gpd
from shapely.geometry import shape
from pyproj import Transformer

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("source", type=Path, help="Local cb_2024_us_state_5m.zip")
args = parser.parse_args()
source_hash = hashlib.sha256(args.source.read_bytes()).hexdigest()
states = gpd.read_file(f"zip://{args.source.resolve()}")
ca = states.loc[states["STATEFP"] == "06"].to_crs(3310)
if len(ca) != 1:
    raise ValueError("Expected exactly one California feature")
geom = ca.geometry.iloc[0]
if not geom.is_valid:
    raise ValueError("Invalid state geometry")
xmin, ymin, xmax, ymax = geom.bounds
scale = min(700 / (xmax-xmin), 950 / (ymax-ymin))
def project(x, y):
    return 120 + (x-xmin)*scale, 1050 + (ymax-y)*scale
def ring(coords):
    return "M " + " L ".join(f"{x:.2f},{y:.2f}" for x,y in (project(*p[:2]) for p in coords)) + " Z"
polygons = geom.geoms if geom.geom_type == "MultiPolygon" else [geom]
d = " ".join(ring(p.exterior.coords) + " " + " ".join(ring(r.coords) for r in p.interiors) for p in polygons)
feature = json.loads((ROOT/"geography/landmarks.geojson").read_text())["features"][0]
lon, lat = feature["geometry"]["coordinates"]
from shapely.geometry import Point
px, py = Transformer.from_crs(4326,3310,always_xy=True).transform(lon,lat)
if not geom.covers(Point(px,py)):
    raise ValueError("Regional anchor outside California")
x,y = project(px,py)
def save(name, body):
    (ROOT/"layers"/name).write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="2700" viewBox="0 0 1800 2700">'+body+'</svg>\n')
save("04_california.svg", f'<path d="{d}" fill="#123e60" fill-opacity=".3" fill-rule="evenodd" stroke="#8dd6f5" stroke-width="4"/>')
save("07_annotations.svg", f'<g stroke="#f2efe8" fill="none"><circle cx="{x:.2f}" cy="{y:.2f}" r="12" stroke-width="4"/><path d="M{x+12:.2f},{y:.2f} h45 l25,-25 h25" stroke-width="3"/></g><text x="{x+112:.2f}" y="{y-16:.2f}" fill="#f2efe8" font-family="sans-serif" font-size="32">BEALE AFB</text>')
report = {"projection":"EPSG:3310","source_sha256":source_hash,"source_name":args.source.name,"anchor_inside_state":True,"anchor_svg":[x,y],"scale":scale,"packages":{n:importlib.metadata.version(n) for n in ("geopandas","pyproj","shapely")}}
(ROOT/"geography"/"build-evidence.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report))
