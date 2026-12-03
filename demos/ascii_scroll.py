# -*- coding: utf-8 -*-
"""ASCII 捲動動畫：畫面進度綁定『捲動位置』，往下捲正放（日出）、往上捲倒放。
用法：python3 ascii_scroll.py [輸出.gif]
原理：每個字元格取一個亮度值（這裡由程式生成的日出場景，等同影片取樣），
依亮度對應到字元階梯 ' .:-=+*#%@'，顏色隨高度變化；場景時間 = 捲動進度（用 lerp 平滑）。"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw
from common import W, H, mono, save_gif

RAMP = " .:-=+*#%@"
CW, CH = 6, 10
COLS, ROWS = (W - 24) // CW, H // CH

def scene(p):
    """回傳 (ROWS, COLS) 亮度 0..1 與 色相 0..1。p：0 夜 → 1 日出。"""
    yy, xx = np.mgrid[0:ROWS, 0:COLS]
    u, v = xx / COLS, yy / ROWS
    sun_y = 0.95 - 0.55 * p
    glow = np.exp(-(((u - 0.5) * 1.6) ** 2 + (v - sun_y) ** 2) / 0.03) * (0.4 + 0.6 * p)
    sun = ((u - 0.5) ** 2 * 2.6 + (v - sun_y) ** 2) < 0.03
    hill = 0.78 + 0.07 * np.sin(u * 9 + 1) + 0.03 * np.sin(u * 25)
    ground = v > hill
    sky = 0.18 + 0.45 * p * (1 - v)
    lum = np.where(ground, 0.30 + 0.25 * p + 0.15 * np.sin(u * 40), sky + glow)
    lum = np.where(sun & ~ground, 1.0, lum)
    hue = np.where(ground, 0.6, 0.62 - 0.55 * np.clip(glow + 0.2 * p, 0, 1))
    return np.clip(lum, 0, 1), hue

def render():
    import colorsys
    font = mono(10)
    frames = []
    n = 60
    smooth = 0.0
    for f in range(n):
        t = f / n
        target = 0.5 - 0.5 * math.cos(2 * math.pi * t)       # 捲動位置：下去再回來
        smooth += (target - smooth) * 0.35                   # lerp 平滑
        lum, hue = scene(smooth)
        im = Image.new("RGB", (W, H), (8, 8, 16)); d = ImageDraw.Draw(im)
        for r in range(ROWS):
            for c in range(COLS):
                ch = RAMP[int(lum[r, c] * (len(RAMP) - 1))]
                if ch == " ": continue
                rr, gg, bb = colorsys.hsv_to_rgb(hue[r, c] % 1, 0.7, 0.35 + 0.65 * lum[r, c])
                d.text((c * CW, r * CH), ch, font=font, fill=(int(rr * 255), int(gg * 255), int(bb * 255)))
        # 右側捲軸
        d.rectangle((W - 14, 8, W - 8, H - 8), outline=(90, 90, 110))
        y = 8 + int((H - 28) * smooth)
        d.rectangle((W - 14, y, W - 8, y + 12), fill=(200, 200, 230))
        d.text((8, H - 14), f"scroll {int(smooth * 100):3d}%", font=mono(9), fill=(150, 150, 180))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/ascii-scroll.gif"
    print(out, save_gif(render(), out, fps=15, colors=64))
