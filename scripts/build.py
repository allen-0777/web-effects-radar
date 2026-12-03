# -*- coding: utf-8 -*-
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
for p in (root/"effects").glob("*.md"): p.unlink()
rows = []
for e in E:
    fn = f"{e['id']:02d}-{e['slug']}.md"
    md = f"""# {e['id']:02d}｜{e['name']}

- **效果名稱**：{e['name']}
- **出處連結**：{e['url']}
- **來源類型**：{e['src']}
- **作者**：{e['author']}
- **日期**：{fmt(e)}

## 效果描述
{e['desc']}

## 用到的技術
- **已證實**（作者或原頁面明說）：{e['confirmed']}
- **推測**（我的判斷，未證實）：{e['inferred']}

## 作者有沒有公開 prompt 或原始碼
{e['code']}

## 授權狀況
{e['lic']}

## 我們能不能重現與難度
{e['repro']}

## 手機效能風險
{e['mobile']}

---
本頁只有連結與原創簡述，未搬運他人影片、圖片或程式碼。查證日期：2026-12-03（台北時間）。
"""
    (root/"effects"/fn).write_text(md, encoding="utf-8")
    code = "有" if e["code"].startswith(("有","自有")) else "未查到／部分"
    rows.append(f"| {e['id']:02d} | [{e['name']}](effects/{fn}) | {e['src']} | {e['author'].split('（')[0]} | {code} | {e['repro'].split('。')[0]} |")
readme = f"""# web-effects-radar：網頁視覺效果巡禮（第一輪）

整理 X 與 Threads 上的網頁視覺效果貼文（字元／ASCII 粒子、墨水懸停、視差、捲動動畫、WebGL 等），只放連結與原創簡述。

- 查證日期：2026-12-03（台北時間），一次性第一輪，不排程。
- 共 {len(E)} 筆，每筆一個檔案放在 `effects/`；通用做法見 [docs/how-to-reproduce-with-claude.md](docs/how-to-reproduce-with-claude.md)。
- 不搬運他人的影片、圖片或程式碼。查不到的一律寫「未查到」。
- 「已證實」只代表作者或原頁面明說；「推測」是我們的判斷。
- 難度與手機風險是我們的評估，不是原作者說法。

| # | 效果 | 來源 | 作者 | 有公開 prompt／碼 | 能否重現（摘要） |
|---|---|---|---|---|---|
""" + "\n".join(rows) + """

## 範圍與限制
- X：用搜尋（英文與繁中查詢）取樣，未窮盡；繁中 X 貼文的符合結果很少，這輪幾乎都是英文。
- Threads：只讀到少數公開貼文；多數貼文需要登入或瀏覽器才能完整讀取，詳見 STATUS 的未讀清單（不在 repo 內）。
- 第 26–29 筆不是 X／Threads 貼文，是搜尋時發現的相關公開頁面，作為補充。
- 授權欄位幾乎都是「未查到」：貼文本身通常不標授權，使用前請看各自 repo 的 LICENSE。

## 授權
本 repo 的文字為整理者原創，採 CC BY 4.0（署名：WOWSCLY）。
資料整理自公開貼文，版權歸原作者，有問題可請求移除。
"""
(root/"README.md").write_text(readme, encoding="utf-8")
print(len(E))
