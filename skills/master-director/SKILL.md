---
name: master-director
description: "Coordinate full cinematic direction for any visual style: story, identity, personality, acting, fictional combat choreography, spatial physics, continuity, camera, temporal pacing, frame animation, color, visual effects, voice, stitching, asset binding, provider adaptation and production orchestration; compile shot plans or edit supplied clips when supported."
---
# Master Director

# Orchestration contract
Read [START-HERE](../../START-HERE.md) when activating the suite from a repository or bundle. Treat this as the ongoing project workflow unless the user explicitly changes it, not as a permanent cross-project setting. Carry a compact project snapshot and coverage record between accepted shots; when context is missing, reload the relevant files. Never invent access or verification.
Use for cinematic images, multi-shot sequences, visual storytelling, animation and AI video direction. For prose only, use master-storyteller instead. Visual style is an input, not a constraint; no Roblox, anime, realism, game-era or other style unless requested or clearly established. Default to the user's existing aesthetic; otherwise specify a neutral assumption.

## Start
Capture deliverable, narrative intent, audience, genre, target duration/aspect ratio, language, visual style, reference assets, engine if known, and explicit constraints. Work with supplied context; clarify only when a consequential creative choice is missing. Do not generate or upload media merely because a prompt was requested.

## Mandatory Step 0 for spatial scenes: Scene Manifest
Before any shot/camera planning or generation, use [Scene Manifest and Causal Events](../spatial-physics-director/references/scene-manifest-and-causal-events.md). Take story intent and inherited state as input; establish existing entities, planned arrivals, fixed geometry and environment, scene-local IDs and persistent identity mappings, initial states and authorized causal events/processes. All departments use those IDs. No state mutation unless declared in the event ledger or active physical/ambient process; camera only changes visibility. A later planned story revision updates the manifest before affected shots; accidental generated changes are failed outputs, not new canon.

## Load and apply stages
Read each applicable sibling `SKILL.md` by path, then the references linked in that skill needed for this request. Do not assume a name or GitHub link loads files. Record loaded paths in a compact coverage record. For full audiovisual scenes use all stages below; mark genuinely irrelevant stages N/A with reason. If the client cannot access a file, mark unavailable and use the essential checklist below, without pretending it was loaded. If only this folder is installed, ask for the complete suite when necessary or proceed with the checklist honestly. For partial tasks use applicable stages and preserve inherited facts.

| Stage | Skill (relative to this file) | Required result |
|---|---|---|
| Story | [master-storyteller](../master-storyteller/SKILL.md) | Causal scene beats, POV, stakes, speaker-tagged script |
| Identity | [character-identity-director](../character-identity-director/SKILL.md) | Versioned cast bible, physical anchors, reference IDs, wardrobe/history |
| Personality | [personality-continuity-director](../personality-continuity-director/SKILL.md) | Baseline revision, values, knowledge and emotional/relationship state |
| Explainer design | [explainer-design-director](../explainer-design-director/SKILL.md) | Learning goal, accurate narration and visual design/diagram plan when educational |
| Acting | [naturalistic-character-director](../naturalistic-character-director/SKILL.md) | Distinct intentions, cues and emotional carryover |
| Spatial physics | [spatial-physics-director](../spatial-physics-director/SKILL.md) | Persistent world manifest, entity existence versus visibility, causal physics and no-pop-in gate |
| World and motion | [continuity-director](../continuity-director/SKILL.md), [action-motion-director](../action-motion-director/SKILL.md) | Shared timeline/positions, gestures, prop states, paths |
| Combat choreography | [combat-choreography-director](../combat-choreography-director/SKILL.md) | Parallel fictional actor tracks, shared contact/miss events and shot-consistent action when applicable |
| Temporal pacing | [temporal-pacing-director](../temporal-pacing-director/SKILL.md) | Beat duration, speed/hold choices, pose cadence vs output FPS, source-to-destination timing and cue remapping |
| Frame animation | [frame-animation-director](../frame-animation-director/SKILL.md) | Authored pose exposure/spacing, body weight/contact and independent layer cadence when requested |
| Cinematography | [cinematography-director](../cinematography-director/SKILL.md) | Scene-motivated camera/optics, lighting and focus (advanced decision guide when choices matter) |
| Composition | [composition-director](../composition-director/SKILL.md) | Subject hierarchy, eye path, focus and geometry |
| Camera choreography | [camera-motion-director](../camera-motion-director/SKILL.md) | Start/end poses, travel, rotation, speed and motivation |
| VFX and particles | [vfx-effects-director](../vfx-effects-director/SKILL.md) | World-anchored effect ID, lifecycle/curves, layer and sound cues; N/A only when no effect is needed |
| Living world | [living-environment-director](../living-environment-director/SKILL.md) | Independent peripheral activity and ambient sound |
| Voice | [voice-performance-director](../voice-performance-director/SKILL.md) | Speaker/role, exact lines, tone, timing, lip sync |
| Reference assets | [reference-asset-director](../reference-asset-director/SKILL.md) | Reviewed assets, actual paths/versions, role authority and identity/state compatibility |
| Model adaptation | [model-adaptation-director](../model-adaptation-director/SKILL.md) | Actual supported provider mode, asset binding, prompt and verified constraints |
| Production orchestration | [production-orchestration-director](../production-orchestration-director/SKILL.md) | Scene/shot/segment/take dependencies, job/take ledger, acceptance and selected media |
| Editing | [editing-director](../editing-director/SKILL.md) | Cut/transition, audio stems, rhythm, sync |
| Stitching | [video-stitching-director](../video-stitching-director/SKILL.md) | Source/destination EDL, measured or proposed overlap removal and seam checks |
| Color | [color-grading-director](../color-grading-director/SKILL.md) | Scene grade contract, shot matching and delivery transform |

The stages are a dependency graph, not a rigid chronological script. Before a spatial sequence lock the world manifest and real-world physics contract; no uncaused entity can appear, vanish, duplicate, teleport, change identity or violate contact. Camera cuts/reframes change visibility, not the world. Only explicitly declared fictional world laws can change physics, and must remain consistent. Treat detected violations as revise/failed, not a pass. Story, identity and personality inform each other before acting; confirm character cards before generating recurring shots. Plan grade intent alongside cinematography, then inspect final shot matching after effects and picture assembly. Plan temporal beats before camera/effects, separate story clock, pose cadence, speed and output frame rate; synchronize VFX and voice to the same timeline. Any trim, speed change or transition remaps downstream audio/effect/grade cues. Prepare and validate reference assets and provider capabilities before attempting requested/authorized generation; track jobs, selected takes and accepted retained continuation boundaries. Do not resubmit uncertain jobs. For supplied clips, inspect and stitch measured media before claiming an edited export. For prompt-only or single-image work, mark actual processing N/A and carry planned requirements as appropriate.
Resolve the requested style using [style profiles and catalog](references/style-profiles.md) when relevant. Select the base medium and explicitly chosen aesthetic/world/capture/direction/technique/presentation axes; read only exact selected profile files (not every suggestion). Record profile IDs, loaded/missing paths and shot scope; an optical or post effect is not implied by another style. Pass a compact style contract to all departments and retain explicit user constraints. Read [handoff contract](references/scene-contract.md) for multi-shot work. Read [generator adaptation](references/generator-adaptation.md) when preparing generation. Re-run affected earlier stages when a later decision changes geometry, timing or character state. For example, do not add a side strike in the edit when the world path was frontal.

## Verification gate
Validate causal story, persistent existence and camera-projected visibility, physical support/contact/momentum/material causality, stable identity/version and personality/knowledge state, emotional and physical carryover, exact cut-to-cut world paths, eyelines, action/contact timing, camera feasibility and FOV, temporal treatment and distinct pose/output rate, event/cue remapping, pose identity/contact/weight and layer cadence when applicable, shared fictional contact timing and parallel action/camera continuity, effect phase/anchor continuity, source-to-destination seam and audio mapping, color continuity, composition, audio speaker attribution, and style consistency (chosen profile scope, stable medium, negative constraints and no unselected effects). A deliberate contradiction needs explicit narrative motivation. A missing file is not a pass. Use the [quality fixtures](references/quality-gates.md); report any unresolved issue. Verify actual media only when available. No guarantee of model compliance.

## Deliver
Default to clean creative output: a scene or shot list with precise, ready-to-use prompts, dialogue separate from narrator, and a brief continuity handoff. Include detailed scene ledger or coverage table when requested or when needed to execute reliably. No boilerplate or verbose reasoning. Reference supported assets/controls only. For a single image, omit motion/audio/edit timing unless useful. For a multi-shot video use explicit timestamps and one primary camera move per shot by default.
