# Sacred Reverence & "Safed Noor" Concealment Filter (Zero Behurmati Protocol)

> **MANDATORY HARD GATE:** Whenever **any** video, script, narration, caption, or storyboard mentions or involves a **Nabi / Paigambar / Prophet / Messenger / Rasool**, **their Wives (`Azwaj-e-Mutahharat` / `Biwiyan`)**, or **their Sacred Family (`Ahl al-Bayt` / righteous household)**, this protocol is **100% NON-NEGOTIABLE** across all engines (**Shadow Puppet Theatre**, **Kinetic Motion Graphics**, **Lemo-Opuscar 99-Style Studio**, **Cine-Image-Motion**, and **AI Image Generation**).

---

## 1. Core Mandate: Zero Behurmati & Complete "Safed Noor" Concealment

1. **Cover Body Completely With Pure White Light (`Safed Noor` — सफेद नूर):**
   - **Rule:** Wherever the name or presence of any **Nabi / Paigambar / Prophet / Messenger / Rasool** (and respectfully their **honored Wives & Sacred Family / Ahl al-Bayt**) appears in audio, `.srt`, captions, or scene choreography, **completely cover/replace their physical body with luminous Pure White Noor (`#FFFFFF` opaque radiant light pillar / cloud veil)** so that **no viewer can see, trace, or imagine their physical body, face, or anatomy.**
   - **Never draw a human-shaped outline for them:** Even a black silhouette (`INK` cutout or `human_*.png`) or a glowing body-shaped human figure lets the audience imagine head, shoulders, arms, and body contours. Instead, render a **formless, radiant white pillar or billowing cloud-veil of Safed Noor** (`scripts/safed_noor_veil.js` → `drawSafedNoor(...)` or `assets/images/noor_prophet_veil_white.png` / `noor_family_halo_white.png`).
2. **Zero Disrespect (`Behurmati` Prevention):**
   - Protect **Prophets**, **their Wives**, and **their Family (`Ahl al-Bayt`)** from **every** visual, textual, audio, or stylistic indignity across the entire pipeline.

---

## 2. Protected Entities (Multilingual Detection Scope)

The automated guard (`scripts/noor_respect_guard.py`) and AI director MUST recognize protected references in **English, Hinglish, Urdu-Roman, Hindi (Devanagari), and Arabic**:

| Category | Protected Figures & Titles (Non-Exhaustive) | Visual Rule |
| :--- | :--- | :--- |
| **Prophets & Messengers** (`Nabi`, `Paigambar`, `Rasool`, `Prophet`, `Messenger`, `नबी`, `पैगंबर`, `पैग़ंबर`, `रसूल`, `نبي`, `رسول`) | Hazrat Adam (AS), Sheeth (AS), Idris (AS), Nuh (AS), Hud (AS), Salih (AS), Ibrahim (AS), Lut (AS), Ismail (AS), Ishaq (AS), Yaqub (AS), Yusuf (AS), Ayub (AS), Shuaib (AS), Musa (AS), Harun (AS), Dhul-Kifl (AS), Dawud (AS), Sulaiman (AS), Ilyas (AS), Al-Yasa (AS), Yunus (AS), Zakariya (AS), Yahya (AS), Isa (AS), Khidr (AS), **Muhammad Mustafa ﷺ** | **Mandatory `Safed Noor` Pillar (`#FFFFFF`)** — 100% opaque white radiant concealment, zero body/face/limb silhouette, zero rods/pins |
| **Wives of Prophets** (`Biwi`, `Azwaj-e-Mutahharat`, `Ummahat-ul-Momineen`) | Bibi Hawwa (AS), Bibi Sarah (AS), Bibi Hajirah (AS), Bibi Asiya (AS), Bibi Khadijah (RA), Bibi Aisha (RA), Bibi Hafsa (RA), Bibi Zainab (RA), Bibi Umm Salamah (RA), Bibi Safiyyah (RA), Bibi Mariyah (RA), etc. | **Mandatory `Safed Noor` Veil (`#FFFFFF` Pearl Aura)** — 100% covered in pure white light, zero face/hair/skin/body outline, utmost modesty & honor |
| **Sacred Family / Ahl al-Bayt** (`Family`, `Ahl al-Bayt`, `Ahle Bait`, `Khandan-e-Nabuwat`) | Bibi Fatimah (RA), Hazrat Ali (RA), Imam Hasan (RA), Imam Hussain (RA), Hazrat Abbas (RA), Bibi Maryam (AS), righteous offspring/household (e.g., Habil). *(Note: Non-righteous estranged individuals mentioned in Quranic warnings like Qabil, Abu Lahab, or Canaan are NOT honored with Safed Noor, yet stories about them must still treat the Prophet & pious family with complete dignity.)* | **Mandatory `Safed Noor` Aura / Veil** — zero disrespectful portrayal, zero visible face/anatomy for sacred figures |

---

## 3. Strictly Forbidden Visuals, Lighting & Effects (Red-Line Bans)

When any Prophet, Wife, or Sacred Family member is on-screen or named in the current audio cue (`noor_required_windows`), **NEVER** allow any of the following:

1. **NO Faces, Eyes, Skin, Hair, Beards, or Hands:**
   - Never use `dot()` eye cutouts, facial profiles, `#E8C59E` skin fills, beard arcs, or `gildedMiniatureFigure` / `wcPaintedRobedPerson` / `carveFigure` / `robedFigure` / `adamPuppet` / `hawwaPuppet` anatomy for sacred figures.
2. **NO Black Cutout Silhouettes or `human_*.png` Files:**
   - Never use `human_elder_wise.png`, `human_female_hijab.png`, `human_female_walking.png`, `human_female_dua.png`, `human_family_group.png`, `human_male_standing.png`, etc., to represent a Prophet, their wife, or Ahl al-Bayt.
   - Replace with `assets/images/noor_prophet_veil_white.png` / `noor_family_halo_white.png` or procedural `SAFED_NOOR.drawSafedNoor(...)`.
3. **NO Puppet Control Rods or Joint Pins on Sacred Presences:**
   - Never attach `rods.push(...)` strings/sticks or `pin(...)` metal/hole rivets to a Prophet, Wife, or Ahl al-Bayt presence. Safed Noor floats/radiates naturally with 60fps celestial shimmer (`yOffset` + soft breath).
4. **NO Crimson / Danger / Evil Color Tints on Sacred Figures:**
   - Never pass `crimson: true` or `#FF3B2F` / `#C8321F` body tints to any Prophet, Wife, or Family figure. Crimson danger lighting belongs strictly to antagonists (Shaitan, Pharaoh, Nimrod, Qabil, Abraha) or danger alerts — never to sacred figures.
5. **NO Negative-Invert Strobes (`invert(1)`) or Harsh Glitch Shakes on Sacred Names/Visuals:**
   - In **Pre-Intro Suspense Hooks (`ekta_kapoor_hits`)**: Prefer selecting a hook line about the *mystery, event, or antagonist* rather than a Prophet's name. If a Prophet/Wife/Family name appears in the Pre-Intro hook (`sacred_reverence_mode: true`), `srt_preintro.py` automatically replaces `invert_2f_strobe` and `crimson_red` with **`white_noor_bloom`** and **`gold_light_flare`**, and disables violent camera shake (`<= 1.5px` gentle pulse only).
6. **NO Goofy/Mocking Cartoon Styles (`T21` & `✦` Image-Gen Guard):**
   - Never render Prophets, their wives, or Ahl al-Bayt in `rubber-hose`, `comic-history`, `manga-panels`, `stick-explainer`, `microgame`, or `game-show` cartoon character rigs.
   - For `image-generator` prompts involving scenes from a Prophet's life: explicitly instruct **"No human faces, no visible human bodies or silhouettes — represent sacred presence strictly as a radiant pillar of pure white light (Safed Noor) illuminating desert/architecture/clouds, zero anatomy."**

---

## 4. Engine-by-Engine `Safed Noor` Implementation

Include `<script src="safed_noor_veil.js"></script>` (copied from `~/.gemini/config/skills/puppet-motion-studio/scripts/safed_noor_veil.js`) in every project HTML build:

- **Shadow Puppet Theatre (`story*.js`):**
  - Instead of drawing `INK` robes/heads/limbs inside `pup()`, render **`SAFED_NOOR.drawSafedNoor(ctx, x, y, { kind: 'prophet', scale: 1.15, t })`** directly over the compositor stage (`end(ctx, st, t)` or post-stage glow layer) so the **Pure White Noor (`#FFFFFF`)** is never darkened by `INK` or orange oil-lamp multiplication — it radiates unmistakably as pure white light!
- **Lemo-Opuscar (`T21` — `Gilded Illumination`, `Watercolor`, `Woodcut`, `Whiteboard`, `Dark Documentary`):**
  - **Dark Stages (`Gilded Illumination`, `Radar`, `Night`):** `drawSafedNoor(ctx, x, y, { kind: 'prophet', t, brightStage: false })` emits pure `#FFFFFF` radiant pillar + white rays + ascending Noor motes.
  - **Bright Paper Stages (`Whiteboard`, `Watercolor`, `Woodcut`):** Pass `brightStage: true` so a subtle warm celestial ivory-gold aura halo frames the `#FFFFFF` dazzling opaque core, keeping the Safed Noor radiant and unmistakable even against `#FAF9F5` / `#F2E7D3` paper!
  - **Fail-safe Overlay (`coverWithSafedNoor`):** If any background photo or pre-rendered scene contains a silhouette where a sacred person is referenced, call `SAFED_NOOR.coverWithSafedNoor(ctx, x, y, w, h, t)` to blanket that region in opaque pure white Safed Noor.
- **Cine-Image / Raster Image-Sequence Mode:**
  - Composite `assets/images/noor_prophet_veil_white.png` or `assets/images/noor_family_halo_white.png` with soft Ken Burns breathing (`scale 1.0 → 1.06`) and additive white shimmer — never `human_*.png`.

---

## 5. Script, Hook & Caption Respect Rules (`Behurmati` Filter)

1. **Mandatory Honorifics:**
   - Prophets: `Hazrat ... (AS)` / `Prophet ... (AS)` / `Nabi-e-Kareem ﷺ` / `RasoolAllah ﷺ`.
   - Wives / Ahl al-Bayt: `Bibi ... (AS)/(RA)` / `Hazrat ... (RA)` / `Imam ... (RA)`.
2. **Respectful Hooks (`hooks.json` & `/ig-reel`):**
   - Never apply derogatory, mocking, or roast-style framing (`"mistake"`, `"flop"`, `"scam"`, `"cringe"`, `"exposed"`, `"stupid"`) to a Prophet, Wife, or Family member.
   - When debunking fabricated stories (`T03`, `T12`, `T13`), attack the **fabricated narration / Shaytan's deception / historical myth**, NEVER the Prophet or their family.
3. **Typography Contrast:**
   - When pure white `Safed Noor` illuminates the middle of the stage (`y = 480..1210`), keep Motion Graphics `slabCard` headers cleanly in `y = 220..460` and animated captions inside `y = 1260..1440` with `#140803` thick strokes or a dark frosted pill plate (`rgba(11, 8, 6, 0.78)`) so captions stay 100% legible without cluttering the Noor.

---

## 6. Mandatory Automated Verification Gate (`noor_respect_guard.py`)

Run **before rendering** (Gate 1) and **after building code** (Gate 2):

```bash
# 1. Audit script / SRT / words.json & get exact millisecond Safed Noor timeline:
python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/noor_respect_guard.py audit-script <file.srt_or_words.json>

# 2. Audit entire project folder (checks code, assets, captions, strobes, & Safed Noor coverage):
python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/noor_respect_guard.py audit-project <project_dir>
```

**Gate 2 Visual Audit (`6 PNGs` via `read_file`):**
In addition to safe zones and motion deltas, visually confirm on every rendered PNG where a Prophet, Wife, or Sacred Family member appears:
- [ ] **Zero face, eyes, beard, limbs, or dark human silhouette visible**
- [ ] **Entire figure/spot is covered by dazzling Pure White Safed Noor (`#FFFFFF`)** so nobody can imagine their body
- [ ] **Zero crimson danger glow, invert strobe, puppet rods, or mocking visual elements on sacred presences**
