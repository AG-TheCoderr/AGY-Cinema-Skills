# Stitching and seam repair

## Diagnose before trimming

| Symptom | Evidence | Repair |
|---|---|---|
| Exact duplicate | Ordered frame sequence matches at A tail/B head | Retain one occurrence |
| Near-duplicate | Same progression despite changed light, texture or compression | Match action phase, not single image |
| Replayed beat | B restarts an event completed in A | Trim to genuinely subsequent state |
| Frozen generation handle | Repeated initial/final seed frame, unwanted pause | Remove only unwanted hold |
| Generation drift | Identity, outfit or prop differs | Choose coherent seam or flag for regeneration |
| Repeated speech | Same performance/event in adjacent audio | Keep one complete intelligible performance |
| Missing action | B skips essential connective action | Report missing beat; bridge only if appropriate |
| Deliberate repetition | Flashback, replay, comic repeat, suspense hold | Preserve and annotate intention |

No overlap is a valid result. Inspect a relevant boundary window first, expanding if evidence warrants. Decode frames and presentation timestamps; exact hashes detect lossless duplicates, downscaled perceptual comparison can handle compression, then compare ordered landmarks, pose, prop state, motion direction and audio waveforms. Static camera and repeated walking strides yield false matches. A different viewpoint can show the same world state with different pixels. Never apply one global similarity threshold or assume the last image of a generated clip is replicated by the next clip for a fixed duration.

If B was seeded from A's final frame, distinguish one shared seed, a longer duplicate tail, a frozen opening, restarted action or genuinely new motion. Preserve anticipation, contact, recovery and meaningful reactions.

## Select and map the seam
Choose a compatible motion phase, facing, identity, eyeline, costume and landmark. Avoid cutting a necessary syllable or visible contact. Retain overlap in A, B or a complementary split; do not remove both versions. Prefer a clean hard cut over a forced dissolve that ghosts mismatched limbs or faces. Interpolation, blending and generated transition frames are optional reviewed tools, never proof of coherence.

Separate source/destination timelines. Use half-open ranges [in, out) with rational FPS for constant-frame-rate content; variable frame rates require actual presentation timestamps. Keyframes in a compressed stream are not necessarily exact edit points; decode/re-encode or verify the actual stream cut. Choose delivery cadence explicitly; do not silently retime mixed rates or interpolate across cuts.

Example, 24 fps: A [0,120), B [0,96), duplicate A [102,120) equals B [0,18). Retain A [0,120), B [18,96). Destination A [0,120), B [120,198). Final 198 frames = 8.25 s, removal 18 frames = 0.75 s. A purposeful transition has separate overlap and is not counted twice.

## Audio stitching
Align embedded or separate audio using actual timestamps and speaker/event equivalence, not transcript similarity alone. Preserve intentional repetition, one full performance of accidental duplicate phrases, transients, lip sync, diegetic contacts, room tone and audio tails. Use brief click-preventing fades where suitable; J/L cuts and ambience bridges must be intentional. Crossfading duplicate intelligible speech may sound doubled. At 48 kHz and 24 fps one frame is 2000 samples; for fractional rates calculate each boundary from exact rational time and round once, never accumulate rounded samples/frame. Preserve original tracks/channels, do not claim separable stems if unavailable.

## EDL and validation
Record preceding/following IDs, temporal relationship, candidate overlap/evidence, retained/removed source intervals, destination intervals, transition, audio mapping, fades, inherited world and emotional state, confidence and planned/measured/rendered/reviewed status. If source available, normal-speed playback then frame stepping + listening at each seam; verify no duplicate action, skipped causal beat, morph, wrong direction, repeated word, clipping or audible pop. Inspect exported cadence, duration, frame count, channel layout and aspect ratio. Keep sources unchanged.

Tests: exact 18-frame overlap yields 198 frames; visually similar but distinct static shot yields no trim; changed viewpoint of continuous action preserves state; camera-seed frozen handle removes only unwanted frames; duplicated phrase retained once; deliberate replay or suspenseful hold remains intact. These are evaluation targets, not proof of model or editor support.
