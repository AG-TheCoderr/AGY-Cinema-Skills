# Gemini / Veo / Omni production adapter

Identify requested frontend: Gemini Apps/manual prompt, Google Flow, Gemini API, Vertex AI or available MCP. Their features, limits and costs differ. Verify current official documentation and actual connected tools. No assumed credentials, network or automatic submissions.

## Input modes
- Text: coherent primary beat with parallel actor tracks, camera/environment/style, world locks and audio.
- Image-to-video: actual approved first frame with supported ratio; describe action/motion and camera rather than conflicting appearance.
- Start/end frames: both actual compatible images where supported; validate identity/pose/props/light/geometry. End anchor doesn't guarantee path.
- Subject/style references or ingredients: role-bind actual files. Verify capacity and allowed combinations; don't assume ingredients can combine with first/last. Prioritize story-relevant inputs if limited.
- Extend eligible accepted continuous video only when supported; continued action and residual state, no replay. Some results contain accumulated full clip, others only segment; inspect actual semantics before concatenating. For new viewpoint prepare same state from new camera. First/last images are not full simulation state.
- Local edit/upscale: requested change only, protect identity/material/time/geometry. Compare output; don't equate reconstructed microtexture with recovered detail. Prefer readable post labels if generator cannot keep text stable.

## Specific frontend caveats
The pinned Google GenMedia MCP and Gemini Media MCP wrappers document different Omni duration ranges and interfaces. These are separate historical wrapper snapshots, not current universal limits. Verify native audio, supported duration/size, reference counts/types, first/last/ingredient combinations, extension and negative fields directly. Do not emit guessed REST keys or reference tokens. Use observable framing/action/style language, quote exact speech and label speaker; if voice recorded later specify appropriate ambient-only/silent behavior and distinct lip sync. Flow/manual prompts do not imply a connected renderer or automated browser access.

## Execution and verified media
Preflight assets, model, supported settings, duration, cost and user authorization before actual submission. Record job ID, exact inputs/settings/take and status. Poll same job; reconcile uncertain timeout rather than duplicating jobs. Quota/budget/auth/safety rejection requires appropriate stop/report, not circumvention/provider substitution. Actual decode checks: duration, aspect/geometry, timestamps, streams, start/mid/contact/end, audio roles and lip sync; measure spoken track for sync. Repair rejected segment only. If no supported execution tools return prompt/manifest. No external scripts included.

Adapted from [GoogleCloudPlatform/genmedia-creative-studio](https://github.com/GoogleCloudPlatform/genmedia-creative-studio) and [mordor-forge/gemini-media-mcp](https://github.com/mordor-forge/gemini-media-mcp), both Apache 2.0. [Pinned source attribution](../../../third-party/SOURCES.md).
