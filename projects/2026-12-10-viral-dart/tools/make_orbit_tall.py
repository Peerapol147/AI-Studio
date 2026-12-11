# ใช้: python3 -I tools/make_orbit_tall.py video/assets/orbit_anim.mp4 video/assets/orbit_tall.mp4
# orbit_anim.mp4 (1920x750) -> orbit_tall.mp4 1080x1920: starfield full screen + big feathered pair crop, slow zoom-out
import sys, subprocess, numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
W, H, SW, SH, FPS = 1080, 1920, 1920, 750, 30
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, SH, SW, 3); n = len(fr)
# starfield: real NASA star background tiled vertically (mirror), slightly dimmed; median of frames removes moving rocks
rng = np.random.default_rng(7)
stars = np.zeros((H, W, 3), np.float32)
xs, ys = rng.integers(0, W, 900), rng.integers(0, H, 900); br = rng.uniform(60, 230, 900)
stars[ys, xs] = br[:, None]
big = rng.random(70) ; xb, yb = rng.integers(0, W, 70), rng.integers(0, H, 70)
st_img = Image.fromarray(stars.clip(0, 255).astype(np.uint8))
glow = np.asarray(st_img.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32) * 2.2
bg = np.maximum(stars, glow); bg[yb, xb] = 255
bg = bg.clip(0, 255)
# feather mask along y for the band
def band_mask(h, f=140):
    y = np.arange(h, dtype=np.float32); m = np.minimum(1, np.minimum(y / f, (h - 1 - y) / f))
    return (m * m * (3 - 2 * m))[:, None, None]
CX, CY = 1060, 480
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
for i in range(n):
    t = i / FPS; u = min(1, max(0, (t - 0.3) / 5.34)); e = 0.5 - 0.5 * np.cos(np.pi * u)
    s = 1.6 + (0.80 - 1.6) * e
    img = Image.fromarray(fr[i]).resize((round(SW * s), round(SH * s)), Image.LANCZOS)
    a = np.asarray(img).astype(np.float32)
    ox, oy = round(W / 2 - CX * s), round(H * 0.42 - CY * s)
    canvas = bg.copy(); h, w = a.shape[:2]
    x0, y0 = max(0, ox), max(0, oy); x1, y1 = min(W, ox + w), min(H, oy + h)
    part = a[y0 - oy:y1 - oy, x0 - ox:x1 - ox]; m = band_mask(h)[y0 - oy:y1 - oy]
    canvas[y0:y1, x0:x1] = canvas[y0:y1, x0:x1] * (1 - m) + np.maximum(part, canvas[y0:y1, x0:x1] * 0.6) * m
    p.stdin.write(canvas.clip(0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print("frames", n)
