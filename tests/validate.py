from pathlib import Path
import re, json, math
root=Path(__file__).resolve().parents[1]
skills=sorted(root.glob("skills/*/SKILL.md"))
assert len(skills)==11
for p in skills:
 front=p.read_text().split("---",2)[1]
 assert re.search(r"^name: "+re.escape(p.parent.name)+r"$",front,re.M)
 assert re.search(r"^description: .+",front,re.M)
for p in root.rglob("*.md"):
 for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)",p.read_text()):
  if not (link.startswith(("http","mailto:","#"))):
   assert (p.parent/link.split("#",1)[0]).exists(), (p,link)
master=(root/"skills/master-director/SKILL.md").read_text()
for p in skills:
 if p.parent.name!="master-director": assert f"../{p.parent.name}/SKILL.md" in master
for p in root.glob("skills/*/references/*.md"):
 if p.name!="style-profiles.md" and p.name!="quality-gates.md":
  assert "roblox" not in p.read_text().lower(),p
f=json.loads((root/"tests/fixtures.json").read_text())
def continuous(a,b):
 return math.dist(a,b)<1e-6
assert continuous(f["cut"]["end"],f["cut"]["good_start"])
assert not continuous(f["cut"]["end"],f["cut"]["bad_start"])
def voice_ok(cue):
 return cue["lip_sync"]==cue["speaker"] if cue["role"]=="DIALOGUE" else cue["lip_sync"] is None
assert all(map(voice_ok,f["audio"]["good"]))
assert not all(map(voice_ok,f["audio"]["bad"]))
# Pinhole camera: +Y up, camera aimed at origin; screen X comes from right vector.
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def unit(a):
 n=math.sqrt(dot(a,a))
 return tuple(x/n for x in a)
def cross(a,b):
 return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def screen_x(point, camera):
 forward=unit(sub((0,0,0),camera))
 right=unit(cross(forward,(0,1,0)))
 rel=sub(point,camera)
 return dot(rel,right)/dot(rel,forward)
near=(0,.2,.5)
far=(0,.2,2)
assert abs(screen_x(near,(0,1.3,8))-screen_x(far,(0,1.3,8)))<1e-8
assert abs(screen_x(near,(8,1.3,0))-screen_x(far,(8,1.3,0)))>.05
print(f"PASS: {len(skills)} skills, Markdown links, routing, style isolation, cut and voice fixtures.")

# Style routing: every detailed profile is unique and reachable from the catalog.
from collections import Counter
import subprocess, sys, tempfile
style_root=root/"skills/master-director/references/styles"
profile_paths=sorted(style_root.rglob("*.md"))
assert len(profile_paths)==100
assert len({p.stem for p in profile_paths})==100
assert len(Counter(p.parent.name for p in profile_paths))==10
assert set(Counter(p.parent.name for p in profile_paths).values())=={10}
catalog_text=(style_root.parent/"style-profiles.md").read_text()
for p in profile_paths:
 content=p.read_text()
 assert f"- ID: `{p.stem}`" in content
 assert f"styles/{p.parent.name}/{p.name}" in catalog_text
 axis=re.search(r"^- Axis: (.+)$",content,re.M).group(1)
 assert axis in {"medium","aesthetic","world","capture","direction","technique","presentation"}
 for field in ("Visual language","Direction and motion","Sound","Avoid / keep honest","Optional compatible profiles"):
  assert f"**{field}:**" in content,(p,field)
 assert "not dependencies" in content
for required in ("PS2-era game aesthetic","Roblox-inspired","CRT/scanlines/tube curvature are separate"):
 assert required in catalog_text
assert "read only exact selected profile files" in master
# The portable bundle includes all departments, then exactly the requested detailed files.
with tempfile.TemporaryDirectory() as temp:
 dst=Path(temp)/"bundle.md"
 tool=root/"tools/build_bundle.py"
 cmd=[sys.executable,str(tool),"--output",str(dst)]
 subprocess.run(cmd,check=True,capture_output=True)
 full=dst.read_text()
 markers=re.findall(r"<!-- BEGIN (.*?) -->",full)
 assert len(markers)==130 and len(set(markers))==130
 assert sum("/references/styles/" in x for x in markers)==100
 subprocess.run(cmd+["--style","folk-horror-daylight-dread","--style","atmospheric-slow-cinema","--style","folk-horror-daylight-dread"],check=True,capture_output=True)
 partial=dst.read_text()
 marks=re.findall(r"<!-- BEGIN (.*?) -->",partial)
 assert len(marks)==32 and len(set(marks))==32
 assert all(str(p.relative_to(root)) in marks for p in skills)
 assert sum("/references/styles/" in x for x in marks)==2
 assert any(x.endswith("/folk-horror-daylight-dread.md") for x in marks)
 assert any(x.endswith("/atmospheric-slow-cinema.md") for x in marks)
 assert not any(x.endswith("/broadcast-crt-public-access.md") for x in marks)
 assert "Detailed style files included: 2 of 100" in partial
 assert "Unselected catalog entries" in partial
 invalid=subprocess.run(cmd+["--style","not-a-style"],capture_output=True)
 assert invalid.returncode!=0
print("PASS: 100 style files, ten categories, link routing, explicit axes, full/selective bundle and no implicit CRT.")
