# Generator adaptation
The suite plans shots and provides inputs, not a video generation engine. Ask which engine if tool-specific settings matter; otherwise supply portable natural-language prompts. Consult current official engine documentation before claiming any syntax, resolution, duration, aspect ratio, seed, reference, audio or motion-control feature.

For text-only models, keep one clear focal action and camera path per short clip. Use style anchors and explicit identities; never promise exact positions or lip sync. For image-to-video, use an aligned first frame. For new camera angles, prefer shared scene layout, pose/depth or gray-box clips if supported. A previous last frame is a continuation anchor, not a new-view camera or trajectory constraint. When supported, separate character look references from geometry and motion guides.

If the engine produces audio in the same pass, provide role-tagged exact lines; when independent audio is possible, use isolated voice tracks and dialogue-driven lips, add ambience and score after. Verify transcript, speaker and lip sync. If audio synthesis cannot meet requirements, provide a clean ADR plan. Score should be original or authorized. Don't embed any unauthorized music or assume an external model.

Render a short low-cost proof before a full sequence if explicitly asked to generate. Inspect actual frames and audio, compare to ledger, repair only failed shots. Never call unverified tools or claim rendering happened when only a plan was made.
