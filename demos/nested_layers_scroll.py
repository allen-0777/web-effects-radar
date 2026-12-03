# -*- coding: utf-8 -*-
"""巢狀 3D 旋轉層（捲動驅動）：一疊沿 z 軸排列的方框，隨捲動逐層旋轉，遠處淡出。
原理：每層 i 的旋轉角 = 捲動進度 × 層序 × 係數；以透視投影畫外框；顏色亮度依深度遞減，模擬一個遮罩做淡出。"""
import sys, math
from PIL import Image, ImageDraw
from common import W, H, mono, save_gif

def render():
    frames = []
    N = 16
    for f in range(60):
        p = 0.5 - 0.5 * math.cos(2 * math.pi * f / 60)
        im = Image.new("RGB", (W, H), (12, 12, 20)); d = ImageDraw.Draw(im)
        for i in reversed(range(N)):
            z = 1 + i * 0.35
            ang = p * i * 0.22 + i * 0.05
            s = 70
            pts = []
            for cx, cy in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
                x, y = cx * s, cy * s
                xr, yr = x * math.cos(ang) - y * math.sin(ang), x * math.sin(ang) + y * math.cos(ang)
                pts.append((W / 2 + xr / z * 1.6, H / 2 + yr / z * 1.6))
            k = 1 - i / N
            col = (int(60 + 150 * k), int(70 + 120 * k), int(120 + 135 * k))
            d.polygon(pts, outline=col, width=2)
        d.rectangle((W - 20, 12, W - 12, H - 12), outline=(80, 80, 110))
        yb = 12 + int((H - 48) * p); d.rectangle((W - 20, yb, W - 12, yb + 24), fill=(200, 200, 235))
        d.text((10, H - 16), "nested rotated layers, angle = scroll x depth", font=mono(10), fill=(130, 140, 170))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/nested-layers-scroll.gif"
    print(out, save_gif(render(), out, fps=15, colors=48))
