# Parallel fight choreography

This is a fictional animation and camera design guide, not martial arts training. Treat all physical contact as virtual/staged action; describe visible story, motion and continuity instead of instructions for harming people or using real weapons. A clearly staged clash can be compelling without cruelty, injury or tactical detail.

## 1. Make simultaneous motion readable

The common AI failure is A performs a complete move, becomes statue, then B starts, with both resetting to identical idle poses. Replace it with parallel layers:
- A's independent intent, stance/frame state, locomotion, pose changes, active motion, follow-through and reaction.
- B's distinct active timeline: viewing and body shifts, contextual anticipation, independent movement, reaction and recovery.
- Scene environment/peripheral motion.
- Shared encounter events, prop attachments, effects and sound.
- Camera's independent viewpoint and timing.

Actors need not move nonstop. A motivated pause or deliberate freeze is meaningful; an unexplained waiting avatar is not. Ensure one character remains visibly alive during another's movement (gaze, breathing, weight, body/prop state or ongoing movement). Use visual overlap between anticipation, motion, reactions and recovery when the story and space permit. Simultaneous tracks do not mean both wildly moving in every frame. Distinct poses, personalities and goals help the audience read who is doing what.

## 2. Shape movement speed visually
Choose apparent movement timing by narrative intent, rig geometry, mass/inertia, scene distance and representation. The authoritative action path stays in world space. For animated fictional punch/kick/prop-swing gestures, use a clear setup and readable silhouette, faster mid-motion spacing, exact contact or near-miss phase and believable follow-through/settle. Do not prescribe actual fighting technique, universal real-world speeds or timings.

| Visual beat | Animation choice | Preserve |
|---|---|---|
| Tension / face-off | Subtle asynchronous gaze, weight change, prop idle movement | Distinct personalities, physical positions |
| Fast fictional hand/leg gesture | Strong readable start/end pose, selective ones or stylized smear mid-path | Limb identity, origin/destination, camera clearance |
| Large prop motion | Scale-appropriate spacing, apparent mass, start/stop inertia, readable full silhouette | Prop shape, hand attachment, direction |
| Visual clash / contact | One shared event on matching paths, short readable accent; optional recoil and VFX | Common contact position, one cue, persistent prop continuity |
| Avoidance / near miss | Clearly separate trajectories or explicit miss event | No contact sound/spark/recoil unless narratively supported |
| Recovery / regroup | Asymmetric follow-through, balance, breath and residual motion | No identical simultaneous idle-state reset |
| Dramatic reversal | A purposeful change in motion rhythm or camera angle that reveals new outcome | Established geometry and causal order |
| Multi-character sequence | Stagger focal actions, clear depth layers and secondary reaction tracks | Stable participant identities, avoid everyone moving identically |

Relative timing may change with style. Realistic film, animation on twos, stylized fantasy and a game cinematic do not require the same frame count, blur or pose cadence. A small acceleration can be stronger than a sped-up clip. Use slow motion/held contact only where it enhances the selected moment. Do not freeze or accelerate dialogue, cloth, dust and camera blindly. Use frame-animation director for pose spacing and contact invariants, temporal director for speed/retime, action-motion director for shared paths.

## 3. One contact event, two coordinated actors

Each event has a unique ID, world timestamp/frame, fictional actor and prop IDs, world positions/paths, visible contact point or clear miss, prior/outgoing animation states, declared motion direction, light/effect and audio IDs, and narrative consequence. For a clash, the visual endpoints agree at a single logical instant. Both relevant objects must be present and attached to their intended character. Contact cannot happen at two incompatible positions, or before either path arrives.

Distinguish anticipation (perceiving an incoming movement) from contact response (cause-driven recoil), an intentional miss from a hit, and a separate subsequent exchange from a replay. Match displacement and reaction direction to the fictional event or document explicit stylized physics. Keep recoil proportion, body balance, limb constraints and residual animation credible; avoid actors flying from negligible fictional touch unless chosen fantasy physics. Effects do not create additional physical events. One contact should not produce duplicated flashes, particles or audio in the next shot unless deliberately repeated in an edit.

Prop state: stable IDs, size, material, handedness and actual attachment throughout; track dropped, broken or transferred items only through documented narrative events. If obscured, inherit previous state rather than assume change. Enforce character appearance, clothes, physical proportions and positions through the shared identity and continuity contract.

## 4. Camera and generation continuity

Establish a wide/shared shot to read distance, facing, primary actors and geography. Closer shots can emphasize an expression, prop or event, but must not hide essential cause/effect. When camera changes from head-on to profile, derive screen travel from the **same world path**. Do not rotate the world movement to match screen direction or change actors' relative positions. Cross screen axis only intentionally with movement or re-establishing context. Track camera and actors separately, plan collision clearance, and keep the readable action inside crop; overhead, low and close angles are scene-dependent choices. Selective sharp motion silhouettes, controlled shake, whip pans and impact accents are optional; excessive cuts and blur can turn choreography into unreadable noise.

For video generation:
- Lock actual character/prop references, environment layout, style, look and scale. Define shared axes + positions, actor IDs and time-coded action beats. Do not invent seeds/references/control parameters.
- Prompt both characters' actions **in the same timeline**, e.g. "while A moves, B continues its own weight shift; they meet in one staged prop-contact event; both separate with visible follow-through." Do not ask for multiple incompatible actions in one indistinct 3-second clip.
- Plan manageable short exchanges; do not split at contact if the generator cannot preserve pose and effect state. A purposeful stable handoff may be stronger. Condition next clip on actual observed last frame when supported. Record incoming/outgoing pose, facing, location, velocity, contact IDs, prop state, emotion and VFX/audio tail. Compare source clip tails/heads; remove only accidental repeated material with stitching.
- Inspect generated frames for limb count/identity, prop attachment, world motion, repeated contact, inconsistent direction, penetrating silhouettes, teleporting and cue timing. Regenerate a single broken exchange or use a justified cut if needed; do not claim that text maps guarantee simulation. Don't use morphs or blur to hide real mismatches.

## 5. Example: fictional stylized prop exchange

At 24fps, two animated performers in a non-injurious staged prop sequence use 48 presentation frames. These timings are an illustrative **animation** cue sheet, not real-world combat timing.

| Interval | Performer A | Performer B | Shared event / camera |
|---|---|---|---|
| [0,8) | Alert pose, small weight change | Independent gaze and body shift | Wide establishes A/B and inert glowing props |
| [8,16) | Broad moving silhouette, prop follows assigned hand | Independent visible movement and pose transition | Both tracks active, same world geometry |
| [16,20) | Motion resolves at agreed fictional contact state | Prop meets same world point, then visible response | Event C1 at frame 18; single sound/visual accent |
| [20,30) | Moving recovery, expression remains tense | Offset recovery and continued small weight shift | Side view may cut at 23; carry pose, actual direction and residual FX |
| [30,40) | New story beat with forward motion | Shifts position concurrently | Distinct action C2 only if documented; no replay |
| [40,48) | Settles, breath/cloth continue | Settles at different cadence | Wide confirmation; no repeated C1 or teleport |

At the cut, world positions/velocities, prop IDs/attachments, pose phase and effect age continue. C1 can have anticipation sound earlier and a tail later; the main cue remains attached to the visible contact frame. No forced camera shake or loud effect on every pose. This is an example of shared clocks and different animation timing, not a template for physical combat.

## 6. Quality gates
- Check both performers have purposeful overlapping visible actions in dynamic intervals; purposeful stillness remains valid.
- Check every fictional contact/miss is a unique event; contact positions agree at its timestamp, effects and sounds occur once; anticipation versus recoil is causal.
- Check recognizable identity, anatomical consistency, stable prop ownership/attachment and camera crop. Verify world position and motion across each cut; state changes must be motivated.
- Check varied cadence, visually clear origin/contact/recovery, no arbitrary interpolation across cuts, no reset to idle every shot.
- Check visual and sound cues after any trim or retime, audio roles and dialogue remain coherent, intentional replay labeled.
- Actual render review at normal speed and frame-step for contact and seam; no claim of verified motion, game physics, audio or character consistency from planning alone.
