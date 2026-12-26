# Common scene and shot contract
Use one shared ledger across stages. Units: meters (or stated scene units), seconds; right-handed world +Y up, character forward vector explicit; screen origin top-left with normalized coordinates. World coordinates are not screen coordinates.

Scene: ID, intent, location/world map, chronology, style profile, aspect ratio, duration, entity IDs and reference assets.
Entity: position XYZ, facing unit vector, pose, physical/emotional state, props, knowledge and goal.
Beat: timestamp range, initiator, receiver, action path with start/end XYZ, contact/avoidance, reaction and consequence, ambient changes.
Shot: ID, timestamp range, camera start/end position and aim/vector, lens or FOV, framing, focus target/rack schedule, primary/secondary/tertiary subjects, screen positions, light, path/easing, cut reason.
Audio cue: ID, start/end, role, speaker ID or null, exact spoken text or sound description, delivery/language, distance, lip-sync entity ID or null.
Handoff: last world state, next first state, intentional time jump if any, active motion/velocity, prop and wardrobe state, emotional carryover and audio tails.
Coverage: stage, file actually loaded (or unavailable), outcome, status pass/revise/N/A, unresolved issue.

For each shot include a compact generator prompt using positive action order, viewpoint and key constraints. For untrusted or unavailable controls, do not invent filenames, parameter names or reference URLs. Record exact times only when useful; distinguish planned from measured timestamps.
