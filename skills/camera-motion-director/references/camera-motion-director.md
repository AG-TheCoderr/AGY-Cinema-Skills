# Camera Motion Director Reference Guide

Core principle: **Every camera movement must reveal information, follow meaningful action, or change the viewer's emotional relationship with the scene.**

Distinguish clearly between **camera rotation**, **physical translation**, **lens optical zoom**, and **subject movement**. Respect real-world camera inertia, physical collision (never clipping through walls, booths, or characters), screen direction, and spatial continuity.

## 1. Physical Camera Movement Vocabulary

### Rotation (Camera Stays Planted, Lens Rotates)
- **Pan:** Horizontal rotation left or right to follow an eyeline, track across a room, or reveal an adjacent threat.
- **Tilt:** Vertical rotation upward or downward to reveal height, towering scale, or a detail on the floor/ceiling.
- **Roll:** Rotation around the lens axis (moving into or out of a Dutch tilt) to evoke disorientation, vertigo, or psychological collapse.
- **Whip Pan:** High-velocity horizontal rotation using directional motion blur to snap violently to a reveal or bridge a stylized transition.

### Physical Translation (Camera Body Moves Through 3D Space — Creates Real Parallax)
- **Dolly In / Dolly Out:** Linear forward/backward movement toward or away from the subject (foreground and background shift in real parallax depth).
- **Truck Left / Right:** Linear sideways translation parallel to the subject or scene; ideal for lateral reveals past foreground obstructions.
- **Pedestal Up / Down:** Vertical camera translation raising or lowering camera height (changes perspective geometry unlike a simple tilt).
- **Tracking:** Traveling smoothly alongside, ahead of (leading shot), or behind (rear-follow shot) a moving character at matched or contrasting speed.
- **Crane / Jib:** Sweeping elevated arc rising above or descending into a scene for grand openings or isolating finales.
- **Controlled Arc / Orbit (AI-Video Safeguarded):** A motivated curved trajectory around a stationary or moving subject; define center, radius, angular change and orientation. Short arcs are often easier to control; longer orbits are valid when justified.

### Specialized Movements
- **Follow / Leading / Rear-Follow Shots:** Leading shot tracks backward facing an approaching character; rear-follow tracks behind to share mystery/exploration.
- **Shoulder-Mounted / Handheld / Stabilized Tracking:** Subtle organic handheld micro-shake for raw pursuit or combat impact vs. gliding stabilized tracking for creeping dread.
- **POV & Subject-Relative Movement:** Camera moves as the character's eyes or stays locked to a moving vehicle/doorframe.
- **Ground-Level Glide / Overhead Descent / Rising Reveal:** Low floor skim for momentum, top-down descent for entrapment, upward pedestal/crane for scale.
- **Foreground Pass-By & Parallax Reveal:** Camera trucks past a doorway, pillar, locker, or booth edge to uncover the primary subject naturally.
- **Optical Zoom In / Out:** Fixed camera body changing focal length (flat magnification without parallax; great for sharp deadpan crash-zooms).
- **Dolly Zoom (Vertigo Effect):** Simultaneous opposite dolly and optical zoom keeping the subject the same size while warping background scale.
- **Locked-Off Static Shot:** Zero camera motion—often the most powerful choice for intimate stillness, quiet dread, or deadpan comedy.

## 2. Scene-Dependent Movement Selection

| Scene / Narrative Purpose | Motivated Camera Trajectory | Why It Works |
|---|---|---|
| **Suspense** | Slow, restrained linear dolly push-in or cautious rear-follow tracking | Gradually tightens space and builds dread without calling attention to itself |
| **Emotional Separation / Realization** | Gradual linear dolly pull-back revealing surrounding empty space | Physically distances the viewer from the character, emphasizing isolation |
| **Exploration** | Smooth stabilized follow movement with motivated pans at corners | Lets the viewer discover the geography alongside the character |
| **Discovery / Reveal** | Lateral truck reveal from behind a foreground obstruction (wall, shelf, pillar) | Uses real foreground parallax and occlusion to uncover information organically |
| **Character Introduction / heroic** | Controlled rising pedestal/tilt or brief motivated arc | Builds stature and presence without distracting movement |
| **Pursuit / Combat** | Directional straight tracking with crisp acceleration and grounded impact recoil | Preserves screen direction, contact clarity, and visceral momentum |
| **Intimate Conversation / Quiet Dread** | Complete locked-off stillness or imperceptibly slow push-in | Lets subtle human micro-acting, gaze, and silence carry full emotional weight |
| **Disorientation / Psychological Break** | Subtle controlled roll, restrained handheld instability, or sudden directional shift | Physically mirrors mental destabilization |

## 3. Motion Intelligence and Compound Choreography

Define every important camera move explicitly to reduce ambiguity:

1. **Start & End Positions + Height:** Exact starting placement and ending placement.
2. **Path Shape, Speed, Easing & Inertia:** State linear vs. curved path, crisp acceleration/deceleration, and natural settle.
3. **Motivation to Start and Stop:** Tie the camera's start directly to a story trigger and stop cleanly when the focal detail locks.
4. **Supported Compound Movements:** Leading-shot backward tracking, rising pedestal + gentle downward tilt, lateral truck out from behind foreground occlusion while pushing slightly closer. Avoid incompatible simultaneous moves.
