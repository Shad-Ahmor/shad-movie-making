---
name: shad-movie-making
description: >-
  Universal 60fps hybrid movie-making & animation engine for creators of every
  religion, culture, and niche (Islamic, Sanatan/Hindu, Sikh, Christian,
  Buddhist/Jain, History, Science/Tech, Business, and Storytelling). Combines
  Shadow Puppet Theatre, Kinetic Motion Graphics, and the Lemo-Opuscar 99-style
  code-film studio (26 templates T01–T26), tailored by faith, mood, audience,
  and emotion, plus the Instagram Agent and YouTube suites.
---

# Shad Movie Making (Universal 60fps Hybrid Engine)

A unified 60fps animation, viral psychology, and storytelling engine fusing **3 Animation Pillars** — (1) **Shadow Puppet Theatre** (hand-cut backlit silhouettes on pinned rods, colored gels, woven cloth), (2) **Kinetic Motion Graphics** (3D-stacked slab cards, sweeping neon-lime highlighter pills, shockwave bursts, word-by-word animated captions), and (3) **Lemo-Opuscar Code-Film Studio (`T21`)** (**99 coded film styles across 15 categories** + `~/lemo-my-styles/` custom style designer, Canvas/WebGL2/Three.js, sampled & plucked-string scores, TTS + `readcheck`) — alongside **21 deeply engineered templates (`T01–T21`)**, and the complete **13-skill Instagram Agent** + **YouTube Agent** suites.

Built on the **30% Audio / 70% Visual Momentum Law**: audio accounts for ~30% of engagement; the remaining **70%** comes from continuous 60fps visual movement, ≤ 1-second pattern interrupts, Zeigarnik open loops, and suspense payoffs.

---

## 📁 AI Video Editor Workspace Structure (`AI video Editor/`)

All raw media, reference manuals, and final exported videos are organized inside `AI video Editor/`:
- **`AI video Editor/raw footage/`** — Master catalog: [`RAW_FOOTAGE_CATALOG.md`](./AI%20video%20Editor/raw%20footage/RAW_FOOTAGE_CATALOG.md) (**169 assets**):
  - [`🦴 2D Skeleton Animation Modular Rigs/`](./AI%20video%20Editor/raw%20footage/%F0%9F%A6%B4%202D%20Skeleton%20Animation%20Modular%20Rigs/) — 12 Nano Banana modular character & creature rigs (Scholar, Traveler, Woman in Hijab, Wise Elder, Child, Crow/Eagle, White Dove, Arabian Horse, Tech Presenter, etc.).
  - [`🏃 2D Animation Sprite Sheets & Expressions/`](./AI%20video%20Editor/raw%20footage/%F0%9F%8F%83%202D%20Animation%20Sprite%20Sheets%20%26%20Expressions/) — Walk/Run cycles, Hand Gestures Pack, Lip-Sync Mouth Shapes.
  - [`🕌 Islamic & Historical Props/`](./AI%20video%20Editor/raw%20footage/%F0%9F%95%8C%20Islamic%20%26%20Historical%20Props/) — Open Quran/Rehal, Brass Astrolabe, Oil Lamp, Parchment Scroll, Quill & Inkpot, Balance Scale, Camel, Wooden Ship, Hourglass, etc.
  - [`🔬 Science, Space & Tech/`](./AI%20video%20Editor/raw%20footage/%F0%9F%94%AC%20Science%2C%20Space%20%26%20Tech/) — 3D Earth Globe, DNA Helix, AI Neural Brain, Rocket Launch, Golden Microchip.
  - [`📈 Business, Finance & Motion UI/`](./AI%20video%20Editor/raw%20footage/%F0%9F%93%88%20Business%2C%20Finance%20%26%20Motion%20UI/) — Gold Trophy, Growth Arrow, Gold Coins, Bullseye Target, 3D Megaphone.
  - [`🎬 Full-Bleed Cinematic Backgrounds/`](./AI%20video%20Editor/raw%20footage/%F0%9F%8E%AC%20Full-Bleed%20Cinematic%20Backgrounds/) — 5 photorealistic 9:16 backdrops (Kaaba Night Makkah, Arabian Desert Dunes Sunset, Ancient Library of Wisdom, Crimson Stormy Suspense Sky, Emerald Paradise Oasis).
  - [`✨ VFX Overlays/`](./AI%20video%20Editor/raw%20footage/%E2%9C%A8%20VFX%20Overlays/) — 3 pitch-black (`#000000`) Screen/Add overlays (Anamorphic Amber Lens Flare, Gold Dust & Embers, Golden God Rays).
  - [`🌐 Downloaded Open-Source Packs/`](./AI%20video%20Editor/raw%20footage/%F0%9F%8C%90%20Downloaded%20Open-Source%20Packs/) — **2490 open-source transparent PNGs**: `fluent_3d_props` (22), `kenney_cc0_packs` (2374), `spine_skeletal_rigs` (94).
  - `2d_animation/`, `skeleton_animation/` (Spine atlases + bird rig), and `existing_assets/` (117 pre-built scenes/props/VFX; `assets/images` symlinks here).
- **`AI video Editor/reference/`** — All template specs (`T01–T26`, including [`T26_Cinematic_Video_Editing_Template.md`](./AI%20video%20Editor/reference/T26_Cinematic_Video_Editing_Template.md)), [`skeleton_modular_rigs_guide.md`](./AI%20video%20Editor/reference/skeleton_modular_rigs_guide.md), `frame_architecture_60fps.md`, `sacred_reverence_noor_filter.md`, `long_audio_reel_pipeline.md`, and IG/YT psychology guides.
- **`Brand Kit/brand-kit.md`** — Visual style profile (font hierarchy, text casing, jump-cut speed, pause thresholds, zoom scaling, SFX, color grading).
- **`AI video Editor/bgm_library/`** — Central BGM & Soundtracks store ([`BGM_CATALOG.md`](./AI%20video%20Editor/bgm_library/BGM_CATALOG.md)). Scan new tracks with `ffprobe` + `whisper` (speech-to-text) + energy profiling to tag mood/genre, duck `-14 dB` to `-18 dB` under narration, or download missing moods directly here for reuse.
- **`AI video Editor/exports/`** (and `Exports/[PROJECT_NAME]_Final.mp4`) — All final exported `.mp4` videos go here automatically (via `scripts/deliver_video.py`, alongside `~/Downloads/PuppetMotionStudio/`) without modifying original raw footage.

---

## Step 00: Crash-Recovery Check (MANDATORY FIRST CHECK — Resuming After Any Interruption)

यदि किसी पुराने प्रोजेक्ट फ़ोल्डर में पहले से **`00_Pipeline/PROGRESS.md`** और **`00_Pipeline/MANIFEST.md`** मौजूद हैं (जैसे इंटरनेट जाने, कोटा/लिमिट ख़त्म होने, लैपटॉप/Antigravity बंद होने, या नया चैट टैब खोलने के बाद एजेंट को पिछला संदर्भ याद न हो):
1. **तुरंत चलाएं / पढ़ें:**
   ```bash
   python3 ~/.gemini/config/skills/shad-movie-making/scripts/long_reel_pipeline.py status <project_dir>
   ```
   और `00_Pipeline/PROGRESS.md` (`QUICK CRASH-RECOVERY CONTEXT`), `00_Pipeline/MANIFEST.md`, व `00_Pipeline/ANIMATION_SYNC_PLAN.md` को पढ़ें।
2. **सीधे वहीं से Resume करें:** जो Parts `COMPLETE` हो चुके हैं उन्हें दोबारा न बनाएं; जो Part `WORKING`, `STARTED`, `WAITING`, `FAILED`, या `PENDING` है, सीधे उसके लॉक किए गए **Audio MP3 + Caption SRT/Words JSON + Story MD + Animation & Sync Plan MD** को पढ़कर उसी micro-step से काम आगे बढ़ाएं।

---

## Step 0: Auto-Diagnostic Intake — ALWAYS ASK IN HINDI (हर बार हिंदी में पूछें)

Whenever the user invokes `/shad-movie-making` (with or without an uploaded audio file, script, or topic), **immediately** do two things before building:
1. **If an audio file is attached:** Immediately run ALL diagnostic analyzers:
   - `python3 ~/.gemini/config/skills/shad-movie-making/scripts/srt_preintro.py transcribe <audio> --use-uv` (पूरे ऑडियो को millisecond-accurate `.srt` + `.words.json` में बदलने के लिए — हर कैप्शन और शब्द के सटीक सेकंड व मिलीसेकंड रिकॉर्ड करने के लिए)।
   - `python3 ~/.gemini/config/skills/shad-movie-making/scripts/analyze_audio_sync.py <audio>` (exact duration, speech density, `/yt-edit` dead-air gaps `> 0.35s`, और natural pause gaps मापने के लिए)।
   - **यदि ऑडियो `> 60.0s` (1 मिनट से बड़ा) है और Instagram Reel बनानी है:** तुरंत यह भी चलाएं:
     ```bash
     python3 ~/.gemini/config/skills/shad-movie-making/scripts/long_reel_pipeline.py analyze <audio> --words-json <file.words.json>
     ```
     (ताकि पूरी `.srt` कहानी को समझकर बिना किसी शब्द/भाव के नुकसान के सटीक `zero-loss` स्प्लिट कट पॉइंट्स तय किए जा सकें!)
2. **MANDATORY HINDI QUESTIONNAIRE (`ask_question` में सभी सवाल और विकल्प हिंदी में पूछें):**
   Whether starting fresh OR selecting **any template (`T01–T21`)** — **INCLUDING even if the user already named a template (`T21 Lemo-Opuscar` या `T01–T20`) in their prompt** — **ALWAYS ask the user all of the following in clear Hindi every time** (`ask_question` labels + options in Hindi):
   - **1. वीडियो टाइप — सीरीज या इंडिविजुअल? (Series vs Individual — MANDATORY FIRST CHECK):**
     - **यह वीडियो किसी सीरीज का हिस्सा है (Multi-Part Series)** या **इंडिविजुअल / स्टैंडअलोन वीडियो (Individual Video)** है?
     - **यदि सीरीज (Series) है, तो ये भी पूछें:**
       - **सीरीज का नाम (Series Name)** क्या है?
       - **यह कौन-सा पार्ट है?** `Part 1 (पहला पार्ट)` / `Part 2+ (बीच का पार्ट)` / `Final / Last Part (आखिरी पार्ट)`।
       - **पिछले पार्ट का क्विक प्रीकैप (Part 2+ के लिए):** पिछले पार्ट की कौन-सी मुख्य बात 2 सेकंड में दिखानी है?
       - **सस्पेंस / अलर्ट हुक (Pre-Intro 1–2s):** इस पार्ट का सबसे चौंकाने वाला, विवादास्पद (controversial), दुर्घटना/घटना (accident/incident), या **अधूरी जानकारी (half-information)** वाला हिस्सा कौन-सा है?
     - **यदि इंडिविजुअल (Individual) है:** सीरीज का `series_intro.ogg` ("अब तक आपने देखा...") और `series_outro.ogg` ("बाकी कहानी के लिए फॉलो करें...") **बिल्कुल इस्तेमाल नहीं होंगे** — इसके लिए टॉपिक के अनुसार अलग कस्टम Intro और Outro बनेंगे।
    - **1B. धर्म, संस्कृति और विषय श्रेणी (Universal Faith, Culture & Niche BGM — MANDATORY):**
      - **यह वीडियो किस धर्म, संस्कृति या विषय के लिए है?** (`Islamic` / `Sanatan (Hindu)` / `Sikh` / `Christian` / `Buddhist / Jain` / `History & Documentary` / `Science & Tech` / `Business & Finance` / `General Storytelling`).
      - **Islamic Video:** बंडल्ड दोनों इस्लामिक ऑडियो (`islamic_emotional_bg.mp3` और `islamic_praise_allahumma.mp3`) को स्क्रिप्ट व नरेशन के भाव के अनुसार अपने-आप अरेंज करके लगाया जाएगा।
      - **Sanatan / Sikh / Christian / Buddhist / Other Faiths & Non-Religious Niches:** इस्लामिक BGM **बिल्कुल नहीं** लगेगा। हर धर्म/विषय के अनुसार उपयुक्त मूड, कलर पैलेट और BGM चुनें (`AI video Editor/bgm_library/` के रॉयल्टी-फ़्री ट्रैक, यूज़र का दिया हुआ BGM/भजन/कीर्तन/हाइम, या Lemo `sampler.py`/`pluck.py` स्कोर) — जैसे *Sanatan/Vedic* (Saffron/Gold, Flute/Sitar/Temple ambience), *Sikh* (Royal Blue/Gold, serene Kirtan/Rabab mood), *Christian* (Warm Amber/Cathedral light, Piano/Choir pad), *Buddhist/Jain* (Lotus/Zen, Singing Bowl/Flute), *Science/Tech* (Blueprint/Neon), *Business* (Obsidian/Gold).
    - **1C. 🔴 सार्वभौमिक पवित्र सम्मान व "नूर / दिव्य आभा" फ़िल्टर (Universal Sacred Reverence Gate — ALL RELIGIONS, ZERO DISRESPECT):**
      - **किसी भी धर्म के पूजनीय व्यक्तित्व, नबी/पैगंबर/रसूल, अवतार, गुरु, संत या पवित्र प्रतीकों के लिए सम्मान अनिवार्य है:**
        - **Islamic Prophets / Ahl al-Bayt / Sahaba (`Safed Noor Veil`):** वीडियो में जहाँ-जहाँ नबी, पैगंबर, रसूल, या उनकी पत्नी/अहले बैत का प्रसंग आए, **उनके पूरे शरीर को चमकते हुए शुद्ध सफ़ेद नूर (`#FFFFFF` Pure White Radiant Noor — `scripts/safed_noor_veil.js` या `assets/noor/noor_prophet_veil_white.png` / `noor_family_halo_white.png`) से पूरी तरह ढक दें** — न चेहरा, न हाथ-पैर, न काला सिल्हूट, न पपेट रॉड।
        - **Hindu / Sanatan Deities & Rishis / Sikh Gurus / Christian / Buddhist / Jain Sacred Figures:** यूज़र से `ask_question` में पूछें कि पूजनीय स्वरूप को कैसे दिखाना है (`Pure White/Golden Divine Light`, `Sacred Halo Silhouette`, `Respectful Classical Art`, या `Symbolic / Temple Emblem Only`)।
        - **जीरो बेहुर्मती / Zero Mockery (सभी धर्मों के लिए):** किसी भी धर्म के पूजनीय व्यक्तित्व पर लाल/ख़तरनाक टिंट (`crimson`), नेगेटिव इनवर्ट स्ट्रोब (`invert(1)`), मज़ाकिया कार्टून/स्टिक-फिगर, पपेट डोरी/कील (`pin`/`rods`), या अपमानजनक क्लिकबेट बिल्कुल न लगाएं। पूरा स्पेक: [sacred_reverence_noor_filter.md](./AI video Editor/reference/sacred_reverence_noor_filter.md).
   - **2. प्लेटफ़ॉर्म, साइज़ और वीडियो क्वालिटी (4K vs 1080p — ALWAYS ASK BEFORE BUILDING):**
     - **कभी भी बिना पूछे 4K रेंडर न करें — यूज़र से हमेशा पूछें कि वीडियो `1080p Full HD` में बनाना है या `4K UHD` में**, क्योंकि कम RAM / लो-कॉन्फ़िग PC पर 4K रेंडरिंग बहुत स्लो हो सकती है या क्रैश/अटक सकती है:
       - **Full HD `1080p @ 60fps` (`1080×1920` वर्टिकल / `1920×1080` लैंडस्केप — सभी PCs के लिए सुरक्षित व तेज़):** हर सिस्टम पर तेज़ी से रेंडर होता है, छोटा फ़ाइल साइज़ (`~25–60 MB`), और Instagram/YouTube पर स्मूद चलता है।
       - **True 4K UHD `4K @ 60fps` (`2160×3840` वर्टिकल / `3840×2160` लैंडस्केप — हाई-कॉन्फ़िग PC `16GB+ RAM` के लिए):** अल्ट्रा-शार्प `2×` वेक्टर सुपरसैंपलिंग। *(चेतावनी: लो-कॉन्फ़िग PC में न चुनें।)*
     - **Instagram Reels (अनिवार्य 9:16 — `1080×1920` या `2160×3840` @ 60fps):** Instagram चुनते ही वीडियो हमेशा strictly **9:16 वर्टिकल** बनेगा—**दोनों Shadow Puppet स्टेज और Motion Graphics पूरी स्क्रीन पर natively रेंडर होंगे** (`1080×1920` लॉजिकल ग्रिड पर `RENDER_SCALE = 1` for 1080p या `RENDER_SCALE = 2` for 4K, कभी भी `9:16` के अंदर छोटा `16:9` बॉक्स नहीं बनेगा), और `820px` सेफ़ कॉलम (`y=220..1440`, दायां `230px` और नीचे का `300px` पूरी तरह साफ़) रहेगा।
     - **YouTube Shorts (अनिवार्य 9:16 — `1080×1920` या `2160×3840` @ 60fps):** 9:16 वर्टिकल + लूप-बैक कंप्लीशन फोकस (`/yt-shorts`)।
     - **YouTube Long-Form (16:9 — `1920×1080` या `3840×2160` @ 60fps):** लैंडस्केप डॉक्यूमेंट्री स्टाइल (`/yt-package`, `/yt-retention`, `/yt-script`)।
   - **3. टेम्पलेट और मूड चुनें (`T01–T25`):**
     - ऑडियो/टॉपिक के मूड, अवसर और दर्शक के हिसाब से `T01–T20` ([templates_01_10.md](./AI video Editor/reference/templates_01_10.md) और [templates_11_20.md](./AI video Editor/reference/templates_11_20.md)), **`T21 — Lemo-Opuscar 99-स्टाइल कोड स्टूडियो` ([template_21_lemo_opuscar.md](./AI video Editor/reference/template_21_lemo_opuscar.md))**, **`T22–T24` ([viral_visual_styles_22_24.md](./AI video Editor/reference/viral_visual_styles_22_24.md))**, और **`T25 — Kohistani 3D Atlas`**:
       - **`T22 Paper Kinetic Collage`** (क्रीम पेपर, कोबाल्ट-ब्लू + इटैलिक सेरिफ़ मिक्स्ड टाइपोग्राफ़ी, लाल अंडरलाइन व साइड-पीकिंग कैरेक्टर स्टिकर्स)
       - **`T23 2D Vector Cartoon`** (फुल-स्क्रीन स्काई/सिटी/समुद्र/पहाड़ बैकड्रॉप, आउटलाइन्ड आर्टिकुलेटेड 2D कैरेक्टर्स व प्रॉप्स)
       - **`T24 3D Minimalist Pawn Studio`** (डार्क स्लेट-ऑब्सीडियन 3D स्पॉटलाइट स्टेज, लेफ्ट बोल्ड गोल्ड हेडलाइन, 3D पॉन व पेडेस्टल, फ़्रॉस्टेड सबटाइटल पिल)
       - **`T25 Kohistani 3D Atlas`** (Esri 3D Shaded Relief मैप + `MovingMapObject` गोल्ड-रिबन बैनर/कारवाँ/कश्ती + `StickmanActor` [`talk`/`point`/`worship`/`think`/`shock`] + `SafedNoorAura` + Editorial Italic Serif **Active-Word-Only Box** कैप्शन, Native `60fps` `cinematic-film` इंजन — [engine.py](./references/cinematic_film_skill/scripts/engine.py))
     - **Kinetic Typography Engine (`iart-ai/kinetic-typography-skills`):** सभी टेक्स्ट/हेडलाइन/कैप्शन एनिमेशन के लिए [kinetic-typography/SKILL.md](../kinetic-typography/SKILL.md) और [reveal-recipes.md](../kinetic-typography/references/reveal-recipes.md) लागू करें — `easeOutExpo` (`cubic-bezier(0.16, 1, 0.3, 1)`), **Mask-Clip Rise** (`translateY(110%)→0`), **Directional Wipe**, **Blur-In**, **20–40ms Per-Character Stagger**, और **Variable-Font Weight / Stroke Draw-On**।
     - **Short-Form & Caption Pack (`iart-ai/tiktok-video-skills`):** वर्ड-टाइम्ड कैप्शन ([caption-animation](./references/tiktok_video_skills/caption-animation/SKILL.md)), रिटेंशन पेसिंग ([short-form-video](./references/tiktok_video_skills/short-form-video/SKILL.md)), लोअर-थर्ड्स ([lower-thirds](./references/tiktok_video_skills/lower-thirds/SKILL.md)), और काउंटडाउन/फ़्लिप डिजिट्स ([countdown-video](./references/tiktok_video_skills/countdown-video/SKILL.md)) का उपयोग करें।
      - **Frame-by-Frame Motion & Animated Map Standard (`cinematic_film_skill/scripts/engine.py`):** वीडियो कभी भी स्टैटिक इमेज कलेक्शन जैसा न लगे:
        1. हर `Print(...)` में **continuous frame-by-frame Ken Burns zoom/pan + floating bob/sway** (`ken_burns=True` default) अनिवार्य है।
        2. जहाँ भी किसी शहर/कबीले/देश (Location) की बात हो, वहाँ `make_map.py` + `GeoMap` + `RegionFill` + `Route` + **pulsing radar `XMarker`** का उपयोग करें।
        3. पूरे कैनवास पर `AmbientMotes` (तैरते हुए डस्ट/नूर कण) और किसी नबी/पैगंबर के लिए `SafedNoorAura` (साँस लेता हुआ शुद्ध सफ़ेद नूर + पल्स रिंग) लगाएं।
        4. कैप्शन हमेशा **1-लाइन (3–4 words, 60–86px auto-fit)** + **Editorial Italic Serif + Emerald/Teal Bold Italic Highlight** (यूज़र रेफ़रेंस *Tabhi Allah ne bheja / Ek Kawwa* स्टाइल) + **Left-to-Right cubic ease-in-out glide/fade** + **Left-to-Right word-by-word narration highlight sweep** में हों।
        5. **Frame Rate Standard:** Instagram Reels / Shorts हमेशा **Native 60 fps** या **Native 120 fps** (`Film(..., fps=120)` — कभी convert/interpolate नहीं, सीधे 120 frames/sec रेंडर करें)।
        6. **Stickman + Cinematic Hybrid (`kaomei/stickman-video-director` + `StickmanActor`):** केवल फोटो/मैप से वीडियो बोरिंग न लगे, इसलिए सिनेमैटिक एविडेंस बोर्ड और मैप के साथ **`StickmanActor`** (`talk`, `walk`, `point`, `worship`, `shock`, `think`) का उपयोग करें ([stickman_video_director](./references/stickman_video_director/skills/directing-stickman-videos/SKILL.md))। **नियम:** स्टिकमैन केवल आम लोगों/कबीलों/नैरेटर के लिए है; किसी भी नबी/पैगंबर/पत्नी/अहले बैत के लिए **कभी स्टिकमैन न लगाएं** — उनके लिए हमेशा शुद्ध `SafedNoorAura` + `Safed Noor` ही रखें।
        7. **Interactive Animated Map ("The Kohistani" Style — MANDATORY `ask_question`):** यदि स्क्रिप्ट/ऑडियो में कोई भी लोकेशन, शहर, देश, कबीला या यात्रा (Location / Route) हो, तो मैप रेंडर करने से पहले AI एजेंट **हमेशा `ask_question` से यूज़र को बताएगा और पूछेगा:**
           - **Detected Locations:** ऑडियो/स्क्रिप्ट में कौन-कौन सी लोकेशन डिटेक्ट हुई हैं (`From -> To`, जैसे `Qaum-e-Nuh -> Banu Kalb -> Huzail -> Murad`)।
           - **Moving Map Object (`MovingMapObject`):** मैप पर एक जगह से दूसरी जगह मूव होने के लिए कौन-सा ऑब्जेक्ट रखें (`Banner / Flag`, `Wooden Ship / Ark`, `Caravan`, `Crossed Swords`, `Directional Arrow`, या नबी के लिए `Safed Noor Orb`)।
           - **Situation & Colorful Map Theme:** सिचुएशन के अनुसार मैप के रंग (जैसे *The Kohistani* स्टाइल: *Parchment Land + Azure Sea + Emerald/Crimson Territory Fills + Gold Ribbon Labels*) कन्फ़र्म करें।
        8. **Cinematic Video Type Selection (MANDATORY `ask_question`):** जब भी यूज़र `cinematic` / `cinematic-film` स्टाइल में वीडियो बनाने को कहे, **हर बार पहले `ask_question` से पूछें कि किस टाइप का Cinematic वीडियो बनाना है:**
           - `Dark Evidence Board (wall / charcoal)` — डार्क बोर्ड, स्पॉटलाइट, लाल पिन-डोरी और गोल्ड/एमरल्ड हाइलाइट्स
           - `Warm Paper Editorial (paper)` — क्रीम ग्रिड/पेपर बैकग्राउंड + डार्क इंक व एमरल्ड-ग्रीन इटैलिक सेरिफ़ कैप्शन
           - `Night Celestial Spiritual (night)` — गहरा नीला/काला आसमान, चमकता सफ़ेद नूर व सितारे
           - `Blueprint Tactical Map (blueprint)` — टेक्निकल ब्लूप्रिंट ग्रिड व ग्लोइंग मैप रूट्स
           - `Studio Minimalist (studio)` — साफ़ मॉडर्न स्टूडियो स्टेज
     - **Data & Infographic Pack (`iart-ai/data-animation-skills`):** नंबर/तुलना/टाइमलाइन दृश्यों में एनिमेटेड इन्फोग्राफ़िक्स ([animated-infographic](./references/data_animation_skills/animated-infographic/SKILL.md)), चार्ट रेस ([chart-animation](./references/data_animation_skills/chart-animation/SKILL.md)), और प्रेज़ेंटेशन स्लाइड सीक्वेंस ([presentation-video](./references/data_animation_skills/presentation-video/SKILL.md)) चलाएं।
     - **Motion Verification Tools (`iart-ai/motion-skills`):** रेंडर जांचने के लिए [iart_motion_tools](./references/iart_motion_tools/README.md) (`seek-shot.sh`, `contact-sheet.sh`, `probe-mp4.sh`) उपलब्ध हैं।
     - **Remotion Motion Graphics (`haidrrrry/claude-remotion-skill`):** React/Remotion मोशन ग्राफ़िक्स, डिज़ाइन नियम और कंपोनेंट पैटर्न के लिए [remotion_motion_graphics/SKILL.md](./references/remotion_motion_graphics/SKILL.md), [motion-patterns.md](./references/remotion_motion_graphics/references/motion-patterns.md), और [design-rules.md](./references/remotion_motion_graphics/references/design-rules.md) का उपयोग करें।
     - **Stickman 2D/3D Engine & Foley SFX (`krishnagoswami52/stickman-skill` — Safed Noor Upgraded):** 2D/3D स्टिकमैन कैरेक्टर एनिमेशन व बंडल्ड रियल फ़ोली `sfx/*.ogg` के लिए [stickman_skill/SKILL.md](./references/stickman_skill/SKILL.md) और [engine/](./references/stickman_skill/engine) उपयोग करें — **नियम:** स्टिकमैन केवल सामान्य लोगों/भीड़/विरोधियों के लिए है; किसी भी नबी/पैगंबर/पत्नी/अहले बैत पर हमेशा **Pure White `Safed Noor`** लागू रहेगा।
     - **Cinematic Board & Skia Film Engine (`Moh4696/cinematic-skill`):** लगातार एक ही वर्ल्ड/एविडेंस बोर्ड पर ग्लाइड करने वाले कैमरा, स्पॉटलाइट, `make_map.py`, `prep_assets.py` कलर ग्रेडिंग, और वर्ड-टाइम्ड डॉक्यूमेंट्री बीट्स के लिए [cinematic_film_skill/SKILL.md](./references/cinematic_film_skill/SKILL.md) और [references/](./references/cinematic_film_skill/references) का उपयोग करें।
     - **Topic-Matched Raw Footage Lock ([raw_footage_topic_index.md](./references/raw_footage_topic_index.md)):** हर क्यू के बोले गए शब्दों के अनुसार `assets/raw_footage/` और `assets/images/` (`topic_visual_map.json`) से सटीक बैकग्राउंड व प्रॉप चुनें।
     - **3B. यदि `T21 (Lemo-Opuscar)` चुना जाए (या Hybrid में Lemo स्टाइल लेनी हो):** 99 स्टाइल्स (जैसे *Whiteboard Explainer*, *Watercolor Brush*, *Mid-century Cartoon*, *Radar Sweep Documentary*, *Blueprint*, *Swiss Motion*, *Ukiyo-e*, *Chalkboard*, *Paper Pop-up Book*, `✦` इमेज-जेन स्टाइल्स) या यूज़र की सेव की हुई `~/lemo-my-styles/` कस्टम स्टाइल में से कौन-सी स्टाइल रखनी है, या `MY-STYLES.md` के अनुसार नई कस्टम स्टाइल बनानी है — यह स्पष्ट चुनवाएं।
   - **4. कलर थीम और लाइटिंग स्टाइल (Color & Lighting Style — हर टेम्पलेट के लिए हिंदी में पूछें):**
     - **टेम्पलेट / स्टाइल का डिफ़ॉल्ट कलर (Recommended)** — चुने हुए टेम्पलेट या Lemo `STYLE.md` की विशेष लाइटिंग, जेल और हाइलाइटर रंग।
     - **डार्क शैडो थिएटर + नियॉन लाइम (`#140804` + `#D9FF3F` + `#FFB347`)** — हाई-कंट्रास्ट वायरल लुक।
     - **क्रीम एडिटोरियल + नियॉन लाइम (`#F2EFE7` + `#D9FF3F` + `#111111`)** — क्लीन मॉडर्न मोशन कार्ड स्टाइल।
     - **डार्क क्रिमसन सस्पेंस (`#0B0303` + `#FF3B2F` + `#D9FF3F`)** — मिस्ट्री/थ्रिलर के लिए।
     - **कस्टम कलर (अपनी पसंद के रंग बताएं)**।
   - **5. 🚨 POST-TEMPLATE ANIMATION SELECTOR — हर बार पूछें (`T01–T21` चुनने के बाद भी अनिवार्य!):**
     > **HARD RULE:** यूज़र ने चाहे `T21 (Lemo-Opuscar)` चुना हो या `T01–T20` में से कोई भी टेम्पलेट चुना हो, **हर बार** टेम्पलेट तय होने के बाद ये दोनों सवाल अनिवार्य रूप से पूछें:
     - **5A. एनिमेशन प्रकार क्या रखना है? (Which Animation Engine / Hybrid Mode?):**
       1. **तीनों एनिमेशन का Hybrid (`3-Engine Fusion` — Recommended):** **Shadow Puppet Theatre** (कटआउट सिल्हूट, रॉड्स, लैंप) + **Kinetic Motion Graphics** (3D स्लैब कार्ड्स, `-7deg` लाइम/एम्बर पिल्स, `shockBurst`, शब्द-दर-शब्द कैप्शन) + **Lemo-Opuscar Code-Film Style** (Whiteboard ड्रॉ-ऑन / Watercolor / Blueprint / Radar / 3D — तीनों का एक सिंक्ड हाइब्रिड!)। *(यदि `T01–T20` चुना है, तो बताएं कि साथ में कौन-सी Lemo स्टाइल बैकग्राउंड/एक्सप्लेनर लेयर में जुड़नी चाहिए।)*
       2. **कोई 2 एनिमेशन का Hybrid:** `Shadow Puppet + Motion Graphics` / `Lemo-Opuscar Style + Motion Graphics Cards` / `Shadow Puppet + Lemo-Opuscar Stage`।
       3. **केवल एक शुद्ध एनिमेशन (`Single Engine Only`):** `केवल Shadow Puppet` / `केवल Kinetic Motion Graphics` / `केवल Lemo-Opuscar Code-Film Style (DIRECTOR.md + STYLE.md)`।
     - **5B. एनिमेशन कैसे रखना है? (Motion Grammar & Pacing):**
       1. **हाई-एनर्जी वायरल रील मोशन (`15–30` फ्रेम माइक्रो-कट्स, तेज़ शॉकवेव + कैमरा ज़ूम-पंप)**
       2. **सिनेमैटिक कहानी मोशन (स्मूथ क्रेन मूवमेंट, गहरी भावनात्मक लाइटिंग, हर `≤ 60` फ्रेम में पपेट/सीन बदलाव)**
       3. **फ़ोरेंसिक / एक्सप्लेनर ड्रॉ-ऑन मोशन (स्प्लिट-स्क्रीन 3D स्लैब कार्ड्स + स्टेप-बाय-स्टेप वाइटबोर्ड/ब्लूप्रिंट ड्रॉ-ऑन ग्राफ़िक्स)**
       4. **तीनों मोशन स्टाइल्स का Hybrid (Recommended):** Pre-Intro & Hook में **High-Energy** -> कहानी में **Cinematic** -> फैक्ट्स/सबूत पर **Explainer / Draw-On**!
   - **6. कैप्शन स्क्रिप्ट, ऑडियो स्प्लिट (>60s Reels) और वायरल लक्ष्य (Captions, Split & Goal — हिंदी में पूछें):**
     - **कैप्शन भाषा:** Hinglish (रोमन हिंदी — डिफ़ॉल्ट) या शुद्ध देवनागरी हिंदी (`Mukta` फ़ॉन्ट)।
     - **ऑडियो लंबाई (>60s / 1 मिनट से बड़ा होने पर Instagram Reel के लिए):** AI पहले पूरे ऑडियो का `.srt` + कहानी पढ़कर सुझाएगा कि कितने Parts (`~45–60s` प्रति भाग) और किन सटीक pause-gap पॉइंट्स पर बिना किसी लॉस के तोड़ा जाए — यूज़र से पुष्टि लें कि सुझाए गए Parts में तोड़कर एक-एक करके सभी Reels बनाएं (या सिंगल वीडियो)? और `>0.35s` खाली जगह (`/yt-edit`) ट्रिम करें?
     - **मुख्य वायरल लक्ष्य:** ज़्यादा **Shares/DMs**, **Saves**, **Comments/बहस**, या **Followers बढ़ाना**?

---

## 🔴 SERIES vs INDIVIDUAL & MULTI-PART STRUCTURE (MANDATORY — कभी Skip न करें)

यह rule **Step 0** में confirm किए गए Video Type पर निर्भर करता है:
- **यदि वीडियो Individual (स्टैंडअलोन) है:** नीचे दिए गए `series_intro.ogg` और `series_outro.ogg` **बिल्कुल लागू नहीं होंगे** — उस वीडियो के टॉपिक के हिसाब से अलग, कस्टम Intro और Outro बनाए जाएंगे (हालांकि Pre-Intro `1–2s` Suspense Alert Hook + Black Screen Cut किसी भी वीडियो में retention के लिए इस्तेमाल हो सकता है)।
- **यदि वीडियो किसी Series का हिस्सा है (2 या अधिक Parts):** नीचे दिया गया पूरा ढांचा **अनिवार्य (HARDCODED)** है:

### सीरीज वीडियो का पूरा ढांचा (हर Part के लिए):

```
[1. PRE-INTRO SUSPENSE ALERT HOOK (1–2s, ALWAYS)]
   → [2. BLACK SCREEN ANIMATION (0.35–0.5s, ALWAYS)]
   → [3. SERIES INTRO + QUICK PRECAP (2.41s, Part 2+ ONLY — NEVER Part 1)]
   → [4. MAIN VIDEO CONTENT]
   → [5. SERIES OUTRO (8.05s, ALL Parts EXCEPT Final/Last Part)]
```

### 1. ⚠️ SRT-DRIVEN PRE-INTRO SUSPENSE ALERT HOOK (`1.5s–2.2s` — हर वीडियो की शुरुआत में, Intro से पहले)
- **अनिवार्य 4-Step AI Pre-Intro Pipeline (SRT से Audio + Motion Graphics):**
  1. **Step 1A — पूरे Audio का Millisecond SRT बनाना:** सबसे पहले पूरे अटैच्ड ऑडियो को **मिलीसेकंड-सटीक `.srt` और `.words.json`** (`start_ms`, `end_ms` हर शब्द और लाइन के लिए) में कन्वर्ट करें:
     ```bash
     python3 ~/.gemini/config/skills/shad-movie-making/scripts/srt_preintro.py transcribe <audio> --use-uv
     # (ऑफ़लाइन Fallback: ffmpeg 10ms RMS एनर्जी + AI ट्रांसक्रिप्शन के लिए `align-lines <audio> <lines.txt>`)
     ```
  2. **Step 1B — AI Agent द्वारा पूरा `.srt` पढ़कर Viral Hook चुनना (`/ig-plan` + `/ig-reel` 26 Formulas):** AI एजेंट **पूरे `.srt` (या संबंधित Part के SRT हिस्से) को खुद प्रोसेस करेगा** और उसमें से वह `1–2` लाइंस (`~1.5s–2.2s`, `4–10` शब्द) चुनेगा जो `/ig-reel` के **26 Viral Hook Formulas (`PROOF` / `TEACH` / `OPINION` / `STORY`)** और *"अधूरी जानकारी ख़तरे की निशानी होती है"* मनोविज्ञान के अनुसार सबसे ज़्यादा **सस्पेंस, सटीक नंबर/कॉस्ट, विरोधाभास, या अधूरा सवाल** पैदा करे *(साधारण ओपनिंग लाइन कभी न चुनें)*:
     - **Viral Hook Keywords (Hindi / Hinglish / English Triggers):**
       - *Numbers & Stakes:* सटीक संख्या (`950 saal`, `5`, `1`, `100%`, `ek raat`, `poori duniya`, `keemat`, `cost`, `lost`) — *"Numbers over adjectives"*.
       - *Contradiction / Secret:* `lekin`, `magar`, `asal mein`, `koi nahi batata`, `andaaza bhi nahi tha`, `stop`, `never`, `galat`, `raaz`, `sach`, `saboot`.
       - *Mid-Sentence / Open-Loop:* `aur phir`, `lekin tabhi`, `sawaal yeh tha`, `kya hua jab`.
     - **Dual-Hook Rule (Frame 1 On-Screen Card ≤ 6 Words):** Spoken hook और On-Screen hook अलग लिखें — Frame 1 (`0.00s`) पर तुरंत `≤ 6` शब्दों का बोल्ड On-Screen Hook Card (जैसे `950 SAAL KA INTEZAAR`, `5 MOORTIYAN = POORI TABAHI?`) + motion दिखाएं क्योंकि दर्शक सुनने से पहले पढ़ता है।
  3. **Step 1C — Exact Millisecond पर Audio कट करना:** चुनी हुई `.srt` लाइन के सटीक `start_ms` और `end_ms` निकालकर मूल ऑडियो से वही हिस्सा काटें (बिना मुख्य वीडियो से हटाए, क्योंकि यह flash-forward टीज़र है):
     ```bash
     python3 ~/.gemini/config/skills/shad-movie-making/scripts/srt_preintro.py cut <audio> --words-json <file.words.json> --ids <cue_ids> --out preintro_voice.wav
     ```
  4. **Step 1D — SRT शब्दों के अनुसार Motion Graphics + Ekta Kapoor Triple-Hit (`3x "क्या... क्या... क्या..."`):** `cut` कमांड से निकले `preintro_voice.spec.json` के exact मिलीसेकंड शब्द टाइमस्टैम्प (`rel_start_ms`, `rel_end_ms`) पर Motion Graphics बनाएं:
     - **Colors & Typography:** Deep Obsidian (`#0B0303`) + **Crimson Danger Red (`#FF3B2F`)** + **Warning Amber (`#FFB347`)** + **Electric Neon Lime (`#D9FF3F`)**, `800`-weight `Bricolage Grotesque` + `Mukta` Devanagari (`6px` 3D extrusion `#0D0502`), red/lime neon bloom (`shadowBlur: 24`), `-7deg` tilted `markerPill` मुख्य शॉक शब्द पर, और ऊपर urgent alert tag (`⚠️ अधूरी सच्चाई?` / `🚨 बड़ा ख़तरा!` / `❓ क्या हुआ था?`)।
     - **Ekta Kapoor / Balaji Serial Triple-Suspense Camera & Light Hits (`ekta_kapoor_hits`):**
       - **Hit 1 (`~16%`):** कैमरा स्नैप `1.0 → 1.18`, `rotate(-3deg)` डच-टिल्ट + white/amber स्ट्रोब फ्लैश + `±6px` RGB क्रोमैटिक स्प्लिट + `shockBurst` रिंग।
       - **Hit 2 (`~44%`):** कैमरा स्नैप `1.18 → 1.36`, `rotate(+3.5deg)` विपरीत टिल्ट + **Crimson Red (`#FF3B2F`)** लाइट फ्लैश + `4px` micro-shake।
       - **Hit 3 (`~72%`):** कैमरा स्नैप `1.36 → 1.55`, `0deg` स्नैप + **2-फ़्रेम नेगेटिव/इनवर्ट फ्लैश** + blinding स्ट्रोब + `90Hz` थड, जो सीधे Black Screen Animation में कट होता है।
       - **🔴 Sacred Reverence Override:** यदि प्री-इंट्रो हुक में किसी नबी/पैगंबर/पत्नी/अहले बैत का नाम हो, तो पहले प्राथमिकता किसी मिस्ट्री/घटना/दुश्मन लाइन को चुनने की रखें; और यदि नाम हुक में हो तो `srt_preintro.py cut` अपने-आप `sacred_reverence_mode: true` लागू करके `crimson_red` और `invert_2f_strobe` को हटाकर शांत **`soft_white_noor_pulse`** व **`pure_safed_noor_bloom`** में बदल देता है।

### 2. ⬛ BLACK SCREEN TRANSITION ANIMATION (`0.18s–0.25s` / `11–15` Frames — Anti-Swipe Tight Cut)
- Pre-Intro Alert Hook के तुरंत बाद **Intro / Main शुरू होने से पहले** एक तेज़ **Black Screen Slam** चलेगा (`>0.25s` dead black से 10s watch-time गिरता है, इसलिए इसे ultra-tight रखें):
  - **Frames `0..4`:** Horizontal CRT-shutoff / iris-slam wipe से स्क्रीन `#000000` + sharp `90Hz` thud।
  - **Frames `4..10`:** Brief tense blackout (`#000000` पर `0.08` pulse) — कोई dead silence नहीं।
  - **Frames `10..15`:** Crisp flash / iris-open के साथ सीधे **Series Intro** (Part 2+) या **Main Video (`0:02 THE STAKE`)** की शुरुआत।

### 🔥 2B. 10-SECOND DROP-OFF SHIELD (`/ig-plan` + `/ig-reel` Retention Timeline — MANDATORY!)
यदि वीडियो का average watch time **10 सेकंड** पर रुक रहा है, तो इसका कारण हुक के बाद **2s–11s** के बीच धीमा सेटअप या स्थिर फ्रेम है। हर Reel/Short में यह **5-Stage Retention Timeline** अनिवार्य है:
- **`0:00 – 0:02` (THE DUAL HOOK):** Spoken viral hook (`1.5–2.2s`) + **Frame 1 On-Screen Hook Card (`≤ 6 words`)** + पहले ही फ्रेम में तेज़ मोशन (कोई static title या greeting नहीं)।
- **`0:02 – 0:07` (THE STAKE — "क्यों देखें?"):** Blackout (या तेज़ 2.41s kinetic visual precap) के तुरंत बाद बिना किसी धीमे परिचय के **सीधे Stakes/परिणाम** पर आएं — एक शॉकिंग नंबर, टकराव, या *"यह गलती/घटना सब बदल देगी"* कार्ड दिखाएं ताकि 7 सेकंड तक दर्शक लॉक हो जाए।
- **`0:07 – 0:11` (10s PATTERN INTERRUPT / RE-HOOK — 10-Second Drop-Off Shield):** ठीक **`7.5s–10.5s`** पर **अनिवार्य Engine Switch** (जैसे `Shadow Puppet` → `Lemo Gilded/Woodcut/Radar`, या `whip_pan` / `zoom_through`) + नया `3D slabCard` Open-Loop प्रश्न + `markerPill` स्वीप + नया SFX स्टिंग चलाएं — ताकि `10s` पर कोई दर्शक स्वाइप न करे!
- **`0:11 – End-3s` (THE BODY):** हर `0.8s–2.2s` में शॉट/एंगल/इंजन बदलें, एक बीट में एक ही ठोस बात रखें, और हर मुख्य शब्द से `0.25s` पहले विज़ुअल ट्रिगर (`LEAD = 0.25s`) दें।
- **`Last 3s` (THE PAYOFF + LOOP):** हुक का वादा पूरा करें, **सिर्फ 1 स्पष्ट Ask** रखें (जैसे `Follow` या `Comment keyword`), और अंतिम लाइन में हुक के एक मुख्य शब्द को दोहराकर seamless **Loop** बनाएं।

### 3. 📺 SERIES INTRO + QUICK PRECAP (`2.41s` — Part 2+ ONLY, NEVER on Part 1)
- **कब लगेगा:** केवल **Part 2, Part 3, ... और Final Part** की शुरुआत में (Black Screen Animation के ठीक बाद)। **Part 1 में यह Intro नहीं लगेगा।**
- **Audio:** `~/.gemini/config/skills/shad-movie-making/assets/audio/series_intro.ogg` (`2.41s` — *"अब तक आपने देखा..."*)।
- **Motion Graphics (`assets/motion-template/` स्टाइल):**
  - बंडल्ड [free-motion-reel-template](./assets/motion-template/README.md) की तरह `3D slab()` कार्ड्स, `extrude()` ब्लॉक लेटर्स, `-7deg` `Marker` हाइलाइटर स्वीप, `SceneWrap` 3D ज़ूम-थ्रू, और `Bricolage Grotesque` + `JetBrains Mono` + `Mukta` फ़ॉन्ट्स का उपयोग करें।
  - **अनिवार्य तत्व:**
    1. **Series Name + Part Badge:** 3D slab हेडर में सीरीज का नाम और पार्ट नंबर (जैसे `SERIES NAME · PART 02`)।
    2. **मुख्य टेक्स्ट:** `अब तक आपने देखा... ❤️` (golden glow + ❤️ पर `scale 1→1.35→1` heartbeat pulse)।
    3. **Quick Precap (तेज़ रीकैप):** पिछले पार्ट के अंतिम `1.5s–2s` के blurred/darkened विज़ुअल या `2–3` तेज़ kinetic 3D recap cards (`0.5s` each) ताकि *"अब तक आपने देखा"* सुनते ही दर्शक को पिछली कहानी तुरंत याद आ जाए।

### 4. 🎥 MAIN VIDEO CONTENT & BGM ARRANGEMENT (Islamic vs Non-Islamic)
- 60fps Shadow Puppet Theatre + Motion Graphics की मुख्य कहानी (Part 1 हो या Part N)।
- **इस्लामिक वीडियो के लिए BGM अरेंजमेंट (ONLY for Islamic Videos):**
  - स्क्रिप्ट और नरेशन के हर सीन का मूड पढ़कर दोनों बंडल्ड ऑडियो को **डायनामिक क्रॉसफ़ेड (`0.6s`)** के साथ मिक्स करें:
    - **दर्द, ग़म, इम्तिहान, क़ुर्बानी या Emotional सीन:** `~/.gemini/config/skills/shad-movie-making/assets/audio/islamic_emotional_bg.mp3` (`249.1s`) — नरेशन के दौरान `volume=0.15–0.20`, और ख़ामोशी/भावनात्मक पॉज़ में हल्का उभार (`volume=0.30`)।
    - **अल्लाह की तारीफ़/बड़ाई, कामयाबी, मुअजिज़ा (Miracle), या ख़ुशी/सुकून वाला सीन:** `~/.gemini/config/skills/shad-movie-making/assets/audio/islamic_praise_allahumma.mp3` (`103.3s` — *"अल्लाहुम्मा रहमतका अरजू..."*) — नरेशन के दौरान `volume=0.14–0.18`, और तारीफ़ के पॉज़ में `volume=0.28`।
- **गैर-इस्लामिक (Non-Islamic) वीडियो के लिए BGM नियम:**
  - इस्लामिक BGM **बिल्कुल न लगाएं**। स्क्रिप्ट व नरेशन का विश्लेषण करके यूज़र को स्पष्ट बताएं कि किस टाइमस्टैम्प पर किस मूड का और कितनी लंबाई का BGM लगेगा, और यूज़र से BGM मांगें।

### 5. 🔥 SERIES OUTRO (`8.05s` — ALL Series Parts EXCEPT Final / Last Part)
- **कब लगेगा:** सीरीज के **सभी Parts के अंत में**, केवल **आख़िरी / Final Part को छोड़कर**। (Final Part में यह Outro नहीं लगेगा; वहाँ कहानी का समापन/finale conclusion होगा।)
- **Audio:** `~/.gemini/config/skills/shad-movie-making/assets/audio/series_outro.ogg` (`8.05s` — *"बाकी कहानी के लिए हमें फॉलो करें, और कमेंट में लिखें अगला पार्ट जल्दी लाओ, मिलते हैं अगले पार्ट में"*)।
- **Motion Graphics (`assets/motion-template/` स्टाइल):**
  - ऊपर **Series Name** + `PART {N} → PART {N+1} NEXT` 3D slab बैज, और ऑडियो के 3 बीट्स के साथ सिंक किए गए `motion-template` कार्ड्स:
    - `0.0s–2.6s` (**Follow Beat**): `"बाकी कहानी के लिए हमें *फॉलो* करें! ❤️"` — Gold/Neon-lime `slab` कार्ड + pulsing `❤️` (`scale 1→1.4→1` every `0.6s`)।
    - `2.6s–5.6s` (**Comment Beat — `cta` scene style**): एनिमेटेड कमेंट बॉक्स जिसमें `"अगला पार्ट जल्दी लाओ"` टाइप होता है + `#D9FF3F` `Marker` हाइलाइटर स्वीप + कमेंट आइकन पॉप।
    - `5.6s–8.05s` (**Next Part Teaser**): `"मिलते हैं *अगले पार्ट* में! 🔥"` — Crimson-red 3D extrusion + `PART {N+1}` टीज़र बैज + `🔥` स्केल पॉप + shockwave burst।

### 6. 📐 Final Assembly (`ffmpeg concat`)
```bash
# Part 1 (hook + black + main + outro):
ffmpeg -f concat -safe 0 -i <(printf "file '%s'\n" hook.mp4 black.mp4 main_p1.mp4 series_outro.mp4) -c copy final_p1.mp4

# Part 2..N-1 (hook + black + series_intro + main + series_outro):
ffmpeg -f concat -safe 0 -i <(printf "file '%s'\n" hook.mp4 black.mp4 series_intro.mp4 main_p2.mp4 series_outro.mp4) -c copy final_p2.mp4

# Final / Last Part (hook + black + series_intro + main — NO series_outro):
ffmpeg -f concat -safe 0 -i <(printf "file '%s'\n" hook.mp4 black.mp4 series_intro.mp4 main_pN.mp4) -c copy final_pN.mp4
```

> [!IMPORTANT]
> सभी segments में **same codec** (`libx264 High yuv420p`), **same chosen resolution** (`1080×1920` / `2160×3840` for 9:16 या `1920×1080` / `3840×2160` for 16:9), **same sample rate** (`48000Hz`), और **same frame-rate** (`60fps`) होना अनिवार्य है — वरना concat fail होगा।

---

## Non-Negotiable Visual & Motion Laws

1. **The Anti-Freeze & Rapid Shot-Switching Law (NEVER Hold 1 Frame for 3–5s!):**
   - **HARD RULE:** NEVER leave the screen on a single static scene, layout, or still image for `3–5 seconds`. Every visual shot / image MUST switch, morph, or change camera angle every **`0.8s – 2.2s` max** (and **`0.25s – 0.6s`** during high-energy hooks/montages).
   - Every **15 to 60 frames** (`0.25s–1.0s` at `60fps`), an unmistakable visual delta MUST occur: shot/image swap, camera push/pan, puppet entrance/exit on rods, head/limb articulation, new prop/gel flare, or motion-graphic slab transition.
   - On **every single frame** (`dt = 1/60s`), background & camera life runs continuously: Ken Burns push/pull (`scale 1.00 → 1.09`), oil-lamp noise flicker, parallax drift, particle flow, and 12fps-quantized cloth/film grain.
2. **Real-Video-Like Image-Sequence & Seamless Shot Transitions (NO Flat Dead Cuts!):**
   - When building visual scenes—especially using **AI-generated / raster images (`image-generator`)** for a realistic, high-budget documentary look—switch images rapidly (`0.8s–2.2s` per image) with **real-video transitions (`200ms–400ms` overlap)** between every shot:
     - **Whip-Pan / Directional Motion-Blur Push:** Outgoing & incoming shots slide rapidly with ease-in-out momentum.
     - **Zoom-Through / Crash-Zoom Cross-Dissolve:** Outgoing shot zooms `1.0 → 1.32` & fades out while incoming zooms `0.86 → 1.0` smoothly.
     - **Film Light-Leak / Luma Flash Dissolve:** Warm amber/gold flare peaks right across the cut seam.
     - **3D Depth Parallax Wipe:** Incoming shot slides over with soft drop-shadow and `0.95 → 1.0` depth settle.
3. **Strict Millisecond Audio-Video Sync (`words.json` / `CAPS_MAP` Lock):**
   - Before writing any scene or shot timeline, extract exact phrase/word timestamps from the **actual audio track** (`srt_preintro.py transcribe` → `.words.json`). Every image cut, scene switch, and caption pop MUST lock to the exact millisecond where that phrase is spoken—**never** use guessed/arbitrary timestamps that drift out of sync with the voiceover.
4. **Zero Captions Inside the Puppet Stage:**
   - The Shadow Puppet Theatre stage holds **pure visual storytelling only** (cut-out silhouettes, rods, colored gels, particles, arches). Never render spoken-text captions inside the puppet canvas.
   - **ALL captions and typography** live exclusively in the Motion Graphics layer (`drawMotionHeader` + `drawCaption`).
5. **9:16 Motion-Graphics Pop Over Video & Visual Lead (`LEAD = 0.25s`):**
   - Trigger pops, slab entrances, and marker sweeps **15 frames (`0.25s`) before** the target word starts, settling within **12–24 frames (`0.20s–0.40s`)**.
   - On **9:16 Instagram Reels**, extend warm ambient lamp glow + floating depth particles across the full `1080×1920` frame and render Motion Graphics headlines with **3D extrusion (`6px` stacked shadow) + soft neon bloom (`shadowBlur 24`) + `-7deg` highlighter pills (`#D9FF3F` / `#FFB347` / `#E11D48`) + `14px` `#140803` caption strokes** so text shines sharply *over* the living backdrop.
6. **Safe Zones & Humanizer Gate:**
   - On `1080×1920` (Reels/Shorts), keep motion text inside `y = 230..1440` and leave the **right 230px** and **bottom 300px** clear of Instagram UI overlays.
   - Run all spoken scripts, captions, carousel copy, comments, replies, and DMs through `/ig-human` (`humanize.py` + `detect.py`, requiring `PASS` ≥ 70 with no check `< 55`). Never auto-post or scrape.
7. **🔴 Sacred Reverence & Pure White `Safed Noor` Veil Law (Zero Behurmati — NON-NEGOTIABLE):**
   - **Rule A — Complete White Noor Concealment:** Wherever ANY **Nabi, Paigambar, Prophet, Messenger, Rasool**, or their **honored Wives (`Azwaj-e-Mutahharat`)** / **Sacred Family (`Ahl al-Bayt`)** is named or appears in narration, `.srt`, captions, or visuals, **NEVER** draw their face, eyes, beard, skin, limbs, dark cutout silhouette (`INK` / `human_*.png`), puppet pins/rods, or cartoon body. **ALWAYS** cover/replace their entire physical presence completely with **Pure White Radiant Noor (`Safed Noor` — `#FFFFFF` opaque luminous pillar/cloud veil via `SAFED_NOOR.drawSafedNoor` or `assets/noor/*.png`)** so nobody can imagine their body!
   - **Rule B — Zero Behurmati Across All Engines & Text:** Never apply crimson danger tints, negative `invert(1)` strobes, violent glitch shakes, mocking/roast slang, or goofy cartoon engines (`rubber-hose`, `comic-history`, `stick-explainer`) to any Prophet, their wives, or their family. Always include proper honorifics (`(AS)`, `ﷺ`, `(RA)`) and verify with `scripts/noor_respect_guard.py` before rendering. (Full spec: [sacred_reverence_noor_filter.md](./AI video Editor/reference/sacred_reverence_noor_filter.md).)

---

## 🔴 LONG AUDIO (> 60s) INSTAGRAM REELS: ZERO-LOSS SPLIT, BLUEPRINTS & CRASH-PROOF RECOVERY

जब भी अपलोडेड नरेशन ऑडियो **1 मिनट (`> 60.0s`) से बड़ा** हो और **Instagram Reel (`9:16`)** बनानी हो, **अनिवार्य रूप से** [long_audio_reel_pipeline.md](./AI video Editor/reference/long_audio_reel_pipeline.md) और [long_reel_pipeline.py](./scripts/long_reel_pipeline.py) का यह 7-स्टेप सिस्टम चलाएं:

1. **Deep Audio Analysis:** `analyze_audio_sync.py` + `srt_preintro.py transcribe` + `long_reel_pipeline.py analyze` चलाकर पूरे ऑडियो की duration (`ms`), speech/silence windows, और pause midpoints मापें।
2. **Millisecond SRT & Word Map:** पूरे ऑडियो का `.srt` + `.words.json` बनाएं जिसमें **हर एक कैप्शन लाइन और हर शब्द का सटीक सेकंड और मिलीसेकंड** सेव हो।
3. **Full Text Story Understanding & Zero-Loss Split Plan:** AI एजेंट पूरी `.srt` कहानी पढ़कर समझेगा कि कहानी को **कितने भागों** में और **किस pause-gap पर काटना बेहतर है** ताकि एक भी शब्द, वाक्य या भाव का नुकसान (loss) न हो।
4. **Local MP3 Splitting + Per-Part Captions & Story (`long_reel_pipeline.py split`):**
   - अपलोडेड MP3 को मल्टीपल भागों में तोड़कर हर भाग का **लोकल MP3 (`part_XX_voice.mp3`)**, उसकी **`0ms`-reindexed `.srt` (`part_XX_captions.srt`) + `.words.json`**, और उसकी पूरी **`part_XX_story.md`** लोकली सेव की जाएगी (`0 words lost` वेरिफ़िकेशन के साथ)।
5. **Master File Registry (`00_Pipeline/MANIFEST.md`):**
   - इसमें सभी Parts की ऑडियो MP3, कैप्शन फाइलें, स्टोरी, एनिमेशन/सिंक प्लान, बिल्ड स्क्रिप्ट्स, और आउटपुट वीडियो फाइलों के नाम व सटीक पथ दर्ज होंगे। **एजेंट इसी `MANIFEST.md` से एक-एक करके हर Part का ऑडियो, कैप्शन, और स्टोरी उठाकर वीडियो में कन्वर्ट करेगा।**
6. **Video Animation & Audio-Caption-Video Sync Plan (`00_Pipeline/ANIMATION_SYNC_PLAN.md` + `part_XX_ANIMATION_SYNC_PLAN.md`):**
   - हर Part के साथ यह प्लान फाइल बनेगी जिसमें **वीडियो एनिमेशन कैसे बनाना है** (Template, 3-Engine/2-Engine/Pure, Shot-Switching, `Safed Noor` windows, Series Pre-Intro/Intro/Outro) और **कैप्शन, वीडियो व ऑडियो के बीच `LEAD = 0.25s` (`15f`) मिलीसेकंड सिंक कैसे रखना है** — पूरा ब्लूप्रिंट दर्ज रहेगा।
7. **Crash-Proof Progress State Machine (`00_Pipeline/PROGRESS.md` + `pipeline_state.json`):**
   - हर ग्लोबल फेज़ और हर Part (8 micro-steps सहित) की लाइव स्थिति — **`STARTED`**, **`PENDING`**, **`WAITING`**, **`WORKING`**, **`FAILED`**, **`COMPLETE`** — और टॉप पर **`QUICK CRASH-RECOVERY CONTEXT`** मेंटेंन रहेगा।
   - यदि इंटरनेट जाए, लिमिट/कोटा पूरा हो, लैपटॉप/Antigravity बंद हो, या पुराना टैब क्लोज़ होने से AI एजेंट अपनी मेमोरी भूल भी जाए, तब भी `long_reel_pipeline.py status <project_dir>` और `PROGRESS.md` से एजेंट को **तुरंत पूरी जानकारी मिल जाएगी और वह ठीक वहीं से बिना कोई काम खोए Resume कर पाएगा।**

---

## References & Bundled Tools

Read the relevant manuals before authoring code:
- **21 Viral Video Templates (James-Cameron-Level + Lemo-Opuscar 99-Style Studio):**
  - [templates_01_10.md](./AI video Editor/reference/templates_01_10.md) (`T01 Sacred Reverence` · `T02 Crimson Suspense` · `T03 Contrarian Myth-Buster` · `T04 Heartbreak & Separation` · `T05 War Epic` · `T06 Cosmic Genesis` · `T07 Ramadan/Eid` · `T08 Muharram/Sacrifice` · `T09 Founder Flop-to-Win` · `T10 Tech/AI Disruption`)
  - [templates_11_20.md](./AI video Editor/reference/templates_11_20.md) (`T11 Warning & Deadline` · `T12 Forensic Receipt Audit` · `T13 Head-to-Head Split` · `T14 Step-by-Step Blueprint` · `T15 Before/After Shock` · `T16 Whispered Confessional` · `T17 Biopic Chronicle` · `T18 Verbatim Q&A` · `T19 Scarcity Launch & DM Funnel` · `T20 Multi-Part Cliffhanger Bridge`)
  - [template_21_lemo_opuscar.md](./AI video Editor/reference/template_21_lemo_opuscar.md) (`T21 Lemo-Opuscar 99-Style Code-Film Studio`: [AGENTS.md](./assets/lemo-opuscar/AGENTS.md) · [DIRECTOR.md](./assets/lemo-opuscar/DIRECTOR.md) · [TECHNIQUE.md](./assets/lemo-opuscar/TECHNIQUE.md) · [MY-STYLES.md](./assets/lemo-opuscar/MY-STYLES.md) · [99 Styles Index](./assets/lemo-opuscar/styles/README.md) + `scripts/setup_lemo.sh`)
  - **`T25 Kohistani 3D Atlas`** ([engine.py](./references/cinematic_film_skill/scripts/engine.py) — Esri 3D Shaded Relief `GeoMap`, `MovingMapObject` banners/caravans/ships, `StickmanActor`, `SafedNoorAura`, & active-word-box Editorial Italic Serif captions)
- **🔴 Sacred Reverence & "Safed Noor" Filter Manual (MANDATORY):** [sacred_reverence_noor_filter.md](./AI video Editor/reference/sacred_reverence_noor_filter.md) — Zero-behurmati protocol for Prophets, Wives & Ahl al-Bayt + Pure White `Safed Noor` body concealment rules across all engines
- **🔴 Long-Audio (>60s) Reel Splitting & Crash-Proof Recovery Manual:** [long_audio_reel_pipeline.md](./AI video Editor/reference/long_audio_reel_pipeline.md) — Deep audio analysis, zero-loss MP3/caption splitting, `MANIFEST.md`, `ANIMATION_SYNC_PLAN.md`, and `PROGRESS.md` crash-recovery state machine
- **60fps Frame Architecture, 3-Engine Hybrid & Compositing Pipeline:** [frame_architecture_60fps.md](./AI video Editor/reference/frame_architecture_60fps.md)
- **🎬 Cinematic VFX, CGI, DoP Camera & Multi-Track NLE Mastery (Learned from 5 Open-Source Video Agent Repos):** [cinematic_vfx_cgi_mastery.md](./AI video Editor/reference/cinematic_vfx_cgi_mastery.md)
- **🦴 2D Skeleton Animation Modular Rigs Reference:** [skeleton_modular_rigs_guide.md](./AI%20video%20Editor/reference/skeleton_modular_rigs_guide.md) & [RAW_FOOTAGE_CATALOG.md](./AI%20video%20Editor/raw%20footage/RAW_FOOTAGE_CATALOG.md)
- **Full 13-Skill Instagram Agent Suite:** [instagram_agent_suite.md](./AI video Editor/reference/instagram_agent_suite.md) (`/ig-reel`, `/ig-viral`, `/ig-caption`, `/ig-carousel`, `/ig-story`, `/ig-profile`, `/ig-plan`, `/ig-human`, `/ig-comment`, `/ig-reply`, `/ig-dm`, `/ig-repurpose`, `/ig-audit`)
- **Viral Psychology & YouTube Suite:** [viral_psychology_ig_yt.md](./AI video Editor/reference/viral_psychology_ig_yt.md) (`/yt-edit`, `/yt-script`, `/yt-retention`, `/yt-package`, `/yt-shorts`, `/yt-viral`)
- **Bundled Series & Islamic BGM Audio + Motion-Graphics Template + Lemo-Opuscar Library:**
  - `assets/audio/series_intro.ogg` (`2.41s` — *"अब तक आपने देखा..."*, Part 2+ ONLY)
  - `assets/audio/series_outro.ogg` (`8.05s` — *"बाकी कहानी के लिए हमें फॉलो करें... मिलते हैं अगले पार्ट में"*, all non-final series parts)
  - `assets/audio/islamic_emotional_bg.mp3` (`249.10s` — Islamic emotional/painful scene BGM, Islamic videos ONLY)
  - `assets/audio/islamic_praise_allahumma.mp3` (`103.33s` — *"Allahumma rahmataka arju..."* Allah praise/achievement/joyful scene BGM, Islamic videos ONLY)
  - [assets/motion-template/README.md](./assets/motion-template/README.md) (`free-motion-reel-template`: Remotion 3D `slab()`, `extrude()`, `Marker` highlighter, `SceneWrap`, `cta` comment-box, `Bricolage Grotesque` + `JetBrains Mono` + `Mukta` Devanagari)
  - `assets/noor/{noor_prophet_veil_white.png, noor_family_halo_white.png}` (Pure White `Safed Noor` radiant veil PNGs — also mirrored in `assets/images/` — replacing human silhouettes for Prophets, Wives & Ahl al-Bayt)
  - `assets/lemo-opuscar/` (Complete Lemo-Opuscar directory library: `core/` renderer + `sampler.py` + `pluck.py` + `sfx.py` + `tts.py`/`asr_check.py` + `readcheck.mjs` + all 99 `styles/*/STYLE.md` specs)
- **Bundled Scripts:**
  - [long_reel_pipeline.py](./scripts/long_reel_pipeline.py) — Long-audio (`>60s`) Reel analyzer, zero-loss MP3 + `.srt`/`.words.json`/story splitter, `MANIFEST.md` + `ANIMATION_SYNC_PLAN.md` generator, and atomic `PROGRESS.md` crash-recovery state manager (`analyze` / `split` / `progress` / `status`)
  - [safed_noor_veil.js](./scripts/safed_noor_veil.js) — Deterministic 60fps Canvas2D `SAFED_NOOR` pure-white radiant veil renderer (`drawSafedNoor`, `coverWithSafedNoor`, multilingual sacred-name detector) for Shadow Puppet, Lemo-Opuscar & Cine-Image stages
  - [noor_respect_guard.py](./scripts/noor_respect_guard.py) — Automated Sacred Reverence & `Safed Noor` audit gate (`audit-script` millisecond timeline + `audit-project` code/asset/strobe/honorific verifier)
  - [analyze_audio_sync.py](./scripts/analyze_audio_sync.py) — Speech/pause & 60fps frame mapper + `/yt-edit` dead-air check
  - [srt_preintro.py](./scripts/srt_preintro.py) — Full-audio millisecond `.srt` + `.words.json` transcriber, RMS 10ms aligner, और AI-selected Pre-Intro audio slicer + `preintro_spec.json` (`ekta_kapoor_hits`) generator
  - [setup_lemo.sh](./scripts/setup_lemo.sh) — Installs/syncs bundled `assets/lemo-opuscar/` to `~/.lemo-opuscar` (`$LIB`) and optional Playwright/Python/Kokoro/Numba dependencies (`deps [voice] [music]`)
  - [deliver_video.py](./scripts/deliver_video.py) — Zero-fail 4K/1080p exporter (`~/Downloads/PuppetMotionStudio/` में ऑटो-कॉपी, `+faststart` रीमक्स, मोबाइल शेयर कॉपी, macOS Finder reveal, और 1-क्लिक लोकल HTTP डाउनलोड सर्वर)
  - [render_guard.py](./scripts/render_guard.py) — Pre-render disk-space check (`>= 1.5 GB`), `-14 LUFS` / `-16 LUFS` loudness normalization + `-18 dB` music ducking helper, and automatic `out/chunks/` + intermediate file cleanup after final muxing
  - [t25_kohistani_preset.py](./scripts/t25_kohistani_preset.py) — Reusable **`T25 — Kohistani 3D Atlas`** active-word-only box Editorial Italic Serif caption compositor & preset config
  - `Brand Kit/brand-kit.md` — Visual Style Extraction profile (font hierarchy, text casing, jump-cut speed, filler-pause threshold, zoom scaling, SFX, color grading)
  - `scripts/ig/{hooks.json,hookscore.py,beats.py,caption.py,humanize.py,detect.py,slop.json,swipe.py,rubric.json}`

---

## Standard End-to-End Viral Pipeline (With Mandatory Gates)

1. **Auto-Diagnostic, SRT Transcription, Long-Audio Split & Post-Template Animation Lock (Gate 1):**
   - Check `00_Pipeline/PROGRESS.md` first if resuming an existing project (`long_reel_pipeline.py status`).
   - Transcribe full uploaded audio to millisecond `.srt` + `.words.json` (`srt_preintro.py transcribe`), run `analyze_audio_sync.py`, and if audio `> 60.0s` for Instagram Reels, run `long_reel_pipeline.py analyze`, read the complete text story, ask ALL Step 0 Hindi questions, and lock **Series/Individual + Split Plan (`after_cues`) + Islamic/Non-Islamic BGM + Resolution (`1080p` vs `4K`) + Platform + Template (`T01–T21`, plus Lemo Sub-Style if `T21`/Hybrid) + Animation Engine (`Pure` vs `2-Engine` vs `3-Engine Hybrid`) + Animation Pacing (`High-Energy` / `Cinematic` / `Explainer` / `3-Pacing Hybrid`)**.
   - **If Multi-Part Reel (`> 60s`):** Run `long_reel_pipeline.py split` to slice MP3s + `0ms` `.srt`/`.words.json` + `_story.md` locally and generate `00_Pipeline/{MANIFEST.md, ANIMATION_SYNC_PLAN.md, PROGRESS.md}`. Then execute **one part at a time** from `MANIFEST.md`, updating `long_reel_pipeline.py progress` (`STARTED` → `WORKING` → `WAITING`/`FAILED` → `COMPLETE`) after every milestone!
   - **If `T21` or Lemo-Opuscar Engine is active:** Run `sh ~/.gemini/config/skills/shad-movie-making/scripts/setup_lemo.sh`, read `$LIB/DIRECTOR.md` & the chosen `styles/<slug>/STYLE.md`, and write `TREATMENT.md` *before* inspecting `DEMO.md`.
   - **MANDATORY `3-Engine Hybrid` Scene-Switching Rule:** NEVER leave Shadow Puppet orange woven cloth (`lamp() + weave()`) running underneath every scene — that hides Lemo-Opuscar completely! In `3-Engine Hybrid` mode, scenes MUST genuinely **switch full-screen coded stages & physics beat-by-beat** across all 3 engines: (1) dedicated **Shadow Puppet Theatre** shots (woven cloth + oil lamp + rod silhouettes), (2) dedicated **Full-Stage Lemo-Opuscar** shots implementing genuine `STYLE.md` grounds & drawing physics (`whiteboard` glossy warm `#FAF9F5` board + `0.35x` window sheen + floating markers drawing live diagrams, `watercolor` cotton paper `#F2E7D3` + 3-pass wet bristle washes, `gilded-illumination` `#22379a` ultramarine + flat mineral pigments + tiled gold leaf, `woodcut` ink-carved black block + V-gouge contour cuts + single ember plate, `dark-documentary` pitch `#06080C` + advancing radar scan + `#B3DBFF` echoes — ZERO puppet cloth under Lemo scenes!), and (3) **Kinetic Motion Graphics** overlays (`slabCard` headers, `-7deg` `#D9FF3F` pills, **Ekta 3-Hit SRT Pre-Intro**, Series Intro/Outro, and contrast-backed safe-zone captions including an automatic dark translucent caption plate whenever a bright paper/whiteboard Lemo stage is active).
   - **AI Pre-Intro Extraction:** Read the entire `.srt`, select the highest-retention half-info/controversial/accident/suspense line (`~1.5s–2.2s`), slice `preintro_voice.wav` + `preintro_voice.spec.json` via `srt_preintro.py cut`, and build the Ekta Kapoor 3-hit SRT motion graphics (skipped only if the user explicitly picks Pure Lemo-Opuscar Single Engine without Series/Hook structure).
   - **Sacred Reverence Scan (Gate 1B):** Run `python3 ~/.gemini/config/skills/shad-movie-making/scripts/noor_respect_guard.py audit-script <file.words.json_or_script>` to extract exact millisecond `noor_required_windows` and verify zero disrespectful framing or missing honorifics.
   - If writing/refining script or hooks: score 3 hooks from `hooks.json` (`hookscore.py` ≥ 50), verify pacing with `beats.py`, and pass `/ig-human` (or `/yt-script` + `/yt-edit` for YouTube).
2. **Frame-by-Frame 60fps Mapping:**
   - Map every spoken phrase to exact `60fps` frame numbers (`at(k) = WT[k] - 0.25s`).
   - Choreograph every `0.25s–1.0s` (`15–60` frames) inside the locked template (`T01–T21`), lighting, camera rig, and selected Animation Mode (**Pure** vs **2-Engine** vs **3-Engine Hybrid**: Shadow Puppet + Kinetic Motion Graphics + Lemo-Opuscar Code-Film Stage), locking **`SAFED_NOOR.drawSafedNoor(...)`** across every millisecond in `noor_required_windows`.
3. **Scene, Sound & Caption Authoring:**
   - Build pure-silhouette puppet scenes (`story*.js`, strictly substituting Pure White `Safed Noor` via `scripts/safed_noor_veil.js` for ALL Prophets, Wives & Ahl al-Bayt) and/or Lemo-Opuscar coded style layer (`STYLE.md` deterministic `window.render(t)`), synthesized sound score (`sound*.js` or Lemo `sampler.py`/`pluck.py`/`sfx.py`), and Motion Graphics overlay + animated captions (`vertical*.js` or 16:9 HUD).
   - Generate the accompanying **Instagram Caption** (`/ig-caption` Job A, linted with `caption.py`, humanized via `/ig-human`, ≤ 5 targeted hashtags) or **YouTube Packaging** (`/yt-package`).
4. **Storyboard, Reverence Audit & 6 Key-Frame Visual Audit (Gate 2 — BEFORE Full 60fps Render):**
   - Run `python3 ~/.gemini/config/skills/shad-movie-making/scripts/noor_respect_guard.py audit-project <project_dir>` and confirm **`PASS`** (zero unmasked sacred figures, zero prohibited assets/strobes, zero behurmati).
   - Build HTML (`build.py`) and run `render.mjs test` (or `node "$LIB/core/render/still.mjs"`) across **6 critical timestamps**, plus `readcheck.mjs` if using `window.TEXTS(t)`.
   - Visually inspect all 6 PNGs via `read_file`: assert `errors []`, zero text inside puppet canvas, safe-zone compliance, clear puppet/motion evolution across consecutive timestamps, **AND confirm 100% Pure White `Safed Noor` concealment (zero face/body/silhouette imaginable) wherever any Prophet, Wife, or Family member appears**.
5. **Full 60fps Master Render (User-Selected `1080p` or `4K`), Audio Mux & Zero-Fail Download Delivery (MANDATORY):**
   - **Resolution Scaling (`RENDER_SCALE = 1` for `1080p`, `2` for `4K`):**
     - **यदि यूज़र ने `1080p Full HD` चुना है (Low-Config Safe):** `<canvas>` को `1080×1920` (9:16) या `1920×1080` (16:9) और `RENDER_SCALE = 1` रखें; Remotion `--scale=1 --fps=60`; FFmpeg `-c:v libx264 -preset medium -crf 18 -maxrate 14M -bufsize 28M -profile:v high -level:v 4.2 -pix_fmt yuv420p -tag:v avc1 -movflags +faststart`।
     - **यदि यूज़र ने `4K UHD` चुना है (High-Config PC Only):** `<canvas>` को `2160×3840` (9:16) या `3840×2160` (16:9) पर सेट करें और `RENDER_SCALE = 2` (`ctx.setTransform(2, 0, 0, 2, 0, 0)`) इस्तेमाल करें; Remotion `--scale=2 --fps=60`; FFmpeg `-c:v libx264 -preset fast -crf 18 -maxrate 35M -bufsize 70M -profile:v high -level:v 5.2 -pix_fmt yuv420p -tag:v avc1 -movflags +faststart`। *(4K पर पर-फ़्रेम `getImageData` ग्रेन कभी न चलाएं—Pre-baked `512×512` tiled grain pattern इस्तेमाल करें।)*
   - **Audio Mix:** `48kHz` `effects.wav` (`0.45`) + voice (`1.0`) + BGM (`aac 256k`, `48000Hz`)।
   - **Zero-Fail Download & User Access Gate (NEVER leave videos trapped in hidden `~/.gemini/`):**
     - हर फाइनल वीडियो बनने के बाद **अनिवार्य रूप से** `python3 ~/.gemini/config/skills/shad-movie-making/scripts/deliver_video.py <final.mp4> --project <ProjectName> --mobile-copy --reveal` चलाएं (यदि `~/Downloads` सैंडबॉक्स से बाहर हो तो केवल इसी कॉपी कमांड को `BypassSandbox: true` से चलाएं)।
     - इससे फाइनल MP4 (और यदि `4K` फ़ाइल `>65 MB` हो तो एक हल्की `_Share_1080p.mp4` कॉपी भी) सीधे यूज़र के **`~/Downloads/PuppetMotionStudio/<ProjectName>/`** फ़ोल्डर में सेव हो जाएगी और macOS Finder में सीधे दिखेगी — ताकि यूज़र को कभी भी डाउनलोड बटन अटकने की समस्या न आए।
     - यदि यूज़र ब्राउज़र से क्लिक-डाउनलोड चाहे, तो `--serve` मोड से `http://127.0.0.1:<port>/` (`Content-Disposition: attachment`) भी उपलब्ध कराएं।
   - Verify stream metadata (selected resolution, `60/1` fps, `yuv420p`, exact duration) via `ffprobe`. Deliver BOTH the `~/Downloads/PuppetMotionStudio/...` link and `07_Export/...` link + copy-ready caption/packaging, and end with: **Ship it, or change it?**


---

## Autonomous 4-Stage AI Video Editor Workflow (Raw Footage / Sample-to-Export)

When the user provides sample videos or raw project footage (`Raw Footage/[PROJECT_NAME]`) for end-to-end autonomous editing:

1. **Stage 1 — Engine Diagnostics & Prerequisites:**
   - Verify `ffmpeg` (`8.1.2+`), `whisper-cli` (`whisper-cpp` + `~/.cache/whisper/ggml-base.bin`), `yt-dlp`, `remotion` (`assets/motion-template/`), `hyperframes` (`0.10.1+`), and `uv` (`skia-python`, `numpy`, `pillow`, `scipy`) are installed and ready.
2. **Stage 2 — Visual Style Extraction & `Brand Kit/brand-kit.md`:**
   - Analyze reference/sample videos (or `T25 Kohistani 3D Atlas` defaults) for font hierarchy, text casing, jump-cut speed, filler-pause removal thresholds, zoom scaling, sound effects, and color grading.
   - Save the extracted profile to `Brand Kit/brand-kit.md` and ask for user approval before cutting.
3. **Stage 3 — Storyboarding & Cut Planning (Interactive Review Dashboard):**
   - Run `whisper-cli` on `Raw Footage/[PROJECT_NAME]` to strip dead air, long pauses, false starts, and filler words (never modifying original raw footage).
   - Plan word-level captions, punch-in zooms, HyperFrames/Remotion overlays or `T25` 3D map/stickman inserts, audio leveling (`-14 LUFS` or `-16 LUFS`), and music ducking (`-18 dB`).
   - Output an interactive **Storyboard Review Dashboard** (beat-by-beat cards with `[Approve]`, `[Reject]`, `[Notes]`) and wait for user feedback before rendering.
4. **Stage 4 — Final 9:16 Render & Export + Disk Guard:**
   - Run `python3 ~/.gemini/config/skills/shad-movie-making/scripts/render_guard.py check <project_dir>` before rendering.
   - Render approved edits via Remotion / HyperFrames / Skia (`T25`) / `T26-Cinematic` (`AI video Editor/reference/T26_Cinematic_Video_Editing_Template.md`) / FFmpeg at `1080×1920`, `60fps` or `30fps` (`yuv420p`, `avc1`, `+faststart`), save to `Exports/[PROJECT_NAME]_Final.mp4` (and `~/Downloads/PuppetMotionStudio/`), and auto-clean `out/chunks/` and intermediate files.

---

## `T26-Cinematic` Video Editing Template (Uncropped 16:9-in-9:16 + Hollywood LUT Matrix)
- **Trigger:** When the user asks for `T26-Cinematic`, or wants an uncropped 16:9 documentary/cinema video delivered in `1080×1920` (9:16) with top/bottom motion graphics and scene-adaptive Hollywood movie color grading.
- **Spec:** [`AI video Editor/reference/T26_Cinematic_Video_Editing_Template.md`](./AI%20video%20Editor/reference/T26_Cinematic_Video_Editing_Template.md) — `1080×608` centered uncropped Track 0, Top/Bottom Motion Graphics HUD (`KEY:` pills, 10-segment progress, crimson captions, Follower CTA), Kohistani 3D Map cutaways, DoP `zoompan` + flash-cuts + sub-bass SFX, and 4-movie color grading (**Interstellar**, **Lord of the Rings**, **Jack the Giant Slayer / Avengers**, **Abraham Lincoln: Vampire Hunter**).

---

## 🧊 `T27` Blender 3D Video Engine via `blender-mcp`
Use `blender-mcp` whenever a scene needs real 3D geometry, volumetric lighting, 3D sacred books/scriptures, architectural reveals, 3D metallic title cards, or smooth orbital camera fly-throughs in `1080p` / `4K @ 60fps` (both `16:9` and `9:16`):

1. **Verify Live Blender Connection:**
   - Call `call_mcp_tool` on server **`blender-mcp`** (`status`, `scene`) to confirm Blender is connected and inspect active scene objects/render engine.
   - *(If `blender-mcp` socket is not running, launch headless Blender `--background --python <script.py>` as fallback so rendering never stalls.)*
2. **Build & Animate 3D Scene (`prim`, `mat`, `proc`, `tex`, `gentex`, `run`):**
   - **Multi-Faith & Documentary 3D Presets:**
     - *Sacred Scriptures / Books:* Gold-embossed hardcover 3D book opening with glowing parchment pages + floating dust motes (Quran, Vedas/Gita, Guru Granth Sahib, Bible, Tripitaka, Historical Chronicles).
     - *3D Title & Credit Plates:* Extruded metallic gold/obsidian bevel text with warm rim-light sweep and shallow depth-of-field.
     - *Historical Architecture & Maps:* Extruded terrain/monument silhouettes with volumetric sunbeams, atmospheric fog, and smooth Bezier camera dolly/orbit keyframes.
   - **Animation & Physics:** Keyframe camera location/rotation (`interpolation = 'BEZIER'`), animated area/spot lights, and subtle particle embers at `60fps` (`fps = 60`).
3. **Fast Render & Video Assembly (`render` / `export` + `ffmpeg`):**
   - Use **`BLENDER_EEVEE_NEXT`** (or `BLENDER_EEVEE`) with `taa_render_samples = 32–64` and Metal/GPU acceleration (`1920×1080` or `1080×1920`, or `3840×2160` if user chose 4K).
   - Render as PNG frame sequence (`frame_0001.png`...) into `<project_dir>/blender_frames/` so any interrupted render can resume cleanly, then encode to `yuv420p` H.264 MP4 (`-framerate 60 -c:v libx264 -crf 16 -pix_fmt yuv420p`) and composite audio/captions/SFX via FFmpeg or Remotion.
   - Verify output via `ffprobe` + `read_file` on a rendered frame before mixing into the final movie.

---

## 🎙️ Sarvam AI Voiceover Generator (No Login Required — `sarvam_tts_generate.mjs`)
When the creator has only a **script or topic** (no recorded narration audio yet), generate studio-grade Hindi / Hinglish / Indian-English voiceovers directly inside `/shad-movie-making` using `https://www.sarvam.ai/` (zero login or API key needed):

1. **MANDATORY 2 Questions Before Generating (`ask_question`):**
   - **Voice Gender:** `Male` (Shubh / Anand) or `Female` (Aparna / Ishita / Roopa).
   - **Audio Model / Scene:** `(Recommended) Storytelling — 48 kHz Hinglish (Roopa / Anand, Bulbul V4)` or `Voice agent — 24 kHz Hindi (Aparna / Shubh, Bulbul V4 Flash)` / `Collections` / `Healthcare` / `Telephony`.
2. **Generate & Losslessly Capture Audio (`scripts/sarvam_tts_generate.mjs` — Upgraded Raw CDP + Normal Incognito Chrome):**
   - Split scripts > `1,800` characters at sentence boundaries and concatenate with `ffmpeg`.
   - Run (`BypassSandbox: true`, needs network + normal Chrome):
     ```bash
     node ~/.gemini/config/skills/shad-movie-making/scripts/sarvam_tts_generate.mjs \
       --text "आपका टेक्स्ट यहाँ लिखें" \
       --gender female \
       --scene Storytelling \
       --out <project_dir>/narration.mp3
     ```
   - **Human-Like Normal Incognito Chrome + 11-Step Pipeline (Mandatory Every Time):**
     - Connects via **raw CDP WebSocket** to normal Google Chrome (`--incognito` on port `9333`, `~/.sarvam_chrome_profile`, zero Playwright automation flags) — never closes/reopens Chrome repeatedly; if manual verification is needed, keeps Chrome open (`WAITING_FOR_MANUAL_VERIFICATION`) and retries on `\n` (`manage_task` `send_input`).
     - Executes: `sarvam.ai` open → Inspect (`Application` tab) → Clear Browser Cache & Site Data → Clear all IndexedDB → Clear all Local/Session/Extension Storage → Close Inspect → Hard Reload → `Text to Speech` tab → Select Voice Model (Scene) & Gender → Paste text → Click `Play <Voice>` / `Generate with <Voice>` → Capture raw audio bytes, pad `0.35s` tail, and output `48 kHz` stereo audio ready for `srt_preintro.py`.
