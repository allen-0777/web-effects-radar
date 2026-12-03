# -*- coding: utf-8 -*-
"""磁吸按鈕：游標靠近時按鈕朝游標偏移、文字偏移更多，離開後彈回。
用法：python3 magnetic_button.py [輸出.gif]
原理：距離 < 半徑 時，目標偏移 = (指標 − 中心) × 強度；按鈕用 lerp 追目標，文字用較大的強度（視差感）；離開後目標為 0。"""
import sys, math
from PIL import Image, ImageDraw
from common import W, H, mono, bold, save_gif

def render():
    cx, cy, bw, bh = W / 2, H / 2, 150, 54
    off = [0.0, 0.0]
    frames = []
    n = 64
    for f in range(n):
        t = f / n
        # 游標：從左上走進按鈕附近，停留晃動，再離開到右下
        if t < 0.35: px, py = 40 + t / 0.35 * (cx - 30 - 40), 40 + t / 0.35 * (cy - 20 - 40)
        elif t < 0.65: px, py = cx - 30 + 60 * math.sin((t - 0.35) * 8), cy - 20 + 30 * math.sin((t - 0.35) * 5)
        else: k = (t - 0.65) / 0.35; px, py = cx + 30 + k * (W - cx - 50), cy + 10 + k * (H - cy - 30)
        dist = math.hypot(px - cx, py - cy)
        tx, ty = ((px - cx) * 0.35, (py - cy) * 0.35) if dist < 150 else (0, 0)
        off[0] += (tx - off[0]) * 0.25; off[1] += (ty - off[1]) * 0.25
        im = Image.new("RGB", (W, H), (20, 22, 34)); d = ImageDraw.Draw(im)
        d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), outline=(45, 50, 75))        # 感應範圍
        bx, by = cx + off[0], cy + off[1]
        d.rounded_rectangle((bx - bw / 2, by - bh / 2, bx + bw / 2, by + bh / 2), 27, fill=(90, 120, 255))
        d.text((bx + off[0] * 0.6, by + off[1] * 0.6), "Hover me", font=bold(18), fill=(255, 255, 255), anchor="mm")
        d.ellipse((px - 5, py - 5, px + 5, py + 5), outline=(255, 255, 255), width=2)
        d.text((10, H - 16), "magnetic: button x0.35, label x0.6 more", font=mono(10), fill=(130, 140, 170))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/magnetic-button.gif"
    print(out, save_gif(render(), out, fps=15, colors=32))
