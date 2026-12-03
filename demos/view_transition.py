# -*- coding: utf-8 -*-
"""View Transitions 換頁轉場：列表頁的卡片放大成詳情頁的標題區，其餘內容淡入淡出。
原理：瀏覽器替新舊頁面各拍一張快照；有相同 view-transition-name 的元素，其位置與尺寸在兩張快照之間插值，其餘做交叉淡化。"""
import sys
from PIL import Image, ImageDraw
from common import W, H, mono, bold, ease, save_gif

def lerp(a, b, t): return a + (b - a) * t
def mix(c1, c2, t): return tuple(int(lerp(a, b, t)) for a, b in zip(c1, c2))

def render():
    bg = (16, 16, 26); frames = []
    cards = [(30 + i * 148, 70, 130, 150) for i in range(3)]
    hero_a, hero_b = cards[1], (0, 0, W, 130)
    for f in range(60):
        t = ease(min(1, max(0, (f - 14) / 26))) if f < 44 else ease(min(1, max(0, (f - 46) / 14)))
        t = ease(min(1, max(0, (f - 12) / 24))) if f < 46 else 1 - ease(min(1, max(0, (f - 46) / 14)))
        im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
        for i, c in enumerate(cards):
            if i == 1: continue
            col = mix((60, 70, 120), bg, t)
            d.rounded_rectangle((c[0], c[1], c[0] + c[2], c[1] + c[3]), 10, fill=col)
        x0, y0 = lerp(hero_a[0], hero_b[0], t), lerp(hero_a[1], hero_b[1], t)
        x1, y1 = lerp(hero_a[0] + hero_a[2], hero_b[2], t), lerp(hero_a[1] + hero_a[3], hero_b[3], t)
        d.rounded_rectangle((x0, y0, x1, y1), int(lerp(10, 0, t)), fill=(110, 120, 255))
        d.text((x0 + 14, y1 - 30), "Card B", font=bold(int(lerp(16, 30, t))), fill=(255, 255, 255))
        for i in range(4):
            d.rectangle((30, 160 + i * 28, 30 + lerp(0, 400 - i * 60, t), 170 + i * 28), fill=mix(bg, (90, 95, 140), t))
        d.text((10, H - 16), "view-transition-name: shared element morphs, rest crossfades", font=mono(10), fill=(130, 140, 170))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/view-transition.gif"
    print(out, save_gif(render(), out, fps=15, colors=48))
