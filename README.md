# AGY Cinema Skills

A style-independent AI storytelling and filmmaking toolkit, adapted and reorganized from the supplied AI Cinema & Storytelling Skills pack. Twenty-four modular skills share one directing workflow so shots, character behavior, voice, composition, physical space and edits agree.

**AI agents and creators: [START HERE → Activate the workflow](START-HERE.md)** · [Master Director](skills/master-director/SKILL.md) · [Story writing](skills/master-storyteller/SKILL.md)

When this repository is supplied as a filmmaking skill pack, begin by reading START-HERE.md, AGENTS.md and Master Director. Use the applicable skills as the default production workflow for that project, maintain scene state and verify each clip; follow the user's explicit creative overrides. Access must be real: a link alone cannot force an AI to read the repository.

## Skill library
- [Action Motion Director](skills/action-motion-director/SKILL.md)
- [Camera Motion Director](skills/camera-motion-director/SKILL.md)
- [Character Identity Director](skills/character-identity-director/SKILL.md)
- [Color Grading Director](skills/color-grading-director/SKILL.md)
- [Combat Choreography Director](skills/combat-choreography-director/SKILL.md)
- [Cinematography Director](skills/cinematography-director/SKILL.md)
- [Composition Director](skills/composition-director/SKILL.md)
- [Continuity Director](skills/continuity-director/SKILL.md)
- [Editing Director](skills/editing-director/SKILL.md)
- [Explainer Design Director](skills/explainer-design-director/SKILL.md)
- [Frame Animation Director](skills/frame-animation-director/SKILL.md)
- [Living Environment Director](skills/living-environment-director/SKILL.md)
- [Master Director](skills/master-director/SKILL.md)
- [Master Storyteller](skills/master-storyteller/SKILL.md)
- [Model Adaptation Director](skills/model-adaptation-director/SKILL.md)
- [Naturalistic Character Director](skills/naturalistic-character-director/SKILL.md)
- [Personality & Continuity Director](skills/personality-continuity-director/SKILL.md)
- [Production Orchestration Director](skills/production-orchestration-director/SKILL.md)
- [Reference Asset Director](skills/reference-asset-director/SKILL.md)
- [Spatial Physics Director](skills/spatial-physics-director/SKILL.md)
- [Temporal Pacing Director](skills/temporal-pacing-director/SKILL.md)
- [VFX & Particle Effects Director](skills/vfx-effects-director/SKILL.md)
- [Video Stitching Director](skills/video-stitching-director/SKILL.md)
- [Voice Performance Director](skills/voice-performance-director/SKILL.md)

Each department keeps its reference files inside its skill, without a second duplicate category tree. The master reads the applicable skills and their relevant references by explicit path, keeps a shared scene ledger and checks handoffs. Full-suite direction uses all relevant stages; narrower tasks skip unrelated departments with reasons.

## Use
Keep the entire `skills/` directory together when importing into an Agent Skills-compatible tool. Select or invoke `master-director` for complete video direction, or an individual skill for a narrow task. For general AI chats or Gemini, provide the files as accessible context and explicitly ask:

> Activate AGY Cinema Skills for this project. Follow START-HERE.md and AGENTS.md, read Master Director and the applicable department/style files. Maintain the scene manifest, causal state and coverage record, verify actual clips when available, and continue this workflow unless I explicitly override it.

A link alone does not guarantee repository access, skill discovery or instruction adherence. This is portable Markdown guidance, not a verified integration with any vendor's generation engine. Private repos require access; upload a ZIP or relevant files to a client that cannot read the repository.

For a chat without repository browsing, build one portable context file with `python3 tools/build_bundle.py --output cinema-skills.md` and upload it. This bundles all entrypoints and their references exactly once, including the expanded style library. To reduce context usage, include only selected detailed styles: `python3 tools/build_bundle.py --output cinema-skills.md --style folk-horror-daylight-dread --style atmospheric-slow-cinema`. All 24 departments and the seven base profiles remain included. Use `--list-styles` to see IDs. A client may still truncate or ignore context; request a coverage report.

## Gemini Apps native skill import

On a computer, build the single-skill package with `python3 tools/build_gemini_skill.py --output agy-cinema-director.zip`. Use optional repeated `--style ID` arguments for a lean style selection. The ZIP contains one root SKILL.md and a compiled Markdown reference (all applicable skills and selected style bodies), no scripts, account connection or API secrets. On the Gemini web app, if the Skills feature is available, use Customize → Skills → Create → Upload and select this ZIP. Explicitly invoke the skill for the project. See [Google's skill import guide](https://support.google.com/gemini/answer/18977944). Native skill import is a reusable guidance layer, not direct Flow/Veo API access or proof of model adherence. For Gemini without Skills, use Import Code or attach the Markdown bundle.

## Reviewed upstream production skills

Eight public repositories were reviewed and their video, visual asset, provider, workflow, speech/QA and explainer techniques reorganized into four AGY specialists and related references. [See pinned sources, credits and licenses](third-party/SOURCES.md). No upstream scripts or media are copied, provider-specific claims must be verified, and AGY's world-state invariants remain authoritative.

## Advanced workflows
- **Generated clip assembly:** inspect overlap, remove only duplicated timeline material, preserve speech and effect timing, output a reversible EDL.
- **Character bibles:** define stable physical details, background and reference anchors separately from personality, knowledge and emotional state.
- **[Spatial physics](skills/spatial-physics-director/SKILL.md):** mandatory scene manifest, scene-local/persistent ID mapping, event-driven state, no uncaused pop-in or disappearance, camera-independent world state, real-world physics by default.
- **[Combat choreography](skills/combat-choreography-director/SKILL.md):** overlapping fictional actor tracks, visual speed variation, shared clash events, consistent characters and props across cuts.
- **[Frame animation](skills/frame-animation-director/SKILL.md):** expressive authored poses, exposure sheets, weight and contact, layered cadence and animation craft.
- **[Temporal pacing](skills/temporal-pacing-director/SKILL.md):** motivated speed, pose cadence on ones/twos/threes, hold/smear/skip decisions, time maps and remapped sound/effects.
- **Color and effects:** coherent shot grading, exposure/gamut delivery, emitter phases, charge/burst/decay, occlusion and sync.
- **[Advanced camera decision guide](skills/cinematography-director/references/advanced-camera-decisions.md):** choose motion, viewpoint, FOV, lens/distance and blocking by the scene's actual information and emotion.

## Styles
[Browse the style library](skills/master-director/references/style-profiles.md): seven original base profiles plus 100 detailed profiles in ten categories (107 options). Each entry separates visual language, direction/motion, sound, negative constraints and optional combinations. Select the relevant files rather than loading the entire catalog; combine compatible axes, e.g. PS2 + folk horror + slow cinema, without automatically adding CRT. Style never overrides spatial or audio-role continuity. Other styles may be defined from the brief.

## Validation
Run `python3 tests/validate.py` to check entrypoint names, descriptions, linked local files and deterministic example data for world-space/voice continuity, clip intervals, identity and personality state, grade anchors, VFX timing and optical math. [Quality fixtures](skills/master-director/references/quality-gates.md) describe behavioral evaluations. Static validation is not proof that a particular AI follows every rule or can render video.

No other repository or user configuration is changed by installing these files.
