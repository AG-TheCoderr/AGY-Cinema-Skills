---
name: spatial-physics-director
description: "Enforce persistent spatial reality, physically causal object lifecycles, real-world gravity, momentum and contact, occlusion, camera reveal logic and strict no-pop-in continuity."
---
# Spatial Physics Director

## Hard world-state contract
Default to a physically plausible real world. A visible scene comes from one persistent world-state ledger, not a newly invented layout per generated frame. Offscreen and occluded objects persist; camera visibility is not existence. Do not invent additional scenery, props, people or effects after establishing a scene merely to fill the frame. An explicitly specified fictional world may have declared alternative laws, but those rules remain fixed and causal; no unrequested fantasy physics.

**No uncaused appearance, disappearance, duplication, identity swap, spatial teleportation, interpenetration or unexplained state change.** Reject or revise any planned shot that violates these constraints. If a generated clip violates them, mark it failed or unverified and repair/regenerate the affected segment where the authorized tool supports it. A prompt is not a physics simulator.

**Mandatory Step 0:** load [scene manifest and causal events](references/scene-manifest-and-causal-events.md) before shot planning. Assign scene-local IDs and persistent recurring identities, pre-register future objects, and allow state changes only via a recorded causal event or ongoing process. Read [world persistence and physical causality](references/world-persistence-and-physics.md). Use with continuity director (cross-cut handoff), action and frame animation (movement), living environment (peripheral actors), camera (visibility), VFX (effects and residuals), editing/stitching (time maps).

## Process
1. **Establish:** fix world units, axes, scale, spatial bounds/floor/walls, actual reference regions, persistent entities and prop IDs, origin and starting location/pose, materials/collision volumes, attachments, initial motion, visibility, lighting/environment and relevant world laws. Unknown or out-of-view space is not automatically empty or filled; mark unestablished areas. Plan original fictional details before revealing them, not retrospectively.
2. **Evolve:** each entity persists across frames and shots with a causal state transition (move, enter through known boundary, leave, attach/detach, become occluded, physically transform, dissipate or explicitly advance in time). No entity is deleted just because the camera cannot see it. Log transformation/retirement and successor IDs. Do not duplicate an active object.
3. **Constrain:** require plausible trajectories, gravity/support, balance, inertia, contact and collision, attachment coherence, material response and scale. No unexplained levitation, instantaneous flips, sinking through solids, impossible weight, uncaused fluid or effect. Distinguish intentional stylized animation cadence from impossible world motion. Do not invent numerical physical data when parameters are unknown.
4. **Project:** camera/view/framing can reveal or conceal existing entities, change apparent direction/size, and shift focus/exposure; it cannot modify objects' world positions, shape, count, orientation, attachment or history. Known foreground occlusion remains correct; a fixed-position pan cannot make a truly blocked object visible. If a shot needs unseen space, define it consistently before expanding the camera coverage.
5. **Hand off:** use exact ending world state/time as next continuous shot start; for a time jump give elapsed time/cause and resulting states. Keep entity IDs, locations, velocities, support/attachments, active effect lifetimes and ambient motion. Remap presentation time without silently changing story time.
6. **Gate:** audit identity/existence, conservation, positions, contact and material response at start, intermediate and end; check actual decoded frames/cuts when available. Keep known facts separate from planned/inferred and unverified geometry. A failed or missing state is not a pass; resolve it before delivery or clearly flag the limitation.

Deliver a shared world-state manifest, per-shot visibility/state list, causal event log, physics constraints, camera/world handoff and pass/revise/unverified findings. Use brief relevant constraints in generator prompts, not an indiscriminate wall of rules.
