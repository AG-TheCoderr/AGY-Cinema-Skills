---
name: color-grading-director
description: "Plan and execute cinematic color grading, exposure and white-balance matching, tonal shaping, palette control, selective refinements and output color verification."
---
# Color Grading Director

Design a coherent color treatment that supports the story and selected medium. Cinematography owns physical lighting/capture; grading modifies image appearance. Grading cannot silently alter character identity, wardrobe colors, light direction or intended time of day.

## Color contract
Record medium, reference frame/look ID, known source encoding/gamut/transfer/range (or unknown), working space, target SDR/HDR/delivery transfer, viewing assumptions, dominant palette and locked skin/costume/object colors. Distinguish intentional time-of-day, light, memory or viewpoint changes. No invented log profile, metadata or scope readings.

## Processing order
1. Interpret input correctly; transform only known encoding; avoid double log-to-display/LUT application.
2. Normalize and match unwanted exposure, WB and tint differences while retaining motivated colored illumination. Use comparable materials under comparable lighting rather than averages.
3. Shape blacks, toe, midtone contrast, highlight shoulder, local contrast; protect textures and avoid unintended clipping.
4. Create look with saturation, actual hue relationships, selective shadows/midtones/highlights and controlled highlight behavior. Do not simply overlay a color.
5. Refine selectively via tracked masks, luminance keys or hue qualifiers when available; feather edges, inspect temporal stability. A conventional LUT does not encode spatial masks, tracking or temporal changes.
6. Transform to target gamut/transfer/range; inspect highlights, color clipping, banding and export consistency. Use suitable scene-referred or high-precision work when available; honor the actual tool's pipeline, not a presumed space.

## Narrative choices
| Intent | Optional treatment | Preserve |
|---|---|---|
| Warm intimacy | Gentle shoulder, warm practicals, restrained chroma | Natural skin, neutral material relationships |
| Clinical isolation | Cool neutrals, precise contrast, selective desaturation | Story color clues, faces |
| Daylight dread | Bright plausible daylight, clear greens, controlled contrast | Daytime, not generic dark horror |
| Night suspense | Separated shadows, motivated practicals, controlled peaks | Readable faces/geography |
| Nostalgia | Era-specific palette and tonal response | Actual material and texture style, no unrelated tape or screen effect |
| Product reveal | Accurate neutral/product colors and specular peaks | Material and brand color |

These are options, not universal emotional meanings. Track per-lighting-setup grade anchor, tonal range, hue relationships, recurring colors, shot-specific deviations and transition times. A daylight-to-tungsten walk may legitimately shift; camera change alone does not justify a new look. Match VFX integration without changing their emitter logic. Animation and retro game style can use constrained palette without modern gloss or unrelated CRT.

## Evaluate actual media
Use waveform for tonal levels/clipping, RGB parade for channel balance, vectorscope for hue/chroma, histogram as supporting evidence, and calibrated display/viewing where possible. Compare neighboring frames and playback, masks at moving edges, face detail, unwanted flicker, clipping, gamut/banding and decoded export versus grade. No universal skin-tone line for all skin and lighting; no measured output claim without evidence.

Return grade contract (input/working/output, anchor, look, tone/palette, locked colors, per-shot deviations, mask targets, constraints, export checks), or generator language when only prompting. Fixtures: same red scarf under the same light across angles; motivated daylight-to-tungsten change; brightest daylight folk horror remains bright when slow direction chosen; matched export frames preserve intended signal. Label planned, previewed, measured or verified.
