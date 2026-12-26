"""Compile the suite into a portable context document without duplicated references."""
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parents[1]
master = ROOT / "skills/master-director"
styles_dir = master / "references/styles"
catalog = {p.stem: p for p in sorted(styles_dir.rglob("*.md"))}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path)
parser.add_argument("--style", action="append", choices=sorted(catalog),
                    help="Include only this detailed style ID (repeatable). Default: all.")
parser.add_argument("--list-styles", action="store_true", help="List style IDs and exit.")
args = parser.parse_args()
if args.list_styles:
    print("\n".join(sorted(catalog)))
    raise SystemExit(0)
if args.output is None:
    parser.error("--output is required unless --list-styles is used")

chosen = set(args.style or catalog)
paths = [ROOT / "START-HERE.md", ROOT / "AGENTS.md", master / "SKILL.md", *sorted((master / "references").glob("*.md")),
         *[catalog[key] for key in sorted(chosen)]]
for folder in sorted((ROOT / "skills").iterdir()):
    if folder == master or not folder.is_dir():
        continue
    paths += [folder / "SKILL.md", *sorted((folder / "references").rglob("*.md"))]
paths += [ROOT / "third-party/SOURCES.md", *sorted((ROOT / "third-party/notices").iterdir()), *sorted((ROOT / "third-party/licenses").iterdir())]
assert len(paths) == len(set(paths)) and all(p.is_file() for p in paths)
parts = [
    "# AGY Cinema Skills — portable bundle\n",
    "Activation guide, repository instructions, all twenty-four skill entrypoints and relevant references follow. Read START-HERE.md and AGENTS.md, then Master Director "
    "for a full visual sequence or select an appropriate department for narrow tasks. "
    "Internal links refer to sections identified by their repository paths below. "
    "Apply only relevant stages and record coverage; do not assume the client retained "
    "every section if its context was truncated. Style remains user-selected.\n",
    f"Detailed style files included: {len(chosen)} of {len(catalog)}. "
    "Unselected catalog entries and optional combination links may not have a section in this bundle. "
    "Do not claim to have read them; request their files or use the available base profile if needed.\n"
]
for p in paths:
    parts.append(f"\n<!-- BEGIN {p.relative_to(ROOT)} -->\n\n{p.read_text(encoding='utf-8').rstrip()}\n\n<!-- END {p.relative_to(ROOT)} -->\n")
args.output.write_text("\n".join(parts), encoding="utf-8")
print(f"Wrote {len(paths)} source documents ({len(chosen)} detailed styles): {args.output}")
