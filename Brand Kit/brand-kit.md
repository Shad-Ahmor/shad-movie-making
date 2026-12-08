# Brand Kit — Visual Style Profile (`puppet-motion-studio`)

> Default profile pre-configured for **`T25 — Kohistani 3D Atlas`** and **9:16 Autonomous AI Video Editing**. Update per project during **Stage 2: Visual Style Extraction** and get user approval before cutting.

## 1. Typography & Captions
- **Primary Caption Font:** Editorial Italic Serif (`Georgia Italic` / `Times New Roman Italic`, 60–86px auto-fit)
- **Headline / Banner Font:** Condensed Bold / Display Sans (`Impact` / `Bricolage Grotesque` / `Arial Narrow Bold`)
- **Text Casing:** Sentence case for spoken captions; `UPPERCASE` for map region/idol/scroll labels
- **Active-Word Highlight:** Emerald/Lime (`#8CC63F` / `#10B981`) bold italic + underline + **rounded box ONLY around the active/highlighted word** (dark translucent fill + emerald border, never full-line card)
- **Max Words Per Line:** 3–4 words (1-line safe zone, `y=1520..1620` in `1080×1920`)

## 2. Pacing, Jump Cuts & Camera Motion
- **Dead-Air / Pause Threshold:** Trim silences `> 0.35s` (unless dramatic beat explicitly kept in Storyboard)
- **Filler / False-Start Removal:** Strip filler words & retakes via `whisper-cli` word timestamps without modifying raw footage
- **Beat Duration:** `0.7s–2.5s` per camera move / visual beat
- **Zoom Scaling:** Continuous Ken Burns (`1.00 → 1.06`) and punch-in zooms (`1.12–1.18`) on emphasis words (`0.7s` cubic ease glides)

## 3. Map, Actor & Sacred Reverence Rules (`T25`)
- **3D Map Terrain:** Esri `World_Shaded_Relief` (`GeoMap(..., relief_img=...)` + `RegionFill` with `kMultiply` blend)
- **Moving Objects:** `MovingMapObject` (`banner`, `ship`, `caravan`, `swords`, `noor`, `arrow`) with gold scroll ribbon labels & Bezier glide
- **Stickman Actors:** `StickmanActor` (`talk`, `walk`, `point`, `worship`, `shock`, `think`) for general narration/tribes ONLY
- **Sacred Reverence (`Safed Noor`):** NEVER use stickman or human silhouettes for Prophets, Wives, or Ahl al-Bayt — use `SafedNoorAura` ONLY

## 4. Audio & Color Grading
- **Voice Loudness Target:** `-14 LUFS` (YouTube/General) or `-16 LUFS` (Reels/Shorts), True Peak `-1.0 dBTP`
- **Music Ducking:** `-18 dB` under active speech
- **SFX:** Subtle whooshes on map glides/banner moves, soft thuds on marker pins
- **Color Palette:** Warm Parchment Land + Azure Sea + Emerald/Crimson Territory Fills + Dark Charcoal Evidence Vignette (`glow=0`, `crf=16`, `60fps` `yuv420p`)
