"""Synthetic fixtures; no empirical route assertions."""
import csv
import json
import math
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from enriched import SCHEMA, inspect, networks, distance

FIELDS = [x["name"] for x in json.loads(SCHEMA.read_text())["fields"]]

def row(a="1",b="2",airline="10",**kw):
    d = dict.fromkeys(FIELDS,"")
    d.update(source_airport_id=a,destination_airport_id=b,airline_id=airline,
             stops="0",equipment="ABC DEF",equipment_count="2",primary_equipment="ABC")
    d.update(kw)
    return d

class EnrichedTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
    def write(self,rows,fields=FIELDS):
        p=self.root/"input.csv"
        with p.open("w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        return p
    def cli(self,p):
        out=self.root/"out"
        proc=subprocess.run([sys.executable,str(Path(__file__).with_name("enriched.py")),str(p),"--out",str(out)],capture_output=True,text=True)
        return proc,out
    def test_schema(self):
        self.assertEqual(len(FIELDS),44)
        self.assertEqual(len(set(FIELDS)),44)
    def test_empty_partial_rejected(self):
        proc,out=self.cli(self.write([{}],FIELDS[:10]))
        self.assertNotEqual(proc.returncode,0)
        profile=json.loads((out/"profile.json").read_text())
        self.assertEqual(profile["blank_rows"],1)
        self.assertEqual(len(profile["missing_columns"]),34)
        self.assertFalse((out/"networks.json").exists())
    def test_bad_number_rejected(self):
        proc,out=self.cli(self.write([row(source_lat="nan")]))
        self.assertNotEqual(proc.returncode,0)
        self.assertIn("invalid_source_lat",json.loads((out/"profile.json").read_text())["errors"])
        self.assertFalse((out/"networks.json").exists())
    def test_seven_layers_and_conservation(self):
        p=self.write([row(source_country="X",destination_country="Y"),
                      row(airline="11",source_country="X",destination_country="Y"),
                      row("2","1","",source_country="Y",destination_country="X"),
                      row("1","1"),row(stops="1"),row("1.5","2")])
        profile,rows=inspect(p)
        self.assertFalse(profile["errors"])
        g=networks(rows)
        self.assertEqual(g["accepted_records"],3)
        self.assertEqual(g["adjacency"],[[1,2],[2,1]])
        self.assertEqual(g["record_weights"],[[1,2,2],[2,1,1]])
        self.assertEqual(sum(r[2] for r in g["record_weights"]),3)
        self.assertEqual(g["carrier_layers"],[[10,1,2,1],[11,1,2,1]])
        self.assertEqual(g["airline_airport"],[[10,1],[10,2],[11,1],[11,2]])
        self.assertEqual(g["country_counts"],[["X","Y",2],["Y","X",1]])
        self.assertEqual(g["airport_equipment"],[[1,"ABC"],[1,"DEF"],[2,"ABC"],[2,"DEF"]])
        self.assertEqual(g["distance_candidates"],[])
        self.assertEqual(g["issues"]["unknown_airline_id"],1)
    def test_antimeridian_distance(self):
        self.assertAlmostEqual(distance(0,179,0,-179),6371.0088*math.pi/90,places=6)
        _,rows=inspect(self.write([row(source_lat="0",source_lon="179",destination_lat="0",destination_lon="-179",eastbound="true",lon_gap="-358")]))
        g=networks(rows)
        self.assertNotIn("wrapped_eastbound_review",g["issues"])
        self.assertEqual(len(g["distance_candidates"]),1)
    def test_filtered_stop_flags(self):
        _,rows=inspect(self.write([row(),row(stops="1",has_stops="false"),row(stops="-1")]))
        g=networks(rows)
        self.assertEqual(g["issues"]["has_stops_mismatch"],1)
        self.assertEqual(g["issues"]["invalid_stops"],1)
    def test_conflicts(self):
        _,rows=inspect(self.write([row(source_lat="0",source_lon="0",destination_lat="0",destination_lon="1"),
                                   row(source_lat="0",source_lon="0",destination_lat="0",destination_lon="2")]))
        g=networks(rows)
        self.assertEqual(g["issues"]["airport_identity_conflicts"],1)
        self.assertEqual(g["issues"]["distance_conflicts"],1)
    def test_valid_cli(self):
        proc,out=self.cli(self.write([row()]))
        self.assertEqual(proc.returncode,0,proc.stderr)
        self.assertEqual(json.loads((out/"networks.json").read_text())["accepted_records"],1)
if __name__=="__main__":
    unittest.main()
