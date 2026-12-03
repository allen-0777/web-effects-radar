# -*- coding: utf-8 -*-
"""從 data.py 重建 effects/ 與 README 索引表。效果本文在 readme_body.md。"""
import re, datetime as dt
from pathlib import Path
from data import E

root = Path(__file__).resolve().parent.parent

def fmt(e):
    d = e["date"]
    if re.fullmatch(r"\d{4}-\d\d-\d\dT[\d:]+Z", d):
        t = dt.datetime.strptime(d, "%Y-%m-%dT%H:%M:%SZ") + dt.timedelta(hours=8)
        return t.strftime("%Y-%m-%d %H:%M") + "（台北時間）"
    if e["src"] == "X" and re.fullmatch(r"\d{4}-\d\d-\d\d", d):
        return d + "（X 時間戳的 UTC 日期，台北時間可能差一天）"
    return d

# 已做出示意版的效果，連到 README 對應段落。第 30 筆（頭貼）未收錄，不列入公開索引。
STATUS = {
    1: "[已實作](#1-字元粒子拼出形狀)",
    2: "[已實作](#3-墨線山水捲動繪製)",
    3: "[已實作](#2-滑鼠移過顯露墨線稿)",
    9: "[已實作](#6-ascii-極光夜景)",
    20: "[已實作](#4-分層視差)",
    27: "[已實作](#5-ascii-捲動動畫)",
    28: "[已實作](#7-文字粒子指標推開)",
    31: "[已實作](#8-捲動驅動的-3d-地球)",
    32: "[已實作](#9-磁吸按鈕)",
    33: "[已實作](#10-游標驅動的-3d-傾斜卡片)",
    34: "[已實作](#11-故障文字)",
    35: "[已實作](#12-游標跟隨漸隱圖形)",
    36: "[已實作](#13-尾焰扭曲標題文字)",
    37: "[已實作](#14-捲動逐字亮起)",
    38: "[已實作](#15-巢狀-3d-旋轉層)",
    39: "[已實作](#16-view-transitions-換頁轉場)",
    41: "[已實作](#17-點陣解碼-hover-揭示)",
    42: "[已實作](#18-捲動扭曲圖片)",
    43: "[已實作](#19-雙層游標追隨)",
    44: "[已實作](#20-齒輪鏈條捲動)",
    45: "[已實作](#21-背靠背翻書)",
    47: "[已實作](#22-游標群組逐塊組裝頁面)",
    48: "[已實作](#23-飄落楓葉與光暈)",
}

for p in (root / "effects").glob("*.md"):
    p.unlink()

rows = []
for e in E:
    fn = f"{e['id']:02d}-{e['slug']}.md"
    (root / "effects" / fn).write_text(
        f"""# {e['id']:02d}｜{e['name']}

- **效果名稱**：{e['name']}
- **出處連結**：{e['url']}
- **來源類型**：{e['src']}
- **作者**：{e['author']}
- **日期**：{fmt(e)}

## 效果描述
{e['desc']}

## 用到的技術
- **已證實**：{e['confirmed']}
- **推測**：{e['inferred']}

## 作者有沒有公開 prompt 或原始碼
{e['code']}

## 授權狀況
{e['lic']}

## 我們能不能重現與難度
{e['repro']}

## 手機效能風險
{e['mobile']}
""",
        encoding="utf-8",
    )
    if e["id"] == 30:
        continue
    author = e["author"].split("（")[0]
    url = e["url"]
    credit = f"[連結]({url})" if url.startswith("http") else "—"
    st = STATUS.get(e["id"], "待實作")
    rows.append(f"| {e['id']:02d} | [{e['name']}](effects/{fn}) | {author} | {credit} | {st} |")

readme = (root / "scripts" / "readme_body.md").read_text(encoding="utf-8")
readme += (
    "\n| # | 效果 | 作者 | 出處 | 狀態 |\n|---|---|---|---|---|\n"
    + "\n".join(rows)
    + "\n"
)
(root / "README.md").write_text(readme, encoding="utf-8")
print("effects", len(E), "index", len(rows), "readme", readme.count("\n") + 1)
