from pathlib import Path
import re, json, math
root=Path(__file__).resolve().parents[1]
skills=sorted(root.glob("skills/*/SKILL.md"))
assert len(skills)==24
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
 assert len(markers)==172 and len(set(markers))==172
 assert sum("/references/styles/" in x for x in markers)==100
 assert markers[:3]==["START-HERE.md","AGENTS.md","skills/master-director/SKILL.md"]
 subprocess.run(cmd+["--style","folk-horror-daylight-dread","--style","atmospheric-slow-cinema","--style","folk-horror-daylight-dread"],check=True,capture_output=True)
 partial=dst.read_text()
 marks=re.findall(r"<!-- BEGIN (.*?) -->",partial)
 assert len(marks)==74 and len(set(marks))==74
 assert all(str(p.relative_to(root)) in marks for p in skills)
 assert marks[:3]==["START-HERE.md","AGENTS.md","skills/master-director/SKILL.md"]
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

# Spatial persistence fixture: visibility is not existence.
def world_ok(before,after,events):
 def unique(states): return len({s["id"] for s in states})==len(states)
 if not unique(before) or not unique(after): return False
 a={s["id"]:s for s in before}; b={s["id"]:s for s in after}
 for entity_id in a.keys()|b.keys():
  if entity_id not in a:
   if (entity_id,"introduce") not in events: return False
  elif entity_id not in b:
   if (entity_id,"retire") not in events: return False
  elif a[entity_id]["pos"]!=b[entity_id]["pos"] and (entity_id,"move") not in events:
   return False
 return True
mug={"id":"MUG-01","pos":(1,.8,2),"visibility":"visible"}
off={**mug,"visibility":"offscreen"}; on={**off,"visibility":"visible"}
assert world_ok([mug],[off],set()) and world_ok([off],[on],set())
assert not world_ok([mug],[],set())
assert not world_ok([mug],[mug,{**mug}],set())
assert not world_ok([mug],[mug,{"id":"MUG-02","pos":(0,0,0)}],set())
assert not world_ok([off],[{**on,"pos":(9,.8,2)}],set())
assert world_ok([mug],[{**mug,"pos":(1,1.2,2)}],{("MUG-01","move")})
# Ray from (x,z)=(0,0) to stationary mug at (0,4) intersects pillar x[-.3,.3],z[1,2].
def ray_blocked(camera,target):
 dx=target[0]-camera[0]; dz=target[1]-camera[1]
 return any(-.3<=camera[0]+dx*t/100<=.3 and 1<=camera[1]+dz*t/100<=2 for t in range(101))
assert ray_blocked((0,0),(0,4)) # pan changes aim, not camera center/line-of-sight
assert not ray_blocked((3,0),(0,4)) # truck changes actual ray
# Simple unsupported object example under ideal gravity (no drag), support plane y>=0.
def free_height(y,v,t,g=9.81):
 return y+v*t-.5*g*t*t
assert 0<free_height(1,0,.25)<1
assert free_height(1,0,.5)<0 # solver/plan must resolve floor contact before continuing
print("PASS: spatial fixtures — entity persistence, duplicates, causal movement, occlusion and support.")

# User-reported umbrella case: preserve count, articulation, height and parent.
open_umbrella={"id":"UMB-01","pos":(1,2,2),"state":"open","holder":"CHAR-01","anchor":"hand","relative_height":1.0}
def umbrella_ok(before,after,events):
 if len(before)!=1 or len(after)!=1 or before[0]["id"]!=after[0]["id"]:
  return False
 a,b=before[0],after[0]
 for key in ("state","holder","anchor","relative_height"):
  if a[key]!=b[key] and (a["id"],key) not in events:return False
 return world_ok(before,after,events)
assert umbrella_ok([open_umbrella],[{**open_umbrella,"visibility":"partially-occluded"}],set())
closed={**open_umbrella,"state":"closed","pos":(1,.6,2),"relative_height":-.4}
assert not umbrella_ok([open_umbrella],[open_umbrella,{**closed,"id":"UMB-02"}],set())
assert not umbrella_ok([open_umbrella],[closed],set())
assert umbrella_ok([open_umbrella],[closed],{("UMB-01","state"),("UMB-01","relative_height"),("UMB-01","move")})
print("PASS: umbrella continuity — same entity, count, state, attachment and causal lowering.")

# Mandatory scene-local IDs with persistent identities and field-level event permissions.
manifest={"S001.O003":{"persistent_id":"UMB-01","state":"open","holder":"CHAR-01","cloth_sway":0,"status":"active"},
 "S002.O003":{"persistent_id":"CUP-02","state":"intact","status":"active"},
 "S001.O004":{"persistent_id":"VISITOR-01","status":"planned","origin":"door"}}
def allowed_delta(local_id,before,after,events,world_t):
 if not (set(before)==set(after)): return False # schema change is a manifest revision
 changed={k for k in before if before[k]!=after[k]}
 permitted=set()
 for event in events:
  if event["target"]==local_id and event["start"]<=world_t<event["end"]:
   permitted.update(event["fields"])
 return changed<=permitted and "persistent_id" not in changed
u=manifest["S001.O003"]
assert manifest["S002.O003"]["persistent_id"]!=u["persistent_id"]
carried={**u}
assert carried["persistent_id"]=="UMB-01" # alias S002.O008 after scene handoff
wind={"target":"S001.O003","start":0,"end":4,"fields":["cloth_sway"]}
assert allowed_delta("S001.O003",u,{**u,"cloth_sway":0.2},[wind],1)
assert not allowed_delta("S001.O003",u,{**u,"state":"closed"},[wind],1)
assert not allowed_delta("S002.O003",manifest["S002.O003"],{**manifest["S002.O003"],"state":"broken"},[wind],1)
close={"target":"S001.O003","start":5,"end":6,"fields":["state"]}
assert not allowed_delta("S001.O003",u,{**u,"state":"closed"},[close],4)
assert allowed_delta("S001.O003",u,{**u,"state":"closed"},[close],5)
visitor=manifest["S001.O004"]
assert not allowed_delta("S001.O004",visitor,{**visitor,"status":"active"},[],1)
arrival={"target":"S001.O004","start":2,"end":3,"fields":["status"]}
assert allowed_delta("S001.O004",visitor,{**visitor,"status":"active"},[arrival],2)
print("PASS: scene-scoped IDs, persistent aliases, planned arrivals and event-scoped field changes.")

# Entry-point routing: all consumers can find activation through the repository or bundle.
start=(root/"START-HERE.md").read_text()
readme=(root/"README.md").read_text()
agents=(root/"AGENTS.md").read_text()
assert "(START-HERE.md)" in readme and "(START-HERE.md)" in agents
assert "(../../START-HERE.md)" in master
assert "(skills/master-director/SKILL.md)" in start and "(AGENTS.md)" in start
assert "Step 0: scene manifest" in start and "coverage line" in start
assert "unavailable" in start and "N/A" in start
assert "unless the user explicitly changes it" in start
print("PASS: activation entrypoint in README, AGENTS, master and portable bundles.")

# All eight reviewed upstream source credits and exact licenses travel with bundles.
import zipfile
src=root/"third-party/SOURCES.md"
assert len(re.findall(r"^## [1-8]\. ",src.read_text(),re.M))==8
assert len(list((root/"third-party/licenses").glob("*.txt")))==9
assert (root/"third-party/notices/smixs-NOTICE.txt").is_file()
assert (root/"third-party/notices/pronova-NOTICE.md").is_file()
assert "third-party/SOURCES.md" in markers and "third-party/SOURCES.md" in marks
assert sum(x.startswith("third-party/licenses/") for x in markers)==9
# A retained 6s CFR portion of 8s at 24fps ends at 143, not 191.
retained=list(range(6*24)); raw=list(range(8*24))
assert retained[-1]==143 and raw[-1]==191 and retained[-1]!=raw[-1]
# Reference authority cannot silently transfer unrelated visual state; actual uploads not tested.
def reference_change_ok(role_fields,changes):
 return set(changes)<=set(role_fields)
assert reference_change_ok(["outfit"],["outfit"])
assert not reference_change_ok(["outfit"],["outfit","face"])
def submit_allowed(record):
 return record["status"]=="planned" and not record.get("job_id")
assert submit_allowed({"status":"planned"})
assert not submit_allowed({"status":"pending","job_id":"test-existing"})
assert not submit_allowed({"status":"uncertain"})
with tempfile.TemporaryDirectory() as t:
    dest=Path(t)/"pack.zip"
    subprocess.run([sys.executable,str(root/"tools/build_gemini_skill.py"),"--output",str(dest),"--style","folk-horror-daylight-dread"],check=True,capture_output=True)
    with zipfile.ZipFile(dest) as z:
        assert z.namelist()==["SKILL.md","references/cinema-workflow.md"]
        entry=z.read("SKILL.md").decode()
        bundle=z.read("references/cinema-workflow.md").decode()
        assert entry.startswith("---\nname: agy-cinema-director\ndescription:") and "[cinema-workflow.md](references/cinema-workflow.md)" in entry
        assert "<!-- BEGIN START-HERE.md -->" in bundle and "<!-- BEGIN third-party/SOURCES.md -->" in bundle
        assert "Detailed style files included: 1 of 100" in bundle
        assert "<!-- BEGIN skills/production-orchestration-director/SKILL.md -->" in bundle
        assert sum(x.startswith("<!-- BEGIN ") and "/references/styles/" in x for x in bundle.splitlines())==1
        assert all(info.file_size<10_000_000 for info in z.infolist())
print("PASS: upstream notices, retained-frame vs raw-tail, reference authority, duplicate-job guard and Gemini text-only package structure.")
