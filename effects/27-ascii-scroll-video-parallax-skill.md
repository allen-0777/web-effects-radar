# 27｜Pats-ASCII-Scroll：捲動驅動的 WebGL2 ASCII 影片視差

- **效果名稱**：Pats-ASCII-Scroll：捲動驅動的 WebGL2 ASCII 影片視差
- **出處連結**：https://github.com/Patonchain/Pats-ASCII-Scroll
- **來源類型**：網路（GitHub）
- **作者**：Patonchain
- **日期**：2026-02-24（repo 建立）

## 效果描述
影片播放進度綁定捲動位置，向下正放、向上倒放，WebGL2 shader 把每格亮度對應到字元，暗部透明，浮在頁面上。

## 用到的技術
- **已證實**：README：Claude Code skill；用 Nanobanana 產圖、Veo 3.1 轉影片；8 種字元集；參數 SCROLL_HEIGHT、LERP_FACTOR 等；需 GEMINI_API_KEY（有手動模式）。
- **推測**：無。

## 作者有沒有公開 prompt 或原始碼
有（GitHub repo）。

## 授權狀況
MIT（README 與 repo 標示）

## 我們能不能重現與難度
可直接當參考。難度：中。注意 API 會花錢，我們可改用自有影片。

## 手機效能風險
中到高：全螢幕 WebGL2＋影片。
