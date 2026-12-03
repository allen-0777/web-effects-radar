# -*- coding: utf-8 -*-
"""捲動驅動的 3D 地球：捲動（兩軸）轉動一顆由點組成的球，只畫朝向前方的半球。
用法：python3 css_globe_scroll.py [輸出.gif]
原理：球面點 (緯度, 經度) → 旋轉矩陣（偏航 = 水平捲動、俯仰 = 垂直捲動）→ 透視縮放；z < 0 的點不畫；赤道上的點放大（像『最常用』的項目）。"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw
from common import W, H, mono, save_gif

def render():
    pts = []
    for lat in range(-75, 90, 15):
        for k in range(int(24 * math.cos(math.radians(lat))) + 1):
            pts.append((math.radians(lat), 2 * math.pi * k / max(1, int(24 * math.cos(math.radians(lat))) + 1)))
    lat, lon = np.array(pts).T
    P = np.stack([np.cos(lat) * np.sin(lon), np.sin(lat), np.cos(lat) * np.cos(lon)], 1)
    frames = []
    n = 60
    for f in range(n):
        t = f / n
        sx = 0.5 - 0.5 * math.cos(2 * math.pi * t)            # 水平捲動 0..1
        sy = 0.5 - 0.5 * math.cos(4 * math.pi * t)            # 垂直捲動
        yaw, pitch = sx * 2 * math.pi, (sy - 0.5) * 0.9
        cy, sy_, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
        x = P[:, 0] * cy + P[:, 2] * sy_
        z0 = -P[:, 0] * sy_ + P[:, 2] * cy
        y = P[:, 1] * cp - z0 * sp
        z = P[:, 1] * sp + z0 * cp
        im = Image.new("RGB", (W, H), (14, 16, 28)); d = ImageDraw.Draw(im)
        R = 120
        for i in np.argsort(z):
            if z[i] <= 0: continue
            persp = 1 / (1.6 - 0.5 * z[i])
            px, py = W / 2 + x[i] * R * persp * 1.6, H / 2 - y[i] * R * persp * 1.6
            eq = 1 - min(1, abs(lat[i]) / 0.5)                  # 越靠赤道越大
            r = 2.5 + 5 * eq * z[i]
            c = int(90 + 160 * z[i])
            d.ellipse((px - r, py - r, px + r, py + r), fill=(c, int(c * 0.8 + 20 * eq), 255 - int(60 * eq)))
        d.rectangle((W - 16, 10, W - 10, H - 10), outline=(90, 90, 120))
        d.rectangle((W - 16, 10 + int((H - 40) * sy), W - 10, 30 + int((H - 40) * sy)), fill=(200, 200, 235))
        d.rectangle((10, H - 16, 10 + int(120 * sx), H - 12), fill=(200, 200, 235))
        d.text((10, H - 30), "scroll x/y -> yaw/pitch", font=mono(10), fill=(140, 150, 180))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/css-globe-scroll.gif"
    print(out, save_gif(render(), out, fps=15, colors=48))
