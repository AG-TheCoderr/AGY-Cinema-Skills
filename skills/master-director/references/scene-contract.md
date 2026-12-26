# Common scene and shot contract
Use one shared ledger across stages. Units: meters (or stated scene units), seconds; right-handed world +Y up, character forward vector explicit; screen origin top-left with normalized coordinates. World coordinates are not screen coordinates.

Scene: ID, intent, location/world map, chronology, style profile, aspect ratio, duration, entity IDs and reference assets.
Entity: persistent entity_id, identity_revision, personality_revision, actual reference IDs, canonical appearance/history/locked facts, state-variable wardrobe/props, position XYZ, facing unit vector, pose, emotional state, known facts/beliefs, current goal, relationship state, and causal change history. Keep full bibles once, reference revisions per shot.
Beat: timestamp range, initiator, receiver, action path with start/end XYZ, contact/avoidance, reaction and consequence, ambient changes.
Shot: ID, timestamp range, camera start/end position and aim/vector, lens or FOV with axis and active aspect/sensor assumption, framing, focus target/rack schedule, primary/secondary/tertiary subjects, screen positions, light, path/easing, cut reason.
Audio cue: ID, start/end, role, speaker ID or null, exact spoken text or sound description, delivery/language, distance, lip-sync entity ID or null.
Temporal beat: ID, narrative purpose, output interval/fps, associated entity/shot, world-event interval and source interval or time map, local speed curve, pose cadence and per-layer holds/smears/intentional skips; remapped dialogue/lip sync, audio, effects and contact cues. Distinguish planned visual cadence from measured output timestamps. Preserve intentional holds when stitching.
Grade: look ID, lighting anchor, source/working/output encoding or unknown, tone/palette, locked colors, intentional shot deviation and tracking/mask constraints; grade intent planned before generation and actual matching checked after assembly.
VFX cue: ID, cause, anchor and coordinate space, phase ranges, release frame, emission/trail/light state, depth/occlusion, residuals, associated audio cue IDs, supported controls and verified/unverified status.
Clip assembly: source IDs, actual presentation timestamps or declared rational frame rate, half-open retained/removed intervals, destination intervals, overlap evidence, visual/audio transitions, EDL confidence and proposed/measured/rendered/reviewed status. Re-map all downstream cue times on trim, transitions or retiming.
Handoff: last world state, next first state, intentional time jump if any, active motion/velocity, identity/personality revisions, prop and wardrobe state, knowledge/relationship/emotional carryover, grade anchors, VFX phase and residuals, audio tails.
Coverage: stage, file actually loaded (or unavailable), outcome, status pass/revise/N/A, unresolved issue.

For each shot include a compact generator prompt using positive action order, viewpoint and key constraints. For untrusted or unavailable controls, do not invent filenames, parameter names or reference URLs. Record exact times only when useful; distinguish planned from measured timestamps.
