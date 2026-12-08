# Long-Audio (>60s) Instagram Reels Splitting & Crash-Proof Resumable Pipeline

> **MANDATORY RULE:** Jab bhi user **Instagram Reels (`9:16`)** (ya short-form vertical series) banane ko kahe aur uploaded narration audio **1 minute (`> 60.0s`) se bada** ho, kabhi bhi poore audio ko andha-dhundh kaatein ya ek saath memory-bhar ke video na banayein — hamesha niche diya **7-Step Zero-Loss & Crash-Proof Pipeline** follow karein.

---

## Phase-by-Phase Execution Architecture

### Step 00 — Crash-Recovery Check (Session Resume First!)
Naye chat tab, internet drop, quota limit, ya Antigravity/laptop band hone ke baad jab bhi `/puppet-motion-studio` start ho:
1. Check karein kya project folder mein `00_Pipeline/PROGRESS.md` maujood hai:
   ```bash
   python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/long_reel_pipeline.py status <project_dir>
   ```
2. Agar `PROGRESS.md` mein koi part `PENDING`, `STARTED`, `WORKING`, `WAITING`, ya `FAILED` hai:
   - **Purani memory ke bina turant recover karein:** `00_Pipeline/PROGRESS.md` (`QUICK CRASH-RECOVERY CONTEXT`), `00_Pipeline/MANIFEST.md`, `00_Pipeline/ANIMATION_SYNC_PLAN.md`, aur active part ke `part_XX_ANIMATION_SYNC_PLAN.md` + `part_XX_story.md` + `part_XX_captions.words.json` padhein.
   - Completed parts ko dobara build na karein — seedhe active part ke exact micro-step (`Step 1..8`) se kaam aage badhayein!

### Step 1 — Deep Audio Analysis & Millisecond SRT/Words Map
Poore uploaded audio par dono scripts chalayein:
```bash
python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/srt_preintro.py transcribe <audio> --use-uv
python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/analyze_audio_sync.py <audio>
python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/long_reel_pipeline.py analyze <audio> --words-json <file.words.json>
```
- Isse poore audio ki exact duration (`ms`), dead-air gaps (`>0.35s`), silence midpoints, har caption line ke **exact seconds + milliseconds (`start_ms..end_ms`)**, har word ke timestamps, aur `sacred_noor_cues` (jahaan `Safed Noor` chahiye) mil jaate hain.

### Step 2 — Complete Text Story Understanding & Zero-Loss Semantic Cut Plan
1. AI agent **poori `.srt` story ko shuru se aakhir tak padhega** (sirf timestamps dekhkar cut na karein!).
2. Kahani ke natural cliffhangers, chapter turns, aur sentence boundaries (`[.!?।]`) samajh kar **suggested splits** review karein:
   - Har part lagbhag **`40s–62s`** (target `~52s–56s`) ka rakhein taaki `Pre-Intro` + `Blackout` + `Series Intro` + `Series Outro` jodne ke baad har Instagram Reel ideal **`~60s–75s`** ke andar crisp rahe.
   - **Zero-Loss Guarantee:** Cut hamesha kisi natural speech pause / silence window ke beech (`after_cue_id`) mein lagayein — kabhi bhi kisi word ya aadhi line ke beech cut nahi lagana hai.
3. Step 0 Hindi questionnaire mein user ke options (Series Name, `1080p` vs `4K`, Template `T01–T21`, Engine Mode, Pacing, Caption Script, Islamic/Non-Islamic BGM, aur split plan confirmation) lock karein.

### Step 3 — Split MP3 Locally With Per-Part Captions, Story & Blueprint Files
Lock hone ke baad `split` command chalayein:
```bash
python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/long_reel_pipeline.py split <audio> \
  --words-json <file.words.json> \
  --project-dir <project_dir> \
  --after-cues <id1,id2,...> \
  --project-name <ProjectName> \
  --series-name "<Series Name>" \
  --resolution <1080p|4k> \
  --template <T01..T21> \
  --engine "<3-Engine Hybrid|...>" \
  --pacing "<3-Pacing Hybrid|...>" \
  --caption-lang "<Hinglish|Devanagari>" \
  [--islamic]
```
Yeh command atomically yeh poora local workspace banati hai (`0 words lost` assert karke):
- `05_Audio/master/` — Original audio, master `.srt`, master `.words.json`, `full_story.txt`.
- `05_Audio/parts/part_XX/` (har part ke liye alag folder):
  - `part_XX_voice.mp3` (clean MP3 slice `48kHz`, micro-faded)
  - `part_XX_captions.srt` (`00:00:00,000` re-indexed local SRT)
  - `part_XX_captions.words.json` (part-relative exact `start_ms`/`end_ms` + `start_s`/`end_s` + `sacred_noor_cues`)
  - `part_XX_story.md` (part ki poori story, role, timestamped cue breakdown)
  - `part_XX_ANIMATION_SYNC_PLAN.md` (part ki cue-by-cue animation & sync table)
- `00_Pipeline/`:
  - **`MANIFEST.md`** — Sabhi parts ke local audio MP3, caption files, story files, animation plans, build scripts, aur target export MP4 paths ki master index.
  - **`ANIMATION_SYNC_PLAN.md`** — Master blueprint: video animation kaise banana hai, `LEAD = 0.25s` (`15f`) audio-caption-video sync formula, `≤60f` motion, shot-switching transitions, `Safed Noor` concealment, Series Intro/Outro assembly, aur BGM rules.
  - **`PROGRESS.md`** (+ `pipeline_state.json`) — Live state machine tracking `STARTED`, `PENDING`, `WAITING`, `WORKING`, `FAILED`, aur `COMPLETE` across global phases, per-part matrix, 8 granular micro-steps, aur top **`QUICK CRASH-RECOVERY CONTEXT`**.

### Step 4 — Sequential Part-by-Part Production Loop (`MANIFEST.md` → Video)
Agent **ek samay par sirf ek Part** (`part_01` → `part_02` → ... → `part_N`) uthayega:
1. `PROGRESS.md` update karein (`--status STARTED` / `--status WORKING --step 2..8`):
   ```bash
   python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/long_reel_pipeline.py progress <project_dir> \
     --part part_01 --step 3 --status WORKING --note "Extracting Pre-Intro & authoring scenes"
   ```
2. `MANIFEST.md` se sirf us part ka `part_XX_voice.mp3`, `part_XX_captions.srt`, `part_XX_captions.words.json`, `part_XX_story.md`, aur `part_XX_ANIMATION_SYNC_PLAN.md` (+ `00_Pipeline/ANIMATION_SYNC_PLAN.md`) load karein.
3. Video build, `noor_respect_guard.py audit-project`, 6-PNG visual audit (`render.mjs test`), full 60fps render + concat + `ffprobe`, aur `deliver_video.py` export complete karke `PROGRESS.md` update karein:
   ```bash
   python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/long_reel_pipeline.py progress <project_dir> \
     --part part_01 --step 8 --status COMPLETE --output-mp4 07_Export/part_01_final.mp4 \
     --note "Rendered, verified & exported to ~/Downloads"
   ```
4. Agar koi step user response ya long render ke intezaar mein ho to `--status WAITING` lagayein; agar error aaye to `--status FAILED --error "..."` lagayein taaki naya session seedhe wahin se fix karke resume kar sake!
