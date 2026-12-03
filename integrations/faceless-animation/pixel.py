"""Original, offline pixel animation starter. Python 3.10+ and FFmpeg."""
import argparse
import math
import shutil
import subprocess
import tempfile
from pathlib import Path

W, H, FPS = 180, 320, 30
PALETTES = {
    "night": ((18, 24, 46), (42, 55, 82), (242, 192, 88)),
    "day": ((79, 159, 197), (50, 103, 82), (255, 230, 136)),
}

def frame(t, motion="walk", palette="night"):
    sky, ground, accent = PALETTES[palette]
    buf = bytearray(bytes(sky) * W * H)
    def rect(x, y, w, h, color):
        x0, y0 = max(0, int(x)), max(0, int(y))
        x1, y1 = min(W, int(x+w)), min(H, int(y+h))
        if x1 <= x0 or y1 <= y0:
            return
        stripe = bytes(color) * (x1-x0)
        for row in range(y0, y1):
            start = (row*W+x0)*3
            buf[start:start+len(stripe)] = stripe
    # Parallax skyline and tiled ground; no external assets.
    for i in range(12):
        x = (i*31 - int(t*5)) % (W+40)-30
        h = 25+(i*17)%64
        rect(x, 210-h, 21, h, (59, 75, 102))
        for y in range(215-h, 202, 12):
            rect(x+5, y, 4, 5, accent)
    rect(0, 210, W, H-210, ground)
    for i in range(12):
        rect((i*24-int(t*15))%(W+24)-24, 244, 12, 3, accent)
    x = int(75+32*math.sin(t*1.4)) if motion == "walk" else 78
    y = int(167-32*(1-math.cos(t*2))/2) if motion == "jump" else 167
    white = (239, 242, 233)
    dark = (19, 22, 38)
    rect(x-7, y-17, 16, 16, white)
    rect(x+3, y-12, 3, 3, dark)
    rect(x-3, y, 10, 21, white)
    swing = int(6*math.sin(t*8)) if motion == "walk" else 3
    rect(x-10-swing, y+3, 7+max(0,swing), 4, white)
    rect(x+7, y+5, 8, 4, white)
    rect(x-5+swing, y+21, 5, 20, white)
    rect(x+4-swing, y+21, 5, 20, white)
    rect(126, 178, 18, 29, accent)
    rect(130, 183, 10, 19, ground)
    return bytes(buf)

def render(output, seconds, motion, palette):
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("FFmpeg not found on PATH")
    output = Path(output).resolve()
    if output.suffix.lower() != ".mp4" or output.exists():
        raise ValueError("Choose a new .mp4 output")
    output.parent.mkdir(parents=True, exist_ok=True)
    # Temporary file + exclusive destination copy: never replace a prior result.
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        temp = Path(tmp)/"clip.mp4"
        cmd = [ffmpeg, "-hide_banner", "-loglevel", "error", "-f", "rawvideo",
               "-pixel_format", "rgb24", "-video_size", f"{W}x{H}",
               "-framerate", str(FPS), "-i", "pipe:0", "-vf",
               "scale=1080:1920:flags=neighbor", "-an", "-c:v", "libx264",
               "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(temp)]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        try:
            for n in range(seconds*FPS):
                proc.stdin.write(frame(n/FPS, motion, palette))
            proc.stdin.close()
            if proc.wait():
                raise RuntimeError("FFmpeg failed")
        finally:
            if proc.poll() is None:
                proc.kill()
                proc.wait()
            if not proc.stdin.closed:
                proc.stdin.close()
        with temp.open("rb") as src, output.open("xb") as dst:
            shutil.copyfileobj(src, dst)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", required=True)
    p.add_argument("--seconds", type=int, choices=range(1,61), default=6)
    p.add_argument("--motion", choices=["walk","jump"], default="walk")
    p.add_argument("--palette", choices=PALETTES, default="night")
    a = p.parse_args()
    render(a.output, a.seconds, a.motion, a.palette)

if __name__ == "__main__":
    main()
