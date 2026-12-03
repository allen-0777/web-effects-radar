# -*- coding: utf-8 -*-
# 每筆：id, slug, name, url, author, date(UTC ISO 或文字), desc, confirmed, inferred, code, lic, repro, mobile, src(X/Threads/網路)
NA = "未查到"
E = []
def add(**k): E.append(k)

add(id=1, slug="char-code-film-source", src="X", name="程式碼字元拼成鯨魚與教堂的 40 秒影片（SOURCE）",
 url="https://x.com/pradeepXkapoor/status/2127874867366449265", author="Pradeep Kapoor（@pradeepXkapoor）", date="2026-12-01T21:17:57Z",
 desc="整支畫面都由程式碼文字字元組成，字元當發光粒子，拼出 3D 鯨魚、動物、抽象圖形與哥德式教堂，鏡頭推拉旋轉，最後回到編輯器畫面。是影片，不是網頁。",
 confirmed="作者說用 Claude Code + Opus 5.5、主要是 Python、沒用外部 repo；後續貼出的 prompt 寫明 1080×1350、30fps、20–40k 個自由粒子、逐字元 3D 位置與景深、原創配樂（合成）。",
 inferred="粒子由 Python 逐幀算出後輸出成影片（prompt 寫 render 1,200 frames on a CPU，指向離線算圖，不是即時網頁）。",
 code="有公開 prompt：作者於 2026-12-03 07:49（台北時間）在同串貼出主工作階段交給子代理的完整 prompt（https://x.com/pradeepXkapoor/status/2128275298449830304）。重點：離線算出約 1,200 幀（prompt 寫在 CPU 上渲染），不是即時網頁。本頁只放連結與重點，不複製 prompt 全文。原始碼：未查到。",
 lic="未查到（貼文未標授權；prompt 是否可再用未說明，本 repo 不複製其全文）",
 repro="可做縮小版：改成網頁即時的『字元粒子』會比離線影片簡單。難度：影片版高，網頁縮小版中。",
 mobile="影片版不適用（是影片）；若改即時網頁，2 萬以上粒子在手機偏高，需降到數千並用 canvas/WebGL 批次繪製。")

add(id=2, slug="ink-landscape-scroll-reveal", src="Threads", name="墨線山水捲動繪製（animate-ink-landscapes）",
 url="https://www.threads.com/@mengto/post/Dgc18SDBekQ", author="mengto（MengTo）", date="Threads 頁面只顯示『14h』相對時間，絕對日期未查到",
 desc="插畫背景先露出墨線輪廓，再讓淡彩暈染進來，像用毛筆分幾道筆觸畫出來；進入視窗時播放一次，或可綁定捲動。",
 confirmed="貼文說用 Seedream 5.0 Pro 做設計參考、5.5 做透明 PNG 圖層，並公開 SKILL.md。SKILL.md 寫明：用事先算好的『筆刷抵達時間』遮罩、先線稿後淡彩、支援 reduced motion、完成後丟掉遮罩保持銳利。",
 inferred="遮罩實作細節（canvas 或 CSS mask）以 demo 為準，我沒有逐行驗證。",
 code="有：SKILL.md 與 demo 在 https://github.com/MengTo/Skills/blob/main/agent-skills/web-design/animate-ink-landscapes/SKILL.md",
 lic="未查到（我沒有讀到該 repo 的 LICENSE，使用前請自行確認）",
 repro="可重現。需要『線稿＋彩圖』兩張對齊的圖與一張筆刷遮罩。難度：中。",
 mobile="低到中：只動一塊區域且播完即停；注意兩張大圖的記憶體。")

add(id=3, slug="ink-on-hover-reveal", src="Threads", name="滑鼠移過顯露墨線稿（reveal-ink-on-hover）",
 url="https://www.threads.com/@mengto/post/Dgc18SDBekQ", author="mengto（MengTo）", date="同上，絕對日期未查到",
 desc="一個物件有彩色版與墨線稿版，滑鼠所在位置用柔邊遮罩像墨水滲進紙一樣露出線稿；移開後退回。觸控以點擊代替，鍵盤有切換鈕。",
 confirmed="SKILL.md 寫明：兩層疊在同一個 frame、彩色與線稿同尺寸同透明邊界、柔邊 alpha 遮罩隨指標緩動、觸控不攔截捲動、提供鍵盤替代、reduced motion 直接顯示最終狀態；貼文說透明 PNG 用 Seedream 5.5 產生。",
 inferred="無。",
 code="有：https://github.com/MengTo/Skills/blob/main/agent-skills/web-design/reveal-ink-on-hover/SKILL.md",
 lic="未查到", repro="可重現，難度：低到中，關鍵是兩張完全對齊的圖。",
 mobile="低：單一遮罩；注意不要在 touchmove 攔截捲動。")

add(id=4, slug="scroll-scrubbed-rewind-video", src="Threads", name="捲動拖動影片時間（影片倒帶式首頁）",
 url="https://www.threads.com/@mengto/post/DfpZdcMn37H/then-the-landing-page-one-prompt-to-claude-code-one-index-html-no-libraries-a/", author="mengto（MengTo）", date="頁面顯示『2d』相對時間，絕對日期未查到",
 desc="一整段很高的區塊裡放全螢幕黏住的影片，捲動進度對應影片時間（由尾到頭倒帶），旁邊章節與時鐘跟著變。",
 confirmed="貼文原文：單一 index.html、不用函式庫、sticky 全螢幕影片、捲動進度對應影片時間；訣竅是影片每 4 格一個關鍵影格（keyframe）讓拖動順。完整 prompt 在貼文附的下載裡。",
 inferred="用 video.currentTime 隨捲動設定，屬常見做法，作者沒逐項說明。",
 code="貼文說完整 prompt 在下載裡，連結我未讀取到（頁面文字未列出）。", lic="未查到",
 repro="可重現，難度：低到中。影片要用 ffmpeg 重新編碼（密集關鍵影格）。",
 mobile="中：行動瀏覽器對 currentTime 連續跳動的解碼負擔高，iOS 尤其要實測；影片檔大。")

add(id=5, slug="ascii-playground", src="X", name="瀏覽器即時寫程式的 ASCII 遊樂場 v2.0",
 url="https://x.com/andreasgysin/status/2124343681201152078", author="@andreasgysin", date="2026-11-22T03:26:16Z",
 desc="在瀏覽器裡即時寫程式、每個字元格一個函式（類似 fragment shader 的寫法），可用固定網址分享，內附 40 多個範例。",
 confirmed="貼文說明：免帳號、一格一函式、可永久連結分享、40+ 範例、新增 console、支援 AI 代理即時 vibe coding。",
 inferred="渲染方式（canvas 或 DOM）未說明。", code="貼文內有連結，我未開啟站點；原始碼是否公開：未查到。", lic="未查到",
 repro="可自做簡化版：每格跑一個 (x,y,t)→字元的函式。難度：中。",
 mobile="中：每幀要對每個字元格跑函式，格數多時耗電；需限制格數。")

add(id=6, slug="ascii-trail-fractal-glass", src="X", name="ASCII 軌跡＋文字 shader＋碎形玻璃",
 url="https://x.com/esazzam/status/2104497065631842570", author="@esazzam", date="2026-09-28",
 desc="滑鼠軌跡以 ASCII 字元呈現，疊上文字 shader 與碎形玻璃折射效果。",
 confirmed="貼文標籤：WebGL、Shaders、ASCII；說明是『組合』ASCII 軌跡、文字 shader 與碎形玻璃。",
 inferred="多 pass 的 WebGL 後製（推測）。", code="貼文有連結，未開啟；原始碼：未查到。", lic="未查到",
 repro="可重現，需要 shader 經驗。難度：高。", mobile="高：多個全螢幕 shader pass。")

add(id=7, slug="ascii-sky-glsl", src="X", name="ASCII 天空元件（程序雲＋抖動漸層＋指標擾動）",
 url="https://x.com/Mannan_k2005/status/2127762219639402674", author="@Mannan_k2005", date="2026-12-01",
 desc="用自訂 GLSL 產生程序雲與抖動天空漸層，再經字元階梯（ASCII glyph ramp）顯示，滑鼠會擾動雲，並有即時參數面板。",
 confirmed="貼文：custom GLSL shaders、procedural clouds、dithered sky gradients、pointer turbulence、live ASCII glyph ramp、real-time shader controls。",
 inferred="無。", code="貼文有線上 demo 連結，未開啟；原始碼：未查到。", lic="未查到",
 repro="可重現。難度：中到高（GLSL）。", mobile="中到高：全螢幕 fragment shader，建議降解析度。")

add(id=8, slug="css-ascii-pre-quake", src="X", name="純文字 <pre> 的 ASCII 3D 場景（不用 canvas 或 WebGL）",
 url="https://x.com/jcfortunatti/status/2096265857739428068", author="@jcfortunatti", date="2026-09-05",
 desc="把 cssQuake 改成 ASCII 版，整個場景是一串文字放在 <pre> 裡。",
 confirmed="貼文：fork cssQuake、場景以文字字串呈現在 <pre> 內，沒有 canvas 或 WebGL。",
 inferred="每幀改寫整段文字，字元數多時 DOM 重排成本高（推測）。", code="貼文有連結，未開啟；原始碼：未查到（fork 自 cssQuake，授權依原專案，未查）。", lic="未查到",
 repro="可做小尺寸版本。難度：中。", mobile="中：頻繁改寫大段文字。")

add(id=9, slug="ascii-aurora-peaks", src="X", name="ASCII 極光雪山（純 Canvas＋原生 JS）",
 url="https://x.com/sunset_evm/status/2126327374140641315", author="@sunset_evm", date="2026-11-27",
 desc="互動式高山夜景，滑鼠扭動極光、點擊出流星，數字鍵 1–4 切換四種配色。",
 confirmed="貼文：plain HTML5 Canvas + vanilla JS、沒有 WebGL 和函式庫、操作方式如上、由 Gemini 4 Neon 製作。貼文附 demo 與 Code 連結。",
 inferred="無。", code="貼文說有 Code 連結（短網址）；授權與內容我未開啟，未查到。", lic="未查到",
 repro="可重現，難度：低到中。純 2D canvas，最適合當我們的入門範例。", mobile="低到中。")

add(id=10, slug="ascii-portrait-playground", src="X", name="靜態肖像變成互動 ASCII 遊樂場（六種模式）",
 url="https://x.com/sonuv_dev/status/2126656628292505653", author="@sonuv_dev", date="2026-11-28",
 desc="一張肖像轉成 ASCII，有六種即時視覺模式、彈簧物理的滑鼠互動、彩色震波、片假名下落（解碼雨）與孔版印刷紙質感。",
 confirmed="貼文：由 Gemini 4 Neon 產生，全部跑在純 2D Canvas、單一檔案內；列出六模式、spring-physics、chromatic shockwave、katakana decode rain、risograph paper effects。約 43.6 萬次曝光、215 讚（抓取當下）。",
 inferred="無。", code="貼文有連結，未開啟；是否公開原始碼：未查到。", lic="未查到",
 repro="可重現，難度：中。2D canvas 即可。", mobile="中：每幀重繪大量字元，要降取樣。")

add(id=11, slug="ascii-portrait-scroll-sky", src="X", name="ASCII 肖像＋捲動從夜到黎明的天空",
 url="https://x.com/AnzalAbidi/status/2095886849902575665", author="@AnzalAbidi", date="2026-09-04",
 desc="個人網站首屏的肖像以 canvas 字元渲染，捲動時天空由夜轉黎明，連網站圖示（favicon）也同步變化。",
 confirmed="貼文：raw WebGL2 + 一些 GSAP、不用 three.js；標籤 #ClaudeAI。",
 inferred="無。", code="貼文有網站連結，未開啟；原始碼：未查到。", lic="未查到",
 repro="可重現，難度：中。", mobile="中：WebGL2 全螢幕；favicon 動態更新要節流。")

add(id=12, slug="photo-to-3d-ascii-video", src="X", name="一張照片變 3D ASCII 影片（深度圖＋ASCII shader）",
 url="https://x.com/Bajanpunkw/status/2121008035598631143", author="@Bajanpunkw", date="2026-11-12",
 desc="由照片估出深度圖，重建成 3D 場景，鏡頭穿過去（櫻花樹滑過、富士山不動、花瓣在前景落下），每一幀再過 ASCII shader。",
 confirmed="貼文：用 Claude Code；Claude 取出深度圖、重建 3D 場景、每幀跑 ASCII shader、鏡頭實際移動。",
 inferred="深度估計用哪個模型：未查到。", code="貼文有連結，我未開啟；未查到。", lic="未查到",
 repro="可重現，難度：高（要深度模型與離線渲染）。", mobile="輸出是影片時無問題；即時版高。")

add(id=13, slug="ascii-apple-music-twist", src="X", name="把蘋果音樂動畫改成 ASCII 版（WebGL）",
 url="https://x.com/MarceloDesignX/status/2115305411809026239", author="@MarceloDesignX", date="2026-10-28",
 desc="模仿蘋果新音樂動畫的動態，再轉成 ASCII 呈現。",
 confirmed="貼文：Apple's new Music animation 的 ASCII 版，All WebGL。", inferred="無。",
 code="貼文有連結，未開啟；未查到。", lic="未查到（涉及模仿他人動畫，商用需留意）", repro="可重現同類做法，難度：中到高。", mobile="中到高。")

add(id=14, slug="glyph-svg-typewriter-ascii-dither", src="X", name="字型轉 SVG 逐字繪出＋WebGL ASCII 抖動＋繩索物理",
 url="https://x.com/rluijtenant/status/2115440449708281955", author="@rluijtenant（與其他協作者）", date="2026-10-28",
 desc="新專案預覽：文字用字型解析成 SVG 逐字形描繪出現；整個 3D 場景再套 ASCII＋抖動 pass；每枚硬幣各有一條物理模擬的繩子。",
 confirmed="貼文列出：fonts parsed to SVG for glyph-by-glyph typewriter reveals、WebGL ASCII + dither pass on the full 3D scene、physics-driven strings。",
 inferred="無。", code="未查到。", lic="未查到", repro="可重現各別部分：逐字形描邊難度中，物理繩索高。", mobile="高：全場景後製加物理。")

add(id=15, slug="video-ascii-shader-60fps", src="X", name="影片即時轉 ASCII（亮度採樣字元階梯）",
 url="https://x.com/srbh_here/status/2116093591831667135", author="@srbh_here", date="2026-10-30",
 desc="在瀏覽器即時把影片畫面依亮度轉成等寬字元密度階梯，作者稱 60fps。",
 confirmed="貼文：real-time pixel to ASCII video shader、samples video canvas luminance、monospace ASCII density ramp、60fps。",
 inferred="無。", code="貼文有連結；未查到。", lic="未查到", repro="可重現，難度：低到中（經典做法）。", mobile="中：影片解碼加每幀重繪。")

add(id=16, slug="ink-bleed-hover", src="X", name="墨水暈開的滑鼠懸停效果（作品集網站）",
 url="https://x.com/____pambudi/status/2113240717963518171", author="@____pambudi", date="2026-10-22",
 desc="作品集網站上，滑鼠經過時墨水暈開的效果（貼文為進行中的作品）。",
 confirmed="貼文只說是『ink bleed hover effect』，用在新的作品集網站（wip）。", inferred="多半是 canvas 或 SVG 濾鏡（純推測，未證實）。",
 code="未查到。", lic="未查到", repro="可重現，難度：中。可參考 MengTo 的 reveal-ink-on-hover。", mobile="中。")

add(id=17, slug="dutch-oil-painting-scroll-site", src="X", name="荷蘭油畫風捲動網站（每段一個場景）",
 url="https://x.com/himanshubuildss/status/2114611197572202754", author="@himanshubuildss", date="2026-10-26",
 desc="捲動式網站，每個區段是一幅新場景（燭光房間、一牆李子、手剝開一顆），像荷蘭油畫。",
 confirmed="貼文：scroll-driven、場景如上；稱 prompt 放在作者自己的網站（該站販售 prompt，我未開啟）。", inferred="技術未說明。",
 code="prompt 在作者站（可能付費，我未查）。", lic="未查到", repro="可重現風格：先用圖像模型出場景，再做捲動切換。難度：中。", mobile="中。")

add(id=18, slug="astro-gsap-pixel-transition", src="X", name="Astro＋GSAP 的捲動像素轉場與圖片揭示",
 url="https://x.com/codrops/status/2108591154279166073", author="@codrops（教學作者 Kaisei Sadatoki）", date="2026-10-09",
 desc="極簡建築事務所首頁，捲動驅動的像素格轉場與圖片揭示。",
 confirmed="貼文：Astro 與 GSAP、scroll-driven pixel transitions、image reveals；附 Codrops 教學文章連結。", inferred="無。",
 code="教學文章有程式碼（Codrops）；本次未開啟，授權未查到。", lic="未查到", repro="可重現，有教學可跟。難度：中。", mobile="中：像素格轉場層數多時注意效能。")

add(id=19, slug="house-of-yellow-gsap", src="X", name="HOUSE OF YELLOW：以動態為品牌的 GSAP 介面",
 url="https://x.com/codrops/status/2100241749931135068", author="@codrops（Ronald De Groot、Mees Verberne）", date="2026-09-16",
 desc="快速、好玩、持續動態的捲動式網站，連播放鈕都有自己的編舞動畫。",
 confirmed="貼文：scroll-driven、GSAP powered；附 https://tympanus.net/codrops/2026/09/16/house-of-yellow/ 。", inferred="無。",
 code="文章是案例介紹，是否附程式碼：未查到。", lic="未查到", repro="僅能學習概念；難度：高（整體編舞）。", mobile="中到高。")

add(id=20, slug="layered-assets-parallax-occlusion", src="X", name="分層圖＋捲動視差與遮擋轉場",
 url="https://x.com/happycapyai/status/2100194873529991441", author="@happycapyai", date="2026-09-16",
 desc="先用圖像模型產生場景與分層素材，再讓前後層隨捲動視差、遮擋與轉場，像走進畫裡。",
 confirmed="貼文：用 GPT-Image-2.5 產生場景與分層素材，再由 GPT-6 Astra 做 scroll-driven parallax、occlusion、transitions。",
 inferred="無。", code="未查到（為產品模板）。", lic="未查到", repro="可重現，與我們『分層插圖＋視差』方向一致。難度：中。", mobile="中：圖層多時要壓縮。")

add(id=21, slug="chip-landing-web-audio", src="X", name="晶片 3D 首頁＋即時合成音效（Web Audio）",
 url="https://x.com/SammmAing/status/2105453590584205498", author="@SammmAing", date="2026-10-01",
 desc="3D 晶片首頁，所有音效都由瀏覽器 Web Audio 即時產生，沒有音檔；晶片用 Blender 依真實封裝尺寸建模。",
 confirmed="貼文：Opus 5.5 製作、Web Audio 即時音效、無音檔、Blender 建模；附 github.io 線上 demo。", inferred="無。",
 code="demo 在 GitHub Pages；是否公開 repo：未查到。", lic="未查到", repro="可重現，難度：高（3D 建模加音效）。", mobile="中到高：3D 模型加音訊，記得需使用者互動後才能播音。")

add(id=22, slug="banana-land-r3f-scroll", src="X", name="3D 迷因幣主題樂園網站（R3F＋GSAP ScrollTrigger）",
 url="https://x.com/Funshox01/status/2126947060842733778", author="@Funshox01", date="2026-11-29",
 desc="捲動驅動的 3D 網站，整座主題樂園可探索。",
 confirmed="貼文：Astra 6、React、Three.js、React Three Fiber、GSAP ScrollTrigger、Vite。", inferred="無。",
 code="未查到。", lic="未查到", repro="可重現同類，難度：高。", mobile="高：整個 3D 場景。")

add(id=23, slug="scroll-3d-logistics-template", src="X", name="一件貨物從卡車到船、飛機、火車的捲動 3D 範本",
 url="https://x.com/EdokStudio/status/2112521823233712639", author="@EdokStudio", date="2026-10-20",
 desc="捲動時跟著一件貨物穿過 3D 世界，依序是卡車、船、飛機、火車。",
 confirmed="貼文：Next.js、three.js、GSAP；demo 在第一則留言。", inferred="無。", code="未查到（為出售的範本，可能付費）。", lic="未查到",
 repro="可重現概念，難度：高。", mobile="高。")

add(id=24, slug="html-3d-scenes-claude-code", src="X", name="Claude Code 寫出的單一 HTML 3D 場景（技能包）",
 url="https://x.com/aifindr/status/2123189844759511329", author="@aifindr", date="2026-11-18",
 desc="影片中每個場景都是一個 HTML 檔，貼文並列出多個免費 skills（例如平面圖照片轉可走動 3D）。",
 confirmed="貼文說每個場景是 Claude Code 寫的單一 HTML；列出多個 skills。", inferred="無。",
 code="貼文說連結在下方，我未逐一開啟；未查到。", lic="未查到", repro="可重現。難度：中。", mobile="視場景而定，未評估。")

add(id=25, slug="particle-scrolly-90000", src="X", name="9 萬粒子 WebGL 隨捲動與滑鼠變形",
 url="https://x.com/himanshubuildss/status/2097155985756598402", author="@himanshubuildss", date="2026-09-08",
 desc="即時 WebGL 粒子層隨捲動與滑鼠變形。",
 confirmed="貼文自述：Claude Code、React/Next.js、零影片檔；粒子數 9 萬為作者說法，我沒有驗證。", inferred="無。",
 code="未查到（可能導向作者販售的 prompt）。", lic="未查到", repro="可重現，難度：中到高。", mobile="高：9 萬粒子在手機要大幅降量。")

add(id=26, slug="ink-earth-webgl-fluid", src="網路（作者個人網站）", name="水墨地球：滑鼠攪動的 WebGL 水墨地圖（台灣浮現）",
 url="https://paulkuo.tw/articles/ink-earth-claude-fable/", author="Paul Kuo 郭曜郎", date="2026-06-12",
 desc="和紙質感的世界地圖，滑鼠攪動墨水、陸地邊界被捲進漩渦、放手後回沉；約 15 秒後褪成淡墨並浮現台灣，旁邊蓋一方朱紅印章。",
 confirmed="作者文章：WebGL 流體模擬（Navier-Stokes）、和紙紋理與墨色地圖為程式生成的 Canvas 紋理、單一檔案零外部依賴、輪廓使用 Natural Earth 海岸線；程式全由 Claude Fable 5 產生。",
 inferred="無。", code="網站即作品（paulkuo.tw）；原始碼是否公開：未查到。對話過程文章有寫，但 prompt 全文：未查到。", lic="未查到",
 repro="可重現，難度：高（流體模擬）。可用較便宜的『墨暈遮罩』替代。", mobile="高：流體模擬要降解析度。")

add(id=27, slug="ascii-scroll-video-parallax-skill", src="網路（GitHub）", name="Pats-ASCII-Scroll：捲動驅動的 WebGL2 ASCII 影片視差",
 url="https://github.com/Patonchain/Pats-ASCII-Scroll", author="Patonchain", date="2026-02-24（repo 建立）",
 desc="影片播放進度綁定捲動位置，向下正放、向上倒放，WebGL2 shader 把每格亮度對應到字元，暗部透明，浮在頁面上。",
 confirmed="README：Claude Code skill；用 Nanobanana 產圖、Veo 3.1 轉影片；8 種字元集；參數 SCROLL_HEIGHT、LERP_FACTOR 等；需 GEMINI_API_KEY（有手動模式）。",
 inferred="無。", code="有（GitHub repo）。", lic="MIT（README 與 repo 標示）",
 repro="可直接當參考。難度：中。注意 API 會花錢，我們可改用自有影片。", mobile="中到高：全螢幕 WebGL2＋影片。")

add(id=28, slug="dotmatter-particle-field", src="網路（GitHub）", name="dotmatter：圖片／文字變成會被游標推開的粒子場",
 url="https://github.com/Tresnanda/dotmatter", author="Tresnanda", date="未查到",
 desc="十種效果（粒子、抖動、半色調、ASCII、LED、縫線…）共用一套 WebGL2 粒子模擬：游標推開粒子、帶彈簧回彈；可隨捲動由散到聚，並尊重 reduced motion。",
 confirmed="README 與 llms.txt：@dotmatter/react、需 React 19、WebGL2、MIT、scrollReveal 與 DotMatterText。",
 inferred="無。", code="有（GitHub repo）。", lic="MIT",
 repro="可直接使用或參考。我們自己的頭貼粒子可借其互動概念。難度：低。", mobile="中：README 稱螢幕外會暫停渲染，仍需實測。")

add(id=29, slug="ascii-diorama-tiltshift", src="網路（技能目錄）", name="ASCII 景深小世界（tilt-shift ASCII diorama）",
 url="https://skillsf.com/skills/jdhruv14/ascii-diorama", author="JDhruv14（技能目錄 SkillsF 收錄）", date="2026-11-02（目錄顯示建立日期）",
 desc="用 Three.js 把一座密集的小 3D 世界畫成彩色等寬字元，從高處俯視，上下緣像移軸攝影般模糊，可循環播放。",
 confirmed="技能目錄頁文字：Three.js、移軸模糊、草用 / | \\ 筆劃、水用 ~ 等；提供 scene 範本與 serve 腳本。",
 inferred="無。", code="有（技能 repo，經目錄頁連結）。", lic="未查到",
 repro="可參考。難度：高（要自建 3D 場景）。", mobile="高。")

add(id=30, slug="our-avatar-char-particles", src="WOWSCLY 自製", name="WOWSCLY 字元頭貼粒子（自製 demo，僅說明）",
 url="（本機專案，無公開連結）", author="WOWSCLY", date="2026-12-03",
 desc="把頭貼取樣成字元粒子：每個字元用原圖該點的 RGB，旋入組裝；滑鼠靠近散開再彈回；特寫與半身兩種題材。",
 confirmed="自製：2D canvas、無外部 CDN、手機（寬度小於 600px）只畫 60% 字元、系統開『減少動態』時顯示靜態組好畫面、可輸出單檔 HTML。",
 inferred="無。", code="自有，未公開；本 repo 不放頭貼圖檔與原始 demo。", lic="自有（本 repo 不含）",
 repro="已完成。難度：已做。", mobile="低到中：已做降量與 reduced motion。")

# ---- 第二輪新增 ----
add(id=31, slug="css-scroll-globe", src="X", name="捲動驅動的 3D 地球（兩軸 CSS scroll-driven animation）",
 url="https://x.com/jh3yy/status/2116321049851908266", author="@jh3yy", date="2026-10-31T00:07:12Z",
 desc="用兩個方向的捲動轉動一顆 3D 地球，『最常用』的項目排在赤道上。",
 confirmed="貼文：two-axis CSS scroll-driven animation 轉動 3D 地球。後續貼文（https://x.com/jh3yy/status/2117701538126962767）說：隱形捲動區驅動旋轉，只建構並顯示球的正面。",
 inferred="無。", code="貼文附連結（短網址）未開啟；原始碼：未查到。", lic="未查到",
 repro="可重現概念，難度：中。", mobile="中：球面元素多時要只建構正面。")
add(id=32, slug="magnetic-button", src="X", name="磁吸按鈕（按鈕與文字分別朝游標偏移）",
 url="https://x.com/kodzadev/status/2125952737741345028", author="@kodzadev", date="2026-11-26T14:00:05Z",
 desc="按鈕朝游標傾斜，文字偏移更多，之後彈回；點擊範圍跟著移動，不會躲開點擊。",
 confirmed="貼文：純 HTML、CSS、JS，零依賴；為其 1000 個小元件系列的第 34 個。", inferred="無。",
 code="貼文附連結（短網址）未開啟。", lic="未查到", repro="可重現，難度：低。", mobile="低；觸控裝置應停用。")
add(id=33, slug="css-3d-tilt-button", src="X", name="純 CSS 的游標位置 3D 傾斜按鈕（:has() 感應格）",
 url="https://x.com/elalemanyo/status/2119892883364835420", author="@elalemanyo", date="2026-11-09T20:40:23Z",
 desc="用 CSS 重做 Remotion 網站的 3D 按鈕 hover：游標在哪格，按鈕就往哪個方向傾斜。",
 confirmed="貼文：不用 JS；36 個隱形格子配合 :has() 判斷游標位置，@property 讓傾斜角動畫化。", inferred="無。",
 code="貼文附連結未開啟。", lic="未查到", repro="可重現，難度：中。", mobile="低到中。")
add(id=34, slug="gsap-glitch-text", src="X", name="GSAP 故障文字（錯位圖層、hover 加強）",
 url="https://x.com/fygura_studio/status/2119527736217845985", author="@fygura_studio", date="2026-11-08T20:29:25Z",
 desc="文字以錯位圖層做故障效果，hover 時更強，點擊換下一句。",
 confirmed="貼文：free GSAP glitch text effect、React／Next.js、單一檔案、進場帶狀掃過、偏移圖層不會停。", inferred="無。",
 code="貼文說程式碼在其網站（未開啟）。", lic="未查到", repro="可重現，難度：低。", mobile="低。")
add(id=35, slug="cursor-follow-fading-shape", src="Threads", name="游標跟隨、慢慢變透明的圖形",
 url="https://www.threads.com/@yuchirabbit/post/DUCevgwE-0d", author="yuchirabbit", date="2026-01-27（Threads 頁面顯示 01/27/26）",
 desc="游標移動時，圖形跟著游標並慢慢變透明，不用點擊。",
 confirmed="貼文原文只有：『請移動游標跟隨慢慢變透明的圖形，滑鼠不用點就像影片跟著那個圖移動』。",
 inferred="多半是逐格生成並漸隱的圖形（推測，貼文未說明技術）。", code="未查到（頁面只讀到文字）。", lic="未查到",
 repro="可重現，難度：低。", mobile="低。")
add(id=36, slug="text-wake-distortion", src="X", name="飛行物尾焰直接扭曲標題文字（概念首屏）",
 url="https://x.com/sundyme/status/2127792604372979958", author="@sundyme（介紹 @kaolti 的設計）", date="2026-12-01T15:51:04Z",
 desc="返回艙飛過，尾焰直接作用在標題文字上，比單純的太空背景動畫更能一眼看出公司在做什麼。",
 confirmed="貼文（簡體中文）：為某太空公司概念首屏，尾焰作用在標題文字上。", inferred="技術未說明。",
 code="未查到。", lic="未查到", repro="可做簡化版（位移取樣），難度：中。", mobile="中。")
add(id=37, slug="scroll-driven-text-reveal", src="X", name="捲動逐字亮起（animation-timeline: view()）",
 url="https://x.com/gkurttech/status/2122638812736029133", author="@gkurttech", date="2026-11-17T10:31:44Z",
 desc="用 CSS 的 view() 讓動畫進度由元素在視窗中的位置決定，進入時開始、離開時結束。",
 confirmed="貼文為 CSS 小技巧：view() 搭配 animation-timeline；同系列另有 scroll() 與 animation-range 的貼文。", inferred="逐字亮起是常見應用，非該貼文示範。",
 code="貼文附連結未開啟。", lic="未查到", repro="可重現，難度：低。需 @supports 退路。", mobile="低。")
add(id=38, slug="css-3d-nested-layers-scroll", src="X", name="不用 canvas 的 3D CSS 巢狀旋轉層（捲動驅動）",
 url="https://x.com/BalintFerenczy/status/2116147301823688781", author="@BalintFerenczy", date="2026-10-30T12:36:47Z",
 desc="一疊巢狀旋轉的圖層，用捲動驅動動畫，再加一個遮罩做淡出。",
 confirmed="貼文：3D CSS transforms、nested rotated layers、scroll-driven animation、one mask for the fade。", inferred="無。",
 code="貼文附連結未開啟。", lic="未查到", repro="可重現，難度：中。", mobile="中。")
add(id=39, slug="view-transitions-page", src="X", name="原生 View Transitions API 的頁面轉場",
 url="https://x.com/sardor201316/status/2101656285196292336", author="@sardor201316", date="2026-09-20T12:54:39Z",
 desc="用純 CSS 與原生 View Transitions API 做平滑的換頁轉場。",
 confirmed="貼文：pure CSS、native View Transitions API、不用重量級 JS 框架。", inferred="無。", code="未查到。", lic="未查到",
 repro="可重現，難度：低到中。", mobile="低。")
add(id=40, slug="motion-library-collection", src="網路（Threads 討論整理成的收藏站）", name="Motion Library：327 種網頁動態效果收藏",
 url="https://free.com.tw/motion-library/", author="Hannah（整理者；介紹文為 free.com.tw）", date="2026-10（介紹文寫收錄至 10 月底）",
 desc="依元件、時機、情境分類的網頁動效圖庫，每個效果附可複製的 AI 提示詞。",
 confirmed="介紹文：327 種（CSS 194、GSAP 119、Canvas 14）；站方註明預覽是示意重製、僅供個人參考學習；來源含 Threads 貼文。", inferred="無。",
 code="只有提示詞，沒有原始碼。", lic="站方標示僅供個人參考學習；商用需自行確認原作者授權", repro="可當靈感庫，不需重現。", mobile="不適用。")
add(id=41, slug="dot-matrix-hover-reveal", src="網路（作品集網站）", name="HAOQI.DESIGN：點陣解碼 hover 揭示＋捲動速度彎折圖片",
 url="https://tokenfly.club/en/products/haoqidesign", author="Haoqi Wen（介紹頁為 tokenfly.club）", date="2026-08（介紹頁寫 2026 年 8 月獲獎）",
 desc="滑過專案圖片時，從中心擴散的點陣解碼效果露出第二張圖；捲動速度讓圖片像紙一樣彎折。",
 confirmed="介紹頁：Next.js、React、Lenis、Three.js／R3F；作者在 Codrops 有拆解文章。", inferred="無。", code="未查到。", lic="未查到",
 repro="可重現概念，難度：高。", mobile="高。")
add(id=42, slug="webgl-scroll-distortion", src="網路（Awwwards）", name="Studio DOT：WebGL 捲動扭曲與拖曳扭曲",
 url="https://www.awwwards.com/sites/studio-dot-2", author="Studio DOT 團隊", date="2025-06-11（Awwwards 榮譽提名）",
 desc="捲動與拖曳時，圖片產生 WebGL 扭曲，另有網域捲動器與按鈕 hover 動畫。",
 confirmed="Awwwards 頁面列出的元素：Webgl scroll distortion、Domain Scroller、Button hover。", inferred="無。", code="未查到。", lic="未查到",
 repro="可重現概念，難度：高。", mobile="高。")
add(id=43, slug="two-layer-cursor-follower", src="網路（日文教學）", name="雙層游標追隨（小點先到、外輪慢慢追、hover 變形）",
 url="https://codequest.work/gsap-threejs-mouse-stalker/", author="CodeQuest.work", date="未查到",
 desc="小點用短延遲、外輪用長延遲追游標，形成慣性差；懸停連結時變形，按鈕可磁吸。",
 confirmed="教學頁：gsap.quickTo、duration 與 ease 的建議值、pointer-events:none。", inferred="無。", code="教學內附範例碼（本 repo 未使用）。", lic="未查到",
 repro="可重現，難度：低。", mobile="低；觸控應停用。")

# ---- 第三輪新增 ----
add(id=44, slug="gear-chain-scroll", src="X", name="Motion Pieces 033 Drivetrain：捲動轉動齒輪與鏈條並切換內容",
 url="https://x.com/TONASY99/status/2114643234903454121", author="@TONASY99（とな）", date="2026-10-26T09:00:10Z",
 desc="用齒輪與鏈條做網站演出，捲動時鏈條轉動，內容跟著切換。",
 confirmed="貼文（日文）：自主制作 Motion Pieces 033；WebGL／Three.js／TypeScript；附線上展示頁 https://motion-pieces.pages.dev/drivetrain/（未開啟）。", inferred="無。",
 code="未查到。", lic="未查到", repro="可重現概念，難度：高（3D 模型與同步）。", mobile="高。")
add(id=45, slug="dos-a-dos-menu-book", src="X", name="背靠背（dos-à-dos）菜單書翻轉互動",
 url="https://x.com/nono_ai_archive/status/2126247158265319757", author="@nono_ai_archive", date="2026-11-27T09:30:00Z",
 desc="一本兩面都是封面的菜單書，翻轉後換到另一面，適合咖啡廳與餐廳的網頁菜單。",
 confirmed="貼文（韓文）：用 GPT 做的菜單書互動，套用 dos-à-dos 裝幀；附 91 秒影片（未下載）。", inferred="無。", code="未查到。", lic="未查到",
 repro="可重現，難度：中。", mobile="中。")
add(id=46, slug="named-glitch-effects-54", src="X", name="54 種有名稱的故障／影像特效，直接套在自己的照片上",
 url="https://x.com/grokcodex/status/2122355560473641375", author="@grokcodex", date="2026-11-16T15:46:11Z",
 desc="把 54 種常見的故障與影像特效附上名稱，即時套在使用者上傳的照片。",
 confirmed="貼文（韓文＋英文）：54 named effects、live on your photo；#creativecoding #webgl；附連結（未開啟）。", inferred="無。", code="未查到。", lic="未查到",
 repro="可逐個重現，難度：中。", mobile="中。")

add(id=47, slug="swarm-page-build", src="Threads", name="游標群組由上而下組裝頁面（瀏覽器套件 Swarm Rebuild）",
 url="https://www.threads.com/@93.70.21/post/Dgekw9QGHdP", author="@93.70.21", date="2026-12-03（Threads 頁面顯示相對時間 9m，抓取時約 15:34 Asia/Taipei）",
 desc="多個彩色箭頭游標像設計工具的指標，由上而下把個人網站的區塊組裝出來。",
 confirmed="貼文原文：『發現一個很可愛的瀏覽器套件，看著自己開發的網站被套件自動假裝設計的感覺很舒壓』。影片可見游標飛到空白位置、畫出選取框，再出現標題、圖片與卡片；底部列有數量與進度。套件名稱為 Swarm Rebuild（Chrome 線上應用程式商店）。",
 inferred="內容是頁面上的 HTML 區塊，套件在上面做覆蓋動畫（依影片觀察，未讀套件原始碼）。",
 code="未查到（未開啟套件原始碼）。", lic="未查到",
 repro="可重現概念，難度：中。本 repo 的動圖是原創示意，沒有使用該影片或套件的畫面或程式。", mobile="中；示範為自動播放，不必靠觸控。")

add(id=48, slug="maple-fall-bloom", src="作者本人公開 repo", name="飄落楓葉與光暈（楓葉季）",
 url="https://github.com/allen-0777/three2blender", author="作者本人", date="未查到",
 desc="夜晚的樹林裡，程式畫出的楓葉粒子一邊旋轉、擺動一邊落下，亮的葉子帶有柔和光暈。",
 confirmed="作者本人的作品『楓葉季』：用 three.js 做的 3D 楓樹林，含飄落楓葉與後期光暈。公開原始碼在上述連結。",
 inferred="無。",
 code="原作有公開原始碼；本 repo 的動圖是原創示意，沒有使用原作的圖、模型、貼圖或程式。",
 lic="作者本人作品，未另附授權",
 repro="可重現概念，難度：中。", mobile="中。")
