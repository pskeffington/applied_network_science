"""Offline enriched OpenFlights validation and sparse network export."""
import argparse
import csv
import hashlib
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

SCHEMA = Path(__file__).resolve().parents[2] / "book/data/enriched-schema.json"
MISSING = {"", r"\N"}

def parse(value, kind):
    if value in MISSING:
        return None
    if kind == "string":
        return value
    if kind == "number":
        x = float(value)
        if not math.isfinite(x):
            raise ValueError("nonfinite number")
        return x
    if value.lower() in {"true", "false", "1", "0"}:
        return value.lower() in {"true", "1"}
    raise ValueError("invalid boolean")

def distance(a,b,c,d):
    a,b,c,d = map(math.radians,(a,b,c,d))
    h = math.sin((c-a)/2)**2 + math.cos(a)*math.cos(c)*math.sin((d-b)/2)**2
    return 6371.0088*2*math.asin(math.sqrt(max(0,min(1,h))))

def inspect(path):
    fields = {f["name"]:f["type"] for f in json.loads(SCHEMA.read_text())["fields"]}
    report = {"sha256":hashlib.sha256(path.read_bytes()).hexdigest(), "rows":0,
              "blank_rows":0, "missing_columns":[], "extra_columns":[], "errors":{},
              "missing_values":{}, "distinct_values":{}, "numeric_range":{}}
    errors, missing = Counter(), Counter()
    unique = defaultdict(set)
    bounds = {}
    rows = []
    with path.open(encoding="utf-8-sig",newline="") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames or []
        report["missing_columns"] = sorted(set(fields)-set(header))
        report["extra_columns"] = sorted(set(header)-set(fields))
        if len(header)!=len(set(header)):
            errors["duplicate_header"] += 1
        for raw in reader:
            report["rows"] += 1
            if None in raw or any(v is None for v in raw.values()):
                errors["malformed_row"] += 1
                continue
            if all(v.strip() in MISSING for v in raw.values()):
                report["blank_rows"] += 1
                continue
            row = {}
            for k,kind in fields.items():
                try:
                    v = parse(raw.get(k,"").strip(),kind)
                    row[k] = v
                    if v is None:
                        missing[k] += 1
                    else:
                        unique[k].add(v)
                        if kind=="number":
                            lo,hi = bounds.get(k,(v,v))
                            bounds[k] = (min(lo,v),max(hi,v))
                except ValueError:
                    errors["invalid_"+k] += 1
                    row[k] = None
            rows.append(row)
    report.update(errors=dict(errors),missing_values={k:missing[k] for k in fields},
                  distinct_values={k:len(unique[k]) for k in fields},numeric_range=bounds)
    return report,rows

def networks(rows):
    counts = Counter()
    carrier = Counter()
    affiliation, equipment = set(),set()
    countries = Counter()
    distances = defaultdict(set)
    issues = Counter()
    airports = defaultdict(set)
    accepted = 0
    for r in rows:
        a,b = r["source_airport_id"],r["destination_airport_id"]
        if a is None or b is None or not a.is_integer() or not b.is_integer() or min(a,b)<=0:
            issues["invalid_endpoint_id"] += 1
            continue
        if r["stops"] is None or r["stops"]<0 or not r["stops"].is_integer():
            issues["invalid_stops"] += 1
            continue
        if r["has_stops"] is not None and r["has_stops"]!=(r["stops"]>0):
            issues["has_stops_mismatch"]+=1
        if r["stops"]!=0 or a==b:
            issues["nonstop_or_nonloop_filter"] += 1
            continue
        a,b=int(a),int(b)
        accepted += 1
        counts[a,b]+=1
        for prefix,i in (("source",a),("destination",b)):
            identity=tuple(r[prefix+"_"+key] for key in ("airport","icao","country","lat","lon"))
            airports[i].add(identity)
        al=r["airline_id"]
        if al is not None and al.is_integer() and al>0:
            al=int(al)
            carrier[al,a,b]+=1
            affiliation.update(((al,a),(al,b)))
        else:
            issues["unknown_airline_id"]+=1
        sc,dc=r["source_country"],r["destination_country"]
        if sc and dc:
            countries[sc,dc]+=1
            for key,expected in (("is_domestic",sc==dc),("is_international",sc!=dc)):
                if r[key] is not None and r[key]!=expected:
                    issues[key+"_mismatch"]+=1
        else:
            issues["unknown_country"]+=1
        types=(r["equipment"] or "").split()
        equipment.update((i,t) for i in (a,b) for t in types)
        if r["equipment_count"] is not None and r["equipment_count"]!=len(types):
            issues["equipment_count_mismatch"]+=1
        if r["primary_equipment"] is not None and r["primary_equipment"]!=(types[0] if types else None):
            issues["primary_equipment_mismatch"]+=1
        coords=[r[k] for k in ("source_lat","source_lon","destination_lat","destination_lon")]
        if all(v is not None for v in coords):
            x,y,z,w=coords
            if abs(x)>90 or abs(z)>90 or abs(y)>180 or abs(w)>180:
                issues["coordinate_bounds"]+=1
            else:
                d=distance(x,y,z,w)
                distances[a,b].add(round(d,6))
                if r["distance_km"] is not None and abs(r["distance_km"]-d)>max(1,0.005*d):
                    issues["distance_review"]+=1
                if r["lat_gap"] is not None and abs(r["lat_gap"]-(z-x))>1e-5:
                    issues["lat_gap_mismatch"]+=1
                if r["lon_gap"] is not None and abs(r["lon_gap"]-(w-y))>1e-5:
                    issues["raw_lon_gap_review"]+=1
                if r["crosses_equator"] is not None and r["crosses_equator"]!=(x*z<0):
                    issues["equator_endpoint_sign_review"]+=1
                # Direction is deliberately not accepted as a physical heading.
                if r["eastbound"] is not None and r["eastbound"]!=(((w-y+180)%360-180)>0):
                    issues["wrapped_eastbound_review"]+=1
        else:
            issues["missing_coordinates"]+=1
        if r["source_altitude_ft"] is not None and r["destination_altitude_ft"] is not None and r["altitude_gap_ft"] is not None:
            if r["altitude_gap_ft"]!=r["destination_altitude_ft"]-r["source_altitude_ft"]:
                issues["altitude_gap_mismatch"]+=1
        if r["codeshare"] not in (None,"Y","N"):
            issues["codeshare_flag_review"]+=1
        elif r["codeshare"] is not None and r["is_codeshare"] is not None and r["is_codeshare"]!=(r["codeshare"]=="Y"):
            issues["codeshare_mismatch"]+=1
    if not accepted:
        raise ValueError("No usable nonstop, nonloop routes")
    issues["airport_identity_conflicts"]=sum(len(v)>1 for v in airports.values())
    issues["distance_conflicts"]=sum(len(v)>1 for v in distances.values())
    def records(counter):
        return [list(k)+[v] for k,v in sorted(counter.items())]
    return {"accepted_records":accepted,"vertices":len(airports),"arcs":len(counts),
            "issues":dict(issues),"adjacency":[list(k) for k in sorted(counts)],
            "record_weights":records(counts),
            "distance_candidates":[list(k)+[sorted(v)] for k,v in sorted(distances.items())],
            "airline_airport":[list(k) for k in sorted(affiliation)],
            "country_counts":records(countries),"airport_equipment":[list(k) for k in sorted(equipment)],
            "carrier_layers":records(carrier)}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("csv",type=Path)
    p.add_argument("--out",type=Path,required=True,help="New output directory; must not exist")
    a=p.parse_args()
    report,rows=inspect(a.csv)
    report["nonblank_rows"]=len(rows)
    a.out.mkdir(parents=True,exist_ok=False)
    def save(name,value):
        (a.out/name).write_text(json.dumps(value,indent=2)+"\n")
    save("profile.json",report)
    if report["missing_columns"] or report["extra_columns"] or report["errors"] or not rows:
        raise SystemExit("Ingestion rejected; inspect profile.json")
    try:
        result=networks(rows)
    except ValueError as e:
        raise SystemExit(str(e))
    save("networks.json",result)
    print("Candidate sparse network exports written; review issues before empirical use.")

if __name__=="__main__":
    main()
