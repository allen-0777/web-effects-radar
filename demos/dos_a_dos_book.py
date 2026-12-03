# -*- coding: utf-8 -*-
"""背靠背（dos-à-dos）翻書互動：一本書有兩個封面，翻轉 180 度後，另一面也是正面。
原理：書沿垂直軸旋轉角 θ；寬度 = cosθ × 原寬，近側邊略高做透視；|θ|<90° 畫封面 A，否則畫封面 B（左右鏡像回正）。"""
import sys, math
from PIL import Image, ImageDraw
from common import W, H, mono, bold, ease, save_gif

def render():
    frames = []; bw, bh = 170, 230
    for f in range(64):
        t = f / 64
        th = math.pi * ease(min(1, t * 2)) if t < 0.5 else math.pi * (1 - ease(min(1, (t - 0.5) * 2)))
        c = math.cos(th); w = abs(c) * bw / 2
        near, far = 1.0 + 0.10 * math.sin(th), 1.0 - 0.10 * math.sin(th)
        cx, cy = W / 2, H / 2 - 6
        pts = [(cx - w, cy - bh / 2 * near), (cx + w, cy - bh / 2 * far), (cx + w, cy + bh / 2 * far), (cx - w, cy + bh / 2 * near)]
        im = Image.new("RGB", (W, H), (16, 16, 26)); d = ImageDraw.Draw(im)
        d.ellipse((cx - 90, cy + bh / 2 + 4, cx + 90, cy + bh / 2 + 22), fill=(10, 10, 16))
        front = c >= 0
        d.polygon(pts, fill=(230, 120, 70) if front else (70, 140, 230))
        if w > 14:
            txt = "COFFEE" if front else "DINNER"
            tw = max(1, int(w * 2 * 0.8))
            lab = Image.new("RGBA", (130, 40), (0, 0, 0, 0)); ImageDraw.Draw(lab).text((65, 20), txt, font=bold(28), fill=(255, 255, 255), anchor="mm")
            lab = lab.resize((max(1, int(130 * abs(c))), 40)); im.paste(lab, (int(cx - lab.width / 2), int(cy - 20)), lab)
        d.text((10, H - 16), "dos-a-dos: rotateY 180deg, two front covers", font=mono(10), fill=(130, 140, 170))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/dos-a-dos-book.gif"
    print(out, save_gif(render(), out, fps=15, colors=32))
