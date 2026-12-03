# -*- coding: utf-8 -*-
"""字元粒子：數百個字元從散亂位置飛入，拼成鯨魚／漩渦／資料庫圓柱，停留後再散開（可循環）。
用法：python3 char_particles.py whale|vortex|database [輸出.gif]
原理：每個字元都有「起點、目標點、延遲」，位置 = 起點 + (目標 - 起點) × ease(進度)。全部是原創幾何，沒有取樣任何圖片。"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw
from common import W, H, mono, save_gif, ease

N = 900
FRAMES = 60

def whale_mask():
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    d.ellipse((70, 120, 360, 240), fill=255)                      # 身體
    d.polygon([(330, 170), (430, 110), (445, 130), (400, 175), (448, 215), (430, 232), (335, 195)], fill=255)  # 尾
    d.polygon([(160, 215), (215, 215), (190, 270)], fill=255)     # 側鰭
    d.ellipse((50, 150, 140, 230), fill=255)                      # 頭
    return np.array(m) > 0

def targets(theme, t, rng_pts):
    """回傳 (N,2) 目標座標與 (N,) 色相 0..1。t 為 0..1 的循環時間。"""
    if theme == "whale":
        xs, ys = rng_pts
        sway = 6 * math.sin(2 * math.pi * t)
        tail = np.clip((xs - 300) / 140, 0, 1)
        return np.stack([xs, ys + sway * tail + 2 * np.sin(2 * math.pi * t + xs / 60)], 1), 0.50 + 0.1 * (ys - 110) / 160
    if theme == "vortex":
        r, th0 = rng_pts
        th = th0 + r * 0.035 + 2 * math.pi * t * (1.6 - r / 220)
        return np.stack([W / 2 + r * np.cos(th), H / 2 + 0.62 * r * np.sin(th)], 1), 0.55 + 0.35 * r / 160
    # database：三層圓盤堆疊（上緣橢圓、下緣半橢圓、兩側直線）
    kind, a, layer = rng_pts
    cx = W / 2
    ys0 = 80 + layer * 66
    rim = kind == 0
    low = kind == 1
    x = np.where(kind == 2, cx + 105 * np.sign(np.cos(a)), cx + 105 * np.cos(a))
    y = np.where(rim, ys0 + 30 * np.sin(a),
        np.where(low, ys0 + 46 + 30 * np.abs(np.sin(a)), ys0 + 46 * (np.abs(np.sin(a * 3)))))
    pulse = 0.04 * np.sin(2 * math.pi * (t - layer / 3))
    return np.stack([x, y], 1), 0.52 + 0.08 * layer + pulse

def build(theme):
    rng = np.random.default_rng({"whale": 1, "vortex": 2, "database": 3}[theme])
    if theme == "whale":
        ys, xs = np.nonzero(whale_mask())
        idx = rng.choice(len(xs), N, replace=False)
        pts = (xs[idx].astype(float), ys[idx].astype(float))
    elif theme == "vortex":
        pts = (160 * rng.random(N) ** 0.7 + 8, rng.integers(0, 4, N) * (math.pi / 2) + rng.normal(0, 0.18, N))
    else:
        layer = rng.integers(0, 3, N)
        kind = rng.choice([0, 1, 2], N, p=[0.4, 0.3, 0.3])
        a = rng.random(N) * 2 * math.pi
        pts = (kind, a, layer)
    start = np.stack([rng.random(N) * W, rng.random(N) * H], 1)
    delay = rng.random(N) * 0.35
    chars = rng.choice(list("01{}<>/=;#$&abcdef") if theme == "database" else list("0123456789abcdefXY~*"), N)
    return pts, start, delay, chars

def hsv(h, s=0.55, v=1.0):
    import colorsys
    r, g, b = colorsys.hsv_to_rgb(h % 1, s, v)
    return int(r * 255), int(g * 255), int(b * 255)

def render(theme):
    pts, start, delay, chars = build(theme)
    font = mono(11)
    frames = []
    for f in range(FRAMES):
        t = f / FRAMES
        tgt, hue = targets(theme, t, pts)
        # 進度：0~0.28 飛入，0.28~0.78 停留，0.78~1 散開
        base = np.interp(t, [0, 0.28, 0.78, 0.98, 1], [0, 1, 1, 0, 0])
        p = np.clip((base - delay * (1 - base if t > 0.5 else 1)) / (1 - 0.35), 0, 1)
        p = np.array([ease(x) for x in p])[:, None]
        pos = start + (tgt - start) * p
        im = Image.new("RGB", (W, H), (12, 16, 24)); d = ImageDraw.Draw(im)
        for i in range(N):
            x, y = pos[i]
            c = hsv(hue[i], 0.5 if p[i, 0] > 0.9 else 0.15, 1.0 if p[i, 0] > 0.9 else 0.55)
            d.text((x, y), chars[i], font=font, fill=c, anchor="mm")
        d.text((12, H - 18), f"char-particles: {theme}", font=mono(10), fill=(120, 140, 160))
        frames.append(im)
    return frames

if __name__ == "__main__":
    theme = sys.argv[1] if len(sys.argv) > 1 else "whale"
    out = sys.argv[2] if len(sys.argv) > 2 else f"../assets/char-{theme}.gif"
    print(out, save_gif(render(theme), out, fps=15))
