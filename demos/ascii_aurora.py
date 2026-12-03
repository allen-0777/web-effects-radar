# -*- coding: utf-8 -*-
"""ASCII 極光雪山：純 2D 字元繪製的夜景，指標會扭動極光，並有流星。
用法：python3 ascii_aurora.py [輸出.gif]
原理：極光亮度 = 多個正弦帶（隨時間與指標位置相位偏移）；山脊用一維高度函數；
字元由亮度階梯決定，綠↔紫色相隨高度漸變。"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw
from common import W, H, mono, save_gif

RAMP = " .:-=+*#%@"
CW, CH = 6, 10
COLS, ROWS = W // CW, H // CH

def render():
    import colorsys
    font = mono(10)
    rng = np.random.default_rng(5)
    stars = [(int(rng.integers(0, COLS)), int(rng.integers(0, ROWS // 2))) for _ in range(40)]
    yy, xx = np.mgrid[0:ROWS, 0:COLS]
    u, v = xx / COLS, yy / ROWS
    ridge = 0.72 + 0.12 * np.sin(u * 7 + 0.5) + 0.05 * np.sin(u * 23)
    frames = []
    n = 60
    for f in range(n):
        t = f / n
        mx = 0.5 + 0.38 * math.sin(2 * math.pi * t)           # 指標水平位置（0..1）
        twist = np.exp(-((u - mx) ** 2) / 0.02) * 0.35          # 指標附近扭曲
        wave = np.sin(u * 8 + 2 * math.pi * t * 2 + twist * 9) * 0.07 + np.sin(u * 17 - 2 * math.pi * t) * 0.03
        center = 0.30 + wave
        aur = np.exp(-((v - center) ** 2) / 0.012) * (0.55 + 0.45 * np.sin(u * 5 + 2 * math.pi * t))
        lum = np.clip(aur, 0, 1)
        hue = 0.38 + 0.28 * np.clip((v - 0.2) / 0.3, 0, 1) * 0.8 + 0.2 * twist
        im = Image.new("RGB", (W, H), (6, 8, 20)); d = ImageDraw.Draw(im)
        for r in range(ROWS):
            for c in range(COLS):
                if v[r, c] > ridge[r, c]:
                    shade = "#" if (r + c) % 3 else "%"
                    snow = v[r, c] - ridge[r, c] < 0.05
                    d.text((c * CW, r * CH), shade, font=font, fill=(235, 240, 250) if snow else (40, 46, 70))
                    continue
                k = lum[r, c]
                if k > 0.08:
                    ch = RAMP[min(9, int(k * 9.99))]
                    rr, gg, bb = colorsys.hsv_to_rgb(hue[r, c] % 1, 0.75, 0.4 + 0.6 * k)
                    d.text((c * CW, r * CH), ch, font=font, fill=(int(rr * 255), int(gg * 255), int(bb * 255)))
        for (sx, sy) in stars:
            if lum[sy, sx] < 0.08 and (sx + sy + f // 6) % 5:
                d.text((sx * CW, sy * CH), "." if (sx * 7 + sy) % 3 else "*", font=font, fill=(200, 200, 230))
        if 20 <= f < 32:                                       # 流星
            k = (f - 20) / 12
            sx0, sy0 = int(COLS * (0.15 + 0.3 * k)), int(ROWS * (0.05 + 0.25 * k))
            for j in range(5):
                d.text(((sx0 - j) * CW, (sy0 - j // 2) * CH), "-" if j else "*", font=font, fill=(255, 255, int(255 - j * 40)))
        d.ellipse((mx * W - 5, 8, mx * W + 5, 18), outline=(255, 255, 255), width=2)
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/ascii-aurora.gif"
    print(out, save_gif(render(), out, fps=15, colors=64))
