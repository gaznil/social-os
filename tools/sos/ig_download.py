"""Download own public Instagram reels (clean, no watermark) with yt-dlp. Usage:
python -m tools.sos.ig_download MAP.txt OUTDIR   (MAP.txt lines: '<igMediaId> <shortcode>'). Skips files already there."""
import subprocess, sys
from pathlib import Path
m, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
ok = bad = 0
for line in m.read_text().split("\n"):
    if not line.strip(): continue
    mid, sc = line.split()
    f = out / f"{mid}.mp4"
    if f.exists(): ok += 1; continue
    r = subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "-o", str(f), f"https://www.instagram.com/reel/{sc}/"], capture_output=True, text=True)
    if f.exists(): ok += 1
    else: bad += 1; print("FAILED", mid, sc, r.stderr.strip()[:120])
print("done", ok, "failed", bad)
