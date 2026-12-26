---
name: vfx-effects-director
description: "Design synchronized visual effects and particles with causal triggers, charge, hold, burst, travel, decay, compositing, occlusion and persistent timing."
---
# VFX & Particle Effects Director

Effects should communicate cause/consequence, atmosphere, transformation, attention or graphic rhythm, not decorate every action. Work from action, world, camera, color and edit ledgers. Read [particle cue design](references/particle-cue-design.md).

1. Assign effect ID; cause, narrative function, affected object, anchor/local or world coordinate, scale, visibility and style.
2. Define lifecycle (only applicable phases): preparation, charge, hold, release/burst, travel/propagation, decay, residual. Bind peak to intended visible event and synchronize a distinct audio cue.
3. Define emitter, emission/appearance/motion/lifetime/trail behavior, curves, depth/occlusion and lighting. Specify separate controls only for supported engines; text-only generators receive observable chronological direction.
4. Composite with depth, alpha convention and intentional layer order. Separate actual light interaction from emissive appearance. Never add screen effects or camera shake automatically.
5. Across a cut, preserve simulation time, anchor, phase, released particle world motion, residuals, light and audio tails; restart only on an explicit narrative event. Retiming requires cue remapping.
6. Inspect actual frames/decoded clip if available, checking phase order, spatial anchor, motion, occlusion, color, edge artifacts, readability and actual performance where relevant. Mark absent engine capabilities or unverified state.

Return effect contract, timed cues, layers, negative constraints, continuity handoff and verified/unverified status. Effects are not an excuse to obscure subject identity or action causality.
