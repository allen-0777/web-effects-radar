# 03｜滑鼠移過顯露墨線稿（reveal-ink-on-hover）

- **效果名稱**：滑鼠移過顯露墨線稿（reveal-ink-on-hover）
- **出處連結**：https://www.threads.com/@mengto/post/Dgc18SDBekQ
- **來源類型**：Threads
- **作者**：mengto（MengTo）
- **日期**：同上，絕對日期未查到

## 效果描述
一個物件有彩色版與墨線稿版，滑鼠所在位置用柔邊遮罩像墨水滲進紙一樣露出線稿；移開後退回。觸控以點擊代替，鍵盤有切換鈕。

## 用到的技術
- **已證實**（作者或原頁面明說）：SKILL.md 寫明：兩層疊在同一個 frame、彩色與線稿同尺寸同透明邊界、柔邊 alpha 遮罩隨指標緩動、觸控不攔截捲動、提供鍵盤替代、reduced motion 直接顯示最終狀態；貼文說透明 PNG 用 Seedream 5.5 產生。
- **推測**（我的判斷，未證實）：無。

## 作者有沒有公開 prompt 或原始碼
有：https://github.com/MengTo/Skills/blob/main/agent-skills/web-design/reveal-ink-on-hover/SKILL.md

## 授權狀況
未查到

## 我們能不能重現與難度
可重現，難度：低到中，關鍵是兩張完全對齊的圖。

## 手機效能風險
低：單一遮罩；注意不要在 touchmove 攔截捲動。

---
本頁只有連結與原創簡述，未搬運他人影片、圖片或程式碼。查證日期：2026-12-03（台北時間）。
