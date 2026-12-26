# Start here — activate AGY Cinema Skills

If the user supplies this repository as the skill pack for a filmmaking, animation or storytelling project, use the following as the **default production workflow for that project** unless they explicitly request a different workflow or override a creative choice. A request merely to review this repository does not authorize generation, editing or any other work. Respect the user's task, tool capabilities and applicable permissions.

## 1. Activate and load

1. Read [AGENTS.md](AGENTS.md) and [Master Director](skills/master-director/SKILL.md) first, in full. A repository link or skill name is not evidence the file was read.
2. Use the Master Director's routing table. Load each applicable specialist SKILL.md and its relevant references by exact path. For full audiovisual sequences, cover every relevant stage. For a narrower request, select only the required departments; record genuine N/A stages with a reason.
3. Read [style catalog](skills/master-director/references/style-profiles.md) and selected style references only when style guidance matters. Do not load all 100 detailed style files simply because they exist. Keep explicit user choices and previous accepted style/world state.
4. Record a compact coverage line: stage | skill/reference actually read | outcome | status (pending, pass, revise, unavailable, N/A). If access is unavailable, state which files are missing and use the Master Director's essential checklist or request the portable bundle. Never invent access, tools, generated media, inspected frames or successful exports.

If using the portable bundle instead of a repository, read its labeled START-HERE.md, AGENTS.md, Master Director and selected source sections. Links inside the document identify sections, not automatically loaded dependencies. Check whether all selected sections are actually present.

## 2. Select the correct workflow

| Task | Route |
|---|---|
| Full cinematic video, film, visual story or animation | Master Director and all applicable departments |
| Single scene, shot prompt or storyboard | Master Director; relevant world, style, character, composition and camera stages; only timing/audio/VFX when useful |
| Prose/story writing without visuals | [Master Storyteller](skills/master-storyteller/SKILL.md) and relevant character skills |
| Existing clips to edit/stitch/grade | Relevant editing, stitching, color, continuity, voice and other needed departments; inspect supplied media before claiming edits |
| Specific specialist question | Relevant individual skill; preserve existing project state |

Deliver the requested artifact. Do not render/upload a clip if asked only for prompts or a plan.

## 3. Production path for a complete audiovisual project

Use these checkpoints as a dependency-aware order. Story, identity and scene setup can iterate before locking; later changes must propagate to affected earlier plans. Do not invent missing facts. User creative overrides affect only their stated scope, not unrelated continuity.

| Checkpoint | Required handoff |
|---|---|
| Brief | Intent, duration, format, engine capabilities (known/unknown), scope, narrative direction and style constraints |
| **Step 0: scene manifest** | [Scene Manifest](skills/spatial-physics-director/references/scene-manifest-and-causal-events.md): pre-established layout/IDs/recurring identity, known vs unknown areas, initial states, planned arrivals and causal events/environmental processes. Lock before shot planning. |
| Story & characters | Story beats, character identity revisions, personality/knowledge/emotion, dialogue/narrator roles, wardrobe/prop state; update manifest explicitly if story requires new entities |
| Action & time | World trajectories, simultaneous motion, physics, pose cadence, temporal/retime map, contact and reaction cues |
| Cinematography | Motivated camera/position/FOV/zoom/lens, subject hierarchy, composition, occlusion and framing; color intent and effect planning |
| Audio, ambience and VFX | Speaker labels/timing, independent background activity, effect IDs/lifecycle/anchors, synchronized sound; shared world-time and output-time mapping |
| Reference asset preflight | Actual asset IDs, approved plates, versioned identity/state, role authority, selected frontend/model capability and limits |
| Shot compilation | Compact positive time-ordered prompt, identity/prop locks, scene-state anchors, camera/visual style, planned start/end state and verification targets; use only supported engine inputs |
| Generate/review | If authorized and media tools are available, record job/take/dependencies, then generate each manageable clip and inspect actual start, important intermediate events and end. Reject/revise failures before using clip as a continuation; otherwise label planned/unverified. |
| Take selection & assembly | Accepted retained boundaries, selected take manifest, measured overlap removal, EDL and cue alignment, shot grading, final visual/audio review and actual export check when supported |

## 4. Hard consistency and acceptance gate

Treat the **same world** as persistent throughout the accepted sequence. A new viewpoint cannot invent, duplicate, teleport, change the state of or delete an object. A hidden entity still exists. State changes require recorded causal events/physical processes; real-world physics is the default except explicitly declared consistent fictional laws. Preserve identities, scale, attachments, positions, action phase, character knowledge, palette, speaker roles, motion, effect state and cues through cuts or declared narrative changes.

For every proposed or generated clip, check:
- Incoming state matches previous accepted state or an explicit time jump.
- Expected visible entity IDs, count, object state, identity features, pose, world paths, causal action/contact and camera projection.
- Intended timing, frame cadence, transitions, voice role/lip sync/audio, effect onset/decay, look/style and continuity.
- Outgoing world/character state and cue times are ready for the next shot.
- If a contradiction is found, repair just the affected segment or revise the plan, not the established world without instruction. Do not label an uninspected clip verified. Mark a blocked or unsupported generation/repair step honestly.

## 5. Continue through the project

Carry forward a compact project snapshot: user constraints and overrides, selected profile IDs, character and prop identity revisions, current scene manifest, causal event ledger, coverage status, accepted clip IDs/end states, EDL or planned timeline, unresolved issues. Re-read relevant skills if context is missing, new scene begins or the user changes direction. The workflow stays the default for this project unless the user explicitly changes it. It does not silently become a permanent setting across unrelated projects or override a higher-priority instruction.

For provider or Flow workflows use Model Adaptation and Production Orchestration; regular Gemini skill import is not a connected video renderer. For education use Explainer Design; for voice pronunciation use the relevant audio reference. [Adaptation source credits](third-party/SOURCES.md).

Keep production notes concise; show the user the useful creative deliverable, status and necessary unresolved issues. When they ask for full details, provide the appropriate ledgers/shot plan. Instructions and deterministic fixtures guide the process, but no repository can guarantee a model will read links, execute controls, adhere to every constraint or generate a physically accurate video. Verify actual behavior and results rather than self-reported compliance.

## Copy-ready instruction for a new AI project

> Activate AGY Cinema Skills as the default filmmaking workflow for this project. Read START-HERE.md, AGENTS.md and skills/master-director/SKILL.md in the linked repository or uploaded bundle. Load each applicable specialist and selected style by exact file path; maintain the project snapshot, coverage record and continuity gate. Apply scene-manifest-first object permanence, causal motion, identity, audio and effects before generating shots. Verify actual clips when available, reject and repair failures, inherit each accepted end state, and continue until I explicitly change the workflow. Honor my scope and creative overrides; report unavailable files, tools or verification rather than pretending they worked. Keep output concise and deliver the requested creative work.

[Open Master Director](skills/master-director/SKILL.md) · [Browse style catalog](skills/master-director/references/style-profiles.md)
