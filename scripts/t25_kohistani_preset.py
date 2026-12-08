#!/usr/bin/env python3
"""T25 — Kohistani 3D Atlas reusable active-word-box Editorial Italic Serif caption compositor.
1. Left-to-right cubic ease-in-out glide + fade (-240px -> 0px -> +240px)
2. Left-to-right word-by-word narration highlight sweep
3. Rounded dark box + emerald border strictly around the active/underlined word
"""
import argparse
import concurrent.futures
import json
import math
import pathlib
import shutil
import subprocess

import numpy as np
import skia

EMERALD_DARK_BG = (46, 224, 168)
EMERALD_PAPER_BG = (35, 125, 99)
CREAM_WHITE = (246, 242, 234)
DIM_CREAM = (175, 173, 168)
INK_DARK = (24, 24, 24)
DIM_INK = (110, 110, 110)


def ease_in_out(x: float) -> float:
    """Smooth cubic ease-in-out curve (0 -> 1)."""
    x = min(1.0, max(0.0, x))
    return 4.0 * x * x * x if x < 0.5 else 1.0 - math.pow(-2.0 * x + 2.0, 3) / 2.0


def chunk_segments(segments):
    """Split each narration segment into 1-line 3-4 word beats with per-word timing."""
    beats = []
    for seg in segments:
        words = seg["caption"].split()
        t0, t1 = float(seg["start"]), float(seg["end"])
        dur = max(0.3, t1 - t0)
        groups = []
        i = 0
        while i < len(words):
            rem_w = len(words) - i
            take = 3 if rem_w >= 3 else rem_w
            if rem_w == 4:
                take = 4
            groups.append(words[i : i + take])
            i += take

        total_chars = sum(sum(len(w) for w in g) for g in groups) or 1
        cur_t = t0
        for g in groups:
            g_chars = sum(len(w) for w in g) or 1
            g_dur = dur * (g_chars / total_chars)
            g_end = cur_t + g_dur

            word_spans = []
            w_t = cur_t
            for w_str in g:
                w_dur = g_dur * (len(w_str) / g_chars)
                word_spans.append((w_str, w_t, w_t + w_dur))
                w_t += w_dur

            beats.append({
                "start": cur_t,
                "end": g_end,
                "text": " ".join(g),
                "words": word_spans,
            })
            cur_t = g_end
    return beats


def make_typefaces():
    """Load Editorial Italic Serif + Bold Italic Serif."""
    reg = bold = None
    for name in ("Baskerville", "Georgia", "Times New Roman"):
        if reg is None:
            reg = skia.Typeface(name, skia.FontStyle.Italic())
        if bold is None:
            bold = skia.Typeface(name, skia.FontStyle.BoldItalic())
    if reg is None:
        reg = skia.Typeface.MakeDefault()
    if bold is None:
        bold = reg
    return reg, bold


def fit_fonts(tf_reg, tf_bold, text: str, max_w: float = 940.0, start_size: int = 76, min_size: int = 52):
    """Pick largest Italic Serif size fitting comfortably on 1 line."""
    for sz in range(start_size, min_size - 1, -2):
        f_bold = skia.Font(tf_bold, sz)
        if f_bold.measureText(text) <= max_w:
            return skia.Font(tf_reg, sz), f_bold, sz
    return skia.Font(tf_reg, min_size), skia.Font(tf_bold, min_size), min_size


def draw_caption_frame(surface, tfs, beats, t: float, w: int, h: int, theme: str = "dark"):
    tf_reg, tf_bold = tfs
    canvas = surface.getCanvas()
    canvas.clear(skia.Color4f(0, 0, 0, 0))
    active = next((b for b in beats if b["start"] <= t <= b["end"]), None)
    if active is None:
        return

    dt = t - active["start"]
    rem = active["end"] - t
    e_in = ease_in_out(min(1.0, max(0.0, dt / 0.26)))
    e_out = ease_in_out(min(1.0, max(0.0, rem / 0.22)))
    alpha = int(255 * e_in * e_out)
    if alpha <= 0:
        return

    x_off = -(1.0 - e_in) * 240.0 + (1.0 - e_out) * 240.0

    f_reg, f_bold, font_size = fit_fonts(tf_reg, tf_bold, active["text"], max_w=940.0, start_size=76, min_size=52)
    space_w = f_bold.measureText(" ")
    word_widths = [
        (f_bold if (ws <= t <= we) else f_reg).measureText(w_str)
        for (w_str, ws, we) in active["words"]
    ]
    total_w = sum(word_widths) + space_w * max(0, len(word_widths) - 1)

    start_x = (w - total_w) / 2.0 + x_off
    base_y = int(h * 0.80)

    ar, ag, ab = EMERALD_DARK_BG if theme == "dark" else EMERALD_PAPER_BG
    base_rgb = CREAM_WHITE if theme == "dark" else INK_DARK
    dim_rgb = DIM_CREAM if theme == "dark" else DIM_INK

    cur_x = start_x
    for (w_str, ws, we), ww in zip(active["words"], word_widths):
        is_active = ws <= t <= we
        is_spoken = t > we
        font = f_bold if is_active else f_reg

        if is_active:
            r, g, b = ar, ag, ab
            w_alpha = alpha
            wp_x, wp_top, wp_bot = 16.0, font_size * 0.84, 22.0
            wb_rect = skia.Rect.MakeXYWH(cur_x - wp_x, base_y - wp_top, ww + wp_x * 2, wp_top + wp_bot)
            canvas.drawRoundRect(
                wb_rect, 14.0, 14.0,
                skia.Paint(Color=skia.ColorSetARGB(int(alpha * 0.84), 14, 16, 22), AntiAlias=True),
            )
            canvas.drawRoundRect(
                wb_rect, 14.0, 14.0,
                skia.Paint(
                    Color=skia.ColorSetARGB(int(alpha * 0.65), ar, ag, ab),
                    AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.2,
                ),
            )
        elif is_spoken:
            r, g, b = base_rgb
            w_alpha = alpha
        else:
            r, g, b = dim_rgb
            w_alpha = int(alpha * 0.80)

        if theme == "dark":
            sh_paint = skia.Paint(
                Color=skia.ColorSetARGB(int(w_alpha * 0.72), 6, 6, 10),
                AntiAlias=True,
                ImageFilter=skia.ImageFilters.Blur(8, 8),
            )
            canvas.drawString(w_str, cur_x, base_y + 5, font, sh_paint)
            stroke_paint = skia.Paint(
                Color=skia.ColorSetARGB(int(w_alpha * 0.90), 10, 10, 14),
                AntiAlias=True, Style=skia.Paint.kStroke_Style,
                StrokeWidth=8, StrokeJoin=skia.Paint.kRound_Join,
            )
            canvas.drawString(w_str, cur_x, base_y, font, stroke_paint)

        canvas.drawString(w_str, cur_x, base_y, font, skia.Paint(Color=skia.ColorSetARGB(w_alpha, r, g, b), AntiAlias=True))

        if is_active:
            wp = ease_in_out(min(1.0, max(0.0, (t - ws) / max(0.08, we - ws))))
            bar_w = max(8.0, ww * wp)
            canvas.drawRoundRect(
                skia.Rect.MakeXYWH(cur_x, base_y + 12, bar_w, 5.5), 2.75, 2.75,
                skia.Paint(Color=skia.ColorSetARGB(alpha, ar, ag, ab), AntiAlias=True),
            )

        cur_x += ww + space_w


def render_chunk(args):
    idx, f0, f1, fps, w, h, video_path, chunk_out, beats, theme = args
    tfs = make_typefaces()
    surface = skia.Surface(w, h)
    t_start = f0 / fps
    n_frames = f1 - f0

    dec_cmd = [
        "ffmpeg", "-v", "error", "-ss", f"{t_start:.6f}", "-i", str(video_path),
        "-frames:v", str(n_frames), "-f", "rawvideo", "-pix_fmt", "rgba", "-",
    ]
    enc_cmd = [
        "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba",
        "-s", f"{w}x{h}", "-r", str(fps), "-i", "-",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", str(chunk_out),
    ]
    dec = subprocess.Popen(dec_cmd, stdout=subprocess.PIPE)
    enc = subprocess.Popen(enc_cmd, stdin=subprocess.PIPE)
    frame_bytes = w * h * 4

    for i in range(n_frames):
        raw = dec.stdout.read(frame_bytes)
        if len(raw) < frame_bytes:
            break
        t = (f0 + i) / fps
        draw_caption_frame(surface, tfs, beats, t, w, h, theme=theme)
        cap_img = surface.makeImageSnapshot()
        cap_arr = np.frombuffer(cap_img.tobytes(), dtype=np.uint8).reshape(h, w, 4)

        bg = np.frombuffer(raw, dtype=np.uint8).reshape(h, w, 4).astype(np.uint16)
        a = cap_arr[..., 3:4].astype(np.uint16)
        inv_a = 255 - a
        fg_rgb = cap_arr[..., :3][..., ::-1].astype(np.uint16)
        out_rgb = ((bg[..., :3] * inv_a + fg_rgb * 255) // 255).clip(0, 255).astype(np.uint8)
        out_rgba = np.empty((h, w, 4), dtype=np.uint8)
        out_rgba[..., :3] = out_rgb
        out_rgba[..., 3] = 255
        enc.stdin.write(out_rgba.tobytes())

    dec.stdout.close()
    enc.stdin.close()
    dec.wait()
    enc.wait()
    return chunk_out


def main():
    ap = argparse.ArgumentParser(description="T25 Kohistani 3D Atlas Word-Box Caption Compositor")
    ap.add_argument("--project", required=True)
    ap.add_argument("--fps", type=int, default=60)
    ap.add_argument("--theme", choices=["dark", "paper"], default="dark")
    ap.add_argument("--video", default="out/final_60fps.mp4")
    ap.add_argument("--out", default="out/final_60fps_wordbox.mp4")
    ap.add_argument("--test-frame", type=float, default=-1.0)
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args()

    proj = pathlib.Path(args.project)
    timing = json.loads((proj / "audio" / "timing.json").read_text())
    beats = chunk_segments(timing["segments"])

    video_path = proj / args.video
    audio_path = proj / "audio" / "mix.m4a"
    w, h, fps = 1080, 1920, args.fps
    total_frames = int(round(float(timing["total_duration"]) * fps))

    if args.test_frame >= 0:
        tfs = make_typefaces()
        surface = skia.Surface(w, h)
        draw_caption_frame(surface, tfs, beats, args.test_frame, w, h, theme=args.theme)
        cap_arr = np.frombuffer(surface.makeImageSnapshot().tobytes(), dtype=np.uint8).reshape(h, w, 4)
        raw = subprocess.check_output([
            "ffmpeg", "-v", "error", "-ss", f"{args.test_frame:.4f}",
            "-i", str(video_path), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgba", "-",
        ])
        bg = np.frombuffer(raw, dtype=np.uint8).reshape(h, w, 4).astype(np.uint16)
        a = cap_arr[..., 3:4].astype(np.uint16)
        inv_a = 255 - a
        fg_rgb = cap_arr[..., :3][..., ::-1].astype(np.uint16)
        out_rgb = ((bg[..., :3] * inv_a + fg_rgb * 255) // 255).clip(0, 255).astype(np.uint8)
        from PIL import Image
        out_p = proj / "out" / "probe" / f"wordbox_{args.test_frame:.1f}.png"
        out_p.parent.mkdir(parents=True, exist_ok=True)
        Image.fromarray(out_rgb).save(out_p)
        print(f"wrote {out_p}")
        return

    chunk_dir = proj / "out" / "kinetic_chunks"
    chunk_dir.mkdir(parents=True, exist_ok=True)
    step = (total_frames + args.workers - 1) // args.workers
    tasks = []
    for i in range(args.workers):
        f0 = i * step
        f1 = min(total_frames, (i + 1) * step)
        if f0 < f1:
            tasks.append((i, f0, f1, fps, w, h, video_path, chunk_dir / f"k{i:03d}.mp4", beats, args.theme))

    with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as ex:
        chunk_files = list(ex.map(render_chunk, tasks))

    lst = chunk_dir / "list.txt"
    lst.write_text("\n".join(f"file '{p.resolve()}'" for p in chunk_files))
    out_mp4 = proj / args.out
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
        "-i", str(audio_path), "-map", "0:v", "-map", "1:a",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        str(out_mp4),
    ], check=True)
    shutil.rmtree(chunk_dir, ignore_errors=True)
    print(f"wrote {out_mp4}")


if __name__ == "__main__":
    main()
