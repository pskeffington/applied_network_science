import json
from pathlib import Path
import unittest
from generate_ems import generate
from event_graph import analyze

ROOT = Path(__file__).resolve().parents[1]

class GraphTests(unittest.TestCase):
    def test_committed_reference(self):
        ref = json.loads((ROOT / "manifests/ems-event-graph.json").read_text())
        actual = analyze(generate())
        for key, value in actual.items():
            self.assertEqual(value, ref[key], key)

    def test_no_missing_bridge(self):
        rows = generate(1)
        for i, r in enumerate(rows):
            r.update(record_status="recorded", elapsed_seconds=i-1)
        rows[2].update(record_status="not_recorded", elapsed_seconds=None)
        a = analyze(rows)
        self.assertEqual(a["total_pairs"], 2)
        self.assertEqual(a["counts"][1][3], 0)
        self.assertEqual(a["counts"][1][2], 0)
        self.assertEqual(a["counts"][2][3], 0)
        self.assertEqual(a["complete_episodes"], 0)

    def test_conservation(self):
        a = analyze(generate())
        for i in range(5):
            for j in range(5):
                self.assertEqual(a["counts"][i][j], a["complete_counts"][i][j] + a["incomplete_counts"][i][j])
                self.assertGreaterEqual(a["elapsed_sum_seconds"][i][j], 0)
                if j != i+1:
                    self.assertEqual(a["counts"][i][j], 0)
            self.assertAlmostEqual(sum(a["row_normalized"][i]), int(sum(a["counts"][i]) > 0))
        self.assertEqual(a["total_pairs"], 372)

if __name__ == "__main__":
    unittest.main()
