# -*- coding: utf-8 -*-
"""捲動速度扭曲圖片（WebGL 捲動扭曲的簡化版）：速度越快，圖片越彎、色差越大，停下後回正。
原理：捲動速度 v 經平滑後當作 uniform；每列像素的水平位移 = v × sin(列位置)，並讓 R、B 通道朝相反方向多位移一些。"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw
from common import W, H, mono, bold, save_gif

def base():
    yy, xx = np.mgrid[0:H, 0:W]
    img = np.zeros((H, W, 3), float)
    img[..., 0] = 40 + 80 * (xx / W); img[..., 1] = 60 + 90 * (yy / H); img[..., 2] = 160
    im = Image.fromarray(img.astype("uint8")); d = ImageDraw.Draw(im)
    for i in range(0, W, 40): d.line((i, 0, i, H), fill=(255, 255, 255), width=1)
    for j in range(0, H, 40): d.line((0, j, W, j), fill=(255, 255, 255), width=1)
    d.ellipse((150, 70, 330, 250), outline=(255, 230, 120), width=6)
    d.text((W / 2, H / 2), "SCROLL", font=bold(54), fill=(255, 255, 255), anchor="mm")
    return np.array(im)

def render():
    a = base(); frames = []
    prev = 0; v = 0
    for f in range(60):
        t = f / 60
        pos = 0.5 - 0.5 * math.cos(2 * math.pi * min(1, t / 0.7)) if t < 0.7 else 0
        vel = (pos - prev) * 18; prev = pos
        v += (vel - v) * 0.35
        out = np.zeros_like(a)
        for y in range(H):
            sh = int(v * 60 * math.sin(math.pi * y / H))
            for c, k in ((0, 1.4), (1, 1.0), (2, 0.6)):
                out[y, :, c] = np.roll(a[y, :, c], int(sh * k), axis=0)
        im = Image.fromarray(out); d = ImageDraw.Draw(im)
        d.text((10, H - 16), f"scroll velocity -> bend + rgb split  v={v:+.2f}", font=mono(10), fill=(255, 255, 255))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/scroll-distortion.gif"
    print(out, save_gif(render(), out, fps=15, colors=64))
