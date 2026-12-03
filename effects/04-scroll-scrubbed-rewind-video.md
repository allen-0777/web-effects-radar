# 04｜捲動拖動影片時間（影片倒帶式首頁）

- **效果名稱**：捲動拖動影片時間（影片倒帶式首頁）
- **出處連結**：https://www.threads.com/@mengto/post/DfpZdcMn37H/then-the-landing-page-one-prompt-to-claude-code-one-index-html-no-libraries-a/
- **來源類型**：Threads
- **作者**：mengto（MengTo）
- **日期**：頁面顯示『2d』相對時間，絕對日期未查到

## 效果描述
一整段很高的區塊裡放全螢幕黏住的影片，捲動進度對應影片時間（由尾到頭倒帶），旁邊章節與時鐘跟著變。

## 用到的技術
- **已證實**：貼文原文：單一 index.html、不用函式庫、sticky 全螢幕影片、捲動進度對應影片時間；訣竅是影片每 4 格一個關鍵影格（keyframe）讓拖動順。完整 prompt 在貼文附的下載裡。
- **推測**：用 video.currentTime 隨捲動設定，屬常見做法，作者沒逐項說明。

## 作者有沒有公開 prompt 或原始碼
貼文說完整 prompt 在下載裡，連結我未讀取到（頁面文字未列出）。

## 授權狀況
未查到

## 我們能不能重現與難度
可重現，難度：低到中。影片要用 ffmpeg 重新編碼（密集關鍵影格）。

## 手機效能風險
中：行動瀏覽器對 currentTime 連續跳動的解碼負擔高，iOS 尤其要實測；影片檔大。
