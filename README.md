# web-effects-radar：網頁視覺效果巡禮（第一輪）

整理 X 與 Threads 上的網頁視覺效果貼文（字元／ASCII 粒子、墨水懸停、視差、捲動動畫、WebGL 等），只放連結與原創簡述。

- 查證日期：2026-12-03（台北時間），一次性第一輪，不排程。
- 共 30 筆，每筆一個檔案放在 `effects/`；通用做法見 [docs/how-to-reproduce-with-claude.md](docs/how-to-reproduce-with-claude.md)。
- 不搬運他人的影片、圖片或程式碼。查不到的一律寫「未查到」。
- 「已證實」只代表作者或原頁面明說；「推測」是我們的判斷。
- 難度與手機風險是我們的評估，不是原作者說法。

| # | 效果 | 來源 | 作者 | 有公開 prompt／碼 | 能否重現（摘要） |
|---|---|---|---|---|---|
| 01 | [程式碼字元拼成鯨魚與教堂的 40 秒影片（SOURCE）](effects/01-char-code-film-source.md) | X | Pradeep Kapoor | 有 | 可做縮小版：改成網頁即時的『字元粒子』會比離線影片簡單 |
| 02 | [墨線山水捲動繪製（animate-ink-landscapes）](effects/02-ink-landscape-scroll-reveal.md) | Threads | mengto | 有 | 可重現 |
| 03 | [滑鼠移過顯露墨線稿（reveal-ink-on-hover）](effects/03-ink-on-hover-reveal.md) | Threads | mengto | 有 | 可重現，難度：低到中，關鍵是兩張完全對齊的圖 |
| 04 | [捲動拖動影片時間（影片倒帶式首頁）](effects/04-scroll-scrubbed-rewind-video.md) | Threads | mengto | 未查到／部分 | 可重現，難度：低到中 |
| 05 | [瀏覽器即時寫程式的 ASCII 遊樂場 v2.0](effects/05-ascii-playground.md) | X | @andreasgysin | 未查到／部分 | 可自做簡化版：每格跑一個 (x,y,t)→字元的函式 |
| 06 | [ASCII 軌跡＋文字 shader＋碎形玻璃](effects/06-ascii-trail-fractal-glass.md) | X | @esazzam | 未查到／部分 | 可重現，需要 shader 經驗 |
| 07 | [ASCII 天空元件（程序雲＋抖動漸層＋指標擾動）](effects/07-ascii-sky-glsl.md) | X | @Mannan_k2005 | 未查到／部分 | 可重現 |
| 08 | [純文字 <pre> 的 ASCII 3D 場景（不用 canvas 或 WebGL）](effects/08-css-ascii-pre-quake.md) | X | @jcfortunatti | 未查到／部分 | 可做小尺寸版本 |
| 09 | [ASCII 極光雪山（純 Canvas＋原生 JS）](effects/09-ascii-aurora-peaks.md) | X | @sunset_evm | 未查到／部分 | 可重現，難度：低到中 |
| 10 | [靜態肖像變成互動 ASCII 遊樂場（六種模式）](effects/10-ascii-portrait-playground.md) | X | @sonuv_dev | 未查到／部分 | 可重現，難度：中 |
| 11 | [ASCII 肖像＋捲動從夜到黎明的天空](effects/11-ascii-portrait-scroll-sky.md) | X | @AnzalAbidi | 未查到／部分 | 可重現，難度：中 |
| 12 | [一張照片變 3D ASCII 影片（深度圖＋ASCII shader）](effects/12-photo-to-3d-ascii-video.md) | X | @Bajanpunkw | 未查到／部分 | 可重現，難度：高（要深度模型與離線渲染） |
| 13 | [把蘋果音樂動畫改成 ASCII 版（WebGL）](effects/13-ascii-apple-music-twist.md) | X | @MarceloDesignX | 未查到／部分 | 可重現同類做法，難度：中到高 |
| 14 | [字型轉 SVG 逐字繪出＋WebGL ASCII 抖動＋繩索物理](effects/14-glyph-svg-typewriter-ascii-dither.md) | X | @rluijtenant | 未查到／部分 | 可重現各別部分：逐字形描邊難度中，物理繩索高 |
| 15 | [影片即時轉 ASCII（亮度採樣字元階梯）](effects/15-video-ascii-shader-60fps.md) | X | @srbh_here | 未查到／部分 | 可重現，難度：低到中（經典做法） |
| 16 | [墨水暈開的滑鼠懸停效果（作品集網站）](effects/16-ink-bleed-hover.md) | X | @____pambudi | 未查到／部分 | 可重現，難度：中 |
| 17 | [荷蘭油畫風捲動網站（每段一個場景）](effects/17-dutch-oil-painting-scroll-site.md) | X | @himanshubuildss | 未查到／部分 | 可重現風格：先用圖像模型出場景，再做捲動切換 |
| 18 | [Astro＋GSAP 的捲動像素轉場與圖片揭示](effects/18-astro-gsap-pixel-transition.md) | X | @codrops | 未查到／部分 | 可重現，有教學可跟 |
| 19 | [HOUSE OF YELLOW：以動態為品牌的 GSAP 介面](effects/19-house-of-yellow-gsap.md) | X | @codrops | 未查到／部分 | 僅能學習概念；難度：高（整體編舞） |
| 20 | [分層圖＋捲動視差與遮擋轉場](effects/20-layered-assets-parallax-occlusion.md) | X | @happycapyai | 未查到／部分 | 可重現，與我們『分層插圖＋視差』方向一致 |
| 21 | [晶片 3D 首頁＋即時合成音效（Web Audio）](effects/21-chip-landing-web-audio.md) | X | @SammmAing | 未查到／部分 | 可重現，難度：高（3D 建模加音效） |
| 22 | [3D 迷因幣主題樂園網站（R3F＋GSAP ScrollTrigger）](effects/22-banana-land-r3f-scroll.md) | X | @Funshox01 | 未查到／部分 | 可重現同類，難度：高 |
| 23 | [一件貨物從卡車到船、飛機、火車的捲動 3D 範本](effects/23-scroll-3d-logistics-template.md) | X | @EdokStudio | 未查到／部分 | 可重現概念，難度：高 |
| 24 | [Claude Code 寫出的單一 HTML 3D 場景（技能包）](effects/24-html-3d-scenes-claude-code.md) | X | @aifindr | 未查到／部分 | 可重現 |
| 25 | [9 萬粒子 WebGL 隨捲動與滑鼠變形](effects/25-particle-scrolly-90000.md) | X | @himanshubuildss | 未查到／部分 | 可重現，難度：中到高 |
| 26 | [水墨地球：滑鼠攪動的 WebGL 水墨地圖（台灣浮現）](effects/26-ink-earth-webgl-fluid.md) | 網路（作者個人網站） | Paul Kuo 郭曜郎 | 未查到／部分 | 可重現，難度：高（流體模擬） |
| 27 | [Pats-ASCII-Scroll：捲動驅動的 WebGL2 ASCII 影片視差](effects/27-ascii-scroll-video-parallax-skill.md) | 網路（GitHub） | Patonchain | 有 | 可直接當參考 |
| 28 | [dotmatter：圖片／文字變成會被游標推開的粒子場](effects/28-dotmatter-particle-field.md) | 網路（GitHub） | Tresnanda | 有 | 可直接使用或參考 |
| 29 | [ASCII 景深小世界（tilt-shift ASCII diorama）](effects/29-ascii-diorama-tiltshift.md) | 網路（技能目錄） | JDhruv14 | 有 | 可參考 |
| 30 | [WOWSCLY 字元頭貼粒子（自製 demo，僅說明）](effects/30-our-avatar-char-particles.md) | WOWSCLY 自製 | WOWSCLY | 有 | 已完成 |

## 範圍與限制
- X：用搜尋（英文與繁中查詢）取樣，未窮盡；繁中 X 貼文的符合結果很少，這輪幾乎都是英文。
- Threads：只讀到少數公開貼文；多數貼文需要登入或瀏覽器才能完整讀取，詳見 STATUS 的未讀清單（不在 repo 內）。
- 第 26–29 筆不是 X／Threads 貼文，是搜尋時發現的相關公開頁面，作為補充。
- 授權欄位幾乎都是「未查到」：貼文本身通常不標授權，使用前請看各自 repo 的 LICENSE。

## 授權
本 repo 的文字為整理者原創，採 CC BY 4.0（署名：WOWSCLY）。
資料整理自公開貼文，版權歸原作者，有問題可請求移除。
