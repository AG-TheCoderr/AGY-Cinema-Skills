---
name: continuity-director
description: "Coordinate shot-to-shot spatial and temporal continuity, shared world coordinates, camera changes, object paths, gaze and character state."
---
# Continuity Director

Read [continuity guide](references/continuity-director.md). Establish a world map and persistent entity IDs; define +Y up and coordinate convention. Preserve positions, orientation, movement path, time, knowledge, held objects and action state; a cut changes camera not reality. Screen direction derives from projection and can change with viewpoint. For each cut check inherited end/start state, trajectory, eyelines, timeline, contact and reactions, and explicit axis changes. Use reference stills for appearance and spatial controls for layout when supported. Review produced clips if available; report uncertainties rather than claiming text guarantees continuity.

Use [Spatial Physics Director](../spatial-physics-director/SKILL.md) to explicitly distinguish persistent world existence from visibility, verify causal object lifecycles and reject unexplained changes or physics violations.
