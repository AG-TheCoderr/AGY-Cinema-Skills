# Temporal decisions and frame cadence

## 1. Which speed fits which beat?

| Narrative need | Timing choice | What to protect / avoid |
|---|---|---|
| Explain new geography, complex action, important object | Real-time or longer establishing hold; controlled camera move | Give the audience enough time to read paths, scale and reactions; no automatic rapid montage |
| Deliberation, fear, suspense | Restrained normal movement, longer uncertain pauses, small peripheral motion; defer reveal | Stillness with micro-actions, not frozen character or obligatory jump |
| Realization, emotional weight, grief or intimacy | Hold on a meaningful gaze/reaction, then deliberate cut or motivated expansion | Don't stretch speech or force slow-mo for every emotion |
| Surprise or comic punctuation | Brief quick movement or snap cut after setup, then readable reaction hold | Contrast matters: rapid camera on every joke undermines timing |
| Effort, urgency, chase or stylized action | Efficient fast travel, strong anticipation/impact or arrival pose, short recovery; cut on clear phase | Do not skip the causal contact/arrival or change world path |
| Large-scale reveal | Measured traversal or slow reveal with a clear scale landmark | Speed must communicate scale, not just look dramatic |
| Mundane repeated tasks, passing time | Montage/ellipsis, time-lapse, increased rate when motivated | Establish before/after cause, don't remove necessary story facts |
| Athletic rhythm or energetic montage | Alternating pulses, speed ramps and breath between peaks | Preserve movement readability, physical and audio cue sync |
| Very short, fleeting physical event | Genuine high-speed capture slowed at delivery, or deliberately simulated slow motion | Distinguish observed source rate from desired synthetic look |
| Dream, memory or subjective time | Expressive held poses, discontinuity, step-print-like treatment or selective acceleration | Clearly label time/POV discontinuities; don't let accidental drift appear intentional |
| Dialogue or ordinary social interaction | Mostly real-time with context-appropriate breath and pauses, selective reaction inserts | Preserve word order, natural pace, speaker identity, lip sync; no constant micro-zooms |
| Calm background, loop, ambient world | Slow independently evolving detail; repeat only intentional cyclic action | Preserve phase across shots and loop seam, don't freeze all background on a subject hold |

Use contrast, not constant intensity. Faster intervals may communicate urgency or compression, slower may emphasize comprehension or weight. Genre labels never determine one correct pace. Duration is fitted to scene and delivery length, not one fixed pause length.

## 2. Animation time vs playback time

Keep these separate:
- **Story/world time**: elapsed time for characters, props and events. Ellipsis or replay may deliberately break the relationship to presentation time.
- **Presentation frame rate**: output frame grid (e.g. 24 fps). Duration is output frames / rate for verified constant-frame-rate output.
- **Pose cadence**: how often a new animated drawing/pose appears on that grid. At 24 fps, on ones = a new pose every frame (24 opportunities/s), twos = each pose held two frames (12/s), threes = three (8/s). Intentional holds can be longer or mixed. Camera pans and particles can still be on ones while character poses are on twos. Do not label every duplicate frame an error.
- **Spacing and timing**: displacement/perceptual difference between successive poses is spacing; number of presentation frames allocated to the event is timing. Larger spacing with fewer in-betweens can read faster, but a character on twos does not automatically move twice as fast.
- **Capture and playback**: real 120fps footage conformed to 24fps at one source frame per presented frame becomes 5× slower (20% speed); a generated slow-motion look isn't verified high-FPS capture. Dropping 4 of 5 frames while preserving duration is a different operation (cadence/conversion), not conform slow motion.

Limited anime-style animation is selective, not whole-video degradation. Use strong silhouette, anticipation, clear key poses and purposeful spacing. Held eye expression or body pose while hair, cloth, camera or environment continue can be expressive. Use ones for intricate fast gestures/quick readability when useful, twos for deliberate stylized poses, threes/selective holds for stillness, economy or stylized staccato. Higher pose rate is not always stronger; choose medium and intent. Motion and film grain/overlay cadence need not match. Do not add anime motion conventions to unrelated styles without selecting them.

### Smears, impact accents and frame skips
Smear pose or stretched silhouette is a designed one/few-frame bridge representing rapid movement in stylized animation, not an uncontrolled identity morph. Consider readable origin, direction, destination and recovery key. A brief graphic accent, held contact or "hit stop" can punctuate fictional stylized action; preserve the causal beat, declare whether world simulation or only presentation pauses, and keep sound aligned. Avoid flashing by default; offer nonflashing alternatives such as contrast-free pose accents, tighter framing or sound. Do not turn all moments into impact frames.

Frame skipping may mean distinct operations:
1. Drawing/pose omission (limited animation): use fewer distinct poses while retaining the same output duration; held frames are intentional.
2. Editorial deletion: remove a source interval, shortening timeline; use the stitching EDL and measure intentional vs duplicate.
3. Rate conversion: sample/drop/repeat to fit a delivery cadence with wall-time unchanged.
4. Accelerated playback/retime: source time advances faster than presentation time; rebuild cues according to a monotonic mapping.
5. Accidental render drops: fault to diagnose, never a style. Check decoded timestamps and delivered cadence.
Never assume random frame removal improves animation. Preserve meaningful onset, contact, gaze and change of direction; avoid interpolation across hard cuts or occlusion mismatches. Use source-aware optical flow only where supported and inspect ghosting/warp. Frame-hold can be intentional, not duplicated-opening footage to remove blindly.

## 3. Mapping and speed curves

For real media inspect source presentation timestamps (especially variable frame rate), rational output FPS, audio streams and desired duration. For an ordinary constant speed r = source seconds / presentation seconds, output duration = source duration / r.
- 1.0×: normal playback.
- 2.0×: 2 s source in 1 s output.
- 0.5×: 1 s source in 2 s output.
- Hold: source time remains constant across a nonzero output interval. Do not pretend inverse duration/rate formula works at zero; map cue onset and resume explicitly.
- Ramp: time-varying positive r(t); define knots or a supported curve and map source clock by accumulation of rate over output time. Match endpoint source time exactly. Reverse/replay only if clearly requested and label nonmonotonic story/EDL relationship.

Plan source-to-destination intervals separately from pose cadence. Source and output clocks must agree with EDL, effect and audio ledgers; preserve transition overlap once. At scene-cut boundaries, match world state at the intended source event, not just frame number. If output is 24fps, use half-open frame ranges [start,end); round variable timestamps at exact boundaries, not each frame independently. Record cue per scene/entity and whether it is bound to world event, output timeline or intentionally independent. Remap subtitles, effects, contacts and matched dialogue accordingly. Preserve audio channels and intelligibility. Do not retime unrelated speech just because camera motion speeds up; separately decide contact sounds, time-stretched foley, ambient continuity and pitch-preserving processing. An actual spoken-on-screen retime must keep lips and words aligned.

## 4. Example cue sheet (nonviolent object animation)

24fps delivery, 72 frames (3s). A character notices a ribbon, then swiftly catches its drifting end.
- [0,24): normal pacing, held attentive pose on twos; breeze and camera stable, ribbon gently moves on ones.
- [24,36): anticipation with weight shift and clear reaching pose; controlled spacing, no fixed mandatory pause.
- [36,42): faster action on ones or selected broad spacing/smear; preserve hand/ribbon direction.
- [42,45): readable contact pose accent, hold subject pose while surroundings retain established motion; cue rustle at frame 42 once.
- [45,60): easing recovery as character relaxes and ribbon settles, twos allowed.
- [60,72): stillness with small breathing and independent ribbon movement.

All intervals are presentation frames, not source retime instructions. Camera and background are separately timed; no geometry reset. A cut during recovery preserves grasp, pose, ribbon state, audio tail and timing. If a tool cannot reproduce exact frame cadence, describe alternating held poses/quick clear silhouette and mark precision unverified.

Separate retime fixture: 4 s source; output [0,1)s at 1x maps source [0,1)s; [1,2)s at 2x maps [1,3)s; [2,4)s at 0.5x maps [3,4)s. Source event at 2.0s appears at output 1.5s; source event at 3.5s appears at output 3.0s. Both source and output happen to be 4s but intermediate event timing differs. No duplicate or lost boundary source time. Do not claim these example maps are a verified render.

## 5. Quality gates

Check temporal intent and clock semantics, actual output fps/timestamps if accessible, correct beat order, source/destination mapping, held pose vs accidental duplicate, continuity at cuts, stable identity, clarity at speed peaks, easing and acceleration where intended, no fake dropped/corrupted frames, lip sync, audio cue origin/decay and final duration. Compare normal playback then frames across every changed speed or hold. If an actual engine lacks controls, express desired outcome and conditional timing; never claim the model executed exact keyframes, frame rate, or slow-motion capture just from a prompt.
