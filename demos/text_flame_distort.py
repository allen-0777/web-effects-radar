# -*- coding: utf-8 -*-
"""飛行物的尾焰扭曲標題文字：物體飛過，身後一段區域的文字被熱浪扭曲並染上暖色。
用法：python3 text_flame_distort.py [輸出.gif]
原理：用位移取樣——在尾焰區域（物體後方、離中心線一定高度內）把每個像素的取樣 y 加上 sin 波偏移，偏移量隨離物體距離衰減；同區域顏色往橘色混合。"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw
from common import W, H, mono, bold, save_gif

def render():
    base = Image.new("L", (W, H), 0)
    ImageDraw.Draw(base).text((W / 2, H / 2), "LAUNCH", font=bold(88), fill=255, anchor="mm")
    txt = np.array(base, float) / 255
    yy, xx = np.mgrid[0:H, 0:W]
    frames = []
    n = 56
    for f in range(n):
        t = f / n
        ox = -40 + (W + 80) * t
        oy = H / 2 + 8 * math.sin(4 * math.pi * t)
        behind = ox - xx
        zone = (behind > 0) & (behind < 220) & (np.abs(yy - oy) < 70)
        fall = np.clip(1 - behind / 220, 0, 1) * zone
        sy = np.clip(yy + (np.sin(xx / 7.0 - f * 0.9) * 9 * fall).astype(int), 0, H - 1)
        warped = txt[sy, xx]
        heat = np.clip(fall * 1.4, 0, 1)
        glow = fall * 60
        img = np.stack([warped * (235 * (1 - heat) + 255 * heat) + glow,
                        warped * (235 * (1 - heat) + 140 * heat) + glow * 0.4,
                        warped * (245 * (1 - heat) + 40 * heat)], -1) + np.array([12, 12, 22])
        im = Image.fromarray(np.clip(img, 0, 255).astype("uint8")); d = ImageDraw.Draw(im)
        d.ellipse((ox - 10, oy - 7, ox + 10, oy + 7), fill=(255, 255, 255))
        d.polygon([(ox - 10, oy), (ox - 36, oy - 6), (ox - 36, oy + 6)], fill=(255, 190, 90))
        d.text((10, H - 16), "wake distortion: sin displacement in trail zone", font=mono(10), fill=(130, 140, 170))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/text-flame-distort.gif"
    print(out, save_gif(render(), out, fps=15, colors=64))
