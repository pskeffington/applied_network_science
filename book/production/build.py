"""Build a development PDF from canonical Markdown without editing source."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
PROD = ROOT / "book/production"
OUT = PROD / "build"

def stage(all_chapters=False):
    chapters = sorted((ROOT / "book/chapters").glob("[0-9][0-9]-*.md"))
    expected = 10 if all_chapters else 3
    chapters = chapters[:expected]
    if len(chapters) != expected:
        raise ValueError(f"Expected {expected} chapters, found {len(chapters)}")
    chunks = []
    references = ROOT / "book/references.md"
    for path in [*chapters, references]:
        source = path.read_text(encoding="utf-8")
        if path == references:
            if re.findall(r"^# .+$", source, re.M) != ["# References"]:
                raise ValueError(f"Invalid bibliography heading: {path}")
        elif len(re.findall(r"^# Chapter ", source, re.M)) != 1:
            raise ValueError(f"Invalid chapter heading: {path}")
        def resolve(match):
            target = match.group(2)
            if re.match(r"^(https?://|#|mailto:)", target):
                return match.group(0)
            parsed = urlsplit(target)
            resolved = (path.parent / unquote(parsed.path)).resolve()
            if not resolved.is_relative_to(ROOT) or not resolved.exists():
                raise ValueError(f"Missing or unsafe link: {path}: {target}")
            relative = resolved.relative_to(ROOT).as_posix()
            suffix = (f"?{parsed.query}" if parsed.query else "") + (f"#{parsed.fragment}" if parsed.fragment else "")
            return match.group(1) + relative + suffix + ")"
        source = re.sub(r"(!?\[[^\]\n]+\]\()([^\s)]+)\)", resolve, source)
        chunks.append(source)
    cover = ROOT / "artwork/exports/cover-proof11.png"
    if not cover.is_file():
        raise ValueError("Missing cover proof")
    return "\n\n".join(chunks)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    source = stage(args.all)
    if args.check:
        print("Chapter headings, bibliography, relative Markdown links and cover path checked.")
        return
    for executable in ("pandoc", "xelatex", "inkscape"):
        if not shutil.which(executable):
            raise SystemExit(f"Missing dependency: {executable}")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "chapters.md").write_text(source, encoding="utf-8")
    cover = OUT / "cover.tex"
    cover.write_text(r"""\begin{titlepage}
\centering
\includegraphics[height=0.85\textheight,keepaspectratio]{artwork/exports/cover-proof11.png}
\end{titlepage}
\clearpage
\noindent Written by Paul Skeffington, with assistance from OpenAI.
\clearpage
""", encoding="utf-8")
    cmd = ["pandoc", str(OUT / "chapters.md"), "--from=markdown+tex_math_dollars",
           "--top-level-division=chapter", "--metadata-file", str(PROD / "metadata.yaml"),
           "--include-in-header", str(PROD / "preamble.tex"),
           "--include-before-body", str(cover), "--resource-path=.",
           "--pdf-engine=xelatex", "--output", str(OUT / "applied-network-science.pdf")]
    subprocess.run(cmd, cwd=ROOT, check=True)

if __name__ == "__main__":
    main()
