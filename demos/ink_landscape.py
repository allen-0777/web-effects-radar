# -*- coding: utf-8 -*-
"""墨線山水捲動繪製：先露出墨線，再讓淡彩暈染進來，像毛筆分幾道筆觸。
用法：python3 ink_landscape.py [輸出.gif]
原理：事先算一張『筆刷抵達時間』圖（每個像素記錄何時被畫到：幾道由左到右、邊緣帶噪點的寬筆觸）。
進度 p 增加時：墨線層用 p、彩色層用延遲的 p；兩者各自 < 抵達時間的地方保持紙色。"""
import sys
import numpy as np
from PIL import Image, ImageDraw
from common import W, H, make_plate, make_ink, mono, save_gif, ease

def arrival_map():
    rng = np.random.default_rng(11)
    yy, xx = np.mgrid[0:H, 0:W]
    band = (yy // 64)                                        # 5 道橫向筆觸
    base = xx / W * 0.7 + band * 0.06
    jag = np.array(Image.fromarray((rng.random((H // 4 + 1, W // 4 + 1)) * 255).astype("uint8")).resize((W, H), Image.BICUBIC), float) / 255
    return np.clip(base + jag * 0.3, 0, 1)

def render():
    plate = np.array(make_plate(0), float)
    ink = np.array(make_ink(make_plate(0)), float)
    paper = np.array([244, 238, 224], float)
    arr = arrival_map()
    frames = []
    n = 54
    for f in range(n):
        p = ease(min(1, f / 36))                              # 前 36 格畫完，後面停留
        line = np.clip((p * 1.15 - arr) * 12, 0, 1)[..., None]
        wash = np.clip(((p - 0.25) * 1.3 - arr) * 12, 0, 1)[..., None]
        out = paper * (1 - line) + ink * line
        out = out * (1 - wash) + (0.55 * plate + 0.45 * out) * wash
        im = Image.fromarray(out.clip(0, 255).astype("uint8")); d = ImageDraw.Draw(im)
        d.rectangle((10, H - 14, 10 + int(120 * p), H - 10), fill=(60, 60, 80))
        d.text((10, H - 30), "ink-landscape reveal", font=mono(10), fill=(60, 60, 80))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/ink-landscape.gif"
    print(out, save_gif(render(), out, fps=14, colors=64))
