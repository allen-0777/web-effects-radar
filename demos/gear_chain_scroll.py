# -*- coding: utf-8 -*-
"""齒輪與鏈條的捲動演出：捲動讓兩個齒輪與環繞的鏈條轉動，同時切換內容章節。
原理：捲動進度 p 決定齒輪角度 θ = p × 圈數；鏈節沿『兩圓加兩切線』的環形路徑，以 (θ 弧長) 偏移均勻排列；章節 = floor(p × 3)。"""
import sys, math
from PIL import Image, ImageDraw
from common import W, H, mono, bold, save_gif

def gear(d, cx, cy, r, teeth, th, col):
    pts = []
    for i in range(teeth * 4):
        a = th + i * 2 * math.pi / (teeth * 4)
        rr = r + (8 if i % 4 in (0, 1) else 0)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col); d.ellipse((cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45), fill=(16, 16, 26))

def render():
    c1, c2, r = (110, 170), (250, 170), 34
    L = 2 * (c2[0] - c1[0]) + 2 * math.pi * (r + 14)
    items = ["Overview", "Features", "Pricing"]; frames = []
    for f in range(60):
        p = f / 59
        th = p * 4 * math.pi
        im = Image.new("RGB", (W, H), (16, 16, 26)); d = ImageDraw.Draw(im)
        n = 36
        for k in range(n):
            s = ((k / n) * L + p * L * 2) % L
            top = c2[0] - c1[0]; arc = math.pi * (r + 14)
            if s < top: x, y = c1[0] + s, c1[1] - r - 14
            elif s < top + arc:
                a = -math.pi / 2 + (s - top) / (r + 14); x, y = c2[0] + (r + 14) * math.cos(a), c2[1] + (r + 14) * math.sin(a)
            elif s < 2 * top + arc: x, y = c2[0] - (s - top - arc), c2[1] + r + 14
            else:
                a = math.pi / 2 + (s - 2 * top - arc) / (r + 14); x, y = c1[0] + (r + 14) * math.cos(a), c1[1] + (r + 14) * math.sin(a)
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(190, 195, 230))
        gear(d, *c1, r, 10, th, (110, 120, 255)); gear(d, *c2, r, 10, -th + 0.3, (150, 110, 255))
        idx = min(2, int(p * 3))
        d.text((300, 90), items[idx], font=bold(28), fill=(255, 255, 255))
        for i in range(3): d.ellipse((300 + i * 22, 140, 312 + i * 22, 152), fill=(255, 255, 255) if i == idx else (60, 62, 90))
        d.text((10, H - 16), "scroll progress -> gear angle + chain offset + section", font=mono(10), fill=(130, 140, 170))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/gear-chain-scroll.gif"
    print(out, save_gif(render(), out, fps=15, colors=48))
