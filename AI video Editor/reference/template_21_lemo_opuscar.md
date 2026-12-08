# Template T21 — Lemo-Opuscar 99-Style Code-Film Studio (Full Library + 3-Engine Hybrid)

> **हिंदी निर्देश (Mandatory Post-Template Check):** `T21` चुनने के **बाद भी** यूज़र से हमेशा **3 अनिवार्य सवाल** हिंदी में ज़रूर पूछें:
> 1. **कौन-सी स्टाइल चुननी है?** (99 स्टाइल्स में से नाम बताएं, `~/lemo-my-styles/` की अपनी स्टाइल लें, या `MY-STYLES.md` के अनुसार नई कस्टम स्टाइल बनाएं?)
> 2. **एनिमेशन इंजन क्या रखना है? (`Q5A`):** केवल Lemo-Opuscar Code-Film (`Single`), Lemo + Motion Graphics (`2-Engine`), Shadow Puppet + Motion Graphics (`2-Engine`), या **तीनों एनिमेशन का Hybrid (`3-Engine Fusion`: Shadow Puppet Theatre + Kinetic Motion Graphics + Lemo-Opuscar Coded Style)**?
> 3. **एनिमेशन मोशन और पेसिंग कैसे रखना है? (`Q5B`):** High-Energy Viral (`15–30f`), Cinematic Story (`Smooth Crane + ≤60f`), Explainer/Forensic (`Draw-on + 3D Cards`), या **तीनों पेसिंग स्टाइल्स का Hybrid**?

`T21` unlocks the entire **[lemomo-ai/lemo-opuscar](../assets/lemo-opuscar/AGENTS.md)** code-film studio directly inside `/puppet-motion-studio` — **99 film styles across 15 categories**, deterministic HTML/Canvas/WebGL2/Three.js frame-by-frame rendering, physical instrument sampling + Karplus–Strong plucked string synthesis, offline/neural TTS + Whisper verification, automatic reading-time auditing (`readcheck.mjs`), and a custom style designer (`~/lemo-my-styles/`).

---

## 1. Full 99-Style Catalog (15 Categories)

Complete index & folder slugs live in [../assets/lemo-opuscar/styles/README.md](../assets/lemo-opuscar/styles/README.md). Each style has its own 11-section contract in `../assets/lemo-opuscar/styles/<slug>/STYLE.md` and technical build notes in `DEMO.md`.

| Category | Count | Highlight Slugs & Feel |
| :--- | :---: | :--- |
| **01. Edit & Documentary** | 8 | `caption-news`, `newsreel`, `countdown`, `city-symphony`, `visual-investigation`, `kino-montage`, `telestrator`, `news-package` |
| **02. Painting & Illustration** | 5 | `crayon-book`, `watercolor` (*Follow the Rain*), `impasto`, `urban-sketch`, `colored-pencil` |
| **03. Sketch & Board** | 7 | `one-line`, `whiteboard` (*Einstein in Your Pocket*), `chalkboard`, `sketchnote`, `stick-explainer`, `ipad-sketch`, `marker-paper` |
| **04. Traditional Crafts** | 7 | `ink-wash`, `shadow-puppet` (*Hou Yi Shoots the Suns*), `ukiyoe`, `papercut-red`, `paper-lantern`, `stained-glass`, `gilded-illumination` |
| **05. Print & Printmaking** | 8 | `risograph`, `halftone-dossier`, `woodcut`, `engraving`, `silkscreen-poster`, `printed-long-take`, `pop-art`, `vintage-collage` |
| **06. Graphic & Type** | 8 | `swiss-motion`, `spy-titles`, `art-deco`, `pictogram-motion`, `bauhaus-shapes`, `flat-space-explainer`, `text-flash-cuts ✦`, `silhouette-rhythm` |
| **07. Line Diagrams** | 8 | `blueprint`, `iso-infographic`, `teardown`, `hardcore-info`, `precise-mechanism`, `instruction-manual`, `pen-plotter`, `assembly-line-diagram` |
| **08. Cartoons** | 6 | `rubber-hose`, `cel-anime-80s`, `scifi-toon`, `midcentury-toon` (*Meet Pip*), `comic-history ✦`, `manga-panels ✦` |
| **09. Games** | 4 | `pixel-rpg`, `hd-2d`, `microgame`, `game-show` |
| **10. Film & Tape** | 5 | `ascii-crt`, `silent-film`, `backrooms`, `scratch-film`, `double-exposure` |
| **11. Screens & Interfaces** | 6 | `dark-keynote`, `living-screencast`, `hologram-hud`, `desktop-flythrough`, `spreadsheet`, `one-bit-dither` |
| **12. Light & Lines** | 5 | `circuit-board`, `firefly-pointillism`, `flow-field`, `oscilloscope-math`, `neon-tubes` |
| **13. 3D & Miniature** | 8 | `brick-toy`, `paper-popup`, `tilt-shift`, `lowpoly-island`, `glass-product`, `memphis-diorama`, `isometric-picture-book`, `crayon-world` |
| **14. Instruments & Evidence** | 8 | `satellite-briefing`, `briefing-board`, `lidar-survey`, `microscope`, `archive-lighttable`, `security-xray`, `dark-documentary` (*Catching the Moon*), `thermal-camera` |
| **15. Data & Maps** | 6 | `dataviz`, `white-model`, `data-physical`, `transit-map`, `map-explainer`, `pip-simulation` |

> **✦ Image-Generator Styles Note:** Only 3 styles (`text-flash-cuts`, `comic-history`, `manga-panels`) carry `needs: ["image-generation"]`. Check availability via `python3 "$LIB/core/image/gen_image.py" --check` (Codex CLI) or use user-supplied illustrations; never draw stand-in characters for `✦` styles in code.
>
> **🔴 Sacred Reverence & `Safed Noor` Mandate Across ALL 99 Lemo Styles:**
> - **NEVER** draw faces, skin tones (`#E8C59E`), eyes, beards, limbs, or human silhouettes for ANY **Nabi, Paigambar, Prophet, Messenger**, their **Wives (`Azwaj-e-Mutahharat`)**, or **Ahl al-Bayt** inside `gilded-illumination`, `watercolor`, `woodcut`, `whiteboard`, `shadow-puppet`, `ukiyoe`, `midcentury-toon`, or any other Lemo style!
> - **ALWAYS** render/cover their sacred presence completely with **Pure White `Safed Noor`** (`scripts/safed_noor_veil.js` → `SAFED_NOOR.drawSafedNoor(ctx, x, y, { kind, t, brightStage })`, setting `brightStage: true` on light paper styles like `whiteboard`/`watercolor`/`woodcut`) so their body cannot be imagined.
> - **NEVER** depict Prophets, their wives, or Ahl al-Bayt inside mocking/cartoon styles (`rubber-hose`, `comic-history`, `manga-panels`, `stick-explainer`, `microgame`). For `✦` image-gen prompts, explicitly forbid human faces/bodies and describe only radiant pure white light (`Safed Noor`) illuminating scenery/calligraphy. See [sacred_reverence_noor_filter.md](./sacred_reverence_noor_filter.md).

---

## 2. Three-Way Animation Selector After Choosing `T21` (Or Any `T01–T21` Template)

Every time the user chooses `T21` (or any template `T01–T20`), explicitly resolve BOTH **what animation engine(s) to use** and **how the motion feels**:

### A. Animation Engine Modes ("एनिमेशन क्या रखना है?")
1. **तीनों का Hybrid (`3-Engine Fusion` — Recommended for Viral Reels/Explainers):**
   - **Mandatory Engine-Switching Rule:** Do **NOT** paint Shadow Puppet cloth (`lamp() + weave()`) underneath Lemo-Opuscar scenes! Every video MUST visually alternate across distinct full-screen engines per narrative beat so all 3 worlds are unmistakable:
   - **Stage Mode A (Lemo-Opuscar Full-Stage Coded Worlds — `STYLE.md`):** Dedicated full-bleed Canvas/WebGL2 worlds strictly obeying the chosen Lemo styles with **zero puppet cloth behind them** — e.g., `whiteboard` warm glossy `#FAF9F5` board + `0.35x` window sheen + floating markers drawing live progressive diagrams/equations, `watercolor` cotton paper `#F2E7D3` + 3-pass wet pigment washes & flying-white bristles, `gilded-illumination` `#22379a` ultramarine + flat mineral pigments + white-lead triads + burnished gold-leaf squares, `woodcut` carved `#110D0A` woodblock + progressive white V-gouge hatching + single ember color plate, `mid-century-cartoon` flat mid-century vectors, and `dark-documentary` obsidian `#06080C` radar scan + `#B3DBFF` echoes + warm amber telemetry.
   - **Stage Mode B (Shadow Puppet Theatre — Emotional Drama Shots):** Dedicated high-drama confrontation/villain/suspense beats using woven puppet screen cloth, oil-lamp radial glow, colored gels, and articulated backlit silhouette puppets on rods (`y = 480..1210` on `9:16`). Optional hybrid overlap is allowed only via brief puppet rim silhouettes/cameos when narrative demands it, never masking Lemo's signature lighting/paper.
   - **Universal Layer 3 (Kinetic Motion Graphics Overlay):** `free-motion-reel-template` 3D extruded `slabCard`s, `-7deg` `#D9FF3F`/`#FFB347` `markerPill` sweeps, **Ekta Kapoor 3-Hit SRT Pre-Intro** + Black Screen Cut + Series Intro/Outro, and word-by-word 60fps captions (`y = 1260..1440`, automatic frosted dark pill backing whenever a bright `whiteboard`/`watercolor` Lemo scene is active so caption readability stays 100%).
2. **2-Engine Combos:**
   - **Lemo-Opuscar Style + Kinetic Motion Graphics:** Chosen coded style handles all visuals/props while Kinetic Motion Graphics renders 3D slab headers, SRT pre-intro hook, animated captions, and series intro/outro.
   - **Shadow Puppet Theatre + Kinetic Motion Graphics:** Classic `/puppet-motion-studio` hybrid (`T01–T20`).
   - **Lemo-Opuscar Stage + Shadow Puppet Heroes:** Cinematic code-generated painterly/3D world with backlit jointed puppet actors and minimal cards.
3. **Pure Single Engine:**
   - **Pure Lemo-Opuscar Style Only:** Strictly follows [DIRECTOR.md](../assets/lemo-opuscar/DIRECTOR.md), [TECHNIQUE.md](../assets/lemo-opuscar/TECHNIQUE.md), and the chosen `STYLE.md` (including its native subtitle placard, `readcheck.mjs`, `24fps` default or style FPS, and zero 3D slab overlays).
   - **Pure Shadow Puppet Theatre Only** or **Pure Kinetic Motion Graphics Only**.

### B. Motion Pacing Modes ("एनिमेशन कैसे रखना है?")
1. **High-Energy Viral Cuts (`15–30f` micro-cuts):** Shockwave rings, zoom punches, rapid whip transitions, `2f` word stagger.
2. **Cinematic Story (`Smooth Crane + ≤60f`):** Slow dollies (`1/z`), emotional gel shifts, lyrical puppet breathing, held silences before climax.
3. **Explainer / Forensic Draw-On:** Step-by-step single-line stroke writing, radar sweeps, ledger/split-screen proof cards, beat-locked builds.
4. **तीनों पेसिंग स्टाइल्स का Hybrid (Recommended):** Hook/Pre-Intro runs **High-Energy** -> Narrative beats flow **Cinematic** -> Evidence, numbers, and mechanisms draw in **Explainer / Forensic** mode!

---

## 3. Directing Rules & Technical Toolkit (`assets/lemo-opuscar/`)

When running `T21` or using Lemo-Opuscar core tools:

### Step 1 — Initialize Working Library (`~/.lemo-opuscar`)
```sh
sh ~/.gemini/config/skills/puppet-motion-studio/scripts/setup_lemo.sh
# Install tiers only as needed (takes a few minutes first run):
sh ~/.gemini/config/skills/puppet-motion-studio/scripts/setup_lemo.sh deps          # ~350 MB (playwright-core, Chromium, three, numpy/scipy/soxr/pillow)
sh ~/.gemini/config/skills/puppet-motion-studio/scripts/setup_lemo.sh deps voice    # + Kokoro ONNX, edge-tts, faster-whisper
sh ~/.gemini/config/skills/puppet-motion-studio/scripts/setup_lemo.sh deps music    # + numba for pluck.py
```
- Requires **Node 20+**, **ffmpeg 7+**, and **Python 3.11+ (or `uv`)**.

### Step 2 — Directing Workflow ([DIRECTOR.md](../assets/lemo-opuscar/DIRECTOR.md))
- **Treatment First, Demo Later:** Always write `TREATMENT.md` (3 candidate structures, logline/arc, benchmark, shot list, beat sheet, cue map, sound design table) **before** inspecting `styles/<slug>/DEMO.md`! Never copy the demo's story or LemoLab end credits (`grep -rniE "lemo ?lab|opus 5\.5"` check before delivery).
- **Director Quality Targets:** ≥ 4 distinct camera moves, ≥ 2 real silences, ≥ 2 J-cut/L-cut sound transitions, original style-matched instruments (avoid generic piano+strings), strict map/copyright compliance.

### Step 3 — Deterministic Page Contract & Rendering ([core/README.md](../assets/lemo-opuscar/core/README.md))
Every Lemo-compatible scene exposes in `index.html`:
- `window.READY = true` (after all fonts/images load)
- `window.render(t)` (100% deterministic pure function of time `t`, seeded via `/core/lib.js` `mulberry`/`hash`/`vnoise` — safe across parallel workers)
- `window.DUR` (seconds)
- `window.EV` (`[{t, type, ...}]` exported via `events.mjs` for sample-accurate foley in `sfx.py`)
- `window.TEXTS(t)` (`[{id, text, x0, y0, x1, y1, pass?}]` verified by `readcheck.mjs`: hold ≥ `CJK/4.5 + Latin/15 + 1.5s`)

Run from `$LIB` (`~/.lemo-opuscar`):
```sh
node core/render/still.mjs "<project>" 0.5 1.5 --size 1080x1920
node core/render/readcheck.mjs "<project>" --size 1080x1920
node core/render/events.mjs "<project>"
node core/render/video.mjs "<project>" --fps 60 --workers 3 --size 1080x1920 --out "<project>/out/video.mp4"
sh core/render/mux.sh "<project>/out/video.mp4" "<project>/mix.wav" "<project>/<name>.mp4" 60 2
```
- Then export through `deliver_video.py <final.mp4> --project <Name> --mobile-copy --reveal` so it reaches `~/Downloads/PuppetMotionStudio/`.

### Step 4 — Audio, TTS & Custom Style Builder
- **Score & Instruments ([INSTRUMENTS.md](../assets/lemo-opuscar/core/audio/INSTRUMENTS.md)):**
  - `core/audio/sampler.py`: **97 CC0/CC-BY real instruments** (`vsco2ce`, `vcsl`, `salamander`, `freepats`, `karoryfer`), YIN octave-corrected, cross-correlation sustain extension, convolution `room()`, auto `credits()`.
  - `core/audio/pluck.py`: **11 physically modelled plucked strings** (`guqin`, `pipa`, `shamisen`, `koto`, `banjo`, guitars, `harp`, `kalimba`, `music_box`).
  - `core/audio/sfx.py`: procedural foley (`click`, `clack`, `crash`, `whoosh`, `creak`, `thump`, `ding`, `pop`, `rumble`, `heartbeat`, `compress`, `limit`, `add`).
- **Voice Check:** `core/tts/tts.py` (Kokoro offline), `tts_zh.py` (edge-tts, ask user consent before sending text online), `asr_check.py` (faster-whisper word check + `words.json`).
- **Custom Styles ([MY-STYLES.md](../assets/lemo-opuscar/MY-STYLES.md)):** Check `~/lemo-my-styles/README.md` first when the user asks for a custom style; run the 1-question-at-a-time planner, render `styleframe-vs-base.jpg`, verify with a 15–30 s test film, and save to `~/lemo-my-styles/<slug>/`.
