"""Validate repository navigation metadata without importing laboratory code."""
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_path(path):
    require(isinstance(path, str) and path and not Path(path).is_absolute(),
            f"Invalid path: {path}")
    require(".." not in Path(path).parts, f"Unsafe path: {path}")
    require((ROOT / path).is_file(), f"Missing file: {path}")


def main():
    inventory = load("machine/repository-map.json")
    mapping = load("machine/chapter-map.json")
    require(inventory["schema_version"] == mapping["schema_version"] == 1,
            "Unsupported schema")
    require(inventory["baseline_commit"] == mapping["baseline_commit"],
            "Index baselines differ")
    require(inventory["columns"] == ["path", "role", "bytes", "git_blob_sha"],
            "Unexpected inventory columns")
    rows = inventory["files"]
    paths = [row[0] for row in rows]
    entrypoints = inventory["entrypoints"]
    require(len(paths) == len(set(paths)), "Duplicate inventory path")
    require(len(entrypoints) == len(set(entrypoints)), "Duplicate entrypoint")
    expected = set(paths) | set(entrypoints)
    for path in expected:
        check_path(path)
    for path, role, size, sha in rows:
        require(isinstance(role, str) and role, f"Missing role: {path}")
        require(isinstance(size, int) and size >= 0, f"Invalid bytes: {path}")
        require(re.fullmatch(r"[0-9a-f]{40}", sha), f"Invalid blob SHA: {path}")
    try:
        tracked = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT,
                                 check=True, capture_output=True)
    except (OSError, subprocess.CalledProcessError):
        print("Git coverage unavailable; file checks still executed.")
    else:
        current = set(tracked.stdout.decode("utf-8").rstrip("\0").split("\0"))
        require(current == expected,
                f"Inventory mismatch: {sorted(current ^ expected)}")
    chapters = mapping["chapters"]
    require([c["chapter"] for c in chapters] == list(range(1, 11)),
            "Expected ten ordered chapters")
    actual = sorted(p.relative_to(ROOT).as_posix()
                    for p in (ROOT / "book/chapters").glob("[0-9][0-9]-*.md"))
    require([c["path"] for c in chapters] == actual, "Chapter path mismatch")
    for c in chapters:
        n = c["chapter"]
        for path in [c["path"], c["laboratory"], c["test"], *c["additional_evidence"]]:
            check_path(path)
        source = (ROOT / c["path"]).read_text(encoding="utf-8")
        lines = source.splitlines()
        require(lines[0] == "# " + c["title"], f"Title mismatch: {n}")
        sections = [re.sub(r"^#+ ", "", line) for line in lines
                    if re.match(r"^#{2,3} ", line)]
        require(sections == c["sections"], f"Section mismatch: {n}")
        ids = sorted(set(re.findall(r"\b(?:ANS-S\d{3}|MX\d{3}|H\d{3})\b", source)))
        require(ids == c["literal_reference_ids"], f"Reference ID mismatch: {n}")
        require(c["teaching_week"] == {"intensive": (n + 1) // 2, "standard": n},
                f"Teaching week mismatch: {n}")
        for schedule in ("five-week.md", "ten-week.md"):
            plan = (ROOT / "book/teaching" / schedule).read_text(encoding="utf-8")
            require("../chapters/" + Path(c["path"]).name in plan,
                    f"Chapter missing from {schedule}: {n}")
    print(f"Index valid: {len(rows)} baseline files; {len(expected)} indexed paths; 10 chapters.")


if __name__ == "__main__":
    main()
