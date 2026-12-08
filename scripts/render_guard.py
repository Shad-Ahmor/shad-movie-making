#!/usr/bin/env python3
"""Pre-render disk-space check, audio loudness/ducking helper, and chunk cleanup guard."""
import argparse
import pathlib
import shutil
import subprocess
import sys


def check_disk(path: pathlib.Path, min_gb: float = 1.5) -> bool:
    """Ensure at least min_gb of free disk space before rendering."""
    usage = shutil.disk_usage(path if path.exists() else path.parent)
    free_gb = usage.free / (1024 ** 3)
    print(f"[render_guard] Free disk space: {free_gb:.2f} GiB (minimum required: {min_gb:.2f} GiB)")
    if free_gb < min_gb:
        print(f"[render_guard] ERROR: Insufficient disk space (< {min_gb:.2f} GiB). Clean up chunks/drafts first.", file=sys.stderr)
        return False
    return True


def clean_chunks(project_dir: pathlib.Path) -> None:
    """Remove intermediate chunk directories to reclaim disk space."""
    for sub in ("out/chunks", "out/kinetic_chunks"):
        target = project_dir / sub
        if target.exists():
            shutil.rmtree(target, ignore_errors=True)
            print(f"[render_guard] Cleaned {target}")


def mix_audio_duck(voice_path: pathlib.Path, music_path: pathlib.Path | None, out_path: pathlib.Path, lufs: int = -16, duck_db: int = -18) -> None:
    """Normalize voice to target LUFS (-14 or -16) and duck background music by duck_db."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if music_path and music_path.exists():
        filter_complex = (
            f"[0:a]loudnorm=I={lufs}:TP=-1.0:LRA=11[v];"
            f"[1:a]volume={duck_db}dB[m];"
            f"[v][m]amix=inputs=2:duration=first:dropout_transition=2[out]"
        )
        cmd = [
            "ffmpeg", "-v", "error", "-y", "-i", str(voice_path), "-stream_loop", "-1", "-i", str(music_path),
            "-filter_complex", filter_complex, "-map", "[out]", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(out_path),
        ]
    else:
        cmd = [
            "ffmpeg", "-v", "error", "-y", "-i", str(voice_path),
            "-af", f"loudnorm=I={lufs}:TP=-1.0:LRA=11",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(out_path),
        ]
    subprocess.run(cmd, check=True)
    print(f"[render_guard] Mixed audio saved to {out_path}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Puppet Motion Studio Render & Disk Guard")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_chk = sub.add_parser("check", help="Check free disk space")
    p_chk.add_argument("project", type=pathlib.Path)
    p_chk.add_argument("--min-gb", type=float, default=1.5)

    p_cln = sub.add_parser("clean", help="Clean out/chunks and out/kinetic_chunks")
    p_cln.add_argument("project", type=pathlib.Path)

    p_aud = sub.add_parser("mix-audio", help="Normalize voice and duck music")
    p_aud.add_argument("--voice", required=True, type=pathlib.Path)
    p_aud.add_argument("--music", type=pathlib.Path, default=None)
    p_aud.add_argument("--out", required=True, type=pathlib.Path)
    p_aud.add_argument("--lufs", type=int, default=-16)
    p_aud.add_argument("--duck-db", type=int, default=-18)

    args = ap.parse_args()
    if args.cmd == "check":
        return 0 if check_disk(args.project, args.min_gb) else 1
    if args.cmd == "clean":
        clean_chunks(args.project)
        return 0
    if args.cmd == "mix-audio":
        mix_audio_duck(args.voice, args.music, args.out, args.lufs, args.duck_db)
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
