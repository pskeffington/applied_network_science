"""Regression fixtures for release integrity and editorial reporting."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import validate_release as gate


class ReleaseGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.prod = self.root / "book/production"
        self.prod.mkdir(parents=True)
        patches = patch.multiple(gate, ROOT=self.root, PROD=self.prod)
        patches.start()
        self.addCleanup(patches.stop)
        self.dossier = self.write("book/dossier.md", "Degree identity\n")
        self.test_path = "laboratories/test_fixture.py"
        self.write(self.test_path, "# Candidate test only\n")
        self.records = []
        for n in range(1, 11):
            path = f"book/chapters/{n:02d}-fixture.md"
            chapter = self.write(path, "# Chapter fixture\n\n## Definition\n\n$x$ is defined.\n")
            self.records.append({
                "id": f"ANS-PRF-{n:02d}01", "chapter": n, "path": path,
                "chapter_blob": self.git_blob(chapter), "section": "Definition",
                "dossier_entry": "Degree identity", "candidate_test": self.test_path,
                "method": "fixture", "assumptions": "fixture",
                "dossier_status": "reported", "test_status": "unmapped",
                "independent_review": "pending", "source_status": "pending",
                "empirical_status": "pending",
            })
        self.register()

    def write(self, relative, content):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode("utf-8"))
        return path

    @staticmethod
    def git_blob(path):
        return subprocess.check_output(["git", "hash-object", str(path)], text=True).strip()

    def register(self):
        self.write("book/production/proof-register.json", json.dumps({
            "schema_version": 1, "dossier_path": "book/dossier.md",
            "dossier_blob": self.git_blob(self.dossier), "records": self.records,
        }))

    def test_git_blob_matches_git(self):
        empty = self.write("empty", "")
        self.assertEqual(gate.blob(empty), "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391")
        binary = self.root / "binary"
        binary.write_bytes(b"a\x00\xff\r\n")
        self.assertEqual(gate.blob(binary), self.git_blob(binary))

    def test_valid_register(self):
        self.assertEqual(gate.proof(), ([], 10))

    def test_bad_and_duplicate_ids(self):
        self.records[0]["id"] = "ANS-PRF-1"
        self.records[1]["id"] = self.records[2]["id"]
        self.register()
        findings, count = gate.proof()
        self.assertEqual(count, 9)
        self.assertEqual(sum("duplicate or malformed ID" in f for f in findings), 2)

    def test_stale_chapter_and_dossier(self):
        self.write(self.records[0]["path"], "## Definition\nChanged\n")
        self.write("book/dossier.md", "Degree identity changed\n")
        findings, _ = gate.proof()
        self.assertTrue(any("stale chapter revision" in f for f in findings))
        self.assertTrue(any("Dossier changed" in f for f in findings))

    def test_missing_section_dossier_entry_and_field(self):
        self.records[0].update(section="Absent", dossier_entry="Absent", method="")
        self.register()
        findings, _ = gate.proof()
        for label in ("missing section heading", "missing dossier entry", "missing method"):
            self.assertTrue(any(label in f for f in findings), label)

    def test_missing_chapter_coverage(self):
        self.records.pop()
        self.register()
        findings, _ = gate.proof()
        self.assertIn("Proof register does not cover exactly ten canonical chapters", findings)

    def test_missing_candidate_test(self):
        self.records[0]["candidate_test"] = "missing.py"
        self.register()
        with self.assertRaisesRegex(ValueError, "Missing or unsafe path"):
            gate.proof()

    def test_clean_editorial_and_fenced_code(self):
        self.write(self.records[0]["path"],
                   '# Chapter fixture\n\n$x$ and \\$5.\n\n$$\nx=1\n$$\n\n'
                   '```text\n## Review gate\nCodex $\n```\n')
        self.assertEqual(gate.editorial(), [])

    def test_all_residue_patterns(self):
        self.write(self.records[0]["path"],
                   '## Review gate\n**Reader navigation:**\nDraft only.\n'
                   'Codex assignment.\nSee ANS-S001 and MX011.\n'
                   'Independent review remains pending.\n'
                   '[Dossier](../mathematical-validation.md)\n')
        labels = {f.rsplit(": ", 1)[1] for f in gate.editorial()}
        self.assertEqual(labels, set(gate.RESIDUE))

    def test_equation_defects(self):
        self.write(self.records[0]["path"],
                   'Unmatched $x.\n   $$\n$$ x\n\\operatorname{diag}\n'
                   'text\n$$\nx=1\n')
        labels = {f.rsplit(": ", 1)[1] for f in gate.editorial()}
        self.assertEqual(labels, {
            "unmatched inline math delimiter", "malformed or indented display delimiter",
            "renderer-rejected macro", "display boundary missing blank line", "unclosed display math",
        })


if __name__ == "__main__":
    unittest.main()
