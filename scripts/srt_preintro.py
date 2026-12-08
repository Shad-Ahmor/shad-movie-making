#!/usr/bin/env python3
"""
Puppet Motion Studio — Millisecond SRT Transcriber & Pre-Intro Hook Extractor
1. transcribe: Converts the full attached audio into millisecond-accurate .srt + .words.json
   using local Whisper (openai-whisper / faster-whisper / mlx-whisper / uv fallback) with
   word_timestamps=True, OR falls back to a 10ms-precision FFmpeg RMS energy map so the AI
   agent can inspect exact speech timestamps offline.
2. align-lines: Maps AI-transcribed text lines onto 10ms FFmpeg speech segments to generate a
   millisecond-accurate .srt + .words.json even without Whisper installed.
3. cut: Looks up the AI-selected viral hook text/IDs in the .srt/.words.json, extracts exact
   start_ms..end_ms from the narration audio via FFmpeg (48kHz stereo, click-free fades),
   and emits preintro_spec.json with relative word timings & 3 Ekta Kapoor 60fps hit cues.
"""
import argparse
import json
import math
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    from noor_respect_guard import detect_sacred_entities
except ImportError:
    def detect_sacred_entities(_text: str) -> list[str]:
        return []


def collect_sacred_noor_cues(segments: list[dict]) -> list[dict]:
    """Identify every cue that names a Prophet, Wife, or Sacred Family so Safed Noor is enforced."""
    out = []
    for seg in segments:
        txt = seg.get("text", "")
        matched = detect_sacred_entities(txt)
        if matched:
            out.append({
                "id": seg.get("id"),
                "start_ms": seg.get("start_ms"),
                "end_ms": seg.get("end_ms"),
                "matched": matched,
                "text": txt.strip(),
            })
    return out


def ms_to_srt_time(ms: int) -> str:
    ms = max(0, int(round(ms)))
    hrs, rem = divmod(ms, 3_600_000)
    mins, rem = divmod(rem, 60_000)
    secs, millis = divmod(rem, 1_000)
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{millis:03d}"


def srt_time_to_ms(ts: str) -> int:
    m = re.match(r"(\d+):(\d+):(\d+)[,.](\d+)", ts.strip())
    if not m:
        raise ValueError(f"Invalid SRT timestamp: {ts}")
    h, mi, s, ms = (int(x) for x in m.groups())
    return ((h * 3600) + (mi * 60) + s) * 1000 + ms


def write_srt_and_json(segments: list[dict], out_srt: Path, out_json: Path, audio_path: Path, duration_ms: int) -> list[dict]:
    srt_lines = []
    for idx, seg in enumerate(segments, start=1):
        srt_lines.append(
            f"{idx}\n"
            f"{ms_to_srt_time(seg['start_ms'])} --> {ms_to_srt_time(seg['end_ms'])}\n"
            f"{seg['text'].strip()}\n"
        )
    out_srt.write_text("\n".join(srt_lines), encoding="utf-8")
    sacred_cues = collect_sacred_noor_cues(segments)
    payload = {
        "audio": str(audio_path),
        "duration_ms": duration_ms,
        "safed_noor_required": len(sacred_cues) > 0,
        "sacred_noor_cues": sacred_cues,
        "segments": segments,
    }
    out_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return sacred_cues


def parse_srt(srt_path: Path) -> list[dict]:
    raw = srt_path.read_text(encoding="utf-8").strip()
    blocks = re.split(r"\r?\n\r?\n+", raw)
    cues = []
    for block in blocks:
        lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
        if len(lines) < 3 or "-->" not in lines[1]:
            continue
        cue_id = int(lines[0]) if lines[0].isdigit() else len(cues) + 1
        a, b = lines[1].split("-->", 1)
        start_ms, end_ms = srt_time_to_ms(a), srt_time_to_ms(b)
        text = " ".join(lines[2:])
        cues.append({"id": cue_id, "start_ms": start_ms, "end_ms": end_ms, "text": text})
    return cues


def probe_duration_ms(audio_path: Path) -> int:
    cmd = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(audio_path),
    ]
    return int(round(float(subprocess.check_output(cmd, text=True).strip()) * 1000))


def detect_speech_windows_ms(audio_path: Path, threshold_db: float = -34.0, min_silence_ms: int = 140) -> tuple[int, list[tuple[int, int]]]:
    """Extract exact speech windows at 10ms PCM RMS resolution using FFmpeg."""
    dur_ms = probe_duration_ms(audio_path)
    sr = 16000
    chunk_samples = sr // 100  # 10ms step
    cmd = [
        "ffmpeg", "-loglevel", "error", "-i", str(audio_path),
        "-ac", "1", "-ar", str(sr), "-f", "s16le", "-",
    ]
    pcm = subprocess.check_output(cmd)
    n_samples = len(pcm) // 2
    samples = struct.unpack(f"<{n_samples}h", pcm)
    thresh_amp = 32767.0 * (10.0 ** (threshold_db / 20.0))

    active = []
    for i in range(0, n_samples, chunk_samples):
        frame = samples[i:i + chunk_samples]
        if not frame:
            break
        rms = math.sqrt(sum(s * s for s in frame) / len(frame))
        active.append(rms >= thresh_amp)

    # Smooth gaps shorter than min_silence_ms
    min_gap_frames = max(1, min_silence_ms // 10)
    smoothed = active[:]
    i = 0
    while i < len(smoothed):
        if not smoothed[i]:
            j = i
            while j < len(smoothed) and not smoothed[j]:
                j += 1
            if i > 0 and j < len(smoothed) and (j - i) < min_gap_frames:
                for k in range(i, j):
                    smoothed[k] = True
            i = j
        else:
            i += 1

    windows = []
    in_seg = False
    seg_start = 0
    for idx, flag in enumerate(smoothed):
        if flag and not in_seg:
            in_seg = True
            seg_start = idx * 10
        elif not flag and in_seg:
            in_seg = False
            seg_end = idx * 10
            if seg_end - seg_start >= 80:
                windows.append((seg_start, min(dur_ms, seg_end)))
    if in_seg:
        windows.append((seg_start, dur_ms))
    return dur_ms, windows


def distribute_words_ms(text: str, start_ms: int, end_ms: int) -> list[dict]:
    words = [w for w in text.strip().split() if w]
    if not words:
        return []
    weights = [max(1, len(re.sub(r"[^\w\u0900-\u097F]", "", w))) for w in words]
    total_w = sum(weights)
    span = max(100, end_ms - start_ms)
    out = []
    cur = float(start_ms)
    for w, wt in zip(words, weights):
        w_dur = span * (wt / total_w)
        out.append({"word": w, "start_ms": int(round(cur)), "end_ms": int(round(cur + w_dur))})
        cur += w_dur
    out[-1]["end_ms"] = end_ms
    return out


def transcribe_with_whisper(audio_path: Path, model_name: str, lang: str | None) -> tuple[int, list[dict]] | None:
    dur_ms = probe_duration_ms(audio_path)
    try:
        import whisper  # type: ignore
        model = whisper.load_model(model_name)
        kwargs = {"word_timestamps": True}
        if lang and lang != "auto":
            kwargs["language"] = lang
        res = model.transcribe(str(audio_path), **kwargs)
        segments = []
        for idx, seg in enumerate(res.get("segments", []), start=1):
            s_ms = int(round(seg["start"] * 1000))
            e_ms = int(round(seg["end"] * 1000))
            words = [
                {
                    "word": w["word"].strip(),
                    "start_ms": int(round(w["start"] * 1000)),
                    "end_ms": int(round(w["end"] * 1000)),
                }
                for w in seg.get("words", []) if w.get("word", "").strip()
            ]
            if not words:
                words = distribute_words_ms(seg["text"], s_ms, e_ms)
            segments.append({
                "id": idx,
                "start_ms": s_ms,
                "end_ms": e_ms,
                "text": seg["text"].strip(),
                "words": words,
            })
        return dur_ms, segments
    except ImportError:
        pass

    try:
        from faster_whisper import WhisperModel  # type: ignore
        model = WhisperModel(model_name, device="cpu", compute_type="int8")
        segs_iter, _ = model.transcribe(str(audio_path), language=None if lang == "auto" else lang, word_timestamps=True)
        segments = []
        for idx, seg in enumerate(segs_iter, start=1):
            s_ms = int(round(seg.start * 1000))
            e_ms = int(round(seg.end * 1000))
            words = [
                {
                    "word": w.word.strip(),
                    "start_ms": int(round(w.start * 1000)),
                    "end_ms": int(round(w.end * 1000)),
                }
                for w in (seg.words or []) if w.word.strip()
            ]
            if not words:
                words = distribute_words_ms(seg.text, s_ms, e_ms)
            segments.append({
                "id": idx,
                "start_ms": s_ms,
                "end_ms": e_ms,
                "text": seg.text.strip(),
                "words": words,
            })
        return dur_ms, segments
    except ImportError:
        return None


def cmd_transcribe(args) -> None:
    audio_path = Path(args.audio).expanduser().resolve()
    out_dir = Path(args.out_dir).expanduser().resolve() if args.out_dir else audio_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    out_srt = out_dir / f"{audio_path.stem}.srt"
    out_json = out_dir / f"{audio_path.stem}.words.json"

    result = transcribe_with_whisper(audio_path, args.model, args.lang)
    if result is None and args.use_uv and shutil.which("uv"):
        # Invoke self inside an isolated uv environment with openai-whisper using cached models
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as tf:
            helper = Path(tf.name)
        try:
            helper.write_text(
                "import sys; from pathlib import Path; sys.path.insert(0, str(Path(sys.argv[1]).parent)); "
                "import srt_preintro as sp; "
                "dur, segs = sp.transcribe_with_whisper(Path(sys.argv[2]), sys.argv[3], sys.argv[4]); "
                "sp.write_srt_and_json(segs, Path(sys.argv[5]), Path(sys.argv[6]), Path(sys.argv[2]), dur)",
                encoding="utf-8",
            )
            subprocess.check_call([
                "uv", "run", "--with", "openai-whisper", "python3",
                str(helper), str(Path(__file__).resolve()), str(audio_path),
                args.model, args.lang or "auto", str(out_srt), str(out_json),
            ])
            print(json.dumps({"engine": "uv-whisper", "srt": str(out_srt), "words_json": str(out_json)}, ensure_ascii=False))
            return
        finally:
            helper.unlink(missing_ok=True)

    if result is not None:
        dur_ms, segments = result
        sacred_cues = write_srt_and_json(segments, out_srt, out_json, audio_path, dur_ms)
        print(json.dumps({
            "engine": "local-whisper",
            "srt": str(out_srt),
            "words_json": str(out_json),
            "cues": len(segments),
            "safed_noor_required": len(sacred_cues) > 0,
            "sacred_noor_cues_count": len(sacred_cues),
        }, ensure_ascii=False))
        return

    # Pure-Python 10ms RMS energy fallback: produces exact millisecond speech windows for AI alignment
    dur_ms, windows = detect_speech_windows_ms(audio_path)
    segments = [
        {"id": i + 1, "start_ms": s, "end_ms": e, "text": f"[SPEECH_{i+1}]", "words": []}
        for i, (s, e) in enumerate(windows)
    ]
    write_srt_and_json(segments, out_srt, out_json, audio_path, dur_ms)
    print(json.dumps({
        "engine": "ffmpeg-rms-10ms",
        "note": "No local whisper package found; generated 10ms speech windows. Run align-lines with transcribed lines or pass --use-uv for Whisper.",
        "srt": str(out_srt),
        "words_json": str(out_json),
        "windows": len(windows),
    }, ensure_ascii=False))


def cmd_align_lines(args) -> None:
    audio_path = Path(args.audio).expanduser().resolve()
    lines_path = Path(args.lines_file).expanduser().resolve()
    raw_lines = [ln.strip() for ln in lines_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    dur_ms, windows = detect_speech_windows_ms(audio_path)

    if not windows:
        windows = [(0, dur_ms)]

    # Group or distribute text lines cleanly across detected speech windows
    segments = []
    if len(raw_lines) == len(windows):
        pairs = list(zip(windows, raw_lines))
    else:
        total_speech_ms = sum(e - s for s, e in windows)
        char_counts = [max(1, len(ln)) for ln in raw_lines]
        total_chars = sum(char_counts)
        pairs = []
        cursor_ms = windows[0][0]
        win_idx = 0
        for ln, ch in zip(raw_lines, char_counts):
            target_ms = max(250, int(round(total_speech_ms * (ch / total_chars))))
            while win_idx < len(windows) - 1 and cursor_ms >= windows[win_idx][1]:
                win_idx += 1
                cursor_ms = max(cursor_ms, windows[win_idx][0])
            s_ms = cursor_ms
            e_ms = min(dur_ms, s_ms + target_ms)
            pairs.append(((s_ms, e_ms), ln))
            cursor_ms = e_ms + 30

    for idx, ((s_ms, e_ms), text) in enumerate(pairs, start=1):
        segments.append({
            "id": idx,
            "start_ms": s_ms,
            "end_ms": e_ms,
            "text": text,
            "words": distribute_words_ms(text, s_ms, e_ms),
        })

    out_dir = Path(args.out_dir).expanduser().resolve() if args.out_dir else audio_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    out_srt = out_dir / f"{audio_path.stem}.srt"
    out_json = out_dir / f"{audio_path.stem}.words.json"
    sacred_cues = write_srt_and_json(segments, out_srt, out_json, audio_path, dur_ms)
    print(json.dumps({
        "engine": "rms-aligned-srt",
        "srt": str(out_srt),
        "words_json": str(out_json),
        "cues": len(segments),
        "safed_noor_required": len(sacred_cues) > 0,
        "sacred_noor_cues_count": len(sacred_cues),
    }, ensure_ascii=False))


def cmd_cut(args) -> None:
    audio_path = Path(args.audio).expanduser().resolve()
    out_wav = Path(args.out).expanduser().resolve()
    out_spec = Path(args.spec_out).expanduser().resolve() if args.spec_out else out_wav.with_suffix(".spec.json")
    out_wav.parent.mkdir(parents=True, exist_ok=True)

    cues = []
    words_data = {}
    if args.words_json and Path(args.words_json).exists():
        data = json.loads(Path(args.words_json).read_text(encoding="utf-8"))
        cues = data.get("segments", [])
    elif args.srt:
        cues = parse_srt(Path(args.srt).expanduser().resolve())

    selected = []
    if args.ids:
        wanted = {int(x.strip()) for x in args.ids.split(",") if x.strip()}
        selected = [c for c in cues if c["id"] in wanted]
    elif args.query:
        q = args.query.lower().strip()
        selected = [c for c in cues if q in c["text"].lower()]
    elif args.start_ms is not None and args.end_ms is not None:
        selected = [{"id": 0, "start_ms": args.start_ms, "end_ms": args.end_ms, "text": args.hook_text or ""}]

    if not selected:
        raise SystemExit("No matching SRT cues or start_ms/end_ms found for pre-intro hook.")

    dur_ms = probe_duration_ms(audio_path)
    hook_text = args.hook_text or " ".join(c["text"].strip() for c in selected)
    raw_words = []
    for c in selected:
        wlist = c.get("words") or distribute_words_ms(c["text"], c["start_ms"], c["end_ms"])
        raw_words.extend(wlist)

    if args.word_range and raw_words:
        a_str, b_str = args.word_range.split(":", 1)
        w_start = max(0, int(a_str))
        w_end = min(len(raw_words), int(b_str))
        sliced_words = raw_words[w_start:w_end]
        if sliced_words:
            raw_words = sliced_words
            hook_text = args.hook_text or " ".join(w["word"] for w in raw_words)
            raw_start = raw_words[0]["start_ms"]
            raw_end = raw_words[-1]["end_ms"]
        else:
            raw_start = min(c["start_ms"] for c in selected)
            raw_end = max(c["end_ms"] for c in selected)
    else:
        raw_start = min(c["start_ms"] for c in selected)
        raw_end = max(c["end_ms"] for c in selected)

    start_ms = max(0, raw_start - args.pad_before_ms)
    end_ms = min(dur_ms, raw_end + args.pad_after_ms)
    if args.max_dur_ms and (end_ms - start_ms) > args.max_dur_ms:
        end_ms = start_ms + args.max_dur_ms
    clip_dur_s = max(0.3, (end_ms - start_ms) / 1000.0)
    fade_out_st = max(0.05, clip_dur_s - 0.04)

    cmd = [
        "ffmpeg", "-loglevel", "error", "-y",
        "-i", str(audio_path),
        "-af", (
            f"atrim=start={start_ms / 1000.0:.3f}:duration={clip_dur_s:.3f},"
            f"asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={fade_out_st:.3f}:d=0.04"
        ),
        "-ar", "48000", "-ac", "2",
        str(out_wav),
    ]
    subprocess.check_call(cmd)

    rel_words = []
    for w in raw_words:
        if w["start_ms"] >= end_ms:
            continue
        rel_words.append({
            "word": w["word"],
            "rel_start_ms": max(0, w["start_ms"] - start_ms),
            "rel_end_ms": max(0, min(end_ms, w["end_ms"]) - start_ms),
            "rel_start_s": round(max(0, w["start_ms"] - start_ms) / 1000.0, 3),
            "rel_end_s": round(max(0, min(end_ms, w["end_ms"]) - start_ms) / 1000.0, 3),
        })
    if not args.hook_text and rel_words:
        hook_text = " ".join(w["word"] for w in rel_words)

    # Compute 3 Ekta Kapoor triple-hit timestamps inside the hook duration (frames at 60fps)
    # Sacred Reverence Guard: never apply harsh crimson_red or invert_2f_strobe over a Prophet/Wife/Family name
    sacred_hits = detect_sacred_entities(hook_text)
    sacred_reverence_mode = len(sacred_hits) > 0
    dur_clip_ms = end_ms - start_ms
    hit_times_ms = [
        int(round(dur_clip_ms * 0.16)),
        int(round(dur_clip_ms * 0.44)),
        int(round(dur_clip_ms * 0.72)),
    ]
    hits = (
        [
            {"hit": 1, "t_ms": hit_times_ms[0], "frame_60": round(hit_times_ms[0] * 0.06), "scale": [1.00, 1.08], "rotate_deg": 0.0, "flash": "soft_white_noor_pulse"},
            {"hit": 2, "t_ms": hit_times_ms[1], "frame_60": round(hit_times_ms[1] * 0.06), "scale": [1.08, 1.16], "rotate_deg": 0.0, "flash": "gold_light_flare"},
            {"hit": 3, "t_ms": hit_times_ms[2], "frame_60": round(hit_times_ms[2] * 0.06), "scale": [1.16, 1.24], "rotate_deg": 0.0, "flash": "pure_safed_noor_bloom"},
        ]
        if sacred_reverence_mode
        else [
            {"hit": 1, "t_ms": hit_times_ms[0], "frame_60": round(hit_times_ms[0] * 0.06), "scale": [1.00, 1.18], "rotate_deg": -3.0, "flash": "white_amber"},
            {"hit": 2, "t_ms": hit_times_ms[1], "frame_60": round(hit_times_ms[1] * 0.06), "scale": [1.18, 1.36], "rotate_deg": 3.5, "flash": "crimson_red"},
            {"hit": 3, "t_ms": hit_times_ms[2], "frame_60": round(hit_times_ms[2] * 0.06), "scale": [1.36, 1.55], "rotate_deg": 0.0, "flash": "invert_2f_strobe"},
        ]
    )
    spec = {
        "source_audio": str(audio_path),
        "preintro_audio": str(out_wav),
        "source_start_ms": start_ms,
        "source_end_ms": end_ms,
        "duration_ms": dur_clip_ms,
        "duration_s": round(clip_dur_s, 3),
        "frames_60fps": int(round(clip_dur_s * 60)),
        "hook_text": hook_text,
        "sacred_reverence_mode": sacred_reverence_mode,
        "safed_noor_required": sacred_reverence_mode,
        "sacred_entities": sacred_hits,
        "words": rel_words,
        "ekta_kapoor_hits": hits,
    }
    out_spec.write_text(json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(spec, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description="Millisecond SRT transcription & viral pre-intro audio/motion extractor.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_tr = sub.add_parser("transcribe", help="Transcribe full audio to millisecond .srt + .words.json")
    p_tr.add_argument("audio")
    p_tr.add_argument("--out-dir", default=None)
    p_tr.add_argument("--model", default="base")
    p_tr.add_argument("--lang", default="auto")
    p_tr.add_argument("--use-uv", action="store_true", help="Run via uv with openai-whisper if not locally installed")

    p_al = sub.add_parser("align-lines", help="Align text lines file onto 10ms speech energy windows to build .srt/.words.json")
    p_al.add_argument("audio")
    p_al.add_argument("lines_file")
    p_al.add_argument("--out-dir", default=None)

    p_cut = sub.add_parser("cut", help="Cut AI-selected SRT text from audio & emit preintro_spec.json")
    p_cut.add_argument("audio")
    p_cut.add_argument("--srt", default=None)
    p_cut.add_argument("--words-json", default=None)
    p_cut.add_argument("--ids", default=None, help="Comma-separated SRT cue IDs (e.g. 12 or 12,13)")
    p_cut.add_argument("--query", default=None, help="Substring match in SRT text")
    p_cut.add_argument("--word-range", default=None, help="Optional word slice start:end inside selected cues (e.g. 2:8)")
    p_cut.add_argument("--max-dur-ms", type=int, default=None, help="Optional max hook duration cap in milliseconds")
    p_cut.add_argument("--start-ms", type=int, default=None)
    p_cut.add_argument("--end-ms", type=int, default=None)
    p_cut.add_argument("--hook-text", default=None)
    p_cut.add_argument("--pad-before-ms", type=int, default=30)
    p_cut.add_argument("--pad-after-ms", type=int, default=50)
    p_cut.add_argument("--out", required=True)
    p_cut.add_argument("--spec-out", default=None)

    args = parser.parse_args()
    if args.cmd == "transcribe":
        cmd_transcribe(args)
    elif args.cmd == "align-lines":
        cmd_align_lines(args)
    elif args.cmd == "cut":
        cmd_cut(args)


if __name__ == "__main__":
    main()
