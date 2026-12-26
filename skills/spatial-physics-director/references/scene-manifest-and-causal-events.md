# Mandatory Scene Manifest (Step 0) and Causal Event Ledger

Before designing individual camera shots, read the story beat/outcome, existing reference and inherited state. Freeze an initial scene manifest describing the world required by that story, including planned future arrivals and causal events. The master may iterate the plan before generation, but changing the manifest must be explicit, not a silent consequence of a generated inconsistency. A camera or editor never creates story objects by reframing.

## Two-tier IDs: temporary scene allocation + persistent identity

- Assign a unique scene occurrence ID (S001, S002, etc.). Local object numbers may restart in each scene. Fully qualified local IDs are unique, for example S001.O003 and S002.O003. Reuse of O003 in S002 does not imply it is the same object.
- Use a stable persistent entity ID for anything carried, recurring, or important across scenes, e.g. CHAR-01, UMB-01. Map the local ID to persistent ID; the same physical object can receive a different local ID in a new scene while preserving its identity, history and last known state. If it is genuinely a different umbrella it has a different persistent ID. Within a scene never reuse an ID for a replacement entity. Record retired IDs and successor objects after transformation/splitting when needed.
- Register all meaningful visible objects and characters, their relevant subparts and attachments, ambient/peripheral elements, fixed geography and all future story objects. Avoid pointless per-leaf accounting: repeated non-interactive background details can be a spatially bounded group (e.g. FOLIAGE-01 with stable placement distribution/count/seed if available, wind process). Objects/people with an individual action, contact, narrative role or persistent identity require separate IDs. Grouping must not allow arbitrary new foreground objects.
- Distinguish existing/active, planned-but-not-yet-introduced, retired, and unknown/unobserved. Future planned objects are not visible or physically active until their introduction event and origin are reached. Existing offscreen or occluded objects remain active; visibility is derived from viewpoint, not existence. Unknown actual environment regions are explicitly unknown; only design original fictional extensions before use.

## Initial world manifest (compact table, JSON or other explicit record)

Each record can contain:
- scene_id, local_id, persistent_id (if recurring), category, name, identity_version, reference_id(s) actually available.
- existence status, initial world_position_xyz, orientation/facing, relative dimensions, scale, material/rig, initial velocity, support, parent_id/local attachment, articulation (open/closed etc.), physical/visual condition, lighting/visibility where relevant.
- mutable fields and locked fields; constraints (gravity, contact, collisions, attachment, permitted stylization), scheduled influences/process IDs and planned introduction/retirement events. Stable static surfaces and noninteractive groups need compact records. Camera is a separate entity/record, never the cause of world-object changes.
- provenance: observed/inherited, user-provided, planned fiction, or unknown. Keep actual unknowns unknown; don't invent documentation or measurements.

Establish world units, fixed axes, layout, entrances, supports, occlusion and environmental processes. The scene story proposes entities and possible actions; record them first. Story time and output time are separate; use world-event timestamps or intervals, then map to the shot/presentation frame range.

## State mutates only via authorized causal events or ongoing processes

Default **state persists**. A field doesn't change just because the generation model selects a different image, light angle, return shot or style. A registered event or continuous process must explain every meaningful change to position, orientation, articulation, support, existence, attachment, condition or appearance. Physical forces can be ongoing. Do not freeze a moving thing while waiting for a new event: if gravity/wind/momentum is already established and active, its causal state evolution is already authorized by the recorded process. Apply it continuously within its window, constraints and appropriate physical behavior. No need to write a new individual event for every frame of wind, walking, or falling.

Event/Process record:
- event_id, scene_id, affected local/persistent IDs, source (story beat/actor/contact/environment/physics), world-time start and end (or instant), type (introduce, move, rotate, attach, detach, open, close, transform, retire, ongoing motion/process).
- preconditions and starting state, allowed changed fields, origin/path or supported rule, expected end state and residuals. Record ambient influences explicitly: wind affects foliage/cloth, gravity affects unsupported matter, moving actor affects a held object via attachment. Do not let an influence change an unrelated field (wind bends leaves, it does not duplicate an umbrella).
- dependencies/order when events touch same property; resolve collisions/conflicting updates before continuing. No silent overwrite, invented force, new origin or ID reuse. Existing effects inherit ongoing lifetime and state.
- clip/shot IDs and presentation time derived from world clock when needed; plan/observed/verified status. Never claim actual simulation precision without the corresponding tool/evidence.

Apply ordered events/processes to initial manifest; record deltas rather than all unchanged fields on every frame. At any shot boundary, determine state at the boundary world time, not at a newly reset model default. View/framing/occlusion get computed separately from state. Reject planned changes with no matching registered event/process. If a new creative requirement genuinely introduces an object, explicitly revise the manifest and event log before regenerating relevant shots—no silent retroactive hallucination.

## Example: umbrella in a windy street
S001.O003 → UMB-01, one umbrella, canopy open, overhead, parent CHAR-01 hand, stable grip; initial local height and orientation locked unless movement affects them. S001.G001 foliage group has ongoing wind process affecting leaf sway, not object count. P001 wind: canopy cloth edges may flutter within open state; it cannot close the umbrella or create a second one. No close/lower event is planned.
- Camera close-up then profile: UMB-01 can be partly offscreen/occluded, remains open and attached overhead. A newly generated folded/lowered UMB-02 or changed UMB-01 state is a failed shot.
- If the story requires closing later, register E007 at world time t: same UMB-01 moves down with the holder's hand, articulation open→closed over a stated interval, grip retained unless explicitly changed. Apply only to that ID and permitted fields. Until then original state remains.
- Next scene S002.O003 can be a different object if not carried; if umbrella recurs as S002.O008, persistent identity UMB-01 maps to the new local ID and inherits latest known closed/open state, with any intervening change justified by recorded time jump/event.

## Mandatory handoff and quality gate

Each shot gets the same scene ID, relevant persistent/local IDs, expected shot-visible IDs, incoming/outgoing state delta, event/process IDs and ongoing times. For a real cut/clip inspect visible count, features, pose, orientation, attachment, state, path, causes, camera projection and output timing. Unknown offscreen state is not proof of deletion. Do not accept a shot that invents a new entity, silently alters a locked field, duplicates an ID, reveals unestablished actual-world geometry, or resets active motion. Repair/regenerate or report unresolved failure. A text prompt is not an enforcement or simulation engine; mark the verification status honestly.
