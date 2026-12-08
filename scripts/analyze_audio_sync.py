#!/usr/bin/env python3
"""Analyze narration audio for speech segments, 60fps frame indices, dead air (>0.35s), and split points."""
import re
import subprocess
import sys
from pathlib import Path


def run_probe(audio_path: Path):
    dur_cmd = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(audio_path),
    ]
    dur = float(subprocess.check_output(dur_cmd, text=True).strip())

    sil_cmd = [
        "ffmpeg", "-i", str(audio_path),
        "-af", "silencedetect=noise=-30dB:d=0.14",
        "-f", "null", "-",
    ]
    proc = subprocess.run(sil_cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    starts = [float(x) for x in re.findall(r"silence_start:\s*([0-9.]+)", proc.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end:\s*([0-9.]+)", proc.stderr)]
    return dur, list(zip(starts, ends))


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 analyze_audio_sync.py <audio_file>")
        sys.exit(1)

    audio_path = Path(sys.argv[1])
    if not audio_path.exists():
        print(f"Error: file not found: {audio_path}")
        sys.exit(1)

    dur, silences = run_probe(audio_path)
    fps = 60
    print(f"Audio: {audio_path.name} | Duration: {dur:.2f}s ({round(dur * fps)} frames @ {fps}fps)")
    print("-" * 78)
    print(f"{'Segment':<8} {'Start (s)':<10} {'End (s)':<10} {'Dur (s)':<8} {'Frame60 Range':<18} {'Lead15f (s)':<10}")
    print("-" * 78)

    cursor = 0.0
    seg_idx = 1
    dead_air = []
    split_candidates = []

    for s_start, s_end in silences:
        if s_start - cursor > 0.08:
            f0, f1 = round(cursor * fps), round(s_start * fps)
            lead_t = max(0.0, cursor - 0.25)
            print(f"S{seg_idx:<7} {cursor:<10.2f} {s_start:<10.2f} {s_start - cursor:<8.2f} {f0:>5}..{f1:<10} {lead_t:<10.2f}")
            seg_idx += 1
        gap = s_end - s_start
        if gap > 0.35 and s_start > 0.5 and s_end < dur - 0.5:
            dead_air.append((s_start, s_end, gap))
        if 45.0 <= s_start <= 80.0 and gap >= 0.25:
            split_candidates.append((s_start, s_end, gap))
        cursor = s_end

    if dur - cursor > 0.08:
        f0, f1 = round(cursor * fps), round(dur * fps)
        print(f"S{seg_idx:<7} {cursor:<10.2f} {dur:<10.2f} {dur - cursor:<8.2f} {f0:>5}..{f1:<10} {max(0.0, cursor - 0.25):<10.2f}")

    if dead_air:
        print("\n[yt-edit check] Dead-air gaps > 0.35s (consider trimming mid-gap if unpaced):")
        for a, b, g in dead_air:
            print(f"  - {a:.2f}s -> {b:.2f}s ({g:.2f}s)")

    if split_candidates:
        print("\nSuggested ~60s Reel Split Points (natural breath >= 0.25s):")
        for a, b, g in split_candidates:
            print(f"  - Split at {a + g * 0.5:.2f}s (frame {round((a + g * 0.5) * fps)} @ 60fps, pause {g:.2f}s)")


if __name__ == "__main__":
    main()

