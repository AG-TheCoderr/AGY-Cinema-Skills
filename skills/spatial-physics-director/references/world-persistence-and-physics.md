# World persistence and physical causality

## 1. World manifest before shot design
Create one scene-space ledger in meters or explicit units (default +Y up, convention stated). Define room/stage bounds, floor/support planes, entrances/exits, static structures and depth layers, relevant occluding volumes, camera paths, time and world laws. Reference-backed observed surfaces are distinct from unobserved regions; do not assert unknown hidden content as a fact. For a fictional set, design any required unseen extension before generation and keep it locked thereafter; for supplied real reference footage, request more coverage or label inference rather than fabricate actual geometry.

Entity fields:
- Persistent entity ID and type; stable identity revision/model/material/size, and source/reference if available.
- World position (XYZ), orientation/facing, scale, velocity/active motion, allowed articulation, support/contact state.
- Parent or attachment ID, local transform and attachment onset/release time.
- Existence state (exists, retired through documented event, planned but not introduced); visibility state per camera (visible, partially occluded, occluded, offscreen, unknown). These are distinct. Never assign multiple independent bodies one ID.
- Semantic state (intact, open/closed, wet, damaged, held, illuminated, active effect phase) and event history.
- If an entity enters, appears, transforms, fragments, disappears or leaves, record cause, location/time and successor IDs where meaningful.

A nearby object that was established on a table remains there when the camera cuts away, unless a causal event moves it. A door opening can unveil pre-established hallway, not conjure furniture already contradicting the layout. A passerby can enter the frame along a plausible route from established space, not materialize in the center. If original reference gives no view of a hallway, it is unknown until explicitly designed or observed. Visibility changes alone cannot create or delete an entity.

## 2. Hard rules table

| Invariant | Prohibited failure | Correct condition |
|---|---|---|
| Existence persistence | Pop-in from nowhere, duplicated prop, vanishing background character | Stable identity exists until logged causal change; offscreen persists |
| World position | Object appears at distant location on cut | Continuous path or declared time jump with credible destination |
| Camera independence | Subject jumps sides in world while camera orbits | Projection changes screen location, actual XYZ/facing preserved |
| Occlusion/depth | Hidden object drawn in front of opaque wall; object suddenly gone | Same geometry and visibility derived from relative depth, orientation, camera ray |
| Support/gravity | Unsupported ordinary object floats; foot sinks | Appropriate support, suspension or gravity-driven motion with stable contact |
| Inertia | Instant direction reversal with no cause | Continuous motion or a visible force/contact/motivated stop; plausible acceleration |
| Contact/nonpenetration | Hand passes through solid mug, foot goes through floor | Valid contact geometry or clearance; compliant deformation only if appropriate |
| Attachment | Tool/mug slides out of grip, jumps hand without transfer | Parent/local relation remains stable while held; attach/release event |
| Materials | Cloth becomes rigid randomly, solid/liquid switch uncaused | Material-specific deformation, plausible rigidity, elasticity/fluid flow |
| Effect lifetime | Smoke/particles teleport, restart on every cut | World anchor, phase/time, motion, decay and residuals inherited |
| Conservation/scale | Water multiplies without source, identical object grows on camera change | Plausible source/sink, transfer/splitting event, stable units and relative scale |
| Chronology | Future change before cause, time resets at cut | Common world clock, documented ellipsis/replay/flashback, correct state history |

For ordinary real-world scenes, these are pass/fail rules, not preferences. A style profile cannot override a physical constraint by accident. An expressly fantastical event may create a different law only if specified consistently, with its own cause/state/limits; mark deviation as intentional. Fictional staging and nonphysical graphical overlays belong to their declared layers and need not be treated as matter in the world.

## 3. Physically grounded motion
Use normal terrestrial downward gravity for unsupported ordinary mass unless another environment explicitly exists; reconcile floor, support, suspension, buoyancy or contact. No need to assume exact gravity/drag/friction coefficients if not known. Motion starts/stops/changes direction due to plausible forces or interactions, not unexplained interpolation. Maintain mass/volume and scale where appropriate, grounded center of mass/footing with support and believable acceleration/deceleration, momentum exchange at documented contact, and material-dependent deformation/damping. Static objects stay stable unless a force/event changes them.

- Held tools/cups/accessories: position from parent pose × local attachment; grip remains aligned; release changes support and velocity through a logged event.
- Solid bodies: don't pass through one another or the floor. A contact and compliant deformation may overlap in display approximation, but avoid visible impossible intersections. Collision response should correspond to the depicted approach and material.
- Fluid/particles: source, direction, flow or emission, terrain/container boundaries, dissipation/sink; no magically replenished liquid or new plume on cut. Cloth/hair: anchors, weight, delay, contact and damping where relevant.
- Reflections/shadows/lighting: plausible light sources, surface orientation and camera view; mirror reflections are projected existing entities, not independent duplicate objects. Don't change lamp placement or daylight direction merely because camera moved.
- Animation timing: on twos/threes, smear or hold may alter sampled poses; preserve the underlying action's causal path, contact event and world state. Don't infer collision from a skipped frame alone. If retime changes presentation duration, independently map timestamps and audio/effects.

For difficult dynamics use verified engine/solver and parameters if available. An approximate plan is not a verified numerical simulation; do not claim force magnitudes, measured depth, collision accuracy or renderer controls without supporting evidence. This is general cinematic physics, not technical advice for real weapons or harm.

## 4. Generation and repair workflow
1. Before generating any shot, assemble manifest and blockout, camera coverage and known versus unknown regions. Choose only objects needed for story/ambience and maintain their IDs.
2. Build shot-specific view list from world state; include relevant offscreen actors/props in handoff, but prompt only expected visible action. Establish offscreen movement/time when it matters. An unrequested background generator detail inconsistent with locked layout is not automatically canon.
3. Pass actual reference frames, layout/depth/pose or camera controls when supported. Text-only instructions are constraints, not guarantees that a generator can enforce 3D. Never invent controls or claim exact simulation. Keep manageable clips and locations.
4. Inspect start/mid/end frames and contiguous cuts; compare known landmarks, occlusion, entity count, path, attachment and cause. If one entity pops in/duplicates or intersects, revise the plan or regenerate just the affected segment with anchored refs; if the available tool cannot fix it, report failure rather than disguising it via arbitrary blur, crop or jump cut. Preserve user-provided source media.
5. Reconstruct outgoing state from observed footage where possible and compare proposed next shot. An unexpected inconsistency does not become a new canon silently. Use explicit intentional cuts/reveals/ellipses only where narratively valid.

## 5. Small validation scenarios (fictional)
- Table + mug + pillar: Shot 1 shows mug at (1,0.8,2). Shot 2 pans away; mug is offscreen but exists unchanged. Shot 3 trucks around pillar and reveals it at same position; no arbitrary second mug. A fixed position pan cannot unblock a ray through an opaque pillar.
- A character picks up the mug: at contact, attachment begins; mug leaves table with hand, doesn't slide or float. Release is logged, then downward motion and support/collision; no instant unexplained stop.
- A door opens: behind it a previously designed hallway is revealed; an unestablished new doorway/person is rejected unless intentionally added to manifest before shot. A visitor enters via that hallway along a visible or established route rather than pop-in.
- A lantern emits fantasy-colored motes as a selected stylized effect: emitter and particle age remain at same location across a camera cut; glow continues until decay; any alternative physics is expressly declared.
- A camera cuts from front to side of a rolling ball: same world path through cut, consistent relative positions, different screen projection; contact and sound event once.

For actual media compare decoded clips and visible state, not only a shot plan. Mark all assertions pass/revise/unverified. A hard rule in a skill cannot guarantee model compliance; verification gate must reject detected breaks.

### Real failure pattern: umbrella duplicates or changes state on a cut
A raised, open umbrella is established as UMB-01 attached to CHAR-01's hand. Record count=1, canopy state=open, handle attachment, local grip transform, world canopy height/orientation, holder ID, material and relative position. Camera may see different sides or occlude it; **never create a second lowered, folded umbrella or change its articulation/height without a dated state transition**. If the story requires lowering and folding, plan one continuous movement and visible mechanism/state change using the same ID; if explicitly offscreen/time-jumped, record the cause/time and resulting state. One umbrella does not automatically become two or move from the hand just because the generator sees another view. Use a consistent prop turn-around/reference, current-state reference frame and known hand anchor when available. Short prompt lock: "one UMB-01; open canopy, held overhead by CHAR-01, same grip and world relation through cut; no new or folded umbrella." At the next observed clip, count instances and compare state, holder, attachment and height before accepting; if an extra or folded one appears, reject and regenerate affected segment with the locked prop/reference. Do not simply erase it while losing the original. This is a concrete generated-video failure test, not a guarantee of adherence.
