# 08｜純文字 <pre> 的 ASCII 3D 場景（不用 canvas 或 WebGL）

- **效果名稱**：純文字 <pre> 的 ASCII 3D 場景（不用 canvas 或 WebGL）
- **出處連結**：https://x.com/jcfortunatti/status/2096265857739428068
- **來源類型**：X
- **作者**：@jcfortunatti
- **日期**：2026-09-05（X 時間戳的 UTC 日期，台北時間可能差一天）

## 效果描述
把 cssQuake 改成 ASCII 版，整個場景是一串文字放在 <pre> 裡。

## 用到的技術
- **已證實**：貼文：fork cssQuake、場景以文字字串呈現在 <pre> 內，沒有 canvas 或 WebGL。
- **推測**：每幀改寫整段文字，字元數多時 DOM 重排成本高（推測）。

## 作者有沒有公開 prompt 或原始碼
貼文有連結，未開啟；原始碼：未查到（fork 自 cssQuake，授權依原專案，未查）。

## 授權狀況
未查到

## 我們能不能重現與難度
可做小尺寸版本。難度：中。

## 手機效能風險
中：頻繁改寫大段文字。
