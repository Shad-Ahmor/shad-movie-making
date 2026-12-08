# T26 — Cinematic Video Editing Template (`T26-Cinematic` — LOCKED FOR ISLAMIC REEL VIDEO EDITS)

**STATUS: LOCKED PRODUCTION STANDARD** for all **Islamic Historical / Documentary 16:9-to-9:16 (`1080×1920`)** video edits.

## 1. Visual & Layout Law (Zero Quality Loss, Zero Boxy Cards)
- **Single-Pass `CRF 12` Encode:** Always render directly from original high-res source (`scale=1080:608:flags=lanczos+accurate_rnd+full_chroma_int,unsharp=5:5:0.45:5:5:0.0`) at `-crf 12 -maxrate 30M -bufsize 60M -pix_fmt yuv420p` — never multi-pass re-encode A-roll.
- **Natural Golden-Hour Color:** `eq=contrast=1.06:saturation=1.10` (`bt709`). **NEVER** apply artificial red/magenta tints or disturbing floating particle overlays over A-roll.
- **Face Privacy:** Do **NOT** run automated Haar/OpenCV face blur over A-roll (prevents false-positive squares); reserve `Safed Noor` emblems for **Kohistani 3D Map banners** or manual masks.
- **Islamic Emerald Ambient Backdrop (No Plain Black, No Clunky Boxes):**
  - Duplicate source video -> `scale=1080:1920,boxblur=40:4,eq=brightness=-0.34:saturation=0.80,colorbalance=gs=0.05:bs=0.03:rs=-0.06` behind the `1080×608` center video (`y=656..1264`) framed by `2px` gold hairlines (`#F5D076`).
  - **Floating Luxury Typography (NO giant outer boxes):** Series title, emerald-gold Act pill, Georgia Bold headline, sleek thin gold progress bar, minimal keyword chips, and warm-ivory (`#FFFDF7`) Hinglish captions with `#D97706` glowing amber keyword pills + `FOLLOW FOR PART 2 • COMMENT BELOW`.

## 2. Full 5-Part Narrative & Map Structure
1. **Pre-Intro Suspense Hook (`~3.8s`):** Highest-tension spoken climax + `Shock_Horror_Tension_RoyaltyFree.mp3` sting.
2. **Black Screen Impact (`0.45s`):** Pure `#000000` + `Slow-Heartbeat-Sound-SnapYT.App.mp3`.
3. **Series Intro (`2.41s`):** `series_intro.ogg` over `kaaba_night_glow.jpg` + `DAASTAAN-E-KAABA` title.
4. **Main Film + 3 Kohistani 3D Map Cutaways:** Full-screen `1080×1920` Kohistani 3D shaded-relief maps with hanging cloth banners & `Safed Noor` emblems on geographic beats + `VFX Anamorphic Amber Lens Flare.jpg` (`colorkey + overlay`, `0.5s`) on major cuts.
5. **Series Outro (`8.05s`):** `series_outro.ogg` + Follow/Comment CTA.

## 3. Continuous Stereo Audio Law (`48 kHz`, `-ac 2`)
- **Mandatory Stereo Match:** Force `-ac 2 -ar 48000` on ALL segments (including mono `series_intro.ogg` / `series_outro.ogg`) and re-encode audio cleanly during final concat (`-c:v copy -c:a aac -b:a 256k -ar 48000 -ac 2`) so narration never drops out.
- **Broadcast Narration + Scene BGM:** `highpass=f=85,acompressor=threshold=-16dB:ratio=2.4:attack=8:release=100,volume=1.25` + `loudnorm=I=-16` with `bgm_library/` tracks (`Nolan_Interstellar_Epic`, `Islamic Emotional`, `Nolan_Ticking_Tension`, `Dark Suspense`, `Shock_Horror_Tension`, `Slow-Heartbeat`, `suspense_sfx.wav`).
