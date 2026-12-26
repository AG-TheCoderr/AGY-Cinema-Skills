# Quality gates and practical fixtures
Review story causality and distinct voice; do not use wording matches alone.
1. Frontal-to-profile: character at (0,0,0), facing +Z. Harmless rolling ball moves from (0,0.2,4) to (0,0.2,2) then (0,0.2,0.5). Front camera (0,1.3,8) aims at origin; side camera (8,1.3,0) aims at origin. At the cut, ball must still be at (0,0.2,2), not (2,0.2,0). The apparent horizontal travel differs by viewpoint. Check no unmotivated side jump. 
2. Narrator-only: visible person silently reads a letter while narrator speaks, then one character speaks a separately tagged line. First cue lip-sync null; second cue assigned only to visible speaker. No labels/stage directions spoken.
3. Naturalistic fear: two characters with different knowledge/temperament hear an unexpected sound; choose different reactions and preserve emotional residue in the next shot. No compulsory jump, exact delay, or exaggerated pose.
4. Style isolation: adapt the identical script to photoreal, anime, and Roblox-inspired; keep paths and audio roles, change only style and compatible performance, no unintended R6 details outside the last variant.
5. Composition: primary narrative subject may be soft-focus foreground while a clue is sharp. Maintain visual hierarchy and intentional rack focus; reframe vertically without stretching.
6. Editing: rapid montage should preserve spatial logic and distinguish ellipsis, repeated frames, and distinct actions; check visual flashes and audio sync.
7. Story: compare before/after line: exposition disguised as speech versus context-specific dialogue; character never knows an unrevealed secret.

A plan may pass geometry and attribution checks without proof of render quality. Actual generation must be independently reviewed for warping, identity, timing, speech and continuity.

## Advanced workflow fixtures
8. Stitching: A [0,120), B [0,96), duplicate A [102,120)=B [0,18), 24fps. Keep A plus B [18,96); 198 frames, 8.25s, 0.75s removed once. Normal playback plus frame-step/audio seam and decoded export duration are needed to claim actual repair. Similar but distinct static shot is not duplicate. Preserve intentional replay. At 48 kHz/24 fps, 18 frames=36000 samples.
9. Identity: same entity rotates; scar on anatomical left stays left even if screen side changes. Wardrobe removed at a documented scene remains removed. New identity revision requires a story cause; unexpected face/feature drift fails.
10. Personality: cautious protective caretaker hears of a rescue only after a witness tells them; gratitude may coexist with caution, sudden unconditional trust needs cause. Keep private facts, voice and emotional carryover scoped by entity and scene.
11. Grade: a red scarf in two angles under the same light keeps comparable hue/look anchor, not necessarily same average brightness. A daylight-to-tungsten move has motivated color variation. PS2 + Folk Horror Daylight Dread + Atmospheric Slow Cinema uses PS2 texture, bright daylight and slow cadence; no CRT. If CRT explicitly chosen only for shot 2, keep grade, geography, character, action and sound consistent; do not add public-access studio lighting or broadcast hiss automatically.
12. VFX: lantern cue at 24fps release frame 36; cut at 45 preserves propagation [37,54) and anchor/effect age, not a second burst. Behind-pillar particles remain occluded. Audio peak remains attached to release even after trims.
13. Camera: for hypothetical 36 mm horizontal active sensor, fixed camera 35→70 mm changes FOV ~54.4°→28.8°, not perspective; retreat 3→6m while 35→70 keeps f/z constant and changes background scale. Fixed-position pan cannot reveal an actually occluded object; move laterally or cut. Review starts/midpoints/ends, not only a hero still.

Apply tests to actual output when accessible. Repository fixture math verifies contracts, not AI adherence, rendered grading or edited media.

14. Temporal pacing: 24fps output on twos holds each pose two frames; 24 frames last 1s whether animated on ones or twos (24 vs 12 distinct pose opportunities). Camera may remain on ones. Preserve intended pose repetitions, and distinguish skip from retime. A 4s source map [0,1) at 1x, [1,2) at 2x, [2,4) at 0.5x ends at 4s but source event 2s maps to output 1.5s and event 3.5s to output 3s. Preserve held contact and remap VFX, sound, text and lip-sync; do not interpolate across a cut. Actual output review is required to verify achieved frame cadence.
