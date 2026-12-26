"""Build a single reusable, text-only Gemini Apps skill archive.
No internet or external scripts are needed when the imported skill is invoked.
"""
from pathlib import Path
import argparse
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--style", action="append", default=[], help="Detailed style ID; repeat to narrow bundle. Default: all.")
args = parser.parse_args()
root_skill = """---
name: agy-cinema-director
description: "Direct cinematic films, animation, stories, storyboards and multi-clip editing with AGY Cinema Skills: scene manifest, identity, motion, camera, audio, VFX, model-ready prompts, continuity and verification."
---
# AGY Cinema Director

When invoked for a filmmaking project, read the attached reference file [cinema-workflow.md](references/cinema-workflow.md). It contains labeled source sections. Read START-HERE.md, AGENTS.md and skills/master-director/SKILL.md within that reference first. Follow the production path as project guidance and read applicable specialist/style sections by their path markers. Report absent sections rather than claiming access. Do not load every unrelated style.

Before planning spatial shots, establish the scene manifest, local IDs and recurring persistent identities, then registered causal changes. Preserve world state, character identity, motion, camera geography and audio roles through accepted clips. Inspect actual produced media if available; fix or report inconsistencies instead of quietly changing the world. Keep concise coverage and accepted state across the project unless the user explicitly changes the workflow. Follow the user's scope and creative overrides and applicable tool permissions.

This skill package contains only instructions and reference text. It does not call external APIs, execute scripts, trigger Flow/Veo generation, or guarantee that generator controls exist. Prepare the requested brief, prompt, storyboard or edit plan if actual execution tools are unavailable. Do not claim rendering, access, upload or verification without evidence. Source credit and licenses are included in the reference.
"""
with tempfile.TemporaryDirectory() as tmp:
    bundle = Path(tmp) / "cinema-workflow.md"
    cmd = [sys.executable, str(ROOT / "tools/build_bundle.py"), "--output", str(bundle)]
    for style in args.style:
        cmd += ["--style", style]
    subprocess.run(cmd, check=True)
    if len(root_skill.encode("utf-8")) >= 10_000_000 or bundle.stat().st_size + len(root_skill.encode("utf-8")) >= 100_000_000:
        parser.error("Skill package exceeds documented upload limits. Select fewer styles.")
    with zipfile.ZipFile(args.output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("SKILL.md", root_skill)
        archive.write(bundle, "references/cinema-workflow.md")
print(f"Wrote single-skill archive: {args.output}")
