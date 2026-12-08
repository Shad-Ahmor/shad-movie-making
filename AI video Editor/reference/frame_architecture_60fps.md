# 60fps Frame-by-Frame Architecture & Production Manual

Every second of video at `60fps` contains **60 discrete frames (`f = 0..59`)**. This manual specifies **how** and **why** every frame phase is engineered, tested, and synced.

---

## 1. The 60-Frame Living Cycle (How to Kill the "Static Image" Look)

Viewers swipe away when the screen feels frozen. At `60fps`, divide every second into **four 15-frame micro-quarters (`0.25s` each)**:

| Frame Window | Time (`s`) | Mandatory Motion Activity | Why It Holds Attention |
| :--- | :--- | :--- | :--- |
| **f = 0..14** | `0.00–0.25s` | **Anticipation + Cue Hit:** Visual leads word by 15f (`LEAD = 0.25s`). Puppet rod shifts, silhouette leans in, or caption word 1–2 pop upward. | Signals an imminent event to the visual cortex before the ear hears the syllable. |
| **f = 15..29** | `0.25–0.50s` | **Primary Action / Peak:** Puppet limb swings, head snaps to frontal, prop drops on string, or `markerPill` highlighter sweeps left→right (`scaleX 0→1`). | Delivers the micro-payoff *on* the exact spoken word peak. |
| **f = 30..44** | `0.50–0.75s` | **Secondary Reaction / Depth:** Background puppet tilts, colored gel pulses (`0.35 → 0.75` alpha), vine grows, or 3D slab card settles with spring overshoot. | Prevents the eye from settling; shifts focal anchor slightly so peripheral vision stays alert. |
| **f = 45..59** | `0.75–1.00s` | **Bridge / Next Setup:** Camera micro-zoom (`1.00 → 1.03`), subtle parallax sway, or next prop peeks from edge—setting up frame `60`. | Eliminates "dead frames" between phrases; guarantees ≤ 60f between significant state deltas. |

### Continuous Per-Frame (`dt = 1/60s`) Life Formulas
Even during narration breaths, run these on every `frame`:
- **Lamp Breath & Flicker:** `1 + 0.045 * noise(t * 6.1) + 0.025 * noise(t * 17.3)`
- **Puppet Hover / Breathing:** `yOffset = Math.sin(t * 2.4 + idx) * 3.5` + `headRot = Math.sin(t * 1.5) * 0.035`
- **Rod Pendulum Damping:** `swing(t, hitT, amp, k=2.5, w=8)` so any dropped card/tag naturally swings on its string for 90 frames.
- **Foreground Fern Parallax:** `rot = 0.5 + Math.sin(t * 0.8) * 0.03`
- **Film / Cloth Grain:** Shift grain tile every **5 frames** (`Math.floor(t * 12)`) so texture shimmers organically without strobing.

---

## 2. Pre-Intro Suspense Alert Hook (`0.0s–2.0s`) + Black Screen Cut (`0.4s`) + Series Intro (`2.41s`)

### A. SRT-Driven Pre-Intro Psychological Alert Hook (First `1.5s–2.2s` / `90–132` Frames — MANDATORY)
- **Extraction Workflow (`srt_preintro.py`):**
  1. Convert full attached audio to millisecond-accurate `.srt` + `.words.json` (`transcribe` or `align-lines`).
  2. AI reads ALL SRT cues and selects the single highest-tension, incomplete-info, accident/incident, or controversial phrase (`~1.5s–2.2s`).
  3. Cut that exact `[start_ms..end_ms]` narration clip (`cut`) → produces `preintro_voice.wav` + `preintro_voice.spec.json` containing relative word millisecond timings (`rel_start_ms`, `rel_end_ms`) and the 3 `ekta_kapoor_hits` frame cues (`60fps`).
  4. Render 4K Pre-Intro Motion Graphics directly driven by the extracted SRT words (`rel_start_ms` staggered pops + `-7deg` highlighter sweep on the shock keyword).
- **Psychological Principle:** *"अधूरी जानकारी ख़तरे की निशानी होती है"* — human psychology triggers an immediate alert/curiosity state when exposed to **incomplete information, a shocking contradiction, controversy, or an accident/incident** without full context.
- **Visual & Color Spec:**
  - Deep Obsidian backdrop (`#0B0303`) + **Crimson Alert Red (`#FF3B2F`)** + **Warning Amber (`#FFB347`)** + **Neon Lime (`#D9FF3F`)** high-contrast flash.
  - Heavy `800`-weight `Bricolage Grotesque` + `Mukta` Devanagari with `6px` 3D extrusion (`#0D0502`), neon red/lime `shadowBlur: 24`, `-7deg` `markerPill` sweep, and urgent top badge (`⚠️ अधूरी सच्चाई?` / `🚨 सावधान!` / `❓ क्या हुआ था?`).
- **Ekta Kapoor / Balaji Serial Triple-Suspense Camera & Light Hit (`3x "क्या... क्या... क्या..."`):**
  - Trigger **3 rapid consecutive zoom-punch + dutch-tilt + strobe-flash hits** driven by `ekta_kapoor_hits` (`~16%`, `~44%`, `~72%` of hook duration):
    - **Hit 1:** `scale 1.0 → 1.18`, `rotate(-3deg)`, white/amber strobe flash (`0.85 → 0`), `±6px` RGB chromatic split, `shockBurst` ring.
    - **Hit 2:** `scale 1.18 → 1.36`, `rotate(+3.5deg)`, **Crimson (`#FF3B2F`)** light flash, `4px` micro-shake.
    - **Hit 3:** `scale 1.36 → 1.55`, `0deg` snap, **2-frame `invert(1)` negative flash** + blinding strobe + `90Hz` dramatic thud right before cutting to the Black Screen transition.
  - **🔴 Sacred Reverence Override (`sacred_reverence_mode`):** If the Pre-Intro text names any Prophet, Wife, or Ahl al-Bayt, prefer picking an event/mystery/antagonist cue instead. When a sacred name IS present in `hook_text`, `srt_preintro.py cut` sets `"sacred_reverence_mode": true` and replaces `crimson_red` / `invert_2f_strobe` with respectful **`soft_white_noor_pulse`**, **`gold_light_flare`**, and **`pure_safed_noor_bloom`** (zero negative invert flash, zero dutch-tilt/violent shake over sacred names).

### B. Black Screen Transition Animation (`0.18s–0.25s` / `11–15` Frames — Anti-Swipe Tight Slam)
- **Frames `0..4`:** Horizontal CRT-collapse / iris-slam into pure `#000000` + sharp low-end thud (`90Hz`).
- **Frames `4..10`:** Brief tense blackout (`#000000` with subtle `0.08` crimson/white pulse — never hold `>0.25s` dead black or viewers swipe away before second 3).
- **Frames `10..15`:** Crisp iris-open / flash straight into the **Series Intro** (Part 2+) or **Main Video (`0:02 THE STAKE`)** (Part 1).

### C. Opening & 10-Second Retention Shield (`0.0s–11.0s` — `/ig-plan` + `/ig-reel` Rule)

The first **10 seconds (600 frames)** decide whether Instagram pushes the Reel or buries it at `10s avg watch time`:
- **Frames `0..12` (`0.00–0.20s`) — The Dual Hook (Frame 1 On-Screen Card ≤ 6 Words):**
  - Oil lamp / kinetic slab ignites from `0 → 1` rapidly over 12 frames (`0.2s`), paired with a crisp lamp-whump + low thud + `shockBurst` ring on Frame `3`.
  - **Frame-1 Hook Card (`≤ 6 words`, e.g., `5 IDOLS. 950 YEARS.`)** slams in immediately — viewers read before they listen.
- **Frames `12..420` (`0.20–7.00s`) — `THE STAKE` (Why Keep Watching?):**
  - Never waste `0:02–0:07` on greetings, logo stings, or slow exposition. Immediately state **the exact number, cost, contradiction, or open-loop stake**.
  - On Part 2+, render `series_intro.ogg` (`2.41s`) over **rapid `0.5s` kinetic recap cards** (`3` visual cuts), never a static title screen.
- **Frames `450..660` (`7.50–11.00s`) — Mandatory 10s Pattern Interrupt / Re-Hook:**
  - Right at **`7.5s–10.5s`**, force a **visible Engine Switch** (e.g., `Lemo Gilded` → `Shadow Puppet` or `Woodcut` via `whip_pan` / `zoom_through`) + pop a fresh **Open-Loop `slabCard` Question** + `-7deg` `markerPill` sweep + SFX chime/thud. This breaks the `10s` swipe-away habit and carries retention into `15s–45s+`.
- **Top Progress Bar:** `6px` height `#D9FF3F` bar visibly advancing from Frame `1`.

---

## 3. Mid-Video Split-Point Intro & Long-Audio (`>60s`) Resumable Chunking (For Multi-Part Series)

When splitting an audio `> 60s` into multiple ~`40s–60s` Instagram Reels:
- Run `python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/long_reel_pipeline.py analyze <audio> --words-json <file.words.json>` after reading the entire `.srt` story, and execute `long_reel_pipeline.py split` to cut strictly inside natural speech pauses (`after_cue_id` silence gaps, **0 words lost**), writing per-part `.mp3`, `0ms`-indexed `.srt`/`.words.json`, `_story.md`, `MANIFEST.md`, `ANIMATION_SYNC_PLAN.md`, and crash-proof `PROGRESS.md`.
- Place the split cleanly inside a natural speech pause (`≥ 0.25s` silence) right before a pivotal narrative turn.
- At the exact split timestamp `SC.split_intro` (`f_split`):
  - **Frames `0..15` after split:** Dim lamp `30%`, flash an amber/lime `shockBurst`, and pop a full dark obsidian 3D `slabCard` (`#111111` with `14px` depth) reading `PART 0X` + the new chapter hook!
  - **Frames `15..60` after split:** Sweep the highlighter pill across the chapter header while two fresh silhouettes stride in from opposite stage edges on rods.
  - **Why:** If the viewer scrolls onto Part 2 cold on Instagram/Shorts, the split point acts as a native, self-contained 3-second viral hook.

---

## 4. Suspense Outro Choreography (Final `180–300` Frames)

Never end with a flat fade-out or generic "like and subscribe":
- **Last `3.0s–5.0s` (`180–300` frames before `DURATION`):**
  - Puppet stage shifts into **Crimson Suspense Lighting**: lamp brightness drops to `0.65`, vignette closes inward (`rgba(30,2,2,0.58)`), and a glowing red-gel fracture, silhouette confrontation, or `?` medallion appears.
  - Motion-graphic `slabCard` flips to **Dark Obsidian (`#111111`)** with a **Crimson (`#FF3B2F`)** top pill and **Neon Lime (`#D9FF3F`)** cliffhanger line ending in `...` or `?`.
  - Audio finishes on a resonant low gong (`90Hz` + `96Hz` shimmer) + final spoken hook question—leaving the Zeigarnik curiosity loop wide open for comments, shares, or Part N watch-through.
- **For Shorts Loops:** End the final frame visually matching Frame `0`'s center silhouette position so auto-replay feels seamless.

---

## 5. 9:16 Instagram Reel Text-Over-Video & Word-by-Word Caption Spec (`1080p` or `4K`)

- **Strict Native Full-Screen 9:16 Lock (`1080×1920` for 1080p / `2160×3840` for 4K @ 60fps):** Ask the user in Step 0 whether to target **Full HD `1080p`** (`RENDER_SCALE = 1`, fast & safe on low-spec PCs) or **True 4K UHD** (`RENDER_SCALE = 2`, high-spec PCs only). Set `<canvas>` backing pixels to `1080×1920` (`RENDER_SCALE = 1`) or `2160×3840` (`RENDER_SCALE = 2`) for 9:16 (and `1920×1080` or `3840×2160` for 16:9) using `ctx.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0)` over the logical grid—NEVER embed a `16:9` strip inside a 9:16 frame and NEVER run per-frame `getImageData` grain (use a pre-baked `512×512` tiled grain pattern instead). The woven cloth texture, oil lamp radial glow, lace valance, curtains, and cut-out puppet stage fill the full `9:16` frame so Motion Graphics text floats crisply over the living theatre.
- **NO Captions Inside Puppet Canvas:** Keep `story*.js` 100% free of floating labels, plaques, or subtitle boxes.
- **3D Pop & Bloom for Motion Graphics Over Video:**
  - Display / Headlines: `800` weight bold sans (`"Helvetica Neue", Bricolage Grotesque`, with `"Mukta"` fallback if Devanagari is enabled), rendered with `4px–6px` 3D stacked extrusion (`#0D0502`), soft radial accent bloom (`shadowBlur: 24`, `rgba(217,255,63,0.42)` or `rgba(255,179,71,0.45)`), and `-7deg` sweeping `markerPill`.
  - Meta / Tags / Numbers: `700` weight monospace (`JetBrains Mono / Menlo`), uppercase, wide tracking.
- **Instagram 9:16 Safe Zone (`1080×1920` Full-Screen):**
  - Top Progress + Badge: `y = 110..185` (below IG top status/camera UI)
  - Top Motion Graphics Card / Hook Zone: `y = 220..460` (floating directly over upper backlit cloth, centered within `820px` safe column so the right `230px` IG action rail never covers cards or text!)
  - Center Hero Puppet Stage: `y = 480..1210` (full-width `1080px` vertical theatre horizon & filigree grass at `y = 1160..1240`)
  - Animated Caption Zone: `y = 1260..1440` (floating cleanly below the puppet horizon & strictly above `y = 1440`, clear of the right `230px` rail & **bottom `300px` UI zone**)
- **Per-Word Caption Animation (`60fps`):**
  - Each word staggers by `3 frames` (`0.05s`) from chunk start.
  - Entrance over `10 frames` (`0.16s`): `opacity: 0 → 1`, `translateY: +22px → 0`, `scale: 0.88 → 1.04 → 1.0`.
  - `*Keyword*` Highlighter: `markerPill` (`#D9FF3F` or `#FFB347`, `-7deg` skew, `shadowBlur: 18` soft neon glow) sweeps `scaleX: 0 → 1` over `11 frames` starting 2 frames after word pop; text inside pill renders crisp `#111111` for maximum contrast.
  - Non-highlighted words carry a bold `14px` `#140803` stroke + subtle drop shadow (`rgba(0,0,0,0.65)`, `blur: 10`) so every syllable stands out sharply over the illuminated canvas.
  - Never allow > 2 lines of captions on screen at once (max line width `820px` so text never touches the right `230px` action rail).

---

## 6. Editing, Audio-Video Alignment & Testing Protocol

### Audio Alignment (`/yt-edit` + `analyze_audio_sync.py`)
1. Run `python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/analyze_audio_sync.py <audio>` before writing timestamps.
2. Flag any dead air > `0.35s` (if raw recording, trim mid-gap preserving `0.12s` breath on both sides per `/yt-edit`).
3. Every `WT` timestamp maps directly to a speech onset; `at(k) = Math.max(0, WT[k] - 0.25)` (`15 frames` early!).

### 4-Stage Testing & Verification Gate
1. **Sacred Reverence & `Safed Noor` Gate (MANDATORY):** Run `python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/noor_respect_guard.py audit-project <project_dir>` and confirm **`PASS`** — ensuring every Nabi/Paigambar/Prophet/Messenger, Wife & Ahl al-Bayt is 100% covered by Pure White `Safed Noor` (`safed_noor_veil.js` / `noor_*.png`) with zero faces, zero silhouettes, zero rods/pins, and zero behurmati.
2. **Console & Timing Test:** Run `node render.mjs test <t1> <t2> <t3> <t4> <t5> <t6>` at `FPS=60` and assert `errors []`.
3. **6-Frame Visual Audit (Mandatory):** Read all 6 PNGs (`0.5s` intro, `1.5s` first action, mid-body state, split/climax card, caption sweep, closing suspense). Check:
   - Is text strictly outside the puppet canvas?
   - Does any card/pill clip text vertically or overflow `940px` safe width?
   - Is the bottom `300px` completely clear?
   - Does the puppet pose at `t+0.5s` visibly differ from `t` (proving ≤ 1s motion)?
   - **Safed Noor Visual Check:** On any frame mentioning/showing a Prophet, Wife, or Ahl al-Bayt, verify their entire form is **100% covered in Pure White `Safed Noor` (`#FFFFFF`)** with zero visible face, silhouette, or limbs.
4. **60fps Render (User-Selected `1080p` or `4K`):**
   - **`1080p` (Low-Config Safe):** `-framerate 60 -c:v libx264 -preset medium -crf 18 -maxrate 14M -bufsize 28M -profile:v high -level:v 4.2 -pix_fmt yuv420p -tag:v avc1 -movflags +faststart` (Remotion: `--scale=1 --fps=60`).
   - **`4K` (High-Config PC Only):** `-framerate 60 -c:v libx264 -preset fast -crf 18 -maxrate 35M -bufsize 70M -profile:v high -level:v 5.2 -pix_fmt yuv420p -tag:v avc1 -movflags +faststart` (Remotion: `--scale=2 --fps=60`).
4. **Audio Mux, Stream Audit & Zero-Fail Downloads Export:** Mix voice (`1.0`) + 48kHz synthesized `effects.wav` (`0.45`) + Islamic BGM (`0.14–0.30` ducked) with `aac 256k`; confirm selected resolution (`1080×1920`/`1920×1080` or `2160×3840`/`3840×2160`), `r_frame_rate=60/1`, and matching audio/video durations via `ffprobe`. Finally, ALWAYS run `python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/deliver_video.py <final.mp4> --project <Name> --mobile-copy --reveal` so the finished video lands directly in `~/Downloads/PuppetMotionStudio/` (never trapped only in hidden `~/.gemini/`).

---

## 7. The 3-Engine Hybrid Composition & Lemo-Opuscar Core Bridge (`T21` & All Hybrid Modes)

When the user selects **तीनों एनिमेशन का Hybrid (`3-Engine Hybrid`)** or **`T21` Lemo-Opuscar Code-Film Studio**:

1. **Multi-Engine Scene-Switching Stack (`window.render(t)` Pure Function — NO Cloth-Masking!):**
   - **Never smother Lemo scenes under Shadow Puppet cloth!** In `3-Engine Hybrid` mode, divide each video's narrative timeline (`SC`) into distinct engine beats (`sceneEngine(t)`):
     - **Lemo-Opuscar Full-Stage Beats (`Lemo-Opuscar Style Engine`):** Uses seeded math (`mulberry`, `hash`, `vnoise` from `$LIB/core/lib.js`) so every frame renders identically across parallel workers. Replaces the warm amber puppet cloth completely with the active Lemo `STYLE.md` world & lighting physics (`whiteboard` warm `#FAF9F5` glossy board + `0.35x` window sheen + progressive `multiply` strokes + floating marker barrel props, `watercolor` pre-baked fibrous cotton paper + 3-pass wet bristle washes + paper mist, `gilded-illumination` `#22379a` ultramarine + flat pigments + tiled gold leaf, `woodcut` ink-carved black block + V-gouges + 1 ember plate, `dark-documentary` pitch `#06080C` radar scan + `#B3DBFF` contour echoes). Diegetic diagram text (short whiteboard labels, specimen annotations, or `SURAH` mono telemetry coordinates) may draw inside the Lemo stage; spoken narrative subtitles NEVER do.
     - **Shadow Puppet Theatre Beats (`Shadow Puppet Engine`):** Dedicated dramatic confrontation/suspense scenes render the woven backlit cloth (`lamp() + weave()`), oil-lamp flame warmth, colored gels, and articulated cut-out puppets on visible rods inside `y = 480..1210` at `60fps`.
     - **Top Kinetic Overlay Across All Beats (`Kinetic Motion Graphics`):** Renders `free-motion-reel-template` 3D `slab()` cards (`#FAF6EE` / `#111111`), `-7deg` `#D9FF3F` / `#FFB347` `markerPill` highlighter sweeps, **Ekta Kapoor 3-Hit SRT Pre-Intro**, Black Screen Cut, Series Intro/Outro, and animated captions (`y = 1260..1440`, `820px` safe column, automatically wrapping captions inside a sleek dark pill plate whenever `isBrightStage(t)` is true).
2. **Dynamic Motion Pacing Fusion (When User Picks 3-Pacing Hybrid):**
   - **Hook / Pre-Intro (`0–2.5s`):** **High-Energy Viral** (`15–30f` micro-cuts, 3-Hit zoom punches, `shockBurst`).
   - **Story / Emotional Beats:** **Cinematic Story** (smooth `1/z` crane drift, atmospheric blur, `≤ 60f` puppet continuity).
   - **Facts / Mechanisms / Proofs:** **Explainer / Forensic Draw-On** (live marker stroke-order draw-on, blueprint dimensions, split 3D ledger cards).
3. **Optional Lemo-Opuscar Production Accelerator Tools (`$LIB/core/`):**
   - **Multi-Worker Fast Capture:** `node "$LIB/core/render/video.mjs" "<project>" --fps 60 --workers 3 --size WxH` pipes JPEG (`q=95`) frames across 3 parallel headless Chrome workers straight into `ffmpeg` (with automatic WebGL context-loss detection).
   - **Readable-Time QA (`readcheck.mjs`):** Exposing `window.TEXTS(t)` verifies every on-screen label stays readable (`CJK÷4.5 + Latin÷15 + 1.5s`) and inside frame boundaries.
   - **Pro Mastering (`mux.sh`):** Two-pass `loudnorm` to `-14 LUFS` + 192 kHz 4× oversampled limiter + film grain before `deliver_video.py`.

---

## 8. Rapid Shot-Switching, Real-Video Image Transitions & Millisecond A/V Sync

To prevent boring, static "5-second held frame" videos and achieve a **real cinematic video feel** (especially when using `image-generator` illustrations or multi-shot sequences):

1. **Maximum Shot Duration (`0.8s – 2.2s`):**
   - Never hold a single image, camera framing, or scene beat for `3–5s`. Split every narration sentence into **micro-shots (`0.8s–2.2s`, or `0.25s–0.6s` in hooks)** synced to exact `.words.json` / `CAPS_MAP` timestamps.
2. **Continuous 60fps Ken Burns & Parallax (Zero Frozen Pixels):**
   - Every shot runs continuous camera motion: `scale = lerp(1.00, 1.09, shotProgress)` paired with subtle pan `(dx, dy)` and foreground dust/light-ray drift.
3. **Mandatory Real-Video Transition Recipes (`200ms–400ms` overlap between shots):**
   - **Whip-Pan Push:** `offsetX = easeInOut(p) * W` (outgoing `-offsetX`, incoming `W - offsetX`) with horizontal motion-streak alpha.
   - **Zoom-Through Dissolve:** Outgoing `scale(1.0 → 1.32)` + `alpha(1 → 0)`; incoming `scale(0.86 → 1.0)` + `alpha(0 → 1)`.
   - **Light-Leak / Luma Flash Cut:** Warm gold/amber radial flare peaking (`alpha 0 → 0.75 → 0`) across the exact cut midpoint.
   - **3D Parallax Card Wipe:** Incoming shot slides up/in with soft drop shadow (`shadowBlur: 32`) while outgoing dims & scales `1.0 → 0.94`.
4. **Strict Audio-Visual Lock:**
   - Every shot's `t0` and every caption's `t0` MUST come directly from the audio's millisecond transcript (`.words.json` / `CAPS_MAP`). Never invent fixed scene timestamps independent of the audio file.
