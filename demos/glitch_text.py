# -*- coding: utf-8 -*-
"""故障文字（glitch）：RGB 通道錯位、水平切片位移、掃描線，隨機爆發後歸位。
用法：python3 glitch_text.py [輸出.gif]
原理：先畫乾淨文字；爆發期間把 R、B 通道往相反方向平移，並隨機挑幾條水平切片左右位移，疊上掃描線；強度隨時間衰減。"""
import sys
import numpy as np
from PIL import Image, ImageDraw
from common import W, H, mono, bold, save_gif

def render():
    base = Image.new("RGB", (W, H), (10, 10, 16))
    ImageDraw.Draw(base).text((W / 2, H / 2), "GLITCH", font=bold(86), fill=(235, 235, 245), anchor="mm")
    a = np.array(base)
    rng = np.random.default_rng(4)
    frames = []
    bursts = [6, 24, 36]
    for f in range(48):
        k = max([max(0.0, 1 - (f - b) / 7) if f >= b else 0.0 for b in bursts])
        out = a.copy()
        if k > 0:
            sh = int(10 * k)
            out[..., 0] = np.roll(a[..., 0], sh, axis=1)
            out[..., 2] = np.roll(a[..., 2], -sh, axis=1)
            for _ in range(int(7 * k) + 1):
                y0 = int(rng.integers(90, 230)); hh = int(rng.integers(4, 18)); dx = int(rng.integers(-40, 40) * k)
                out[y0:y0 + hh] = np.roll(out[y0:y0 + hh], dx, axis=1)
        out[::3] = (out[::3] * 0.78).astype("uint8")
        im = Image.fromarray(out)
        ImageDraw.Draw(im).text((10, H - 16), "glitch: rgb split + slice shift + scanlines", font=mono(10), fill=(130, 140, 170))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/glitch-text.gif"
    print(out, save_gif(render(), out, fps=15, colors=48))
