# -*- coding: utf-8 -*-
"""滑鼠移過顯露墨線稿：兩層對齊的圖（彩色版＋墨線稿），用柔邊遮罩跟著「指標」走。
用法：python3 ink_hover.py [輸出.gif]
原理：遮罩 = 沿指標軌跡累加的高斯斑點 × 噪點，做出『墨水滲進紙』的破碎邊緣；
輸出 = 彩色 × (1-遮罩) + 墨線稿 × 遮罩。移開後遮罩逐格衰減（退回彩色）。"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw
from common import W, H, make_plate, make_ink, mono, save_gif

def render():
    color = np.array(make_plate(0), float)
    ink = np.array(make_ink(make_plate(0)), float)
    rng = np.random.default_rng(7)
    noise = np.array(Image.fromarray((rng.random((H // 6 + 1, W // 6 + 1)) * 255).astype("uint8")).resize((W, H), Image.BICUBIC), float) / 255
    yy, xx = np.mgrid[0:H, 0:W]
    mask = np.zeros((H, W))
    frames = []
    n = 48
    for f in range(n):
        t = f / n
        px = W / 2 + 190 * math.sin(2 * math.pi * t)
        py = H / 2 + 70 * math.sin(4 * math.pi * t + 0.6) + 20
        mask *= 0.90                                            # 衰減
        mask = np.maximum(mask, np.exp(-(((xx - px) ** 2 + (yy - py) ** 2) / (2 * 38 ** 2))))
        m = np.clip((mask - 0.25 + (noise - 0.5) * 0.5) * 3.2, 0, 1)[..., None]
        out = color * (1 - m) + ink * m
        im = Image.fromarray(out.astype("uint8")); d = ImageDraw.Draw(im)
        d.ellipse((px - 5, py - 5, px + 5, py + 5), outline=(255, 255, 255), width=2)  # 指標
        d.text((10, H - 16), "ink-on-hover", font=mono(10), fill=(255, 255, 255))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/ink-hover.gif"
    print(out, save_gif(render(), out, fps=14, colors=64))
