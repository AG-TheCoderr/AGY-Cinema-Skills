# AGY Cinema Skills

A style-independent AI storytelling and filmmaking toolkit, adapted and reorganized from the supplied AI Cinema & Storytelling Skills pack. Eleven modular skills share one directing workflow so shots, character behavior, voice, composition, physical space and edits agree.

**Start here: [Master Director](skills/master-director/SKILL.md)** · [Story writing](skills/master-storyteller/SKILL.md)

## Skill library
- [Action Motion Director](skills/action-motion-director/SKILL.md)
- [Camera Motion Director](skills/camera-motion-director/SKILL.md)
- [Cinematography Director](skills/cinematography-director/SKILL.md)
- [Composition Director](skills/composition-director/SKILL.md)
- [Continuity Director](skills/continuity-director/SKILL.md)
- [Editing Director](skills/editing-director/SKILL.md)
- [Living Environment Director](skills/living-environment-director/SKILL.md)
- [Master Director](skills/master-director/SKILL.md)
- [Master Storyteller](skills/master-storyteller/SKILL.md)
- [Naturalistic Character Director](skills/naturalistic-character-director/SKILL.md)
- [Voice Performance Director](skills/voice-performance-director/SKILL.md)

Each department keeps its reference files inside its skill, without a second duplicate category tree. The master reads the applicable skills and their relevant references by explicit path, keeps a shared scene ledger and checks handoffs. Full-suite direction uses all relevant stages; narrower tasks skip unrelated departments with reasons.

## Use
Keep the entire `skills/` directory together when importing into an Agent Skills-compatible tool. Select or invoke `master-director` for complete video direction, or an individual skill for a narrow task. For general AI chats or Gemini, provide the files as accessible context and explicitly ask:

> Load skills/master-director/SKILL.md, follow its orchestration contract and read the referenced department skills from this repository. Use my requested visual style; track loaded/missing stages and check continuity before delivering the final prompt or shot plan.

A link alone does not guarantee repository access, skill discovery or instruction adherence. This is portable Markdown guidance, not a verified integration with any vendor's generation engine. Private repos require access; upload a ZIP or relevant files to a client that cannot read the repository.

For a chat without repository browsing, build one portable context file with `python3 tools/build_bundle.py --output cinema-skills.md` and upload it. This bundles all entrypoints and their references exactly once. A client may still truncate or ignore context; request a coverage report.

## Styles
[Optional profiles](skills/master-director/references/style-profiles.md) cover live-action, anime, stylized 3D, PS2-era game, Roblox-inspired, stop-motion and motion graphics. Other styles can be defined from the brief. Style does not change spatial or audio-role continuity.

## Validation
Run `python3 tests/validate.py` to check entrypoint names, descriptions, linked local files and deterministic example data for world-space and voice continuity. [Quality fixtures](skills/master-director/references/quality-gates.md) describe behavioral evaluations. Static validation is not proof that a particular AI follows every rule or can render video.

No other repository or user configuration is changed by installing these files.
