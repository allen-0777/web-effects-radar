# -*- coding: utf-8 -*-
"""游標位置驅動的 3D 傾斜卡片：把卡片分成 3×3 感應格，游標在哪格就往哪個方向傾斜。
用法：python3 tilt_card.py [輸出.gif]
原理：游標相對中心的偏移 (−1..1) → 傾斜角 → 卡片四個角點做透視投影 → 用透視變形貼回畫面；角度用 lerp 平滑。"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw
from common import W, H, mono, bold, save_gif

CW, CH = 220, 140

def card():
    im = Image.new("RGB", (CW, CH), (255, 255, 255)); d = ImageDraw.Draw(im)
    for y in range(CH): d.line([(0, y), (CW, y)], fill=(int(70 + 90 * y / CH), int(90 + 40 * y / CH), 255))
    d.text((18, 20), "TILT", font=bold(34), fill=(255, 255, 255))
    d.text((18, 70), "3x3 hover cells", font=mono(12), fill=(230, 235, 255))
    d.rounded_rectangle((18, 100, 90, 120), 8, fill=(255, 255, 255))
    return im

def coeffs(src, dst):
    A = []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); A.append([0, 0, 0, x, y, 1, -v * x, -v * y])
    return np.linalg.solve(np.array(A, float), np.array(src, float).reshape(8))

def render():
    c = card(); ax = ay = 0.0
    frames = []
    n = 60
    for f in range(n):
        t = f / n
        px, py = W / 2 + 190 * math.sin(2 * math.pi * t), H / 2 + 110 * math.sin(4 * math.pi * t)
        gx = max(-1, min(1, (px - W / 2) / 110)); gy = max(-1, min(1, (py - H / 2) / 70))
        gx, gy = round(gx), round(gy)      # 3×3 格：只取 -1,0,1
        ax += (gx - ax) * 0.25; ay += (gy - ay) * 0.25
        cx, cy = W / 2, H / 2
        quad = []
        for sx, sy in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
            X, Y, Z = sx * CW / 2, sy * CH / 2, 0.0
            rY, rX = ax * 0.45, -ay * 0.45
            X1, Z1 = X * math.cos(rY) + Z * math.sin(rY), -X * math.sin(rY) + Z * math.cos(rY)
            Y1, Z2 = Y * math.cos(rX) - Z1 * math.sin(rX), Y * math.sin(rX) + Z1 * math.cos(rX)
            s = 520 / (520 + Z2)
            quad.append((cx + X1 * s, cy + Y1 * s))
        im = Image.new("RGB", (W, H), (20, 22, 34)); d = ImageDraw.Draw(im)
        for i in range(3):                                                         # 感應格
            for j in range(3):
                d.rectangle((W / 2 - 165 + i * 110, H / 2 - 105 + j * 70, W / 2 - 165 + (i + 1) * 110, H / 2 - 105 + (j + 1) * 70), outline=(38, 42, 62))
        co = coeffs([(0, 0), (CW, 0), (CW, CH), (0, CH)], quad)
        warped = c.transform((W, H), Image.PERSPECTIVE, co, Image.BICUBIC)
        mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).polygon(quad, fill=255)
        im.paste(warped, (0, 0), mask)
        d = ImageDraw.Draw(im); d.ellipse((px - 5, py - 5, px + 5, py + 5), outline=(255, 255, 255), width=2)
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/tilt-card.gif"
    print(out, save_gif(render(), out, fps=15, colors=48))
