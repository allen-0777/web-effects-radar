# -*- coding: utf-8 -*-
"""游標跟隨、慢慢變透明的圖形軌跡。
用法：python3 cursor_trail_fade.py [輸出.gif]
原理：每一格在游標位置生成一個圖形（記下出生時間）；圖形隨年齡變大、變淡，壽命到了就移除。游標一動就拖出一串漸隱的圖形，不用點擊。"""
import sys, math
from PIL import Image, ImageDraw
from common import W, H, mono, save_gif

def render():
    life, spawned, frames = 14, [], []
    for f in range(64):
        t = f / 64
        px, py = W / 2 + 190 * math.sin(2 * math.pi * t), H / 2 + 90 * math.sin(6 * math.pi * t)
        spawned = [s for s in spawned + [(f, px, py)] if f - s[0] < life]
        base = Image.new("RGB", (W, H), (16, 16, 26))
        over = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(over)
        for born, x, y in spawned:
            age = (f - born) / life
            r = 8 + 26 * age
            col = (int(120 + 130 * (1 - age)), int(150 + 60 * age), 255, int(255 * (1 - age) ** 1.5))
            d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], outline=col, width=3)
        base.paste(over, (0, 0), over)
        d = ImageDraw.Draw(base)
        d.ellipse((px - 4, py - 4, px + 4, py + 4), fill=(255, 255, 255))
        d.text((10, H - 16), "cursor trail: spawn -> grow -> fade -> remove", font=mono(10), fill=(130, 140, 170))
        frames.append(base)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/cursor-trail-fade.gif"
    print(out, save_gif(render(), out, fps=15, colors=48))
