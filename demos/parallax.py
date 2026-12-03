# -*- coding: utf-8 -*-
"""分層視差：天空、遠山、近山、前景樹木各自以不同比例隨指標位移，產生景深。
用法：python3 parallax.py [輸出.gif]
原理：位移 = 指標偏移 × 層深係數（遠層小、近層大）；各層畫得比畫面寬，位移時不露邊。"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw
from common import W, H, mono, save_gif

PAD = 60
def layer(kind):
    im = Image.new("RGBA", (W + 2 * PAD, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rng = np.random.default_rng({"far": 1, "mid": 2, "near": 3, "trees": 4}[kind])
    if kind in ("far", "mid", "near"):
        base, amp, col = {"far": (170, 60, (120, 130, 175, 255)), "mid": (220, 55, (80, 95, 140, 255)), "near": (275, 40, (45, 55, 95, 255))}[kind]
        pts = [(0, H)]
        for x in range(0, W + 2 * PAD + 8, 8):
            pts.append((x, base - amp * (0.5 + 0.5 * math.sin(x / 55 + rng.random() * 0.3 + base)) ))
        pts.append((W + 2 * PAD, H)); d.polygon(pts, fill=col)
    else:
        for x in rng.integers(0, W + 2 * PAD, 14):
            h = int(rng.integers(50, 95)); y0 = H
            d.polygon([(x, y0 - h), (x - 16, y0 - 12), (x + 16, y0 - 12)], fill=(18, 26, 42, 255))
            d.polygon([(x, y0 - h - 22), (x - 12, y0 - h + 10), (x + 12, y0 - h + 10)], fill=(18, 26, 42, 255))
            d.rectangle((x - 2, y0 - 14, x + 2, y0), fill=(18, 26, 42, 255))
    return im

def render():
    sky = Image.new("RGB", (W, H)); sd = ImageDraw.Draw(sky)
    for y in range(H):
        k = y / H; sd.line([(0, y), (W, y)], fill=(int(40 + 190 * k), int(60 + 110 * k), int(120 + 40 * k)))
    sd.ellipse((330, 50, 380, 100), fill=(255, 240, 200))
    layers = [("far", 0.15), ("mid", 0.35), ("near", 0.7), ("trees", 1.2)]
    imgs = {k: layer(k) for k, _ in layers}
    frames = []
    n = 48
    for f in range(n):
        t = f / n
        px = math.sin(2 * math.pi * t)                       # -1..1 指標水平位置
        im = sky.copy().convert("RGBA")
        for k, depth in layers:
            dx = int(-px * 70 * depth)
            im.alpha_composite(imgs[k], (dx - PAD, 0))
        d = ImageDraw.Draw(im)
        cx = int(W / 2 + px * 150)
        d.ellipse((cx - 5, 20, cx + 5, 30), outline=(255, 255, 255, 255), width=2)
        d.text((10, 10), "parallax: far 0.15 / mid 0.35 / near 0.7 / trees 1.2", font=mono(10), fill=(255, 255, 255, 255))
        frames.append(im.convert("RGB"))
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/parallax.gif"
    print(out, save_gif(render(), out, fps=14, colors=64))
