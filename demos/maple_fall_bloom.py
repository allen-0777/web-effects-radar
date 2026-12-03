# -*- coding: utf-8 -*-
"""飄落楓葉與光暈（原創示意）：程式畫出的楓葉粒子一邊旋轉、左右擺動一邊落下，
亮的部分做模糊後疊回畫面形成光暈。不是原作畫面，也沒有使用原作的圖、模型或程式。
用法：python3 maple_fall_bloom.py [輸出.gif]
原理：每片葉子有位置、速度、旋轉與擺動相位；先畫在暗背景上，取出偏亮像素做高斯模糊，再加回原圖。"""
import math, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from common import W, H, mono, save_gif

# 五裂楓葉輪廓（單位座標，尖端朝上），自己畫的多邊形，不是貼圖
_RIGHT = [
    (0.00, -1.00),
    (0.10, -0.78),
    (0.36, -0.86),
    (0.32, -0.62),
    (0.22, -0.52),
    (0.72, -0.42),
    (0.58, -0.22),
    (0.38, -0.18),
    (0.68, 0.12),
    (0.42, 0.16),
    (0.22, 0.02),
    (0.18, 0.28),
    (0.06, 0.18),
    (0.00, 0.42),
]
LEAF = _RIGHT + [(-x, y) for x, y in reversed(_RIGHT[:-1])]

# 秋色，偏亮以便光暈吃得到
COLORS = [
    (220,  70,  36),
    (230, 120,  40),
    (210,  50,  40),
    (240, 180,  55),
    (190,  40,  35),
    (235, 100,  45),
    (200,  80,  30),
    (250, 200,  80),
]


def leaf_pts(cx, cy, s, rot):
    ca, sa = math.cos(rot), math.sin(rot)
    out = []
    for x, y in LEAF:
        x, y = x * s, y * s
        out.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
    return out


def stem(cx, cy, s, rot):
    ca, sa = math.cos(rot), math.sin(rot)
    # 葉柄從葉底往下
    x0, y0 = 0, 0.42 * s
    x1, y1 = 0, 0.78 * s
    return (cx + x0 * ca - y0 * sa, cy + x0 * sa + y0 * ca,
            cx + x1 * ca - y1 * sa, cy + x1 * sa + y1 * ca)


def draw_bg():
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        k = y / H
        # 黃昏到林間暗色，自己調的漸層
        r = int(18 + 36 * (k ** 0.7))
        g = int(16 + 22 * k)
        b = int(28 + 10 * (1 - k) + 8 * k)
        # 地平線一帶加一點暖光
        warm = math.exp(-((y - H * 0.62) / 50) ** 2)
        r = min(255, int(r + 50 * warm))
        g = min(255, int(g + 22 * warm))
        d.line([(0, y), (W, y)], fill=(r, g, b))
    # 幾棵極簡樹影（三角形樹冠 + 樹幹），不是模型
    trees = [(40, 250, 70), (110, 270, 90), (200, 280, 60), (320, 265, 110), (430, 255, 80)]
    for tx, ty, th in trees:
        tw = th * 0.55
        d.polygon([(tx, ty - th), (tx - tw, ty + 8), (tx + tw, ty + 8)], fill=(8, 10, 16))
        d.rectangle((tx - 4, ty, tx + 4, H), fill=(8, 10, 16))
    return im


def make_leaves(n=48, seed=7):
    rng = np.random.default_rng(seed)
    leaves = []
    for i in range(n):
        glow = i < 8  # 少數較亮，光暈更明顯
        leaves.append(dict(
            x=float(rng.uniform(-20, W + 20)),
            y=float(rng.uniform(-40, H + 40)),
            vy=float(rng.uniform(0.55, 1.45)),
            sway=float(rng.uniform(0.6, 1.6)),
            ph=float(rng.uniform(0, 2 * math.pi)),
            rot=float(rng.uniform(0, 2 * math.pi)),
            rv=float(rng.uniform(-0.08, 0.08)),
            s=float(rng.uniform(9, 22) * (1.15 if glow else 1)),
            col=COLORS[int(rng.integers(0, len(COLORS)))] if not glow else (255, 210, 90),
            glow=glow,
        ))
    return leaves


def bloom(im):
    a = np.array(im, dtype=np.float32)
    lum = 0.3 * a[:, :, 0] + 0.6 * a[:, :, 1] + 0.1 * a[:, :, 2]
    bright = a * (lum > 95)[:, :, None]
    # 讓亮葉更飽滿一點再模糊
    bright = np.clip(bright * 1.25, 0, 255)
    g = Image.fromarray(bright.astype("uint8"))
    g1 = np.array(g.filter(ImageFilter.GaussianBlur(2)), dtype=np.float32)
    g2 = np.array(g.filter(ImageFilter.GaussianBlur(7)), dtype=np.float32)
    out = np.clip(a + g1 * 0.35 + g2 * 0.55, 0, 255)
    return Image.fromarray(out.astype("uint8"))


def render():
    bg = draw_bg()
    leaves = make_leaves()
    n = 64
    frames = []
    for f in range(n):
        im = bg.copy()
        # 先畫一般葉，再畫發光葉，讓光暈主體在上層
        order = [L for L in leaves if not L["glow"]] + [L for L in leaves if L["glow"]]
        d = ImageDraw.Draw(im)
        for L in order:
            t = f + L["ph"] * 8
            x = L["x"] + L["sway"] * 10 * math.sin(0.09 * t + L["ph"])
            y = (L["y"] + L["vy"] * f) % (H + 80) - 40
            rot = L["rot"] + L["rv"] * f + 0.25 * math.sin(0.07 * t)
            col = L["col"]
            if L["glow"]:
                # 葉心先鋪一點暖光，後面 bloom 會把它散開
                d.ellipse((x - L["s"] * 0.5, y - L["s"] * 0.5, x + L["s"] * 0.5, y + L["s"] * 0.5),
                          fill=(255, 200, 80))
            pts = leaf_pts(x, y, L["s"], rot)
            d.polygon(pts, fill=col)
            sx0, sy0, sx1, sy1 = stem(x, y, L["s"], rot)
            d.line((sx0, sy0, sx1, sy1), fill=tuple(max(0, c - 50) for c in col), width=1)
        im = bloom(im)
        ImageDraw.Draw(im).text((10, H - 16), "falling maple leaves + bloom (schematic)", font=mono(10), fill=(180, 170, 150))
        frames.append(im)
    return frames


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/maple-fall-bloom.gif"
    print(out, save_gif(render(), out, fps=12, colors=64))
