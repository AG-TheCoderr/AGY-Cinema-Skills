# Art direction profiles
Style controls appearance, anatomy, deformation, motion vocabulary, rendering, sound aesthetic, camera and allowable effects. It does not override narrative causality, role separation or world geometry. Select only user-requested profile(s); create others from a reference and explicit constraints. The seven established base profiles remain available; the 100 detailed profiles below are optional, composable references.

| Profile | Typical controls (adapt, do not mandate) |
|---|---|
| Photoreal/live-action | Human proportions, physically plausible materials, subtle acting, plausible lighting and optics. |
| Anime/cel animation | Intentional lines, stylized anatomy, held frames and expressive posing; suit genre and performance. |
| Stylized 3D | Designed silhouettes, rig-specific shapes, controlled squash/stretch, expressive but motivated movement. |
| PS2-era game aesthetic | Low-poly silhouettes, coarse low-resolution contrasty painted/repeating textures, baked or vertex-style lighting and restrained era-appropriate shading. Avoid modern PBR microdetail, smooth physically accurate reflections, and contemporary post-processing unless requested. CRT/scanlines/tube curvature are separate presentation choices, never implied. |
| Roblox-inspired, optional | Block-like avatar geometry, classic R6 six-part rig when specifically requested, simple 2D decal expression if chosen. Use legible silhouettes and restrained body cues for naturalistic scenes; energetic timing for action only when desired. Do not add blocky limbs, studs, R6, decal faces, or Aura+ effects to unrelated styles. |
| Stop-motion/clay | Tactile surfaces, deliberate stepped animation and consistent material scale. |
| Motion graphics / abstract | Shape language, timing, graphic rhythm, meaningful hierarchy and transitions. |

Specify which attributes are locked (identity, outfit, palette, material, relative proportions) and variable (lighting, expression, pose, lens, framing). Reference images guide appearance; shared layout guides geometry. Use neutral defaults or infer from the user's reference, not a particular franchise.

## Style selection and composition

1. Identify the base **medium** (live action, anime, game-era geometry, clay, etc.) and the user's locked identity, proportion, texture, lighting and format constraints. A base can be one of the seven above or a detailed profile below. No profile is mandatory.
2. Resolve selected names or IDs via the catalog. Read the exact linked Markdown files, not the entire library. Record their IDs, paths, assigned shot ranges and whether they were loaded or unavailable. Suggestions within files are not dependencies and must not trigger additional loads automatically.
3. Stack distinct axes: **medium** (representation), **aesthetic** (render/palette), **world** (setting/mood), **capture** (optics/recording), **direction** (performance/framing/edit grammar), **technique** (specific shot), **presentation** (display/post effect). Prefer one coherent base medium and capture format unless the brief explicitly changes them. Apply techniques and effects only to selected shots or layers. A category is a browsing convenience; its profiles may have different axes.
4. Convert selected guidance into a compact style contract: chosen profile IDs; medium/geometry; palette/material/lighting; optical/framing choices; motion cadence; audio perspective; optional effects; negative constraints; shot-specific exceptions. Explicit user constraints win over style tendencies. Separate camera instructions from subject animation and audio role. Resolve contradictions before prompts are written; do not silently average incompatible styles. Physical camera specifications are aesthetic targets unless verified, not claims of actual capture/rendering capabilities. Do not invent actual film footage or historical evidence.
5. Preserve identity and continuity across cuts. Carry the style contract into generation, review and revision. Revalidate if the medium or format changes. A style reference can guide tone but cannot force a plot event, an exaggerated expression, or externally sourced music.

### Combination examples
- **PS2-era game + [Folk Horror Daylight Dread](styles/genre-moods-worlds/folk-horror-daylight-dread.md) + [Atmospheric Slow Cinema](styles/director-aesthetic-signatures/atmospheric-slow-cinema.md):** coarse painted materials and low-poly silhouettes, bright unsettling pastoral space, patient staging, natural ambient sound. No CRT, modern materials or arbitrary horror jump scares.
- **Anime/cel animation + [Wuxia Martial Arts](styles/genre-moods-worlds/wuxia-martial-arts.md) + [Dolly-Zoom](styles/technical-camera-driven/dolly-zoom.md):** stable stylized anatomy and fantasy motion, then one motivated perspective change at the emotional beat. Keep world-space motion/contact consistent.
- **[VHS Camcorder](styles/vintage-analog-retro/vhs-camcorder.md) + [Found Footage / POV Horror](styles/documentary-realism/found-footage-pov-horror.md):** tape-like recording and believable handheld reactions. CRT presentation is NOT selected, so no phosphor mask, glass curvature or default scanlines.
- **[Minimalist Tech Product Reveal](styles/commercial-luxury-fashion/minimalist-tech-product-reveal.md) + [Kinetic Typography / Motion Graphics](styles/social-digital-creator/kinetic-typography-motion-graphics.md):** accurate product form and separate readable typography. Suppress any generic effects that conflict with the clean product brief.

## 100-profile catalog
Browse by category, select by exact title or ID, and load only those files. Each profile has visual, direction/motion, sound, negative and optional combination guidance. All are creative starting points, not mandatory presets or claims of hardware support.

### Cinema & film movements

- [Film Noir](styles/cinema-film-movements/film-noir.md) (`film-noir`; aesthetic)
- [Neo-Noir](styles/cinema-film-movements/neo-noir.md) (`neo-noir`; aesthetic)
- [French New Wave](styles/cinema-film-movements/french-new-wave.md) (`french-new-wave`; direction)
- [Italian Neorealism](styles/cinema-film-movements/italian-neorealism.md) (`italian-neorealism`; direction)
- [German Expressionism](styles/cinema-film-movements/german-expressionism.md) (`german-expressionism`; aesthetic)
- [Spaghetti Western](styles/cinema-film-movements/spaghetti-western.md) (`spaghetti-western`; direction)
- [Giallo](styles/cinema-film-movements/giallo.md) (`giallo`; aesthetic)
- [Cyberpunk](styles/cinema-film-movements/cyberpunk.md) (`cyberpunk`; world)
- [Solarpunk](styles/cinema-film-movements/solarpunk.md) (`solarpunk`; world)
- [Retro-Futurism](styles/cinema-film-movements/retro-futurism.md) (`retro-futurism`; world)

### Director & aesthetic signatures

- [Symmetrical Pastel (Storybook Precision)](styles/director-aesthetic-signatures/symmetrical-pastel.md) (`symmetrical-pastel`; aesthetic)
- [Neon Urban Melancholy](styles/director-aesthetic-signatures/neon-urban-melancholy.md) (`neon-urban-melancholy`; aesthetic)
- [Monolithic Brutalist Sci-Fi](styles/director-aesthetic-signatures/monolithic-brutalist-sci-fi.md) (`monolithic-brutalist-sci-fi`; aesthetic)
- [Dreamlike Surrealism](styles/director-aesthetic-signatures/dreamlike-surrealism.md) (`dreamlike-surrealism`; aesthetic)
- [Kinetic Action-Comedy](styles/director-aesthetic-signatures/kinetic-action-comedy.md) (`kinetic-action-comedy`; direction)
- [Golden-Hour Poetic Realism](styles/director-aesthetic-signatures/golden-hour-poetic-realism.md) (`golden-hour-poetic-realism`; aesthetic)
- [Clinical Cold-Tone Thriller](styles/director-aesthetic-signatures/clinical-cold-tone-thriller.md) (`clinical-cold-tone-thriller`; aesthetic)
- [High-Contrast Pulp Cinema](styles/director-aesthetic-signatures/high-contrast-pulp-cinema.md) (`high-contrast-pulp-cinema`; direction)
- [Gothic Whimsy](styles/director-aesthetic-signatures/gothic-whimsy.md) (`gothic-whimsy`; aesthetic)
- [Atmospheric Slow Cinema](styles/director-aesthetic-signatures/atmospheric-slow-cinema.md) (`atmospheric-slow-cinema`; direction)

### Vintage, analog & retro formats

- [Super 8 Home Movie](styles/vintage-analog-retro/super-8-home-movie.md) (`super-8-home-movie`; capture)
- [16mm Indie Cinema](styles/vintage-analog-retro/16mm-indie-cinema.md) (`16mm-indie-cinema`; capture)
- [35mm Anamorphic Cinema](styles/vintage-analog-retro/35mm-anamorphic-cinema.md) (`35mm-anamorphic-cinema`; capture)
- [70mm IMAX Epic](styles/vintage-analog-retro/70mm-imax-epic.md) (`70mm-imax-epic`; capture)
- [VHS Camcorder (1980s–90s)](styles/vintage-analog-retro/vhs-camcorder.md) (`vhs-camcorder`; capture)
- [Hi8 / MiniDV Early-2000s](styles/vintage-analog-retro/hi8-minidv.md) (`hi8-minidv`; capture)
- [Silent Era Monochrome](styles/vintage-analog-retro/silent-era-monochrome.md) (`silent-era-monochrome`; capture)
- [Golden Age Technicolor](styles/vintage-analog-retro/golden-age-technicolor.md) (`golden-age-technicolor`; capture)
- [Grindhouse Exploitation](styles/vintage-analog-retro/grindhouse-exploitation.md) (`grindhouse-exploitation`; presentation)
- [Broadcast CRT / Public Access TV](styles/vintage-analog-retro/broadcast-crt-public-access.md) (`broadcast-crt-public-access`; presentation)

### Animation & illustration

- [1990s Cel-Shaded Anime](styles/animation-illustration/1990s-cel-anime.md) (`1990s-cel-anime`; medium)
- [Modern High-Budget Anime](styles/animation-illustration/modern-high-budget-anime.md) (`modern-high-budget-anime`; medium)
- [Hand-Painted Storybook Anime](styles/animation-illustration/hand-painted-storybook-anime.md) (`hand-painted-storybook-anime`; medium)
- [1930s Rubber-Hose Cartoon](styles/animation-illustration/rubber-hose-cartoon.md) (`rubber-hose-cartoon`; medium)
- [Comic Halftone 3D](styles/animation-illustration/comic-halftone-3d.md) (`comic-halftone-3d`; medium)
- [Stylized Feature 3D](styles/animation-illustration/stylized-feature-3d.md) (`stylized-feature-3d`; medium)
- [Claymation / Stop-Motion](styles/animation-illustration/claymation-stop-motion.md) (`claymation-stop-motion`; medium)
- [Paper Cutout / Collage](styles/animation-illustration/paper-cutout-collage.md) (`paper-cutout-collage`; medium)
- [Rotoscope Dreamscape](styles/animation-illustration/rotoscope-dreamscape.md) (`rotoscope-dreamscape`; medium)
- [Pixel Art / 16-Bit Retro](styles/animation-illustration/pixel-art-16-bit.md) (`pixel-art-16-bit`; medium)

### Documentary & realism

- [Cinéma Vérité](styles/documentary-realism/cinema-verite.md) (`cinema-verite`; direction)
- [Investigative Talking-Head](styles/documentary-realism/investigative-talking-head.md) (`investigative-talking-head`; direction)
- [Natural History / Wildlife Macro](styles/documentary-realism/natural-history-wildlife-macro.md) (`natural-history-wildlife-macro`; direction)
- [Found Footage / POV Horror](styles/documentary-realism/found-footage-pov-horror.md) (`found-footage-pov-horror`; direction)
- [Mockumentary Handheld](styles/documentary-realism/mockumentary-handheld.md) (`mockumentary-handheld`; direction)
- [Street Interview / Vox Pop](styles/documentary-realism/street-interview-vox-pop.md) (`street-interview-vox-pop`; direction)
- [Archival Ken Burns](styles/documentary-realism/archival-ken-burns.md) (`archival-ken-burns`; direction)
- [Ethnographic Long-Take](styles/documentary-realism/ethnographic-long-take.md) (`ethnographic-long-take`; direction)
- [Bodycam / Dashcam Raw](styles/documentary-realism/bodycam-dashcam-raw.md) (`bodycam-dashcam-raw`; capture)
- [Aerial Geographic Survey](styles/documentary-realism/aerial-geographic-survey.md) (`aerial-geographic-survey`; direction)

### Commercial, luxury & fashion

- [High-Fashion Editorial](styles/commercial-luxury-fashion/high-fashion-editorial.md) (`high-fashion-editorial`; aesthetic)
- [Tabletop Food & Beverage Macro](styles/commercial-luxury-fashion/tabletop-food-beverage-macro.md) (`tabletop-food-beverage-macro`; direction)
- [Automotive Rolling-Shot](styles/commercial-luxury-fashion/automotive-rolling-shot.md) (`automotive-rolling-shot`; direction)
- [Minimalist Tech Product Reveal](styles/commercial-luxury-fashion/minimalist-tech-product-reveal.md) (`minimalist-tech-product-reveal`; aesthetic)
- [Fragrance / Perfume Surreal](styles/commercial-luxury-fashion/fragrance-perfume-surreal.md) (`fragrance-perfume-surreal`; aesthetic)
- [Streetwear Lookbook](styles/commercial-luxury-fashion/streetwear-lookbook.md) (`streetwear-lookbook`; aesthetic)
- [Architectural Interior Showcase](styles/commercial-luxury-fashion/architectural-interior-showcase.md) (`architectural-interior-showcase`; direction)
- [Jewelry & Horology Macro](styles/commercial-luxury-fashion/jewelry-horology-macro.md) (`jewelry-horology-macro`; direction)
- [Athletic / Sportswear Hype](styles/commercial-luxury-fashion/athletic-sportswear-hype.md) (`athletic-sportswear-hype`; direction)
- [Warm Lifestyle / Authentic UGC](styles/commercial-luxury-fashion/warm-lifestyle-ugc.md) (`warm-lifestyle-ugc`; aesthetic)

### Music video & experimental

- [1990s Fisheye Hip-Hop](styles/music-video-experimental/1990s-fisheye-hip-hop.md) (`1990s-fisheye-hip-hop`; capture)
- [Glitch & Datamosh](styles/music-video-experimental/glitch-datamosh.md) (`glitch-datamosh`; presentation)
- [Psychedelic Liquid Light](styles/music-video-experimental/psychedelic-liquid-light.md) (`psychedelic-liquid-light`; presentation)
- [One-Take Choreographed Steadicam](styles/music-video-experimental/one-take-choreographed-steadicam.md) (`one-take-choreographed-steadicam`; direction)
- [Monochrome Performance](styles/music-video-experimental/monochrome-performance.md) (`monochrome-performance`; aesthetic)
- [Vaporwave / Synthwave Grid](styles/music-video-experimental/vaporwave-synthwave-grid.md) (`vaporwave-synthwave-grid`; world)
- [Liminal Space / Backrooms](styles/music-video-experimental/liminal-space-backrooms.md) (`liminal-space-backrooms`; world)
- [Infrared / Aerochrome False-Color](styles/music-video-experimental/infrared-aerochrome.md) (`infrared-aerochrome`; presentation)
- [Double-Exposure Ethereal](styles/music-video-experimental/double-exposure-ethereal.md) (`double-exposure-ethereal`; presentation)
- [Kaleidoscopic Mirror-World](styles/music-video-experimental/kaleidoscopic-mirror-world.md) (`kaleidoscopic-mirror-world`; presentation)

### Social media, digital & creator

- [Fast-Cut Retention Vlog](styles/social-digital-creator/fast-cut-retention-vlog.md) (`fast-cut-retention-vlog`; direction)
- [Cozy Silent Vlog](styles/social-digital-creator/cozy-silent-vlog.md) (`cozy-silent-vlog`; direction)
- [ASMR Hyper-Close Sensory](styles/social-digital-creator/asmr-hyper-close-sensory.md) (`asmr-hyper-close-sensory`; direction)
- [Desktop / Screenlife Thriller](styles/social-digital-creator/desktop-screenlife-thriller.md) (`desktop-screenlife-thriller`; medium)
- [Lo-Fi Study Loop](styles/social-digital-creator/lo-fi-study-loop.md) (`lo-fi-study-loop`; direction)
- [Kinetic Typography / Motion Graphics](styles/social-digital-creator/kinetic-typography-motion-graphics.md) (`kinetic-typography-motion-graphics`; medium)
- [Split-Screen Comparison](styles/social-digital-creator/split-screen-comparison.md) (`split-screen-comparison`; presentation)
- [POV First-Person Day-in-the-Life](styles/social-digital-creator/pov-day-in-the-life.md) (`pov-day-in-the-life`; direction)
- [Hyperlapse Cityscape](styles/social-digital-creator/hyperlapse-cityscape.md) (`hyperlapse-cityscape`; technique)
- [Mini-Doc Video Essay](styles/social-digital-creator/mini-doc-video-essay.md) (`mini-doc-video-essay`; direction)

### Genre-specific moods & worlds

- [Folk Horror Daylight Dread](styles/genre-moods-worlds/folk-horror-daylight-dread.md) (`folk-horror-daylight-dread`; world)
- [Cozy Autumnal Slice-of-Life](styles/genre-moods-worlds/cozy-autumnal-slice-of-life.md) (`cozy-autumnal-slice-of-life`; world)
- [Post-Apocalyptic Wasteland](styles/genre-moods-worlds/post-apocalyptic-wasteland.md) (`post-apocalyptic-wasteland`; world)
- [High-Fantasy Sword & Sorcery](styles/genre-moods-worlds/high-fantasy-sword-sorcery.md) (`high-fantasy-sword-sorcery`; world)
- [Space Opera Cosmic Scale](styles/genre-moods-worlds/space-opera-cosmic-scale.md) (`space-opera-cosmic-scale`; world)
- [Steampunk Victorian Industrial](styles/genre-moods-worlds/steampunk-victorian-industrial.md) (`steampunk-victorian-industrial`; world)
- [Dark Academia Candlelit](styles/genre-moods-worlds/dark-academia-candlelit.md) (`dark-academia-candlelit`; world)
- [Wuxia Martial Arts](styles/genre-moods-worlds/wuxia-martial-arts.md) (`wuxia-martial-arts`; world)
- [Kaiju Tokusatsu Miniature](styles/genre-moods-worlds/kaiju-tokusatsu-miniature.md) (`kaiju-tokusatsu-miniature`; medium)
- [Bioluminescent Underwater Abyss](styles/genre-moods-worlds/bioluminescent-underwater-abyss.md) (`bioluminescent-underwater-abyss`; world)

### Technical & camera-driven

- [Ultra-Slow-Motion Phantom (1000fps)](styles/technical-camera-driven/ultra-slow-motion.md) (`ultra-slow-motion`; technique)
- [Tilt-Shift Miniature World](styles/technical-camera-driven/tilt-shift-miniature.md) (`tilt-shift-miniature`; technique)
- [SnorriCam Chest-Mount](styles/technical-camera-driven/snorricam-chest-mount.md) (`snorricam-chest-mount`; technique)
- [Whip-Pan & Match-Cut Montage](styles/technical-camera-driven/whip-pan-match-cut-montage.md) (`whip-pan-match-cut-montage`; technique)
- [Long-Exposure Light Trails](styles/technical-camera-driven/long-exposure-light-trails.md) (`long-exposure-light-trails`; technique)
- [Thermal / Night-Vision Tactical](styles/technical-camera-driven/thermal-night-vision.md) (`thermal-night-vision`; capture)
- [Top-Down God's-Eye (Overhead 90°)](styles/technical-camera-driven/top-down-gods-eye.md) (`top-down-gods-eye`; technique)
- [Dolly-Zoom (Vertigo Effect)](styles/technical-camera-driven/dolly-zoom.md) (`dolly-zoom`; technique)
- [Bullet-Time Frozen Orbit](styles/technical-camera-driven/bullet-time-frozen-orbit.md) (`bullet-time-frozen-orbit`; technique)
- [Volumetric Mist & Chiaroscuro Silhouette](styles/technical-camera-driven/volumetric-mist-chiaroscuro.md) (`volumetric-mist-chiaroscuro`; technique)
