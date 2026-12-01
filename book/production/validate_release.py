"""Static proof-integrity and editorial-residue gates. Not a mathematical proof engine."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
PROD = ROOT / "book/production"

def blob(path):
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\\0" + data).hexdigest()

def checked_path(value):
    p = ROOT / value
    if not p.resolve().is_relative_to(ROOT) or not p.is_file():
        raise ValueError(f"Missing or unsafe path: {value}")
    return p

def proof():
    register = json.loads((PROD / "proof-register.json").read_text(encoding="utf-8"))
    errors = []
    if register.get("schema_version") != 1:
        errors.append("Unsupported proof register schema")
    dossier = checked_path(register["dossier_path"])
    if blob(dossier) != register["dossier_blob"]:
        errors.append("Dossier changed; review entries before repinning")
    dossier_text = dossier.read_text(encoding="utf-8")
    ids = set()
    coverage = set()
    actual = sorted((ROOT / "book/chapters").glob("[0-9][0-9]-*.md"))
    for r in register["records"]:
        key = r["id"]
        if key in ids or not re.fullmatch(r"ANS-PRF-\\d{4}", key):
            errors.append(f"{key}: duplicate or malformed ID")
        ids.add(key)
        p = checked_path(r["path"])
        coverage.add(p)
        if not p.name.startswith(f'{r["chapter"]:02d}-'):
            errors.append(f"{key}: chapter/path mismatch")
        if blob(p) != r["chapter_blob"]:
            errors.append(f"{key}: stale chapter revision")
        headings = re.findall(r"^#{2,3} (.+)$", p.read_text(encoding="utf-8"), re.M)
        if r["section"] not in headings:
            errors.append(f"{key}: missing section heading")
        if r["dossier_entry"] not in dossier_text:
            errors.append(f"{key}: missing dossier entry")
        checked_path(r["candidate_test"])
        for field in ("method", "assumptions", "dossier_status", "test_status",
                      "independent_review", "source_status", "empirical_status"):
            if not r.get(field):
                errors.append(f"{key}: missing {field}")
    if coverage != set(actual) or len(actual) != 10:
        errors.append("Proof register does not cover exactly ten canonical chapters")
    return errors, len(ids)

RESIDUE = {
    "review-heading": r"^#{1,6}\\s+(?:Review (?:gate|status)|.*Codex laboratory|Empirical lab development)\\b",
    "navigation": r"^\\*\\*Reader navigation:",
    "draft-label": r"^\\s*(?:Instructional draft|Draft only)\\b",
    "agent-instruction": r"\\bCodex\\b",
    "internal-evidence": r"\\b(?:BOOK-R\\d+|ANS-S\\d{3}|MX\\d{3}|H\\d{3}|FR\\d{2})\\b",
    "development-status": r"\\b(?:pending independent reproduction|independent review remains pending|source locator[s]? pending|remain[s]? pending|not yet implemented)\\b",
    "internal-link": r"\\]\\([^)]*(?:mathematical-validation\\.md|/BOOK-R|/research/|/production/)[^)]*\\)",
}

def editorial():
    findings = []
    for p in sorted((ROOT / "book/chapters").glob("[0-9][0-9]-*.md")):
        fenced = False
        display = False
        lines = p.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines):
            if line.lstrip().startswith(("```", "~~~")):
                fenced = not fenced
                continue
            if fenced:
                continue
            label = f"{p.relative_to(ROOT)}:{i+1}"
            if line == "$$":
                display = not display
                neighbor = i-1 if display else i+1
                if 0 <= neighbor < len(lines) and lines[neighbor].strip():
                    findings.append(f"{label}: display boundary missing blank line")
                continue
            if line.strip() in ("$", "$$") or re.match(r"^\\s*\\$\\$\\s+\\S", line):
                findings.append(f"{label}: malformed or indented display delimiter")
            if "\\operatorname" in line:
                findings.append(f"{label}: renderer-rejected macro")
            if not display and len(re.findall(r"(?<!\\\\)\\$", line)) % 2:
                findings.append(f"{label}: unmatched inline math delimiter")
            if not display:
                for name, pattern in RESIDUE.items():
                    if re.search(pattern, line, re.I):
                        findings.append(f"{label}: {name}")
        if display:
            findings.append(f"{p.relative_to(ROOT)}: unclosed display math")
    return findings

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proof", action="store_true")
    parser.add_argument("--editorial", action="store_true")
    args = parser.parse_args()
    if not (args.proof or args.editorial):
        parser.error("select --proof and/or --editorial")
    errors = []
    if args.proof:
        result, count = proof()
        errors.extend(result)
        print(f"Proof integrity: {count} records; {len(result)} findings")
    if args.editorial:
        result = editorial()
        errors.extend(result)
        print(f"Editorial scan: {len(result)} findings requiring review")
    for error in errors:
        print(error)
    return int(bool(errors))

if __name__ == "__main__":
    sys.exit(main())
