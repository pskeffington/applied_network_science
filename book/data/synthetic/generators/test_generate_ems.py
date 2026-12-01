"""Tests for fictional event record integrity; not clinical validation."""
import copy
import json
from pathlib import Path
import tempfile
import unittest

from generate_ems import FIELDS, generate, validate, csv_bytes, read_csv

ROOT = Path(__file__).resolve().parents[1]

class FixtureTests(unittest.TestCase):
    def setUp(self):
        self.rows = generate(120, 20261201)

    def test_deterministic(self):
        self.assertEqual(csv_bytes(self.rows), csv_bytes(generate(120, 20261201)))
        self.assertNotEqual(csv_bytes(self.rows), csv_bytes(generate(120, 20261202)))

    def test_contract(self):
        c = json.loads((ROOT.parent / "empirical/public-schema/ems-times-contract.json").read_text())
        self.assertEqual(tuple(x["teaching_field"] for x in c["teaching_subset"]), FIELDS)
        self.assertEqual([x["teaching_field"] for x in c["teaching_subset"] if not x["teaching_nullable"]], ["notification_time"])
        self.assertEqual(validate(self.rows), 120)
        self.assertEqual(len(self.rows), 600)
        self.assertEqual({r["record_status"] for r in self.rows}, {"recorded", "not_applicable", "not_recorded"})

    def test_committed_fixture(self):
        path = ROOT / "datasets/ems-events-fictional.csv"
        self.assertEqual(path.read_bytes(), csv_bytes(self.rows))
        self.assertEqual(read_csv(path), self.rows)

    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "events.csv"
            p.write_bytes(csv_bytes(self.rows))
            self.assertEqual(read_csv(p), self.rows)

    def test_invalid_inputs(self):
        for n, s in [(0, 1), (10001, 1), (True, 1), (1, -1), (1, 2**32)]:
            with self.subTest(n=n, s=s), self.assertRaises(ValueError):
                generate(n, s)

    def test_duplicate_and_missing(self):
        for bad in [self.rows + [self.rows[0]], self.rows[1:]]:
            with self.assertRaises(ValueError):
                validate(bad)

    def test_invalid_records(self):
        for patch in [
            {"episode_id": "REAL-1"}, {"event_type": "unknown"},
            {"record_status": "unknown"}, {"record_status": "recorded", "elapsed_seconds": None},
            {"record_status": "not_recorded", "elapsed_seconds": 0},
            {"record_status": "recorded", "elapsed_seconds": True},
            {"record_status": "recorded", "elapsed_seconds": 1}
        ]:
            bad = copy.deepcopy(self.rows)
            bad[1].update(patch)
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                validate(bad)

    def test_chronology(self):
        bad = copy.deepcopy(self.rows)
        bad[0].update(record_status="recorded", elapsed_seconds=1)
        with self.assertRaises(ValueError):
            validate(bad)

if __name__ == "__main__":
    unittest.main()
