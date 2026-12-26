# Voice Performance Director Reference Guide

Core principle: **Voices must sound like people thinking, feeling, and communicating, not machines reciting text.**

## 1. Strict Separation of Audio Roles

Assign every audible element an explicit speaker and role so the engine never confuses narration, dialogue, inner thoughts, or environmental sound:

- **NARRATOR:** Voice-over; no visible character mouths the narrator track unless an explicitly staged on-screen narration is separately tagged as dialogue. Centered, clean acoustic presence unless directed otherwise.
- **DIALOGUE:** Spoken aloud by one specific visible character with matching spatial distance/room acoustics and appropriate expression/timing.
- **INNER THOUGHT:** Internal character voice with intimate close-mic presence and **zero** mouth/lip movement.
- **OFFSCREEN VOICE:** Audible character outside the camera frame, spatially placed off-axis with realistic room reverb.
- **NONVERBAL VOCALIZATION:** Natural human breathing, quiet sighs, exhales, guarded chuckles, effort grunts in combat, or hesitation sounds.
- **AMBIENCE / SFX:** Environmental and physical audio—never interpreted as speech.

**Hard Rule:** Never read speaker labels, stage directions, or camera instructions aloud.

## 2. Persistent Character Voice Identity

Define and preserve each speaker's vocal profile across all scenes (allowing natural modulation from fatigue, tension, exertion, or distance):

- **Age, Pitch Range & Timbre:** Warm baritone, slightly raspy young adult, soft alto, steady mid-range.
- **Language, Accent & Code-Switching:** Preserve natural Hindi, English, Bengali, or Hinglish/multilingual code-switching cleanly without stiff unnatural pronunciation.
- **Speaking Pace & Habits:** Measured with thinking pauses, brisk and practical, understated and guarded, or quietly conversational.

## 3. Human Vocal Psychology and Natural Prosody

Translate internal state and subtext into realistic vocal behavior rather than theatrical overacting:

- **Fear / Dread:** Quieter volume, slightly clipped breath groups, subtle hesitation before a key word—not cartoonish shrieking.
- **Anger:** Often unusually calm, controlled, lower pitch, tighter articulation rather than loud shouting.
- **Combat / Physical Exertion:** Short, sharp exhales on strikes, grounded effort breaths, clipped urgent lines—never melodramatic speeches mid-punch.
- **Prosody Controls:** Guide sentence stress, natural downward/upward pitch contours, breath groups, conversational rhythm, and incomplete thoughts where natural.
- **Ban Synthetic Voice Tells:** Eliminate robotic flat pacing, repetitive sing-song intonation, artificial constant whispering, excessive breathiness, and unnecessary dramatic pauses.

## 4. Voice Synthesis Quality Control and Engine Honesty

- Normalize text for natural pronunciation of names, numbers, and abbreviations (for example, writing `"Platform four"` instead of awkward symbols if needed).
- Phrase speech in complete natural thought groups rather than choppy fragmented lines.
- Check continuity across clips for mispronunciation, clipped words, garbled audio, repeated phrases, or sudden pitch/speaker swaps.
- **Engine Honesty:** Only request controls supported by the active video/audio engine. If an AI video model has inherent speech or lip-sync limitations, state that limitation plainly rather than pretending prompt wording alone can guarantee studio-grade ADR.

## 5. Spatial Audio and Lip-Sync Discipline

- Keep `NARRATOR` clean and centered; position `DIALOGUE` and `OFFSCREEN VOICE` in realistic 3D room acoustics matching camera distance.
- Characters who are **not** speaking must never animate mouths to narration or another character's line. Map mouth motion to the chosen rig and the supported expression controls; stylized faces need not have phoneme-level articulation.

## 6. Structured Vocal Performance Sheet (For Storyboards & Scripts)

Output a clean table per scene:

| Speaker | Audio Role | Exact Spoken Text | Vocal Intention | Tone | Pace | Emphasis | Pauses | Spatial Position | Lip-Sync Requirement |
|---|---|---|---|---|---|---|---|---|---|
| Narrator | NARRATOR | "Nobody waits on the closed side of Platform four." | Quiet warning | Hushed, warm human | Unhurried | "closed side" | 0.4s before "Platform" | Centered, close-mic | None (zero mouth motion) |
