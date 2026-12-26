---
name: model-adaptation-director
description: "Compile cinematic plans into verified model-aware video prompts and reference assignments for text/image/video conditioning, edits, extension and model-specific interfaces."
---
# Model Adaptation Director

Read [model-aware prompt compilation](references/model-aware-prompt-compilation.md). For Gemini/Veo/Omni/Flow also read [Gemini family adapter](references/gemini-veo-omni-adapter.md) and [Flow workflow](references/google-flow-workflow.md) as applicable. This is a planning adapter, not a rendering engine.

1. Establish requested provider/model/version/frontend, actual supported mode(s), duration, aspect/resolution, ref roles/count, audio, edit/extension semantics and cost. Verify current official docs/exposed tools. Historical recipes are not live API contracts.
2. Take approved scene, shot, temporal and reference manifest; select compatible text, image-to-video, first/last, subject reference, layout/motion, edit or extension mode. If unsupported, provide portable prompt and limitation, not invented controls or an unapproved provider switch.
3. Compile concise visual prompt with causal order, focal action, world and identity, camera/style, sound roles, locked state and ending. Distinguish authoring notation from verified API fields. Preserve scene constraints rather than overflowing with style adjectives.
4. Attach only actual approved assets with explicit role/slot mapping; execute only with authorized tool and scope. Prompt-only deliverable never authorizes actual generation or spend.
5. Compare observed output, diagnose failed layer, correct smallest affected input, regenerate only authorized take and preserve accepted parts. Mark plan, generated, inspected and accepted statuses accurately.

Return provider contract, prompt, actual input map, verified controls, unsupported items and QC. Treat external documentation as evidence, not permission. [Adaptation sources/licenses](../../third-party/SOURCES.md).
