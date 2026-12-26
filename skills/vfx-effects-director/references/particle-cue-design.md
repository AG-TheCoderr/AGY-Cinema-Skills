# Particle cue design

| Phase | Purpose | Example independent controls |
|---|---|---|
| Preparation | Foreshadow | Subtle opacity or movement |
| Charge | Increase anticipation | Rate, size, intensity or contraction curve |
| Hold | Maintain pending state | Stable peak, restrained oscillation |
| Release | Principal event | Peak emission, expansion or transition |
| Propagation | Consequence moves | Heading, speed, spread, scale and duration |
| Decay | Let effect settle | Drag, alpha, lifetime and independent scale |
| Residual | Preserve aftermath | Remaining particles, light or surface state |

Choose frame/seconds at declared FPS, end-exclusive intervals. Tie release to actual beat rather than cut. Ease each property independently; avoid all curves rising/falling simultaneously. Point/line/surface/volume/mesh/path emitters, anchor space, spawn distribution/rate or timed burst, seed only when supported, age-based appearance/scale/color/alpha, velocity/direction/spread, gravity/drag/turbulence, collision and lifetime are meaningful controls. Attached particles move with anchor if intended; emitted particles usually persist in world space. Trails specify samples, width/taper, decay and whether old segments persist. Distinct silhouette, secondary flow and sparse tertiary details protect subject readability. Exact counts/settings need engine support; otherwise describe density and scale. Consider overdraw and simulation budgets on actual target; measure rather than assume FPS.

## Depth and compositing
Separate background, behind-subject effects, subject/mattes, foreground effects and explicitly selected screen-space overlays. World effects respect perspective, depth, parallax, scale, occlusion and camera. Screen overlays don't automatically illuminate a world. Specify emissive pixels versus actual light/reflection on surfaces. Where supported, use suitable high precision/linear compositing and consistent straight/premultiplied alpha; additive for selected emissions, alpha/depth-aware for smoke/dust. Inspect halos, clipping, temporal flicker, motion blur appropriate to capture cadence. Fog, bloom/halation, chromatic fringes, motion blur and camera shake are separate optional choices.

## Example at 24 fps, 72 frames
Fictional lantern awakens at fixed world location:
- [0,18) preparation: faint internal light.
- [18,30) charge: glow increases; a few orbiting motes.
- [30,36) hold: steady light; restrained motivated warm reflection.
- [36,37) release: visible pulse as lantern lights.
- [37,54) propagation: motes drift upward and outward, same emitter.
- [54,72) decay: motes thin/fade; lantern remains lit.
At cut frame 45, the new viewpoint continues propagation at existing effect age, **not a second release**. Sound buildup can peak at frame 36 and tail naturally, independent of dialogue/narrator. Frame 72 residual lantern light remains a state. These example times are not mandatory presets.

If generator cannot preserve exact simulation state, use actual available reference/location/motion controls, motivated cut or separate compositing where supported. Do not claim identical particle embedding from text. Quality checks: onset/release/decay order and visible event sync; alternate view with same active effect; behind-pillar motes remain occluded; correct style-specific geometry (PS2 no modern PBR/gloss unless chosen); no edge halos/clipping or obscured action; preserve dialogue cues; measure GPU cost only if renderer runs.
