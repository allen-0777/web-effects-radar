# -*- coding: utf-8 -*-
"""共用工具：字型、存 GIF。只用 Pillow、numpy（以及選用的 ffmpeg 做調色盤）。"""
import os, shutil, subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageFont

W, H = 480, 320
MONO_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    "/usr/share/fonts/dejavu/DejaVuSansMono.ttf",
    "/Library/Fonts/Courier New.ttf",
    "C:/Windows/Fonts/consola.ttf",
]

def mono(size):
    for p in MONO_CANDIDATES:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def save_gif(frames, path, fps=12, colors=48):
    """把 PIL 影格存成 GIF；有 ffmpeg 時用單一調色盤避免閃爍。"""
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    if shutil.which("ffmpeg"):
        with tempfile.TemporaryDirectory() as d:
            for i, f in enumerate(frames):
                f.convert("RGB").save(f"{d}/f{i:03d}.png")
            pal = f"{d}/pal.png"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", f"{d}/f%03d.png",
                            "-vf", f"palettegen=max_colors={colors}:stats_mode=full", pal], check=True)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", f"{d}/f%03d.png",
                            "-i", pal, "-lavfi", "paletteuse=dither=none", "-loop", "0", str(path)], check=True)
    else:
        q = [f.convert("RGB").quantize(colors=colors) for f in frames]
        q[0].save(path, save_all=True, append_images=q[1:], duration=int(1000 / fps), loop=0, optimize=True)
    return path.stat().st_size

def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def make_plate(seed=0):
    """程式生成的原創風景插圖（彩色版）。回傳 PIL RGB 影像，尺寸 W×H。"""
    import numpy as np
    from PIL import ImageDraw
    rng = np.random.default_rng(seed)
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):  # 天空漸層
        k = y / H
        d.line([(0, y), (W, y)], fill=(int(250 - 70 * k), int(190 - 40 * k), int(150 + 20 * k)))
    d.ellipse((330, 60, 410, 140), fill=(255, 236, 190))          # 太陽
    def ridge(base, amp, col, ph):
        pts = [(0, H)]
        for x in range(0, W + 8, 8):
            pts.append((x, base - amp * (0.5 + 0.5 * np.sin(x / 70 + ph)) - amp * 0.4 * np.sin(x / 23 + ph * 2)))
        pts.append((W, H)); d.polygon(pts, fill=col)
    ridge(190, 70, (150, 120, 150), 0.5)
    ridge(230, 55, (100, 90, 130), 2.0)
    ridge(275, 40, (55, 60, 95), 4.0)
    for _ in range(7):  # 小船
        pass
    d.polygon([(90, 262), (150, 262), (140, 276), (100, 276)], fill=(30, 30, 50))
    d.line([(120, 262), (120, 225)], fill=(30, 30, 50), width=3)
    d.polygon([(122, 228), (122, 258), (146, 258)], fill=(240, 235, 220))
    return im

def make_ink(plate, paper=(244, 238, 224), ink=(40, 34, 44)):
    """由彩色版產生對齊的墨線稿：邊緣偵測＋淡灰階暈染。"""
    import numpy as np
    from PIL import ImageFilter, ImageOps
    g = ImageOps.grayscale(plate)
    e = np.array(g.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(0.6)), dtype=float) / 255
    a = np.clip(e * 5, 0, 1)[..., None]
    wash = (1 - np.array(g, dtype=float)[..., None] / 255) * 0.18
    out = np.array(paper, float) * (1 - a - wash).clip(0, 1) + np.array(ink, float) * (a + wash).clip(0, 1)
    return Image.fromarray(out.clip(0, 255).astype("uint8"))


def bold(size):
    """粗體無襯線字型（找不到就退回預設）。"""
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf", "/Library/Fonts/Arial Bold.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()
