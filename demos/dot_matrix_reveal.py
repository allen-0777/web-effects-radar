# -*- coding: utf-8 -*-
"""點陣解碼 hover 揭示：從游標點向外擴散，邊緣先出現隨機點陣，之後整格變成第二張圖。
原理：把畫面切成 10px 格；每格有到中心的距離 d 加隨機抖動；進度半徑 r 超過 d 時顯示圖 B，介於 d 與 d-24 之間顯示小圓點，其餘為圖 A。"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw
from common import W, H, mono, bold, save_gif

def plate(c1, c2, label):
    yy, xx = np.mgrid[0:H, 0:W]
    t = (xx / W * 0.6 + yy / H * 0.4)[..., None]
    a = np.array(c1) * (1 - t) + np.array(c2) * t
    im = Image.fromarray(a.astype("uint8")); ImageDraw.Draw(im).text((W / 2, H / 2), label, font=bold(60), fill=(255, 255, 255), anchor="mm")
    return np.array(im)

def render():
    A = plate((40, 60, 160), (120, 80, 220), "A"); B = plate((230, 120, 60), (240, 200, 90), "B")
    cs = 10; gx, gy = W // cs, H // cs
    rng = np.random.default_rng(2)
    jit = rng.random((gy, gx)) * 30
    cy, cx = np.mgrid[0:gy, 0:gx]
    dist = np.hypot(cx - gx / 2, (cy - gy / 2) * 1.2) * cs + jit
    frames = []
    for f in range(60):
        t = f / 59
        p = 1 - abs(2 * t - 1) if False else (min(1, t * 2) if t < 0.5 else max(0, 2 - t * 2))
        r = p * 300
        out = A.copy()
        for j in range(gy):
            for i in range(gx):
                dd = dist[j, i]
                x, y = i * cs, j * cs
                if dd < r - 26:
                    out[y:y + cs, x:x + cs] = B[y:y + cs, x:x + cs]
                elif dd < r:
                    k = (r - dd) / 26
                    c = B[y + cs // 2, x + cs // 2]
                    rr = int(cs / 2 * k) + 1
                    blk = A[y:y + cs, x:x + cs].copy()
                    m = np.hypot(*np.mgrid[0:cs, 0:cs] - cs / 2) <= rr
                    blk[m] = c
                    out[y:y + cs, x:x + cs] = blk
        im = Image.fromarray(out); ImageDraw.Draw(im).text((10, H - 16), "dot-matrix reveal: radius + dot size at the edge", font=mono(10), fill=(255, 255, 255))
        frames.append(im)
    return frames

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/dot-matrix-reveal.gif"
    print(out, save_gif(render(), out, fps=15, colors=64))
