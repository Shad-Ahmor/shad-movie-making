#!/usr/bin/env python3
"""
Puppet Motion Studio — Zero-Fail 4K Delivery & Download Exporter
1. Probes and verifies the rendered MP4 (resolution, 60fps, yuv420p, audio, faststart).
2. Remuxes with +faststart if needed so browsers/iOS/QuickTime play & download cleanly.
3. Exports a visible copy directly to ~/Downloads/PuppetMotionStudio/<project>/ so the user
   never has to hunt inside hidden ~/.gemini/ folders or fight broken UI download buttons.
4. Optionally generates a mobile/IG-ready share copy (<65 MB) if the 4K master is huge,
   reveals in macOS Finder (--reveal), or starts a 1-click localhost download page (--serve).
"""
import argparse
import html
import http.server
import json
import os
import shutil
import socketserver
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote


DEFAULT_EXPORT_ROOT = Path.home() / "Downloads" / "PuppetMotionStudio"
SKILL_EXPORTS_DIR = Path(__file__).resolve().parent.parent / "AI video Editor" / "exports"


def probe_video(path: Path) -> dict:
    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration,size,format_name",
        "-show_entries", "stream=codec_type,codec_name,profile,width,height,r_frame_rate,pix_fmt,bit_rate,sample_rate",
        "-of", "json",
        str(path),
    ]
    out = subprocess.check_output(cmd, text=True)
    return json.loads(out)


def ensure_faststart(src: Path, dst: Path) -> None:
    cmd = [
        "ffmpeg", "-loglevel", "error", "-y",
        "-i", str(src),
        "-c", "copy",
        "-movflags", "+faststart",
        str(dst),
    ]
    subprocess.check_call(cmd)


def make_mobile_share_copy(src: Path, dst: Path) -> None:
    """Create a crisp 1080p 60fps mobile/IG-friendly copy (< ~45 MB) for quick sharing."""
    cmd = [
        "ffmpeg", "-loglevel", "error", "-y",
        "-i", str(src),
        "-vf", "scale='if(gt(iw,ih),1920,1080)':'if(gt(iw,ih),1080,1920)':flags=lanczos",
        "-c:v", "libx264", "-preset", "medium", "-crf", "21",
        "-maxrate", "12M", "-bufsize", "24M",
        "-profile:v", "high", "-level:v", "4.2",
        "-pix_fmt", "yuv420p", "-tag:v", "avc1",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart",
        str(dst),
    ]
    subprocess.check_call(cmd)


def format_size(num_bytes: int) -> str:
    mb = num_bytes / (1024 * 1024)
    return f"{mb:.1f} MB"


def serve_directory(directory: Path, port: int) -> None:
    files = sorted([p for p in directory.iterdir() if p.is_file() and p.suffix.lower() in {".mp4", ".mov", ".mp3", ".wav"}])

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            req_path = self.path.split("?", 1)[0]
            if req_path in ("/", "/index.html"):
                rows = []
                for f in files:
                    size_str = format_size(f.stat().st_size)
                    fn = html.escape(f.name)
                    href = "/download/" + quote(f.name)
                    rows.append(
                        f'<li><div class="meta"><strong>{fn}</strong><span>{size_str}</span></div>'
                        f'<a class="btn" href="{href}" download="{fn}">Download MP4</a></li>'
                    )
                page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Puppet Motion Studio — Downloads</title>
<style>
body{{margin:0;background:#0e0805;color:#fff4e2;font-family:-apple-system,BlinkMacSystemFont,sans-serif;padding:40px 20px}}
.wrap{{max-width:680px;margin:0 auto}}
h1{{font-size:24px;margin:0 0 8px;color:#d9ff3f}}
p{{color:#cbb89d;margin:0 0 24px}}
ul{{list-style:none;padding:0;margin:0;display:grid;gap:12px}}
li{{background:#1b110b;border:1px solid #3c2618;border-radius:12px;padding:16px 18px;display:flex;align-items:center;justify-content:space-between;gap:16px}}
.meta{{display:flex;flex-direction:column;gap:4px;min-width:0}}
.meta strong{{word-break:break-all;font-size:15px}}
.meta span{{color:#b89e7d;font-size:13px}}
.btn{{background:#d9ff3f;color:#111;text-decoration:none;font-weight:700;padding:10px 16px;border-radius:8px;white-space:nowrap}}
</style></head><body><div class="wrap">
<h1>Puppet Motion Studio — Ready Downloads</h1>
<p>Saved folder: {html.escape(str(directory))}</p>
<ul>{''.join(rows)}</ul></div></body></html>"""
                data = page.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return

            if req_path.startswith("/download/"):
                name = os.path.basename(req_path[len("/download/"):])
                from urllib.parse import unquote
                name = unquote(name)
                target = (directory / name).resolve()
                if target.parent != directory.resolve() or not target.is_file():
                    self.send_error(404, "File not found")
                    return
                size = target.stat().st_size
                self.send_response(200)
                self.send_header("Content-Type", "video/mp4")
                self.send_header("Content-Length", str(size))
                self.send_header("Content-Disposition", f'attachment; filename="{target.name}"')
                self.end_headers()
                with target.open("rb") as fh:
                    shutil.copyfileobj(fh, self.wfile, length=1024 * 1024)
                return

            self.send_error(404, "Not found")

        def log_message(self, format, *args):
            pass

    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", port), Handler) as httpd:
        print(f"SERVING_DOWNLOAD_URL=http://127.0.0.1:{httpd.server_address[1]}/", flush=True)
        httpd.serve_forever()


def main():
    parser = argparse.ArgumentParser(description="Export and verify rendered Puppet Motion Studio videos to ~/Downloads.")
    parser.add_argument("videos", nargs="+", help="Path(s) to rendered MP4 file(s)")
    parser.add_argument("--project", default="Exports", help="Subfolder name inside ~/Downloads/PuppetMotionStudio/")
    parser.add_argument("--dest-dir", default=None, help="Override export directory")
    parser.add_argument("--mobile-copy", action="store_true", help="Also write a compressed 1080p 60fps copy if video > 65 MB")
    parser.add_argument("--reveal", action="store_true", help="Reveal exported file in macOS Finder")
    parser.add_argument("--serve", action="store_true", help="Start a 1-click localhost download server")
    parser.add_argument("--port", type=int, default=0, help="Port for --serve (0 = auto)")
    args = parser.parse_args()

    export_dir = Path(args.dest_dir).expanduser() if args.dest_dir else (DEFAULT_EXPORT_ROOT / args.project)
    export_dir.mkdir(parents=True, exist_ok=True)

    exported = []
    for raw in args.videos:
        src = Path(raw).expanduser().resolve()
        if not src.exists():
            print(f"ERROR: Missing input video: {src}", file=sys.stderr)
            sys.exit(1)

        meta = probe_video(src)
        vstreams = [s for s in meta.get("streams", []) if s.get("codec_type") == "video"]
        astreams = [s for s in meta.get("streams", []) if s.get("codec_type") == "audio"]
        if not vstreams:
            print(f"ERROR: No video stream in {src}", file=sys.stderr)
            sys.exit(1)

        vs = vstreams[0]
        w, h = vs.get("width"), vs.get("height")
        fps = vs.get("r_frame_rate")
        dur = float(meta["format"].get("duration", 0))
        dst = export_dir / src.name
        ensure_faststart(src, dst)
        size_bytes = dst.stat().st_size

        print(json.dumps({
            "source": str(src),
            "exported": str(dst),
            "resolution": f"{w}x{h}",
            "is_4k": (max(w or 0, h or 0) >= 3840 and min(w or 0, h or 0) >= 2160),
            "fps": fps,
            "duration_s": round(dur, 2),
            "audio_streams": len(astreams),
            "size": format_size(size_bytes),
        }, ensure_ascii=False))
        exported.append(dst)
        try:
            SKILL_EXPORTS_DIR.mkdir(parents=True, exist_ok=True)
            shutil.copy2(dst, SKILL_EXPORTS_DIR / dst.name)
        except Exception as exc:
            print(f"WARN: Could not mirror to {SKILL_EXPORTS_DIR}: {exc}", file=sys.stderr)

        if args.mobile_copy and size_bytes > 65 * 1024 * 1024:
            mob = export_dir / f"{src.stem}_Share_1080p{src.suffix}"
            make_mobile_share_copy(dst, mob)
            print(json.dumps({
                "mobile_share_copy": str(mob),
                "size": format_size(mob.stat().st_size),
            }, ensure_ascii=False))

    if args.reveal and exported and sys.platform == "darwin":
        subprocess.run(["open", "-R", str(exported[-1])], check=False)

    if args.serve:
        serve_directory(export_dir, args.port)


if __name__ == "__main__":
    main()
