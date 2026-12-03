# -*- coding: utf-8 -*-
"""捲動逐字亮起（karaoke）：捲到哪，文字就亮到哪；往回捲會再變暗。
用法：python3 scroll_text_reveal.py [輸出.gif]
原理：高區塊內放 sticky 文字，捲動進度 p（0..1）對應『已讀到第幾個字』；每個字亮度 = clamp((p×字數 − 字序) / 軟邊寬)，邊緣有柔和過渡。純 CSS 可用 animation-timeline: view()。"""
import sys, math
from PIL import Image, ImageDraw
from common import W, H, mono, bold, save_gif

TEXT = "The scroll position is the clock now. Every word lights up exactly as fast as you read, pauses when you pause, and rewinds when you change your mind."

def render():
    font = bold(20)
    probe = ImageDraw.Draw(Image.new("RGB", (4, 4)))
    lay, x, y = [], 28, 60
    for w in TEXT.split():
        wd = probe.textlength(w + " ", font=font)
        if x + wd > W - 50: x, y = 28, y + 34
        lay.append((w, x, y)); x += wd
    frames = []
    for f in range(64):
        p = 0.5 - 0.5 * math.cos(2 * math.pi * f / 64)
        im = Image.new("RGB", (W, H), (16, 16, 26)); d = ImageDraw.Draw(im)
        for i, (w, wx, wy) in enumerate(lay):
            k = max(0.0, min(1.0, (p * (len(lay) + 3) - i) / 3))
            c = int(60 + 190 * k)
            d.text((wx, wy), w, font=font, fill=(c, c, int(80 + 175 * k)))
        d.rectangle((W - 22, 12, W - 14, H - 12), outline=(80, 80, 110))
        yb = 12 + int((H - 48) * p)
        d.rectangle((W - 22, yb, W - 14, yb + 24), fill=(200, 200, 235))
        d.text((28, H - 18), f"scroll progress {int(p * 100):3d}%", font=mono(10), fill=(130, 140, 170))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/scroll-text-reveal.gif"
    print(out, save_gif(render(), out, fps=15, colors=32))
