# -*- coding: utf-8 -*-
"""游標群組逐塊組裝頁面（原創示意）：多個帶名牌的彩色箭頭游標飛到空白區塊，
畫出選取框與尺寸標籤，再讓虛構網站的真實區塊出現。示意版，不是套件畫面或程式。
用法：python3 swarm_page_build.py [輸出.gif]
原理：每個區塊有飛入、畫框、揭示、離框四段時間；捲動位置用 lerp 把當前區塊留在視窗中段；
底部列顯示建造者數量與已完成區塊。內容為虛構作品集，沒有使用來源影片或套件的素材。"""
import math, sys
from PIL import Image, ImageDraw, ImageFont
from common import W, H, mono, bold, ease, save_gif

def sans(size):
    try:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    except OSError:
        return ImageFont.load_default()

# 虛構工作室，無真實品牌或人物
SITE = "Harbor Atelier"
CURSORS = [
    ("Ivy",  (232,  72,  72)),
    ("Ren",  ( 36, 160, 140)),
    ("Bo",   ( 80, 110, 230)),
    ("Kai",  (230, 160,  40)),
    ("Mei",  (190,  70, 170)),
    ("Jun",  ( 40, 170,  70)),
    ("Sol",  (230, 110,  50)),
    ("Ada",  ( 50, 140, 200)),
    ("Nia",  (200,  90, 120)),
    ("Teo",  ( 90,  90, 200)),
    ("Pia",  ( 20, 150, 160)),
    ("Lou",  (180, 130,  40)),
]

# 頁面座標中的區塊：name, x, y, w, h, kind, payload
BLOCKS = [
    ("nav",      16,   12, 448,  32, "nav",   None),
    ("hero-t",   16,   64, 250,  86, "hero",  None),
    ("hero-p",  286,   64, 178, 118, "photo", (200, 140, 90)),
    ("works-h",  16,  210, 200,  24, "h",     "Selected work"),
    ("card-a",   16,  244, 140, 100, "card",  ("Field notes", "A booklet on walks")),
    ("card-b",  170,  244, 140, 100, "card",  ("Shop signs", "Painted letterforms")),
    ("card-c",  324,  244, 140, 100, "card",  ("Tea tins", "A set of labels")),
    ("skills",   16,  364, 448,  44, "tags",  ("Layout", "Type", "Print", "Paper")),
    ("quote",    16,  428, 448,  72, "quote", "They sent the booklet two days early.", "a shop in Porto"),
    ("arts-h",   16,  520, 200,  24, "h",     "Notes"),
    ("art-a",    16,  552, 218,  52, "row",   "On paper sizes"),
    ("art-b",   246,  552, 218,  52, "row",   "A week of sketches"),
    ("footer",    0,  624, 480,  56, "foot",  None),
]
PAGE_H = 700
N_FRAMES = 96
BAR_H = 30

# 每個區塊的開始影格（可重疊）；飛入 6、畫框 5、揭示 4
START = [0, 6, 12, 18, 22, 26, 30, 40, 48, 56, 60, 64, 70]


def lerp(a, b, t):
    return a + (b - a) * t


def pointer(d, x, y, col, name, font, angle=0):
    """畫一個彩色箭頭游標與名牌。箭頭形狀是常見指標，不是套件素材。"""
    ca, sa = math.cos(angle), math.sin(angle)
    raw = [(0, 0), (0, 15), (4, 12), (7, 19), (10, 17), (6, 11), (12, 11)]
    pts = [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in raw]
    shadow = [(p[0] + 1, p[1] + 1) for p in pts]
    d.polygon(shadow, fill=(0, 0, 0, 60))
    d.polygon(pts, fill=col + (255,), outline=(255, 255, 255, 255))
    # 名牌在箭頭右側
    tw = font.getlength(name)
    bx, by = x + 14, y + 10
    d.rounded_rectangle((bx, by, bx + tw + 8, by + 13), 3, fill=(30, 30, 36, 230))
    d.text((bx + 4, by + 1), name, font=font, fill=(255, 255, 255, 255))


def draw_content(d, kind, x, y, w, h, payload, fonts):
    fb, fs, fm = fonts
    if kind == "nav":
        d.rounded_rectangle((x, y, x + w, y + h), 4, fill=(250, 248, 244))
        d.text((x + 8, y + 8), SITE, font=fb, fill=(30, 28, 24))
        d.text((x + w - 8, y + 10), "Work    Notes    Hello", font=fs, fill=(90, 86, 80), anchor="rt")
    elif kind == "hero":
        d.text((x, y), "Make quiet", font=bold(28), fill=(28, 26, 22))
        d.text((x, y + 32), "things.", font=bold(28), fill=(28, 26, 22))
        d.text((x, y + 66), "A small studio for type\nand everyday objects.", font=fs, fill=(90, 86, 80))
    elif kind == "photo":
        d.rounded_rectangle((x, y, x + w, y + h), 6, fill=payload)
        # 簡單幾何靜物，不用照片
        d.ellipse((x + 40, y + 28, x + 140, y + 100), fill=(230, 200, 150))
        d.rectangle((x + 70, y + 70, x + 110, y + 118), fill=(160, 90, 50))
    elif kind == "h":
        d.text((x, y), payload, font=fb, fill=(30, 28, 24))
    elif kind == "card":
        title, sub = payload
        d.rounded_rectangle((x, y, x + w, y + h), 6, fill=(255, 255, 255), outline=(220, 216, 208))
        d.rounded_rectangle((x + 8, y + 8, x + w - 8, y + 52), 4, fill=(230, 225, 215))
        d.text((x + 8, y + 58), title, font=fb, fill=(30, 28, 24))
        d.text((x + 8, y + 76), sub, font=fs, fill=(110, 106, 100))
    elif kind == "tags":
        d.text((x, y), "Skills", font=fb, fill=(30, 28, 24))
        tx = x + 70
        for tag in payload:
            tw = fs.getlength(tag) + 14
            d.rounded_rectangle((tx, y + 18, tx + tw, y + 36), 8, fill=(235, 232, 226))
            d.text((tx + 7, y + 20), tag, font=fs, fill=(60, 56, 50))
            tx += tw + 8
    elif kind == "quote":
        quote, who = payload if isinstance(payload, tuple) else (payload, "")
        # payload is (quote, who) from the tuple in BLOCKS - wait, I passed two extra fields
        pass
    elif kind == "row":
        d.rounded_rectangle((x, y, x + w, y + h), 4, fill=(255, 255, 255), outline=(220, 216, 208))
        d.text((x + 10, y + 16), payload, font=fb, fill=(30, 28, 24))
        d.text((x + w - 10, y + 18), "read →", font=fs, fill=(140, 136, 128), anchor="rt")
    elif kind == "foot":
        d.rectangle((x, y, x + w, y + h), fill=(40, 80, 150))
        d.text((x + 20, y + 18), SITE + "  ·  2026", font=fb, fill=(240, 244, 255))


def draw_quote(d, x, y, w, h, quote, who, fonts):
    fb, fs, fm = fonts
    d.rounded_rectangle((x, y, x + w, y + h), 6, fill=(245, 242, 236))
    d.text((x + 16, y + 12), "“" + quote + "”", font=fs, fill=(40, 38, 34))
    d.text((x + 16, y + 44), "— " + who, font=fs, fill=(120, 114, 104))


def box_label(d, x, y, w, h, font, a=255):
    lab = f"{int(w)} × {int(h)}"
    tw = font.getlength(lab)
    lx, ly = x, y - 13
    if ly < 0:
        ly = y + h + 2
    d.rectangle((lx, ly, lx + tw + 6, ly + 12), fill=(40, 90, 220, a))
    d.text((lx + 3, ly), lab, font=font, fill=(255, 255, 255, a))
    # 選取框與四角把手
    d.rectangle((x, y, x + w, y + h), outline=(50, 110, 240, a), width=2)
    for cx, cy in ((x, y), (x + w, y), (x, y + h), (x + w, y + h)):
        d.rectangle((cx - 3, cy - 3, cx + 3, cy + 3), fill=(255, 255, 255, a), outline=(50, 110, 240, a))


def bezier(p0, p1, p2, t):
    u = 1 - t
    return (u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0],
            u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1])


def render():
    fonts = (bold(12), sans(11), mono(10))
    tag_font = sans(10)
    lab_font = mono(9)
    frames = []
    # 每位游標的休息點（頁面外圍／空白處）
    homes = []
    for i, _ in enumerate(CURSORS):
        ang = i / len(CURSORS) * 2 * math.pi
        homes.append((240 + 200 * math.cos(ang), 350 + 280 * math.sin(ang)))

    # 預先算每個區塊的階段
    # fly=6, box=6, hold=4  （揭示發生在 box 末）
    FLY, BOX, HOLD = 7, 6, 3

    for f in range(N_FRAMES):
        # 哪些區塊已揭示、正在畫框
        revealed = set()
        active = []  # (block_idx, box_alpha, box_scale)
        builders = {}  # cursor_idx -> (page_x, page_y, angle)
        done = 0
        current = 0
        for i, b in enumerate(BLOCKS):
            s = START[i]
            if f >= s + FLY + BOX:
                revealed.add(i)
                done += 1
                current = i
            elif f >= s:
                current = i
                t = f - s
                if t >= FLY:
                    k = (t - FLY) / BOX
                    active.append((i, 255, 0.85 + 0.15 * ease(min(1, k))))
                    if t >= FLY + BOX - 1:
                        revealed.add(i)  # 揭示發生在畫框尾聲
                else:
                    # 框還沒出現，但目標位置已知
                    pass

        # 捲動：依各區塊開始時間在目標捲動位置之間插值，讓正在組裝的區塊留在視窗中段
        vmax = PAGE_H - (H - BAR_H)
        def target_for(i):
            b = BLOCKS[i]
            return max(0, min(vmax, b[2] + b[4] / 2 - (H - BAR_H) * 0.42))
        scroll = target_for(0)
        for i, s0 in enumerate(START):
            s1 = START[i + 1] if i + 1 < len(START) else N_FRAMES
            if f < s0:
                break
            if f >= s1:
                scroll = target_for(i)
            else:
                u = ease((f - s0) / max(1, s1 - s0))
                scroll = lerp(target_for(i) if i == 0 else target_for(max(0, i - 1)), target_for(i), min(1, u * 1.4))
                break

        # 游標任務：每個進行中的區塊派 2～3 個游標去四角／中心
        assigned = set()
        for i, b in enumerate(BLOCKS):
            s = START[i]
            if not (s <= f < s + FLY + BOX + HOLD):
                continue
            t = f - s
            bx, by, bw, bh = b[1], b[2], b[3], b[4]
            corners = [
                (bx, by),
                (bx + bw, by),
                (bx, by + bh),
            ]
            for k, (tx, ty) in enumerate(corners):
                ci = (i * 3 + k) % len(CURSORS)
                # 若已被更新到更新的任務，後寫覆蓋前寫亦可；盡量不重複
                home = homes[ci]
                if t < FLY:
                    u = ease(t / FLY)
                    ctrl = ((home[0] + tx) / 2 + (40 if k % 2 == 0 else -40), (home[1] + ty) / 2 - 80)
                    px, py = bezier(home, ctrl, (tx, ty), u)
                    ang = math.atan2(ty - home[1], tx - home[0]) * 0.15
                elif t < FLY + BOX + HOLD:
                    # 微幅游移在角落
                    wiggle = 2 * math.sin((f + ci * 7) * 0.4)
                    px, py = tx + wiggle, ty - 2 * math.sin((f + ci) * 0.5)
                    ang = 0
                else:
                    continue
                builders[ci] = (px, py, ang)
                assigned.add(ci)

        # 未指派的游標在頁面上緩緩遊走（已登場的數量隨進度增加）
        n_visible = min(len(CURSORS), 4 + done + len(active) * 2)
        for ci in range(n_visible):
            if ci in builders:
                continue
            hx, hy = homes[ci]
            # 把 home 拉近可見區，在空白處遊走
            px = 40 + (W - 80) * (0.5 + 0.5 * math.sin(0.07 * f + ci * 1.3))
            py = scroll + 40 + (H - BAR_H - 80) * (0.5 + 0.5 * math.cos(0.05 * f + ci * 0.9))
            builders[ci] = (px, py, 0)

        # 畫頁面
        page = Image.new("RGB", (W, PAGE_H), (244, 241, 235))
        pd = ImageDraw.Draw(page)
        # 極淡的欄位邊線，表示還是一張空白頁
        pd.rectangle((12, 8, W - 12, PAGE_H - 8), outline=(230, 226, 218))
        for i, b in enumerate(BLOCKS):
            if i not in revealed:
                continue
            kind = b[5]
            x, y, w, h = b[1], b[2], b[3], b[4]
            if kind == "quote":
                draw_quote(pd, x, y, w, h, b[6], b[7], fonts)
            else:
                draw_content(pd, kind, x, y, w, h, b[6], fonts)

        # 裁切視窗
        view = page.crop((0, int(scroll), W, int(scroll) + (H - BAR_H)))
        if view.size[1] != H - BAR_H:
            canvas = Image.new("RGB", (W, H - BAR_H), (244, 241, 235))
            canvas.paste(view, (0, 0))
            view = canvas

        # 透明層：選取框與游標
        over = Image.new("RGBA", (W, H - BAR_H), (0, 0, 0, 0))
        od = ImageDraw.Draw(over)
        for i, alpha, scale in active:
            b = BLOCKS[i]
            cx, cy = b[1] + b[3] / 2, b[2] + b[4] / 2 - scroll
            w, h = b[3] * scale, b[4] * scale
            box_label(od, cx - w / 2, cy - h / 2, w, h, lab_font, 255)
        for ci, (px, py, ang) in builders.items():
            name, col = CURSORS[ci]
            pointer(od, px, py - scroll, col, name, tag_font, ang)

        view = view.convert("RGBA")
        view = Image.alpha_composite(view, over)
        frame = Image.new("RGB", (W, H), (28, 28, 34))
        frame.paste(view.convert("RGB"), (0, 0))
        # 底部列（用我們自己的用詞，不是套件原文）
        bd = ImageDraw.Draw(frame)
        bd.rectangle((0, H - BAR_H, W, H), fill=(28, 28, 34))
        n_build = max(n_visible, len(builders))
        bar = f"builders {n_build}    blocks {done} / {len(BLOCKS)}    preview    1×"
        bd.text((12, H - BAR_H + 8), bar, font=mono(11), fill=(210, 214, 230))
        # 小進度條
        px0, px1 = W - 110, W - 12
        bd.rounded_rectangle((px0, H - 18, px1, H - 10), 3, outline=(80, 84, 110))
        fillw = (px1 - px0 - 2) * (done / len(BLOCKS))
        bd.rounded_rectangle((px0 + 1, H - 17, px0 + 1 + fillw, H - 11), 2, fill=(140, 170, 255))
        frames.append(frame)
    return frames


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../assets/swarm-page-build.gif"
    print(out, save_gif(render(), out, fps=14, colors=64))
