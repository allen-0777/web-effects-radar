# -*- coding: utf-8 -*-
"""文字粒子＋指標推開：字被取樣成上千個點，指標靠近就被推開，離開後以彈簧回位。
用法：python3 text_particle_repel.py [輸出.gif]
原理：把文字畫到隱藏畫布→每隔幾個像素取樣成目標點→每個粒子受『回位彈簧力』與『指標半徑內的推力』，
速度乘 0.85 阻尼；顏色依速度變化（越快越亮）。"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from common import W, H, mono, save_gif, MONO_CANDIDATES
import os

def big_font(size):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf", "/Library/Fonts/Arial Bold.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def render():
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).text((W / 2, H / 2 - 10), "RADAR", font=big_font(110), fill=255, anchor="mm")
    ys, xs = np.nonzero(np.array(m)[::3, ::3] > 128)
    home = np.stack([xs * 3.0, ys * 3.0], 1)
    pos = home.copy(); vel = np.zeros_like(home)
    rng = np.random.default_rng(3)
    pos += rng.normal(0, 40, pos.shape)
    frames = []
    n = 64
    for f in range(-20, n):                                    # 前 20 步暖機
        t = max(f, 0) / n
        mx = W / 2 + 200 * math.sin(2 * math.pi * t)
        my = H / 2 + 40 * math.sin(4 * math.pi * t)
        for _ in range(2):
            vel += (home - pos) * 0.06
            dd = pos - np.array([mx, my])
            dist = np.linalg.norm(dd, axis=1) + 1e-6
            push = np.clip((70 - dist) / 70, 0, 1)[:, None] * 6.0
            vel += dd / dist[:, None] * push
            vel *= 0.85
            pos += vel
        if f < 0: continue
        im = Image.new("RGB", (W, H), (14, 14, 22)); d = ImageDraw.Draw(im)
        sp = np.linalg.norm(vel, axis=1)
        for (x, y), s in zip(pos, sp):
            k = min(1.0, s / 4)
            col = (int(120 + 135 * k), int(200 - 60 * k), int(255 - 120 * k))
            d.rectangle((x - 1, y - 1, x + 1, y + 1), fill=col)
        d.ellipse((mx - 6, my - 6, mx + 6, my + 6), outline=(255, 255, 255), width=2)
        d.text((10, H - 16), "text-particles: repel + spring", font=mono(10), fill=(130, 140, 170))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/text-particle-repel.gif"
    print(out, save_gif(render(), out, fps=15, colors=48))
