# -*- coding: utf-8 -*-
"""雙層游標追隨：小點幾乎即時，外輪較慢，形成慣性差；停在連結上時外輪變形成包住連結的框。
原理：每格 pos += (target - pos) × 係數（點 0.6、輪 0.14，等同 gsap.quickTo 的短／長 duration）；hover 時輪的目標改成連結的矩形。"""
import sys, math
from PIL import Image, ImageDraw
from common import W, H, mono, bold, save_gif

def render():
    link = (300, 130, 430, 190)
    dot = [60.0, 60.0]; ring = [60.0, 60.0, 14.0, 14.0]; frames = []
    for f in range(72):
        t = f / 72
        if t < 0.5:
            tx, ty = 60 + 330 * (t / 0.5), 60 + 100 * math.sin(math.pi * t / 0.5 * 1.5) ** 2
        else:
            tx, ty = 365, 160
        hover = link[0] < tx < link[2] and link[1] < ty < link[3]
        dot[0] += (tx - dot[0]) * 0.6; dot[1] += (ty - dot[1]) * 0.6
        if hover:
            goal = ((link[0] + link[2]) / 2, (link[1] + link[3]) / 2, (link[2] - link[0]) / 2 + 8, (link[3] - link[1]) / 2 + 8)
        else:
            goal = (tx, ty, 14, 14)
        for i in range(4): ring[i] += (goal[i] - ring[i]) * 0.14
        im = Image.new("RGB", (W, H), (16, 16, 26)); d = ImageDraw.Draw(im)
        d.rounded_rectangle(link, 8, fill=(40, 44, 80)); d.text(((link[0] + link[2]) / 2, (link[1] + link[3]) / 2), "Link", font=bold(20), fill=(220, 225, 255), anchor="mm")
        d.rounded_rectangle((ring[0] - ring[2], ring[1] - ring[3], ring[0] + ring[2], ring[1] + ring[3]), int(min(ring[2], ring[3])), outline=(150, 160, 255), width=2)
        d.ellipse((dot[0] - 4, dot[1] - 4, dot[0] + 4, dot[1] + 4), fill=(255, 255, 255))
        d.text((10, H - 16), "dot lerp 0.6, ring lerp 0.14, ring morphs to link rect", font=mono(10), fill=(130, 140, 170))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/two-layer-cursor.gif"
    print(out, save_gif(render(), out, fps=15, colors=48))
