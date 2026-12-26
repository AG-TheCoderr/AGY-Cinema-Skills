from pathlib import Path
import re, json, math
root=Path(__file__).resolve().parents[1]
skills=sorted(root.glob("skills/*/SKILL.md"))
assert len(skills)==19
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
 assert len(markers)==144 and len(set(markers))==144
 assert sum("/references/styles/" in x for x in markers)==100
 subprocess.run(cmd+["--style","folk-horror-daylight-dread","--style","atmospheric-slow-cinema","--style","folk-horror-daylight-dread"],check=True,capture_output=True)
 partial=dst.read_text()
 marks=re.findall(r"<!-- BEGIN (.*?) -->",partial)
 assert len(marks)==46 and len(set(marks))==46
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

# Advanced workflows: deterministic contracts, not media-render or AI-adherence claims.
advanced=json.loads((root/"tests/advanced-fixtures.json").read_text())
s=advanced["stitching"]
def span(r):
 assert r[0] <= r[1]
 return r[1]-r[0]
a,b=s["source_ranges"]
keep_a,keep_b=s["keep_ranges"]
o1,o2=s["overlap"]
assert span(o1)==span(o2)==18
assert keep_a==a and keep_b[0]==o2[1] and keep_b[1]==b[1]
result=span(keep_a)+span(keep_b)
assert result==s["expected_frames"]==198 and result/s["fps"]==8.25
assert span(a)+span(b)-result==18
assert span(o2)*s["sample_rate"]//s["fps"]==36000
def valid_stitch(expected_original_frames,kept_frames,duplicate_frames):
 return sum(expected_original_frames)-sum(kept_frames)==duplicate_frames
assert valid_stitch([120,96],[120,78],18)
assert not valid_stitch([120,96],[102,78],18)
assert valid_stitch([120,96],[120,96],0) # distinct shots or intentional replay

i=advanced["identity"]
def identity_ok(previous,next_state):
 return previous["entity_id"]==next_state["entity_id"] and (
  (previous["revision"]==next_state["revision"] and previous["scar_side"]==next_state["scar_side"])
  or (next_state["revision"]>previous["revision"] and bool(next_state.get("change_cause"))))
assert identity_ok(i["before"],i["good"])
assert not identity_ok(i["before"],i["bad"])
assert i["good"]["screen_side"]!=i["before"]["screen_side"]

p=advanced["personality"]
def state_ok(state):
 return set(state["used_facts"]).issubset(state["known_facts"]) and (
  state["trust_before"]==state["trust_after"] or bool(state.get("trust_cause")))
assert state_ok(p["good"]) and not state_ok(p["bad"])

c=advanced["grading"]
def grade_ok(a,b):
 return a["lighting_anchor"]!=b["lighting_anchor"] or (
   a["look_id"]==b["look_id"] and a["scarf_hue"]==b["scarf_hue"])
assert grade_ok(c["before"],c["good"])
assert not grade_ok(c["before"],c["bad"])
assert c["before"]["mean_luma"]!=c["good"]["mean_luma"] # grade need not match averages

v=advanced["vfx"]
phases=v["phases"]
assert phases[0][1]==0 and phases[-1][2]==72
assert all(a[2]==b[1] and a[2]>a[1] for a,b in zip(phases,phases[1:]))
def phase_at(frame): return next((name for name,lo,hi in phases if lo<=frame<hi),None)
assert phase_at(v["release_frame"])=="release"
assert phase_at(v["cut_frame"])=="propagation"
assert v["right_shot"]["phase"]==phase_at(v["cut_frame"]) and v["right_shot"]["emitter"]==v["emitter"]
assert v["wrong_shot"]["phase"]!=phase_at(v["cut_frame"])
assert v["audio_peak"]==v["release_frame"]

def fov(width,lens): return math.degrees(2*math.atan(width/(2*lens)))
cam=advanced["camera"]
assert abs(fov(cam["sensor_width"],35)-54.432)<.01
assert abs(fov(cam["sensor_width"],70)-28.842)<.02
assert 35/3==70/6 # centered subject, pinhole scale f / distance
assert 35/(3+4) < 70/(6+4) # background 4 m behind subject increases in scale
print("PASS: advanced workflow fixtures — seam timing, identity, knowledge, grade, VFX cut and camera optics.")

# Time and pose cadence are separate: same one-second output, different poses.
from fractions import Fraction
fps=24
ones=[i for i in range(fps)]
twos=[i//2 for i in range(fps)]
threes=[i//3 for i in range(fps)]
assert len(ones)==len(twos)==len(threes)==fps
assert [len(set(x)) for x in (ones,twos,threes)]==[24,12,8]
assert all(twos[i]==twos[i+1] for i in range(0,fps,2))
assert Fraction(len(twos),fps)==1
# A time map with same duration as source does not imply unchanged event timestamps.
segments=[(Fraction(0),Fraction(1),Fraction(0),Fraction(1)),(Fraction(1),Fraction(2),Fraction(1),Fraction(3)),(Fraction(2),Fraction(4),Fraction(3),Fraction(4))]
assert all(a[1]==b[0] and a[3]==b[2] for a,b in zip(segments,segments[1:]))
def map_event(source):
 for out_a,out_b,src_a,src_b in segments:
  if src_a<=source<src_b:
   return out_a+(source-src_a)*(out_b-out_a)/(src_b-src_a)
 raise ValueError("outside half-open source")
assert map_event(Fraction(2))==Fraction(3,2)
assert map_event(Fraction(7,2))==3
assert map_event(Fraction(3))==2
assert [Fraction(s[3]-s[2],s[1]-s[0]) for s in segments]==[1,2,Fraction(1,2)]
assert segments[-1][1]==segments[-1][3]==4
print("PASS: temporal fixtures — pose cadence, unchanged delivery duration, retime boundaries and intermediate cue mapping.")

# Mixed exposure chart fixture: an authored held pose is not a dropped playback frame.
exposures=[(0,4),(4,6),(6,8),(8,10),(10,11),(11,12),(12,13),(13,14),(14,16),(16,18),(18,21),(21,24)]
assert all(lo<hi for lo,hi in exposures)
assert all(a[1]==b[0] for a,b in zip(exposures,exposures[1:]))
body={f:pose for pose,(lo,hi) in enumerate(exposures) for f in range(lo,hi)}
assert set(body)==set(range(24)) and len(set(body.values()))==12
assert body[0]==body[3] and body[10]!=body[11]
camera={f:f for f in range(24)}
assert len(set(camera.values()))==24 and set(camera)==set(body)
# Synthetic vertical grip anchor positions; table detachment begins at 10.
mug=[0.0]*10+[0.005,0.02,0.05,0.095,0.14,0.14,0.18,0.18,0.195,0.195,0.195,0.2,0.2,0.2]
def contact_ok(hand,object_height,first,last):
 return all(abs(hand[i]-object_height[i])<1e-9 for i in range(first,last))
hand=[.3,.3,.3,.3,.22,.22,.11,.11]+mug[8:]
assert all(y==0 for y in mug[:10]) and mug[10]>0
assert contact_ok(hand,mug,8,24)
bad_hand=hand.copy()
bad_hand[12]+=.1
assert not contact_ok(bad_hand,mug,8,24)
print("PASS: frame animation — 24-frame exact exposures, independent layer cadence and synthetic grip alignment.")

# Fictional parallel choreography fixture; verify clocks, contact and continuity.
actors={"A":{"active":(8,30),"prop":"P-A"},"B":{"active":(10,32),"prop":"P-B"}}
def shared_frames(a,b):
 return max(0,min(a[1],b[1])-max(a[0],b[0]))
assert shared_frames(actors["A"]["active"],actors["B"]["active"])>0
assert shared_frames((8,16),(16,24))==0 # unwanted turn-based waiting control
contact={"id":"C1","time":18,"kind":"contact","points":((0,.9,0),(0,.9,0)),"props":("P-A","P-B"),"sound":18,"vfx":18}
def valid_contact(event,actors):
 return (event["kind"]=="contact" and math.dist(*event["points"])<1e-6
         and all(x["active"][0]<=event["time"]<x["active"][1] for x in actors.values())
         and event["props"]==tuple(x["prop"] for x in actors.values())
         and event["sound"]==event["vfx"]==event["time"])
assert valid_contact(contact,actors)
assert not valid_contact({**contact,"points":((0,.9,0),(.2,.9,0))},actors)
assert not valid_contact({**contact,"sound":19},actors)
def handoff_ok(left,right):
 return all(left[k]==right[k] for k in ("world_frame","props","positions","motion","past_events"))
left={"world_frame":23,"props":("P-A","P-B"),"positions":((-1,0,0),(1,0,0)),"motion":((-.1,0,0),(.1,0,0)),"past_events":("C1",)}
right={**left,"view":"profile"}
assert handoff_ok(left,right)
assert not handoff_ok(left,{**right,"props":("P-B","P-A")})
assert not handoff_ok(left,{**right,"past_events":("C1","C1")})
print("PASS: combat choreography contract — overlapping actor tracks, shared contact, sync and world handoff.")
