"""Compile the suite into one portable context document, without duplicate references."""
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", required=True, type=Path)
args = parser.parse_args()
master = ROOT / "skills/master-director"
paths = [master / "SKILL.md", *sorted((master / "references").glob("*.md"))]
for folder in sorted((ROOT / "skills").iterdir()):
    if folder == master or not folder.is_dir():
        continue
    paths += [folder / "SKILL.md", *sorted((folder / "references").glob("*.md"))]
assert len(paths) == len(set(paths)) and all(p.is_file() for p in paths)
parts = [
    "# AGY Cinema Skills — portable bundle\n",
    "All eleven skill entrypoints and their references follow. Start with Master Director "
    "for a full visual sequence or select an appropriate department for narrow tasks. "
    "Internal links refer to sections identified by their repository paths below. "
    "Apply only relevant stages and record coverage; do not assume the client retained "
    "every section if its context was truncated. Style remains user-selected.\n"
]
for p in paths:
    parts.append(f"\n<!-- BEGIN {p.relative_to(ROOT)} -->\n\n{p.read_text().rstrip()}\n\n<!-- END {p.relative_to(ROOT)} -->\n")
args.output.write_text("\n".join(parts), encoding="utf-8")
print(f"Wrote {len(paths)} source documents: {args.output}")
