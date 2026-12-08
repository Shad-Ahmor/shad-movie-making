#!/usr/bin/env python3
"""
Puppet Motion Studio — Long-Audio (>60s) Instagram Reel Deep-Analyzer, Zero-Loss Splitter,
Manifest/Animation-Sync Blueprint Builder & Crash-Proof Resumable Progress Manager.

Subcommands:
  analyze   Deep-analyze >60s audio + .words.json, inspect silence gaps & suggest zero-loss splits.
  split     Split audio into per-part MP3s + 0ms-aligned .srt/.words.json/_story.md/_ANIMATION_SYNC_PLAN.md,
            and create 00_Pipeline/{MANIFEST.md, ANIMATION_SYNC_PLAN.md, PROGRESS.md, pipeline_state.json}.
  progress  Atomically update PROGRESS.md (STARTED/PENDING/WAITING/WORKING/FAILED/COMPLETE) for crash recovery.
  status    Print crash-recovery context & next actionable part/step from PROGRESS.md + MANIFEST.md.
"""
import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    from noor_respect_guard import detect_sacred_entities
except ImportError:
    def detect_sacred_entities(_text: str) -> list[str]:
        return []


VALID_STATUSES = ("PENDING", "STARTED", "WORKING", "WAITING", "FAILED", "COMPLETE")

MICRO_STEPS = [
    (1, "Audio/SRT/Story Ready"),
    (2, "Animation & Sync Plan Finalized"),
    (3, "Pre-Intro Hook Extracted & Safe"),
    (4, "Scene Code + SFX + BGM Built"),
    (5, "Guards Passed (Safed Noor + ig-human)"),
    (6, "6-Frame PNG Visual Audit (render.mjs test)"),
    (7, "Final 60fps Render + Concat + ffprobe"),
    (8, "Exported to ~/Downloads (deliver_video.py)"),
]


def now_iso() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def ms_to_srt_time(ms: int) -> str:
    ms = max(0, int(round(ms)))
    hrs, rem = divmod(ms, 3_600_000)
    mins, rem = divmod(rem, 60_000)
    secs, millis = divmod(rem, 1_000)
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{millis:03d}"


def probe_duration_ms(audio_path: Path) -> int:
    cmd = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(audio_path),
    ]
    return int(round(float(subprocess.check_output(cmd, text=True).strip()) * 1000))


def detect_silences_ms(audio_path: Path, noise_db: float = -30.0, min_dur_s: float = 0.14) -> list[tuple[int, int]]:
    cmd = [
        "ffmpeg", "-i", str(audio_path),
        "-af", f"silencedetect=noise={noise_db}dB:d={min_dur_s}",
        "-f", "null", "-",
    ]
    proc = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    starts = [int(round(float(x) * 1000)) for x in re.findall(r"silence_start:\s*([0-9.]+)", proc.stderr)]
    ends = [int(round(float(x) * 1000)) for x in re.findall(r"silence_end:\s*([0-9.]+)", proc.stderr)]
    return list(zip(starts, ends))


def load_words_json(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("segments"), list):
        raise ValueError(f"Invalid words.json format: {path}")
    return data


def normalize_segments(segments: list[dict]) -> list[dict]:
    out = []
    for idx, seg in enumerate(segments, start=1):
        s_ms = int(seg.get("start_ms", 0))
        e_ms = max(s_ms, int(seg.get("end_ms", s_ms)))
        txt = str(seg.get("text", "")).strip()
        words = []
        for w in seg.get("words") or []:
            ws = int(w.get("start_ms", s_ms))
            we = max(ws, int(w.get("end_ms", ws)))
            wt = str(w.get("word", "")).strip()
            if wt:
                words.append({"word": wt, "start_ms": ws, "end_ms": we})
        if not words and txt:
            toks = txt.split()
            span = max(100, e_ms - s_ms)
            step = span / len(toks)
            for k, tok in enumerate(toks):
                ws = int(round(s_ms + k * step))
                we = int(round(s_ms + (k + 1) * step)) if k < len(toks) - 1 else e_ms
                words.append({"word": tok, "start_ms": ws, "end_ms": we})
        out.append({
            "id": int(seg.get("id", idx)),
            "start_ms": s_ms,
            "end_ms": e_ms,
            "text": txt,
            "words": words,
        })
    return out


def compute_cue_boundaries(segments: list[dict], silences_ms: list[tuple[int, int]], dur_ms: int) -> list[dict]:
    boundaries = []
    for i in range(len(segments) - 1):
        cur = segments[i]
        nxt = segments[i + 1]
        raw_gap = max(0, nxt["start_ms"] - cur["end_ms"])
        mid_ms = (cur["end_ms"] + nxt["start_ms"]) // 2

        # Prefer an actual FFmpeg silence window near [cur.end_ms - 80, nxt.start_ms + 80]
        best_sil = None
        for s0, s1 in silences_ms:
            if s1 >= cur["end_ms"] - 80 and s0 <= nxt["start_ms"] + 80:
                best_sil = (s0, s1)
                break
        if best_sil:
            clamped_0 = max(cur["end_ms"], best_sil[0])
            clamped_1 = min(nxt["start_ms"], best_sil[1])
            if clamped_1 >= clamped_0:
                mid_ms = (clamped_0 + clamped_1) // 2
                raw_gap = max(raw_gap, best_sil[1] - best_sil[0])

        ends_sentence = bool(re.search(r"[.!?।؟…\"”']\s*$", cur["text"]))
        boundaries.append({
            "after_cue_id": cur["id"],
            "before_cue_id": nxt["id"],
            "cue_index": i,
            "cut_ms": max(cur["end_ms"], min(nxt["start_ms"], mid_ms)) if nxt["start_ms"] >= cur["end_ms"] else cur["end_ms"],
            "gap_ms": raw_gap,
            "ends_sentence": ends_sentence,
            "before_text": cur["text"],
            "after_text": nxt["text"],
        })
    return boundaries


def suggest_zero_loss_splits(
    segments: list[dict],
    boundaries: list[dict],
    dur_ms: int,
    target_sec: float = 54.0,
    min_sec: float = 34.0,
    max_sec: float = 64.0,
) -> list[dict]:
    if dur_ms <= 60_000:
        return []
    target_ms = int(target_sec * 1000)
    min_ms = int(min_sec * 1000)
    max_ms = int(max_sec * 1000)

    chosen = []
    part_start = 0
    cursor_idx = 0

    while (dur_ms - part_start) > max_ms and cursor_idx < len(boundaries):
        candidates = []
        for b in boundaries[cursor_idx:]:
            seg_len = b["cut_ms"] - part_start
            if seg_len < min_ms:
                continue
            if seg_len > max_ms + 8000 and candidates:
                break
            # Score: closeness to target + sentence boundary bonus + pause gap bonus
            dist_pen = abs(seg_len - target_ms) / 1000.0
            sent_bonus = 12.0 if b["ends_sentence"] else 0.0
            gap_bonus = min(10.0, b["gap_ms"] / 60.0)
            hard_over = max(0.0, (seg_len - max_ms) / 400.0)
            score = sent_bonus + gap_bonus - dist_pen - hard_over
            candidates.append((score, b))

        if not candidates:
            # Fallback: pick boundary closest to part_start + target_ms ahead of cursor_idx
            rem = [b for b in boundaries[cursor_idx:] if b["cut_ms"] > part_start + 15_000]
            if not rem:
                break
            best_b = min(rem, key=lambda b: abs((b["cut_ms"] - part_start) - target_ms))
        else:
            best_b = max(candidates, key=lambda pair: pair[0])[1]

        chosen.append(best_b)
        part_start = best_b["cut_ms"]
        cursor_idx = best_b["cue_index"] + 1

    return chosen


def atomic_write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=path.name + ".", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(content)
        os.replace(tmp_name, path)
    except Exception:
        Path(tmp_name).unlink(missing_ok=True)
        raise


def render_progress_md(state: dict) -> str:
    meta = state["meta"]
    rec = state["recovery"]
    parts = state["parts"]
    phases = state["phases"]

    lines = [
        f"# 🔄 Pipeline Progress & Crash-Recovery Log — {meta['project_name']}",
        "",
        "> **AUTO-MANAGED FILE (`00_Pipeline/pipeline_state.json`).** Agar session beech mein band ho jaaye (internet loss, quota limit, laptop shutdown, ya naya chat tab), AI agent sabse pehle is file ko padhega aur bina purani memory ke seedhe active step se resume karega.",
        "",
        "## 🔄 QUICK CRASH-RECOVERY CONTEXT (READ THIS FIRST ON NEW SESSION)",
        "",
        f"- **Overall Pipeline Status:** `{rec['overall_status']}`",
        f"- **Active Part:** `{rec['active_part'] or 'ALL_DONE'}`",
        f"- **Active Step:** `{rec['active_step']}`",
        f"- **Last Updated:** `{rec['updated_at']}`",
        f"- **Exact Next Action:** `{rec['next_action']}`",
    ]
    if rec.get("last_error"):
        lines.append(f"- **Last Error (Fix Before Continuing):** `{rec['last_error']}`")
    if rec.get("last_verified_artifact"):
        lines.append(f"- **Last Verified Artifact:** `{rec['last_verified_artifact']}`")

    lines.extend([
        "",
        "### Locked User Choices (Persisted Across Crashes)",
        f"- **Platform & Aspect:** `{meta['platform']}` (`{meta['resolution']}` @ `60fps`)",
        f"- **Series Name:** `{meta['series_name']}` (`{meta['total_parts']} Parts`)",
        f"- **Category & BGM:** `{'Islamic (auto emotional/praise crossfade)' if meta['islamic'] else 'Non-Islamic (custom BGM/SFX)'}`",
        f"- **Template & Lemo Style:** `{meta['template']}` (`{meta['lemo_style']}`)",
        f"- **Animation Engine & Pacing:** `{meta['engine']}` · `{meta['pacing']}`",
        f"- **Caption Language:** `{meta['caption_lang']}`",
        f"- **Safed Noor Filter:** `{meta['safed_noor_required']}` (Strict Zero-Behurmati Gate Enabled)",
        f"- **Downloads Export Folder:** `{meta['downloads_dir']}`",
        "",
        "---",
        "",
        "## 1. Global Pipeline Phases",
        "",
        "| Phase | Status | Updated | Notes |",
        "| :--- | :--- | :--- | :--- |",
    ])
    for ph in phases:
        lines.append(f"| **{ph['name']}** | `{ph['status']}` | `{ph['updated_at']}` | {ph['note']} |")

    lines.extend([
        "",
        "---",
        "",
        "## 2. Per-Part Video Production Matrix (One Part at a Time)",
        "",
        "| Part ID | Role | Status | Current Micro-Step | Duration | Safed Noor Cues | Updated | Output / Blocker |",
        "| :--- | :--- | :--- | :--- | :---: | :---: | :--- | :--- |",
    ])
    for p in parts:
        out_col = p.get("error") or p.get("output_mp4") or p.get("note") or "—"
        lines.append(
            f"| `{p['part_id']}` | {p['role']} | `{p['status']}` | {p['current_step']} | "
            f"{p['duration_s']:.2f}s | {p['sacred_cues_count']} | `{p['updated_at']}` | `{out_col}` |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## 3. Granular 8-Step Sub-Checklists (Mid-Part Crash Recovery)",
        "",
    ])
    for p in parts:
        lines.append(f"### `{p['part_id']}` (`{p['status']}` — {p['role']})")
        for step_num, step_title in MICRO_STEPS:
            st = p["steps"].get(str(step_num), "PENDING")
            mark = "x" if st == "COMPLETE" else "!" if st == "FAILED" else "~" if st in ("WORKING", "STARTED", "WAITING") else " "
            lines.append(f"- [{mark}] **Step {step_num} ({st}):** {step_title}")
        lines.append("")

    lines.extend([
        "---",
        "",
        "## 4. Append-Only Execution Event Log",
        "",
    ])
    for entry in state.get("events", []):
        lines.append(f"- `{entry}`")
    lines.append("")
    return "\n".join(lines)


def render_manifest_md(state: dict, master_info: dict) -> str:
    meta = state["meta"]
    parts = state["parts"]
    lines = [
        f"# 📂 Master Production Manifest — {meta['project_name']}",
        "",
        "> **SINGLE SOURCE OF TRUTH:** Agent ko ek-ek karke har Part ka **Audio MP3**, **Caption (.srt + .words.json)**, **Story (.md)**, aur **Animation & Sync Plan (.md)** isi `MANIFEST.md` se uthakar video mein convert karna hai — jab tak `PROGRESS.md` mein sabhi parts `COMPLETE` na ho jaayein.",
        "",
        "## 1. Master Source Assets",
        "",
        f"- **Uploaded Source Audio:** `{master_info['source_audio']}` (`{master_info['duration_s']:.2f}s` / `{master_info['duration_ms']}ms`)",
        f"- **Master SRT:** `{master_info['master_srt']}`",
        f"- **Master Millisecond Words JSON:** `{master_info['master_words_json']}`",
        f"- **Complete Master Text Story:** `{master_info['master_story']}`",
        f"- **Master Animation & Sync Blueprint:** `{master_info['master_anim_plan']}`",
        f"- **Progress Tracker:** `{master_info['progress_md']}`",
        f"- **Total Words Preserved:** `{master_info['total_words']}` words across `{len(parts)}` lossless parts (0 words lost)",
        "",
        "## 2. Locked Production Configuration",
        "",
        f"- **Platform:** `{meta['platform']}` (`{meta['resolution']}` @ `60fps`)",
        f"- **Series Name:** `{meta['series_name']}`",
        f"- **Category:** `{'Islamic' if meta['islamic'] else 'Non-Islamic'}`",
        f"- **Template / Engine / Pacing:** `{meta['template']}` (`{meta['lemo_style']}`) · `{meta['engine']}` · `{meta['pacing']}`",
        f"- **Caption Language:** `{meta['caption_lang']}`",
        f"- **Sacred Reverence & Safed Noor Required:** `{meta['safed_noor_required']}`",
        "",
        "---",
        "",
        "## 3. Per-Part File Registry (`Part 01 .. Part {0:02d}`)".format(len(parts)),
        "",
        "| Part | Role | Source Slice (`ms`) | Local Audio MP3 | Local Caption SRT | Words JSON (ms) | Story MD | Animation & Sync Plan | Build Dir | Final Export Video |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for p in parts:
        lines.append(
            f"| `{p['part_id']}` | {p['role']} | `{p['source_start_ms']}..{p['source_end_ms']}ms` ({p['duration_s']:.2f}s) | "
            f"`{p['audio_mp3']}` | `{p['captions_srt']}` | `{p['words_json']}` | "
            f"`{p['story_md']}` | `{p['anim_plan_md']}` | `{p['build_dir']}` | `{p['target_export_mp4']}` |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## 4. Sequential Per-Part Agent Execution Protocol",
        "",
        "1. Read `00_Pipeline/PROGRESS.md` (`QUICK CRASH-RECOVERY CONTEXT`) and locate the **first part whose status is NOT `COMPLETE`** (`PENDING`, `STARTED`, `WORKING`, `WAITING`, or `FAILED`).",
        "2. Mark that part `WORKING` via `long_reel_pipeline.py progress <project_dir> --part <part_id> --step 2 --status WORKING`.",
        "3. Load ONLY that part's 5 local files from the table above: `audio_mp3`, `captions_srt`, `words_json`, `story_md`, and `anim_plan_md` (+ master `00_Pipeline/ANIMATION_SYNC_PLAN.md`).",
        "4. Run `srt_preintro.py cut` on `audio_mp3` + `words_json` to create `preintro_voice.wav` + `preintro_voice.spec.json` (with automatic `sacred_reverence_mode` check).",
        "5. Author scene code (`build.py`, `story.js`, `vertical.js`, `sound_score.js`) strictly synced to `words_json`, including `scripts/safed_noor_veil.js` (`SAFED_NOOR.drawSafedNoor`) wherever `sacred_cues_count > 0`.",
        "6. Run `noor_respect_guard.py audit-project <build_dir>` + `render.mjs test` (6 PNG visual check via `read_file`).",
        "7. Render full 60fps segments (`Pre-Intro` -> `Blackout` -> `Series Intro (Part 2+ only)` -> `Main + BGM` -> `Series Outro (Non-final only)`), concat, verify via `ffprobe`, export via `deliver_video.py`, and mark the part `COMPLETE` in `PROGRESS.md`.",
        "8. Repeat cleanly for the next part until ALL parts are `COMPLETE`.",
        "",
    ])
    return "\n".join(lines)


def render_master_anim_plan_md(state: dict) -> str:
    meta = state["meta"]
    parts = state["parts"]
    res_wh = "2160x3840" if meta["resolution"].lower() == "4k" else "1080x1920"
    r_scale = 2 if meta["resolution"].lower() == "4k" else 1
    lines = [
        f"# 🎬 Master Video Animation & Audio-Caption-Video Sync Plan — {meta['project_name']}",
        "",
        "> **PURPOSE:** Jab bhi AI agent `MANIFEST.md` se ek-ek karke audio part uthaakar video banayega (chahe same session mein ya crash/restart ke baad naye session mein), **har video isi locked blueprint aur millisecond sync formula par banega** taaki sabhi parts visually unified, rhythmic, aur 100% synced rahein.",
        "",
        "## 1. Locked Visual & Technical Architecture",
        f"- **Target Resolution & FPS:** `{res_wh}` (`9:16` native vertical) @ `60fps` (`RENDER_SCALE = {r_scale}`)",
        "- **Safe Zone (`1080x1920` Logical Grid):** Top header/progress `y = 110..185`; Hook/Card zone `y = 220..460`; Hero stage `y = 480..1210`; Animated Captions `y = 1260..1440`; **Right `230px` aur Bottom `300px` completely clear**.",
        f"- **Template & Style:** `{meta['template']}` (`{meta['lemo_style']}`)",
        f"- **Animation Engine Mode:** `{meta['engine']}` (3-Engine Hybrid mein Lemo scenes ke peeche Puppet cloth `lamp()+weave()` kabhi mat chalayein!)",
        f"- **Motion Pacing:** `{meta['pacing']}`",
        f"- **Caption Language:** `{meta['caption_lang']}`",
        "",
        "## 2. Exact Millisecond Audio ↔ Caption ↔ Video Sync Law",
        "1. **Source Timing File:** Har part apni local `part_XX_captions.words.json` padhega (`0ms` se start).",
        "2. **15-Frame Visual Lead (`LEAD = 0.25s`):** Har visual action, slab card entrance, aur `markerPill` sweep target shabd ke `start_s` se `0.25s` (`15 frames` @ 60fps) pehle trigger hoga: `at(k) = Math.max(0, WT[k] - 0.25)`.",
        "3. **Word-by-Word Pop-Pill Captions:**",
        "   - Har word `start_ms` par `3f` stagger, `10f` elastic lift (`+22px -> 0`, `scale 0.88 -> 1.04 -> 1.0`).",
        "   - Keywords par `-7deg` tilted `#D9FF3F` / `#FFB347` `markerPill` sweep (`11f`), text inside `#111111`.",
        "   - Bright Lemo paper stages (`whiteboard` / `watercolor` / `woodcut`) par captions ke peeche automatic frosted dark plate (`rgba(11,8,6,0.78)`).",
        "4. **Anti-Freeze & Rapid Shot-Switching Law (`≤ 60 frames` / `0.8s–2.2s`):**",
        "   - Ek frame kabhi `3–5s` tak static na chhodein; har `0.8s–2.2s` par camera push/angle/scene/prop delta ya `whip_pan` / `zoom_through` / `light_leak` / `parallax_wipe` (`220ms–380ms`) transition chalayein.",
        "   - Har frame (`dt = 1/60s`) par Ken Burns (`scale 1.0 -> 1.09`), lamp flicker, aur floating particles live rahein.",
        "",
        "## 3. Sacred Reverence & `Safed Noor` Concealment Plan (MANDATORY)",
        "- **Rule:** Jahaan kisi **Nabi / Paigambar / Prophet / Messenger**, unki **Biwi**, ya **Ahl al-Bayt / Family** ka naam aaye, unke body ko **Pure White `Safed Noor` (`#FFFFFF`)** se 100% dhakna anivarya hai — koi face, eyes, beard, limbs, black silhouette (`INK`/`human_*.png`), ya puppet rod/pin nahi banegi.",
        "- **Implementation:** Har part ke HTML/JS mein `scripts/safed_noor_veil.js` include karke `part_XX_captions.words.json` ke `sacred_noor_cues` windows par `SAFED_NOOR.drawSafedNoor(ctx, x, y, { kind, t, brightStage })` chalayein.",
        "- **Pre-Render Verification:** `python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/noor_respect_guard.py audit-project <06_Edit/part_XX>` must exit `0` (`PASS`).",
        "",
        "## 4. Series Segment Assembly & Dynamic BGM Plan",
        "```",
        "[1. SRT Pre-Intro Hook (1.5s–2.2s, ALL Parts)]",
        "  -> [2. Black Screen Cut (0.40s, ALL Parts)]",
        "  -> [3. Series Intro + Quick Precap (2.41s, Part 2+ ONLY — NEVER Part 1)]",
        "  -> [4. Main 60fps Video + Dynamic BGM]",
        "  -> [5. Series Outro (8.05s, ALL Parts EXCEPT Final Part)]",
        "```",
        f"- **BGM Strategy:** `{'Islamic Mode: emotional scene -> islamic_emotional_bg.mp3 (vol 0.16..0.28), praise/miracle/hope -> islamic_praise_allahumma.mp3 (vol 0.15..0.26) with 0.6s crossfades' if meta['islamic'] else 'Non-Islamic Mode: Mood-matched custom BGM / Lemo sampler/pluck + SFX'}`",
        "- **Per-Part Detailed Beat-Sheets:**",
    ]
    for p in parts:
        lines.append(f"  - `{p['part_id']}` ({p['role']}, `{p['duration_s']:.2f}s`): `{p['anim_plan_md']}`")
    lines.append("")
    return "\n".join(lines)


def render_part_story_md(part_meta: dict, segs: list[dict], sacred_cues: list[dict]) -> str:
    full_txt = " ".join(s["text"] for s in segs)
    lines = [
        f"# 📖 Story & Narration Script — {part_meta['part_id']} ({part_meta['role']})",
        "",
        f"- **Part Audio:** `{part_meta['audio_mp3']}` (`{part_meta['duration_s']:.2f}s` / `{part_meta['duration_ms']}ms`)",
        f"- **Original Master Slice:** `{part_meta['source_start_ms']}ms .. {part_meta['source_end_ms']}ms`",
        f"- **Local Captions:** `{part_meta['captions_srt']}` & `{part_meta['words_json']}`",
        f"- **Sacred `Safed Noor` Cues in This Part:** `{len(sacred_cues)}`",
        "",
        "## Complete Spoken Story Text (Zero Words Lost)",
        "",
        full_txt,
        "",
        "## Timestamped Cue Breakdown",
        "",
        "| Cue # | Time (s) | Milliseconds | 60fps Frames | Lead 15f (`at`) | Safed Noor? | Narration Text |",
        "| :---: | :--- | :--- | :--- | :---: | :---: | :--- |",
    ]
    sacred_ids = {c["id"] for c in sacred_cues}
    for s in segs:
        s0, s1 = s["start_ms"], s["end_ms"]
        f0, f1 = round(s0 * 0.06), round(s1 * 0.06)
        lead_s = max(0.0, s0 / 1000.0 - 0.25)
        noor_flag = "WHITE NOOR" if s["id"] in sacred_ids else "—"
        lines.append(
            f"| {s['id']} | `{s0/1000:.2f}s–{s1/1000:.2f}s` | `{s0}..{s1}ms` | `{f0}..{f1}` | `{lead_s:.2f}s` | {noor_flag} | {s['text']} |"
        )
    lines.append("")
    return "\n".join(lines)


def render_part_anim_plan_md(part_meta: dict, segs: list[dict], sacred_cues: list[dict], meta: dict) -> str:
    is_part1 = part_meta["part_index"] == 1
    is_last = part_meta["part_index"] == meta["total_parts"]
    sacred_ids = {c["id"] for c in sacred_cues}

    lines = [
        f"# 🎞️ Video Animation & Sync Plan — {part_meta['part_id']} ({part_meta['role']})",
        "",
        "## 1. Part Assembly Structure",
        f"- **Pre-Intro Hook (`1.5s–2.2s`):** Extract highest-suspense cue from `{part_meta['words_json']}` via `srt_preintro.py cut`.",
        "- **Black Screen Cut (`0.40s`):** Iris-slam blackout + `90Hz` thud.",
        f"- **Series Intro (`2.41s`):** `{'SKIP (Part 1 NEVER uses series_intro.ogg)' if is_part1 else 'INCLUDE series_intro.ogg + 2s quick precap from previous part'}`",
        f"- **Main Content (`{part_meta['duration_s']:.2f}s`):** `{part_meta['audio_mp3']}` + `{meta['engine']}` (`{meta['template']}` / `{meta['lemo_style']}`) + dynamic BGM.",
        f"- **Series Outro (`8.05s`):** `{'SKIP (Final Part — conclude story cleanly)' if is_last else 'INCLUDE series_outro.ogg + Follow/Comment/Next Part cards'}`",
        "",
        "## 2. Exact Cue-by-Cue Sync & Animation Choreography (`LEAD = 0.25s` / `15f`)",
        "",
        "| Cue # | Audio Window (`s`) | Trigger (`Lead -0.25s`) | 60fps Frame Window | Spoken Caption | Visual Engine & Shot Action (Fill/Verify) | Safed Noor Active? |",
        "| :---: | :--- | :---: | :--- | :--- | :--- | :---: |",
    ]
    for idx, s in enumerate(segs):
        s0, s1 = s["start_ms"], s["end_ms"]
        trig = max(0.0, s0 / 1000.0 - 0.25)
        f0, f1 = round(s0 * 0.06), round(s1 * 0.06)
        noor = "**YES (`SAFED_NOOR.drawSafedNoor`)**" if s["id"] in sacred_ids else "No"
        safe_txt = s["text"].replace("|", "\\|")
        lines.append(
            f"| {s['id']} | `{s0/1000:.3f}s–{s1/1000:.3f}s` | `{trig:.3f}s` | `{f0}..{f1}` | {safe_txt} | "
            f"Shot {idx+1} (`<=2.2s` micro-motion, Ken Burns / rod delta / Lemo stage switch) | {noor} |"
        )

    lines.extend([
        "",
        "## 3. Verification Checklist Before Marking `COMPLETE`",
        f"- [ ] `noor_respect_guard.py audit-project {part_meta['build_dir']}` -> **PASS**",
        f"- [ ] `node render.mjs test` across 6 timestamps -> `errors []` + PNG visual check via `read_file`",
        f"- [ ] `ffprobe` confirms `{meta['resolution']}`, `60/1` fps, `yuv420p`, `48000Hz`",
        f"- [ ] `deliver_video.py` exported final MP4 to `{meta['downloads_dir']}`",
        "",
    ])
    return "\n".join(lines)


def cmd_analyze(args) -> int:
    audio_path = Path(args.audio).expanduser().resolve()
    words_path = Path(args.words_json).expanduser().resolve()
    if not audio_path.exists():
        print(f"ERROR: Audio not found: {audio_path}", file=sys.stderr)
        return 2
    if not words_path.exists():
        print(f"ERROR: words.json not found: {words_path}", file=sys.stderr)
        return 2

    dur_ms = probe_duration_ms(audio_path)
    silences_ms = detect_silences_ms(audio_path)
    data = load_words_json(words_path)
    segments = normalize_segments(data["segments"])
    boundaries = compute_cue_boundaries(segments, silences_ms, dur_ms)
    needs_split = dur_ms > 60_000
    suggested = suggest_zero_loss_splits(
        segments, boundaries, dur_ms,
        target_sec=args.target_sec, min_sec=args.min_sec, max_sec=args.max_sec,
    )

    total_words = sum(len(s["words"]) for s in segments)
    sacred_cues = [
        {"id": s["id"], "start_ms": s["start_ms"], "end_ms": s["end_ms"], "matched": detect_sacred_entities(s["text"]), "text": s["text"]}
        for s in segments if detect_sacred_entities(s["text"])
    ]

    # Preview resulting part durations
    cuts_ms = [b["cut_ms"] for b in suggested]
    slice_edges = [0] + cuts_ms + [dur_ms]
    part_previews = []
    for i in range(len(slice_edges) - 1):
        a, b = slice_edges[i], slice_edges[i + 1]
        part_previews.append({
            "part": f"part_{i+1:02d}",
            "start_ms": a,
            "end_ms": b,
            "duration_s": round((b - a) / 1000.0, 2),
        })

    out = {
        "audio": str(audio_path),
        "words_json": str(words_path),
        "duration_ms": dur_ms,
        "duration_s": round(dur_ms / 1000.0, 2),
        "exceeds_60s_reel_limit": needs_split,
        "total_cues": len(segments),
        "total_words": total_words,
        "silence_windows_count": len(silences_ms),
        "safed_noor_required": len(sacred_cues) > 0,
        "sacred_cues_count": len(sacred_cues),
        "suggested_splits": suggested,
        "suggested_after_cues": ",".join(str(b["after_cue_id"]) for b in suggested),
        "suggested_cuts_ms": ",".join(str(b["cut_ms"]) for b in suggested),
        "part_previews": part_previews,
        "all_boundaries": boundaries,
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


def slice_audio_mp3(src_audio: Path, dst_mp3: Path, start_ms: int, end_ms: int) -> None:
    dst_mp3.parent.mkdir(parents=True, exist_ok=True)
    start_s = start_ms / 1000.0
    dur_s = max(0.1, (end_ms - start_ms) / 1000.0)
    fade_out_st = max(0.02, dur_s - 0.012)
    cmd = [
        "ffmpeg", "-loglevel", "error", "-y",
        "-i", str(src_audio),
        "-af", (
            f"atrim=start={start_s:.3f}:duration={dur_s:.3f},"
            f"asetpts=PTS-STARTPTS,afade=t=in:d=0.010,afade=t=out:st={fade_out_st:.3f}:d=0.012"
        ),
        "-c:a", "libmp3lame", "-q:a", "2", "-ar", "48000", "-ac", "2",
        str(dst_mp3),
    ]
    subprocess.check_call(cmd)


def cmd_split(args) -> int:
    audio_path = Path(args.audio).expanduser().resolve()
    words_path = Path(args.words_json).expanduser().resolve()
    project_dir = Path(args.project_dir).expanduser().resolve()

    if not audio_path.exists():
        print(f"ERROR: Audio not found: {audio_path}", file=sys.stderr)
        return 2
    if not words_path.exists():
        print(f"ERROR: words.json not found: {words_path}", file=sys.stderr)
        return 2

    dur_ms = probe_duration_ms(audio_path)
    silences_ms = detect_silences_ms(audio_path)
    data = load_words_json(words_path)
    segments = normalize_segments(data["segments"])
    boundaries = compute_cue_boundaries(segments, silences_ms, dur_ms)
    total_master_words = sum(len(s["words"]) for s in segments)

    # Determine lossless split boundaries
    chosen_boundaries: list[dict] = []
    if args.after_cues:
        wanted_ids = [int(x.strip()) for x in args.after_cues.split(",") if x.strip()]
        b_map = {b["after_cue_id"]: b for b in boundaries}
        for cid in wanted_ids:
            if cid not in b_map:
                raise SystemExit(f"Invalid --after-cues ID {cid}: not a valid boundary between cues.")
            chosen_boundaries.append(b_map[cid])
        chosen_boundaries.sort(key=lambda b: b["cut_ms"])
    elif args.cuts_ms:
        raw_cuts = sorted(int(x.strip()) for x in args.cuts_ms.split(",") if x.strip())
        for c_ms in raw_cuts:
            if c_ms <= 0 or c_ms >= dur_ms:
                raise SystemExit(f"Cut timestamp {c_ms}ms out of bounds (0..{dur_ms}).")
            # Check if cut_ms intersects any spoken word
            offending = [
                w for s in segments for w in s["words"]
                if w["start_ms"] < c_ms < w["end_ms"]
            ]
            if offending:
                if args.snap_to_gap and boundaries:
                    nearest = min(boundaries, key=lambda b: abs(b["cut_ms"] - c_ms))
                    chosen_boundaries.append(nearest)
                else:
                    raise SystemExit(
                        f"Cut timestamp {c_ms}ms falls inside spoken word {offending[0]['word']!r} "
                        f"({offending[0]['start_ms']}..{offending[0]['end_ms']}ms). Use --after-cues or --snap-to-gap."
                    )
            else:
                nearest = min(boundaries, key=lambda b: abs(b["cut_ms"] - c_ms)) if boundaries else None
                if nearest and abs(nearest["cut_ms"] - c_ms) <= 1500:
                    chosen_boundaries.append(nearest)
                else:
                    # Synthetic safe boundary between segments
                    idx_before = max([i for i, s in enumerate(segments) if s["end_ms"] <= c_ms] or [0])
                    chosen_boundaries.append({
                        "after_cue_id": segments[idx_before]["id"],
                        "cue_index": idx_before,
                        "cut_ms": c_ms,
                        "gap_ms": 0,
                        "ends_sentence": True,
                        "before_text": segments[idx_before]["text"],
                        "after_text": segments[idx_before + 1]["text"] if idx_before + 1 < len(segments) else "",
                    })
    else:
        chosen_boundaries = suggest_zero_loss_splits(
            segments, boundaries, dur_ms,
            target_sec=args.target_sec, min_sec=args.min_sec, max_sec=args.max_sec,
        )

    # Deduplicate cue indices if snapped
    dedup = []
    seen_idx = set()
    for b in sorted(chosen_boundaries, key=lambda x: x["cue_index"]):
        if b["cue_index"] not in seen_idx:
            seen_idx.add(b["cue_index"])
            dedup.append(b)
    chosen_boundaries = dedup

    # Partition segments & time ranges losslessly
    cue_slices = []
    start_idx = 0
    start_ms = 0
    for b in chosen_boundaries:
        end_idx = b["cue_index"] + 1
        end_ms = b["cut_ms"]
        cue_slices.append((start_ms, end_ms, segments[start_idx:end_idx]))
        start_idx = end_idx
        start_ms = end_ms
    cue_slices.append((start_ms, dur_ms, segments[start_idx:]))

    # Prepare directories
    pipe_dir = project_dir / "00_Pipeline"
    master_dir = project_dir / "05_Audio" / "master"
    parts_root = project_dir / "05_Audio" / "parts"
    edit_root = project_dir / "06_Edit"
    export_root = project_dir / "07_Export"
    for d in (pipe_dir, master_dir, parts_root, edit_root, export_root):
        d.mkdir(parents=True, exist_ok=True)

    # Store master files locally
    master_audio_dst = master_dir / audio_path.name
    if audio_path != master_audio_dst:
        shutil.copy2(audio_path, master_audio_dst)
    master_words_dst = master_dir / f"{audio_path.stem}.words.json"
    if words_path != master_words_dst:
        shutil.copy2(words_path, master_words_dst)

    master_srt_dst = master_dir / f"{audio_path.stem}.srt"
    master_srt_lines = [
        f"{i}\n{ms_to_srt_time(s['start_ms'])} --> {ms_to_srt_time(s['end_ms'])}\n{s['text']}\n"
        for i, s in enumerate(segments, start=1)
    ]
    atomic_write(master_srt_dst, "\n".join(master_srt_lines))

    master_story_dst = master_dir / "full_story.txt"
    atomic_write(master_story_dst, "\n".join(s["text"] for s in segments) + "\n")

    project_name = args.project_name or project_dir.name
    series_name = args.series_name or project_name.replace("_", " ")
    downloads_dir = str(Path.home() / "Downloads" / "PuppetMotionStudio" / project_name)

    total_parts = len(cue_slices)
    all_sacred_count = sum(1 for s in segments if detect_sacred_entities(s["text"]))

    meta = {
        "project_name": project_name,
        "series_name": series_name,
        "platform": args.platform,
        "resolution": args.resolution,
        "template": args.template,
        "lemo_style": args.lemo_style,
        "engine": args.engine,
        "pacing": args.pacing,
        "caption_lang": args.caption_lang,
        "islamic": bool(args.islamic),
        "total_parts": total_parts,
        "safed_noor_required": all_sacred_count > 0,
        "downloads_dir": downloads_dir,
    }

    ts = now_iso()
    parts_state = []
    total_split_words = 0

    for idx, (p_start_ms, p_end_ms, raw_segs) in enumerate(cue_slices, start=1):
        part_id = f"part_{idx:02d}"
        role = (
            "Standalone (1/1)" if total_parts == 1 else
            f"Part {idx} (Opening)" if idx == 1 else
            f"Part {idx} (Final)" if idx == total_parts else
            f"Part {idx} (Middle)"
        )
        p_dir = parts_root / part_id
        b_dir = edit_root / part_id
        p_dir.mkdir(parents=True, exist_ok=True)
        b_dir.mkdir(parents=True, exist_ok=True)

        part_mp3 = p_dir / f"{part_id}_voice.mp3"
        slice_audio_mp3(audio_path, part_mp3, p_start_ms, p_end_ms)
        actual_part_dur_ms = probe_duration_ms(part_mp3)

        # Re-index captions & words strictly relative to 0ms of this part
        rel_segs = []
        srt_lines = []
        sacred_cues = []
        for local_id, seg in enumerate(raw_segs, start=1):
            ns = max(0, min(actual_part_dur_ms, seg["start_ms"] - p_start_ms))
            ne = max(ns, min(actual_part_dur_ms, seg["end_ms"] - p_start_ms))
            rel_words = []
            for w in seg["words"]:
                ws = max(0, min(actual_part_dur_ms, w["start_ms"] - p_start_ms))
                we = max(ws, min(actual_part_dur_ms, w["end_ms"] - p_start_ms))
                rel_words.append({
                    "word": w["word"],
                    "start_ms": ws,
                    "end_ms": we,
                    "start_s": round(ws / 1000.0, 3),
                    "end_s": round(we / 1000.0, 3),
                })
            total_split_words += len(rel_words)
            rel_seg = {
                "id": local_id,
                "master_cue_id": seg["id"],
                "start_ms": ns,
                "end_ms": ne,
                "start_s": round(ns / 1000.0, 3),
                "end_s": round(ne / 1000.0, 3),
                "text": seg["text"],
                "words": rel_words,
            }
            rel_segs.append(rel_seg)
            srt_lines.append(
                f"{local_id}\n{ms_to_srt_time(ns)} --> {ms_to_srt_time(ne)}\n{seg['text']}\n"
            )
            matched = detect_sacred_entities(seg["text"])
            if matched:
                sacred_cues.append({
                    "id": local_id,
                    "start_ms": ns,
                    "end_ms": ne,
                    "frame60_start": round(ns * 0.06),
                    "frame60_end": round(ne * 0.06),
                    "matched": matched,
                    "text": seg["text"],
                })

        part_srt = p_dir / f"{part_id}_captions.srt"
        part_words_json = p_dir / f"{part_id}_captions.words.json"
        part_story_md = p_dir / f"{part_id}_story.md"
        part_anim_md = p_dir / f"{part_id}_ANIMATION_SYNC_PLAN.md"
        target_export = export_root / f"{part_id}_final.mp4"

        atomic_write(part_srt, "\n".join(srt_lines))
        atomic_write(part_words_json, json.dumps({
            "part_id": part_id,
            "audio": str(part_mp3),
            "source_audio": str(master_audio_dst),
            "source_start_ms": p_start_ms,
            "source_end_ms": p_end_ms,
            "duration_ms": actual_part_dur_ms,
            "duration_s": round(actual_part_dur_ms / 1000.0, 3),
            "safed_noor_required": len(sacred_cues) > 0,
            "sacred_noor_cues": sacred_cues,
            "segments": rel_segs,
        }, ensure_ascii=False, indent=2))

        rel_p = lambda p: str(p.relative_to(project_dir))
        p_entry = {
            "part_id": part_id,
            "part_index": idx,
            "role": role,
            "status": "PENDING",
            "current_step": "Step 2: Animation & Sync Plan Finalized (Ready for Video Build)",
            "source_start_ms": p_start_ms,
            "source_end_ms": p_end_ms,
            "duration_ms": actual_part_dur_ms,
            "duration_s": round(actual_part_dur_ms / 1000.0, 3),
            "sacred_cues_count": len(sacred_cues),
            "audio_mp3": rel_p(part_mp3),
            "captions_srt": rel_p(part_srt),
            "words_json": rel_p(part_words_json),
            "story_md": rel_p(part_story_md),
            "anim_plan_md": rel_p(part_anim_md),
            "build_dir": rel_p(b_dir),
            "target_export_mp4": rel_p(target_export),
            "output_mp4": None,
            "error": None,
            "note": "Audio/SRT/Story/Plan ready locally",
            "updated_at": ts,
            "steps": {
                "1": "COMPLETE",
                "2": "PENDING",
                "3": "PENDING",
                "4": "PENDING",
                "5": "PENDING",
                "6": "PENDING",
                "7": "PENDING",
                "8": "PENDING",
            },
        }
        atomic_write(part_story_md, render_part_story_md(p_entry, rel_segs, sacred_cues))
        atomic_write(part_anim_md, render_part_anim_plan_md(p_entry, rel_segs, sacred_cues, meta))
        parts_state.append(p_entry)

    if total_split_words != total_master_words:
        raise RuntimeError(
            f"Lossless word count mismatch: master={total_master_words} vs split={total_split_words}"
        )

    state = {
        "meta": meta,
        "recovery": {
            "overall_status": "STARTED",
            "active_part": parts_state[0]["part_id"] if parts_state else None,
            "active_step": "Step 2: Finalize Animation & Extract Pre-Intro for part_01",
            "updated_at": ts,
            "next_action": (
                f"Read 00_Pipeline/MANIFEST.md and 05_Audio/parts/part_01/part_01_ANIMATION_SYNC_PLAN.md, "
                f"then start building part_01 (mark WORKING via long_reel_pipeline.py progress)"
            ),
            "last_error": None,
            "last_verified_artifact": str((pipe_dir / "MANIFEST.md").relative_to(project_dir)),
        },
        "phases": [
            {"name": "Phase 1: Deep Audio Analysis & Master SRT/Words JSON", "status": "COMPLETE", "updated_at": ts, "note": f"{dur_ms/1000:.2f}s, {len(segments)} cues, {total_master_words} words"},
            {"name": "Phase 2: Lossless MP3 Split & Per-Part Local Captions/Story", "status": "COMPLETE", "updated_at": ts, "note": f"{total_parts} parts stored with 0 words lost"},
            {"name": "Phase 3: Manifest, Animation/Sync Plan & Progress Init", "status": "COMPLETE", "updated_at": ts, "note": "MANIFEST.md + ANIMATION_SYNC_PLAN.md + PROGRESS.md ready"},
            {"name": "Phase 4: Per-Part Video Production Loop", "status": "PENDING", "updated_at": ts, "note": f"0 / {total_parts} parts rendered"},
        ],
        "parts": parts_state,
        "events": [
            f"[{ts}] [GLOBAL] [STARTED] Deep-analyzed {audio_path.name} ({dur_ms/1000:.2f}s) and split losslessly into {total_parts} parts ({total_split_words}/{total_master_words} words preserved)."
        ],
    }

    manifest_md = pipe_dir / "MANIFEST.md"
    anim_plan_md = pipe_dir / "ANIMATION_SYNC_PLAN.md"
    progress_md = pipe_dir / "PROGRESS.md"
    state_json = pipe_dir / "pipeline_state.json"

    master_info = {
        "source_audio": str(master_audio_dst.relative_to(project_dir)),
        "duration_ms": dur_ms,
        "duration_s": round(dur_ms / 1000.0, 3),
        "master_srt": str(master_srt_dst.relative_to(project_dir)),
        "master_words_json": str(master_words_dst.relative_to(project_dir)),
        "master_story": str(master_story_dst.relative_to(project_dir)),
        "master_anim_plan": str(anim_plan_md.relative_to(project_dir)),
        "progress_md": str(progress_md.relative_to(project_dir)),
        "total_words": total_master_words,
    }

    atomic_write(state_json, json.dumps(state, ensure_ascii=False, indent=2))
    atomic_write(manifest_md, render_manifest_md(state, master_info))
    atomic_write(anim_plan_md, render_master_anim_plan_md(state))
    atomic_write(progress_md, render_progress_md(state))

    print(json.dumps({
        "status": "OK",
        "project_dir": str(project_dir),
        "total_parts": total_parts,
        "total_master_words": total_master_words,
        "total_split_words": total_split_words,
        "words_lost": total_master_words - total_split_words,
        "manifest": str(manifest_md),
        "animation_sync_plan": str(anim_plan_md),
        "progress": str(progress_md),
        "parts": [
            {"part_id": p["part_id"], "duration_s": p["duration_s"], "audio": p["audio_mp3"], "srt": p["captions_srt"]}
            for p in parts_state
        ],
    }, ensure_ascii=False, indent=2))
    return 0


def cmd_progress(args) -> int:
    project_dir = Path(args.project_dir).expanduser().resolve()
    state_json = project_dir / "00_Pipeline" / "pipeline_state.json"
    progress_md = project_dir / "00_Pipeline" / "PROGRESS.md"
    if not state_json.exists():
        print(f"ERROR: pipeline_state.json not found in {project_dir / '00_Pipeline'}", file=sys.stderr)
        return 2

    state = json.loads(state_json.read_text(encoding="utf-8"))
    ts = now_iso()
    st = args.status.upper()
    if st not in VALID_STATUSES:
        raise SystemExit(f"Invalid status {st}. Must be one of {VALID_STATUSES}")

    target_part = args.part
    if target_part.upper() == "GLOBAL":
        if args.phase is not None and 1 <= args.phase <= len(state["phases"]):
            ph = state["phases"][args.phase - 1]
            ph["status"] = st
            ph["updated_at"] = ts
            if args.note:
                ph["note"] = args.note
        state["recovery"]["overall_status"] = st
        state["recovery"]["updated_at"] = ts
        if args.next_action:
            state["recovery"]["next_action"] = args.next_action
        if args.error is not None:
            state["recovery"]["last_error"] = args.error or None
        state["events"].append(f"[{ts}] [GLOBAL] [{st}] {args.note or ''}".strip())
    else:
        found = None
        for p in state["parts"]:
            if p["part_id"] == target_part:
                found = p
                break
        if not found:
            raise SystemExit(f"Part {target_part!r} not found in pipeline_state.json.")

        old_st = found["status"]
        found["status"] = st
        found["updated_at"] = ts
        if args.note:
            found["note"] = args.note
        if args.output_mp4:
            found["output_mp4"] = args.output_mp4
            state["recovery"]["last_verified_artifact"] = args.output_mp4
        if st == "FAILED":
            found["error"] = args.error or args.note or "Failed"
            state["recovery"]["last_error"] = found["error"]
        elif st in ("WORKING", "COMPLETE", "STARTED"):
            found["error"] = None
            if st == "COMPLETE":
                state["recovery"]["last_error"] = None

        if args.step is not None:
            step_str = str(args.step)
            step_map = dict(MICRO_STEPS)
            found["steps"][step_str] = st
            found["current_step"] = f"Step {args.step}: {step_map.get(args.step, '')}".strip()
            if st == "COMPLETE" and args.step == 8:
                for k in found["steps"]:
                    found["steps"][k] = "COMPLETE"
        elif st == "COMPLETE":
            for k in found["steps"]:
                found["steps"][k] = "COMPLETE"
            found["current_step"] = "All 8 Steps COMPLETE"

        # Update Phase 4 summary + quick recovery pointer
        done_cnt = sum(1 for p in state["parts"] if p["status"] == "COMPLETE")
        tot_cnt = len(state["parts"])
        p4 = state["phases"][3]
        p4["updated_at"] = ts
        p4["note"] = f"{done_cnt} / {tot_cnt} parts rendered"

        next_part = next((p for p in state["parts"] if p["status"] != "COMPLETE"), None)
        if next_part is None:
            p4["status"] = "COMPLETE"
            state["recovery"]["overall_status"] = "COMPLETE"
            state["recovery"]["active_part"] = None
            state["recovery"]["active_step"] = "All parts COMPLETE & exported"
            state["recovery"]["next_action"] = "Deliver all parts from ~/Downloads/PuppetMotionStudio/ to user."
        else:
            p4["status"] = "FAILED" if any(p["status"] == "FAILED" for p in state["parts"]) else "WORKING"
            state["recovery"]["overall_status"] = next_part["status"]
            state["recovery"]["active_part"] = next_part["part_id"]
            state["recovery"]["active_step"] = next_part["current_step"]
            state["recovery"]["next_action"] = (
                args.next_action or
                f"Resume {next_part['part_id']} at '{next_part['current_step']}' using {next_part['audio_mp3']}, {next_part['captions_srt']}, {next_part['anim_plan_md']}"
            )
        state["recovery"]["updated_at"] = ts
        state["events"].append(
            f"[{ts}] [{target_part}] [{old_st} -> {st}]"
            + (f" (Step {args.step})" if args.step else "")
            + (f" {args.note}" if args.note else "")
        )

    atomic_write(state_json, json.dumps(state, ensure_ascii=False, indent=2))
    atomic_write(progress_md, render_progress_md(state))
    print(json.dumps({
        "status": "OK",
        "overall_status": state["recovery"]["overall_status"],
        "active_part": state["recovery"]["active_part"],
        "active_step": state["recovery"]["active_step"],
        "next_action": state["recovery"]["next_action"],
        "progress_md": str(progress_md),
    }, ensure_ascii=False, indent=2))
    return 0


def cmd_status(args) -> int:
    project_dir = Path(args.project_dir).expanduser().resolve()
    state_json = project_dir / "00_Pipeline" / "pipeline_state.json"
    if not state_json.exists():
        print(json.dumps({"exists": False, "project_dir": str(project_dir)}))
        return 1
    state = json.loads(state_json.read_text(encoding="utf-8"))
    next_part = next((p for p in state["parts"] if p["status"] != "COMPLETE"), None)
    summary = {
        "exists": True,
        "project_dir": str(project_dir),
        "recovery": state["recovery"],
        "meta": state["meta"],
        "next_part_files": next_part,
        "parts_summary": [
            {"part_id": p["part_id"], "status": p["status"], "current_step": p["current_step"], "output_mp4": p.get("output_mp4")}
            for p in state["parts"]
        ],
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


def main():
    parser = argparse.ArgumentParser(description="Long-audio (>60s) Reel analyzer, lossless splitter & crash-recovery manager.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    pa = sub.add_parser("analyze", help="Analyze audio >60s + words.json and suggest zero-loss cut points")
    pa.add_argument("audio")
    pa.add_argument("--words-json", required=True)
    pa.add_argument("--target-sec", type=float, default=54.0)
    pa.add_argument("--min-sec", type=float, default=34.0)
    pa.add_argument("--max-sec", type=float, default=64.0)

    ps = sub.add_parser("split", help="Split audio into per-part MP3 + captions + story + MD blueprints")
    ps.add_argument("audio")
    ps.add_argument("--words-json", required=True)
    ps.add_argument("--project-dir", required=True)
    ps.add_argument("--after-cues", default=None, help="Comma-separated SRT cue IDs after which to split (zero-loss)")
    ps.add_argument("--cuts-ms", default=None, help="Comma-separated exact cut timestamps in ms")
    ps.add_argument("--snap-to-gap", action="store_true", help="Snap --cuts-ms to nearest inter-cue silence gap if inside a word")
    ps.add_argument("--target-sec", type=float, default=54.0)
    ps.add_argument("--min-sec", type=float, default=34.0)
    ps.add_argument("--max-sec", type=float, default=64.0)
    ps.add_argument("--project-name", default=None)
    ps.add_argument("--series-name", default=None)
    ps.add_argument("--platform", default="Instagram Reels 9:16")
    ps.add_argument("--resolution", default="1080p", choices=["1080p", "4k"])
    ps.add_argument("--template", default="T01")
    ps.add_argument("--lemo-style", default="3-Engine Hybrid")
    ps.add_argument("--engine", default="3-Engine Hybrid")
    ps.add_argument("--pacing", default="3-Pacing Hybrid")
    ps.add_argument("--caption-lang", default="Hinglish")
    ps.add_argument("--islamic", action="store_true")

    pp = sub.add_parser("progress", help="Update PROGRESS.md & pipeline_state.json atomically")
    pp.add_argument("project_dir")
    pp.add_argument("--part", required=True, help="part_01..part_N or GLOBAL")
    pp.add_argument("--status", required=True, choices=list(VALID_STATUSES))
    pp.add_argument("--step", type=int, default=None, help="Micro-step 1..8")
    pp.add_argument("--phase", type=int, default=None, help="Global phase 1..4 when --part GLOBAL")
    pp.add_argument("--note", default=None)
    pp.add_argument("--next-action", default=None)
    pp.add_argument("--output-mp4", default=None)
    pp.add_argument("--error", default=None)

    pst = sub.add_parser("status", help="Read crash-recovery state for a project")
    pst.add_argument("project_dir")

    args = parser.parse_args()
    if args.cmd == "analyze":
        sys.exit(cmd_analyze(args))
    elif args.cmd == "split":
        sys.exit(cmd_split(args))
    elif args.cmd == "progress":
        sys.exit(cmd_progress(args))
    elif args.cmd == "status":
        sys.exit(cmd_status(args))


if __name__ == "__main__":
    main()
