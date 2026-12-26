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
