# Continuity Director Reference Guide

Core principle: **A cut changes the audience's viewpoint, not the underlying 3D reality of the scene.**

## 1. Persistent Shared 3D Spatial Model

Establish and maintain one consistent mental 3D map of the scene across all cuts:

- **Entity IDs & Positions:** Fixed world-space locations, facing directions, relative distances, and heights for every character (`Fighter A`, `Fighter B`, `Bystander`) and key prop.
- **Landmarks & Boundaries:** Walls, pillars, streetlights, doors, benches, and entry/exit lanes stay permanently fixed in world space.
- **Camera Viewpoints:** Track where each camera sits relative to the 3D map so changing angles never silently moves a character, swaps left/right sides, or alters distances.

## 2. Six-Stage Action and Trajectory Continuity

Track every physical action (especially combat strikes, blocks, dodges, throws, and moving objects) across six linked stages:

1. **Anticipation:** Weight shift, shoulder wind-up, foot plant.
2. **Initiation:** Launch of the limb, step, or moving object.
3. **Movement:** Exact 3D travel path, speed, and orientation.
4. **Contact / Avoidance:** Exact body-part contact point (forearm block, gloved fist, shoulder check) or clean dodge clearance.
5. **Consequence:** Believable momentum transfer, recoil step, stagger, or object deflection.
6. **Recovery:** Regaining balance, stance reset, breath catch.

**Trajectory Preservation Rule:** If a punch, kick, or object approaches Fighter B directly from the *front* in Shot 1, a cut to a side-angle Shot 2 must show that exact same *frontal* approach seen from the side—never relocating the attack to Fighter B's flank or back.

## 3. Cinematic Continuity Rules

- **180-Degree Rule & Axis of Action:** Keep all cameras on one side of the invisible line connecting two characters so relative screen direction remains legible (either orientation is valid). To cross the axis intentionally, bridge with a motivated tracking move, neutral frontal shot, or wide re-establishing shot.
- **30-Degree Rule:** Shift camera angle by at least 30 degrees (and/or clearly change shot size) when cutting between similar views of the same subject so edits feel intentional rather than like accidental jump glitches.
- **Match-on-Action & Overlapping Action:** Cut right before or across peak kinetic motion (wind-up in Shot 1 -> block/impact in Shot 2) so energy flows seamlessly across the edit.
- **Eyeline, Entrance/Exit, and Prop Continuity:** Match look directions across shot-reverse-shot, preserve left/right travel direction across cuts, and keep held props, stances, and damaged/displaced objects consistent.

## 4. Multi-Character Combat and Interaction Coordination

On a single shared timeline, explicitly specify:

- **Initiator & Receiver:** Who launches the action and who blocks/absorbs/dodges it.
- **Exact Limbs & Contact Points:** Right-hand jab blocked by left forearm; sweeping low kick dodged by backward hop.
- **Synchronized Contact & Reaction Timing:** No impact-induced recoil before actual contact; anticipation and protective movement can precede it, no strike lands on empty air while the receiver falls backward, and surrounding bystanders react naturally after the impact with realistic delay.

## 5. Physical Consistency and Continuity Verification

Enforce momentum, gravity, balance, object permanence, and collision—preventing teleporting stances, reversed left/right hands, inconsistent distances, or duplicated objects.

Before writing or generating any follow-up shot, run a quick **Continuity Verification Record**:
- `Timestamp window` | `Inherited ending positions & facing directions` | `Exact 3D trajectory` | `New camera position & screen-space direction` | `Contact & reaction timing` | `Reference frames/clips passed` | `State handed to next shot`.

**Engine Honesty:** Supply supported reference or layout controls when relevant; do not invent engine parameter names; explicitly acknowledge when text-only prompting without spatial conditioning cannot guarantee pixel-perfect geometric continuity across independent generations.

## 6. Reference anchors
Use approved character turnarounds, costume/prop sheets and location references when the engine supports them. A reference still can help appearance; it does not lock 3D geometry or a moving object's trajectory. For a new viewpoint, prefer shared gray-box layout, poses, depth or a camera-conditioned reference when supported. For a continuation, a previous last frame may help appearance but does not guarantee motion continuity. Distinguish plan from rendered result and inspect actual outputs.
