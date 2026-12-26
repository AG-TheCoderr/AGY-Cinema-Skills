# Pose choreography and exposure sheets

## 1. Choose a visual cadence, not just a number
24fps can contain 24 distinct images per second and still appear smooth. A visible frame-by-frame style comes from intentional discrete **pose changes**, not playback lag. At 24fps, on ones = new pose opportunity each frame, twos = each drawing held for two frames (12 poses per second), threes = held three (8). Mix for the scene; do not make all layers identical. Hand-drawn anime, cel, clay, low-poly game stylization and other media have different appropriate exposure and material rules. For live-action/photoreal, stepped cadence is an explicit treatment, not the default.

| Layer | Possible cadence | Reason |
|---|---|---|
| Main body on ordinary beats | Twos/mixed holds | Clear silhouette and expressive readable key poses |
| Fast limb, precise contact, eyes/mouth | Selective ones | Important arcs and timing readable; no blanket 12fps lips |
| Hair, fabric, accessories | Offset holds and follow-through | Inertia and overlapping action suggest mass without liquid morph |
| Camera | Usually ones unless aesthetic explicitly wants stepped camera | Stable viewpoint and intentional parallax |
| Background life | Independent twos/ones/slow cycles | Wind, foliage and peripheral characters remain alive while subject holds |
| Effects or graphics | Independent cadence scoped to event | Clear burst/decay and screen-space text readability at delivery rate |

No universally right schedule. A held drawing may remain identical, or a held base pose may coexist with changing pupils/mouth, shadow, or camera. Label each layer's intent. If all layers intentionally step together, preserve it instead of calling it lag. Fluttering textures are not the same as authored motion.

## 2. Build dynamic realism pose-by-pose
1. Plan story intent, staging, world path and actual timing with temporal/action directors. Establish important contacts, feet, object positions and identity anchors; use consistent proportions/scale and light.
2. Block strongest storytelling poses first (start, anticipation, extreme/action, contact, recovery, next stable state). Make silhouettes readable at likely framing. Preserve weight: support foot/hand, center of mass over support or justified dynamic momentum, pelvis/torso rotation, joints and gaze. Avoid arm-only motion if weight shift is needed.
3. Add purposeful breakdowns between keys: change path, orientation, line of action, weight transfer and hand/eye tracking. Hands move along a plausible arc; contacts have correct onset, pressure/grip and release. For stylized squash/stretch conserve recognizable volume and identity unless deliberate transformation. A smear is a designed brief speed impression, not a permanent morph.
4. Space poses: closer increments near starts/stops for easing and acceleration; larger increments around speed peak. Position change between held drawings is authored; duration still comes from exposure count. Use intentional timing variation, not linear interpolation of unrelated images. A sudden movement needs visible preparation or narrative surprise and credible consequence. A heavy object may require slower start, larger body effort and settle; a light object can respond more quickly.
5. Overlap independent parts: eyes may acquire target, head follows, torso/hip responds, hand swings, hair/cloth lags and settles with decreasing oscillation. For fear/joy/conflict use believable small cues from acting director, no mandated exaggerated reaction. Hold state without freezing every peripheral layer. Use asymmetry and tiny shifting weight only where appropriate, not random per-frame jitter.
6. Maintain contact invariants: planted feet stay anchored while root moves, hands contact object surface until release, objects follow the grip after pickup, clothing attachments are stable. Motion blur/smear should preserve path and direction. Camera perspective changes apparent image position but not actual world path.

## 3. Example: 24-frame exposure chart, 1 second at 24fps
A character notices and lifts a light mug from a table. This is an illustrative stylized beat, not a universal speed. Frames are zero-based [start,end), pose IDs identify intended authored drawings. Keep camera at steady three-quarter angle, mug position constant until lift, lighting consistent.

| Frames | Main pose/exposure | Motion/secondary notes |
|---|---|---|
| [0,4) | P0 observe/hold | Eyes acquire mug, breath/steam independent |
| [4,6) | P1 anticipate | Torso inclines, shoulder prepares, planted feet remain |
| [6,8) | P2 reach | Hand follows arc toward handle, sleeve follows |
| [8,10) | P3 contact | Fingers wrap; mug still on table |
| [10,11) | P4 lift begins | Hand and mug start moving together |
| [11,12) | P5 | Small lift increment, upward acceleration |
| [12,13) | P6 | Larger increment, elbow/torso coordinate |
| [13,14) | P7 | Near peak travel, cloth delayed |
| [14,16) | P8 raised | Slow toward desired height, maintain grip |
| [16,18) | P9 settle | Smaller increment, weight adjusts |
| [18,21) | P10 recovery | Tiny torso/sleeve follow-through |
| [21,24) | P11 hold | Stable mug grip; soft breath and steam continue |

12 intended primary poses over 24 output frames, with mixed 4/2/1/3-frame exposures. The character does not have to be photographed or generated at 12fps. Camera and steam can have distinct updates every output frame. If dialogue is present, mark mouth/voice timing separately and ensure correct lip-sync. For a stronger authored look, reduce or hold secondary drawing cadence selectively, rather than globally skipping source footage. For dynamic weight, adjust spacing and timing, not random shakes.

## 4. Production methods (choose only available)
- Hand-drawn/cel: layout, model sheet/reference, key drawings, breakdowns, clean-up, color, exposure sheet. Keep line thickness, proportions, silhouette and screen positions consistent; optional intentional line boil must not erase identity.
- 3D rigs: key poses with root/IK/contact constraints; stepped interpolation or sample animation by layer at specified pose times. Camera can remain smooth; avoid automatic tween/smoothing between held output poses. Inspect mesh/cloth and contact.
- Generated images/video: lock actual reference assets and identity, world layout and motion timeline; provide ordered key poses or reference frames where supported, then generate short shot with explicit "held drawings, quick clear silhouette change, no buttery interpolation" visual language. An image sequence made independently may drift or flicker: compare the actual frames, edges, clothing, character proportions and position; repair offending poses or regenerate consistent chunk if supported. Do not assume a text prompt guarantees exposure sheet compliance.
- Post processing of actual footage: if explicitly requested, use deliberate pose sampling/holds with exact timeline duration. Inspect fast contacts/readability and preserve existing audio time unless retimed separately. A frame-drop effect applied after rendering cannot fix badly designed poses or create realistic weight by itself. No automatic interpolation across cuts.

## 5. Verification
For each layer inspect exposure coverage, pose IDs and exact range boundaries. Inspect matching source/end states across shots. Verify planted contacts, recognizable face/body, movement arcs, weight transfer, spacing, recovery, follow-through, stable light/material, relative camera/actor timing and audio/FX cues. Play at delivery frame rate, then frame-step. Distinguish actual encoded frames from design exposure count and measured vs planned output. A 24-frame schedule with 12 posed drawings and coherent gravity/contact can be successful; 24 independent images with unintentional identity drift is not. A pass on the calendar/range check does not establish visual quality.
