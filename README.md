# web-effects-radar

用原創程式重做的網頁視覺效果示意版，程式在 [`demos/`](demos/)。動圖是示意版，不是原作畫面。文字與程式採 CC BY 4.0。資料整理自公開貼文，版權歸原作者，有問題可請求移除。

## 1. 字元粒子拼出形狀

![字元粒子拼成鯨魚](assets/char-whale.gif)
![字元粒子拼成漩渦](assets/char-vortex.gif)
![字元粒子拼成資料庫](assets/char-database.gif)

上千個字元從亂飛的位置飛入，拼成鯨魚、漩渦或資料庫，停一下再散開。

原理：每個字元有起點、目標點與延遲，位置 = 起點 + (目標 − 起點) × ease(進度)。目標點由幾何產生（鯨魚是遮罩取樣，漩渦是螺旋臂，資料庫是三層橢圓與直線）。

```
用 Python + Pillow 做一個 GIF：900 個等寬字元從隨機位置飛入，拼成鯨魚剪影。
每個粒子有起點、目標點、延遲，用 smoothstep 緩動，停留後散開並循環。目標點用程式畫的遮罩取樣，不要用外部圖片。
```

出處：[Pradeep Kapoor](https://x.com/pradeepXkapoor/status/2127874867366449265)

## 2. 滑鼠移過顯露墨線稿

![滑鼠移過顯露墨線稿](assets/ink-hover.gif)

游標經過的地方，彩色插圖滲出墨線稿；離開後退回彩色。

原理：兩層對齊的圖（彩色、墨線稿）。遮罩是沿游標累加、再慢慢衰減的高斯斑點，加上噪點做出墨暈邊緣。輸出 = 彩色 × (1 − 遮罩) + 墨線稿 × 遮罩。

```
做一個單一 index.html：兩張同尺寸對齊的圖疊在一起，滑鼠位置用柔邊 alpha 遮罩（高斯斑點加噪點）露出墨線稿，移開後緩慢退回。觸控用點擊，並提供鍵盤切換。
```

出處：[MengTo](https://www.threads.com/@mengto/post/Dgc18SDBekQ)、[@____pambudi](https://x.com/____pambudi/status/2113240717963518171)

## 3. 墨線山水捲動繪製

![墨線山水捲動繪製](assets/ink-landscape.gif)

插圖先被筆觸畫出墨線，再讓淡彩暈染進來。

原理：先算一張「筆刷抵達時間」圖（數道帶噪點邊緣的寬筆觸）。進度 p 增加時，墨線層用 p、彩色層用延遲的 p；還沒畫到的地方保持紙色。

```
做一個單一 HTML：同一張插圖有墨線稿與彩色兩層。用 5 道橫向寬筆觸（邊緣加噪點）當抵達時間圖，進入視窗時先露出墨線，再露出淡彩，播完即停。
```

出處：[MengTo](https://www.threads.com/@mengto/post/Dgc18SDBekQ)

## 4. 分層視差

![分層視差](assets/parallax.gif)

天空、遠山、近山、前景樹木以不同比例位移，產生景深。

原理：位移 = 指標（或捲動）偏移 × 層深係數，遠層小、近層大。每層畫得比畫面寬，才不會位移時露邊。

```
做一個單一 HTML：4 層透明圖（遠山、中山、近山、前景樹）疊在一起，滑鼠水平位置乘上 0.15、0.35、0.7、1.2 做 translateX，每層比畫面寬 120px。
```

出處：[@happycapyai](https://x.com/happycapyai/status/2100194873529991441)

## 5. ASCII 捲動動畫

![ASCII 捲動動畫](assets/ascii-scroll.gif)

捲動到哪，場景就播放到哪（這裡是日出），整個畫面由字元組成。

原理：每個字元格取一個亮度，對應到字元階梯 `' .:-=+*#%@'`。場景時間等於捲動進度，用 lerp 平滑，往上捲會倒放。

```
做一個單一 HTML：全螢幕 canvas，依亮度把畫面畫成等寬字元（階梯 ' .:-=+*#%@'）。時間綁捲動進度，用 lerp(0.08) 平滑，往上捲倒放。
```

出處：[Pats-ASCII-Scroll](https://github.com/Patonchain/Pats-ASCII-Scroll)、[@srbh_here](https://x.com/srbh_here/status/2116093591831667135)

## 6. ASCII 極光夜景

![ASCII 極光夜景](assets/ascii-aurora.gif)

用字元畫出極光與雪山，游標一動極光就跟著扭。

原理：極光是數條正弦帶，相位隨時間與游標偏移；山脊是一維高度函數。亮度對應字元階梯，色相由綠到紫。純 2D，不用 WebGL。

```
用純 HTML5 Canvas 與原生 JS（不用 WebGL 或函式庫）做 ASCII 夜景：極光是多條正弦帶，游標靠近時相位被扭曲；山脊用高度函數；點擊出流星。
```

出處：[@sunset_evm](https://x.com/sunset_evm/status/2126327374140641315)

## 7. 文字粒子＋指標推開

![文字粒子推開](assets/text-particle-repel.gif)

一個字被拆成上千個點，游標靠近就被推開，離開後彈回。

原理：把文字畫到隱藏畫布，每隔幾像素取樣成目標點。粒子受回位彈簧力與游標半徑內的推力，速度乘 0.85 阻尼。

```
做一個單一 index.html：把文字畫到離屏 canvas，用 getImageData 每 3 px 取樣。粒子用彈簧回位（加速度 = 0.06 × 位移），游標 70px 內向外推，速度乘 0.85。
```

出處：[dotmatter](https://github.com/Tresnanda/dotmatter)

## 索引

| # | 效果 | 作者 | 出處 | 狀態 |
|---|---|---|---|---|
| 01 | [程式碼字元拼成鯨魚與教堂的 40 秒影片（SOURCE）](effects/01-char-code-film-source.md) | Pradeep Kapoor | [連結](https://x.com/pradeepXkapoor/status/2127874867366449265) | [已實作](#1-字元粒子拼出形狀) |
| 02 | [墨線山水捲動繪製（animate-ink-landscapes）](effects/02-ink-landscape-scroll-reveal.md) | mengto | [連結](https://www.threads.com/@mengto/post/Dgc18SDBekQ) | [已實作](#3-墨線山水捲動繪製) |
| 03 | [滑鼠移過顯露墨線稿（reveal-ink-on-hover）](effects/03-ink-on-hover-reveal.md) | mengto | [連結](https://www.threads.com/@mengto/post/Dgc18SDBekQ) | [已實作](#2-滑鼠移過顯露墨線稿) |
| 04 | [捲動拖動影片時間（影片倒帶式首頁）](effects/04-scroll-scrubbed-rewind-video.md) | mengto | [連結](https://www.threads.com/@mengto/post/DfpZdcMn37H/then-the-landing-page-one-prompt-to-claude-code-one-index-html-no-libraries-a/) | 待實作 |
| 05 | [瀏覽器即時寫程式的 ASCII 遊樂場 v2.0](effects/05-ascii-playground.md) | @andreasgysin | [連結](https://x.com/andreasgysin/status/2124343681201152078) | 待實作 |
| 06 | [ASCII 軌跡＋文字 shader＋碎形玻璃](effects/06-ascii-trail-fractal-glass.md) | @esazzam | [連結](https://x.com/esazzam/status/2104497065631842570) | 待實作 |
| 07 | [ASCII 天空元件（程序雲＋抖動漸層＋指標擾動）](effects/07-ascii-sky-glsl.md) | @Mannan_k2005 | [連結](https://x.com/Mannan_k2005/status/2127762219639402674) | 待實作 |
| 08 | [純文字 <pre> 的 ASCII 3D 場景（不用 canvas 或 WebGL）](effects/08-css-ascii-pre-quake.md) | @jcfortunatti | [連結](https://x.com/jcfortunatti/status/2096265857739428068) | 待實作 |
| 09 | [ASCII 極光雪山（純 Canvas＋原生 JS）](effects/09-ascii-aurora-peaks.md) | @sunset_evm | [連結](https://x.com/sunset_evm/status/2126327374140641315) | [已實作](#6-ascii-極光夜景) |
| 10 | [靜態肖像變成互動 ASCII 遊樂場（六種模式）](effects/10-ascii-portrait-playground.md) | @sonuv_dev | [連結](https://x.com/sonuv_dev/status/2126656628292505653) | 待實作 |
| 11 | [ASCII 肖像＋捲動從夜到黎明的天空](effects/11-ascii-portrait-scroll-sky.md) | @AnzalAbidi | [連結](https://x.com/AnzalAbidi/status/2095886849902575665) | 待實作 |
| 12 | [一張照片變 3D ASCII 影片（深度圖＋ASCII shader）](effects/12-photo-to-3d-ascii-video.md) | @Bajanpunkw | [連結](https://x.com/Bajanpunkw/status/2121008035598631143) | 待實作 |
| 13 | [把蘋果音樂動畫改成 ASCII 版（WebGL）](effects/13-ascii-apple-music-twist.md) | @MarceloDesignX | [連結](https://x.com/MarceloDesignX/status/2115305411809026239) | 待實作 |
| 14 | [字型轉 SVG 逐字繪出＋WebGL ASCII 抖動＋繩索物理](effects/14-glyph-svg-typewriter-ascii-dither.md) | @rluijtenant | [連結](https://x.com/rluijtenant/status/2115440449708281955) | 待實作 |
| 15 | [影片即時轉 ASCII（亮度採樣字元階梯）](effects/15-video-ascii-shader-60fps.md) | @srbh_here | [連結](https://x.com/srbh_here/status/2116093591831667135) | 待實作 |
| 16 | [墨水暈開的滑鼠懸停效果（作品集網站）](effects/16-ink-bleed-hover.md) | @____pambudi | [連結](https://x.com/____pambudi/status/2113240717963518171) | 待實作 |
| 17 | [荷蘭油畫風捲動網站（每段一個場景）](effects/17-dutch-oil-painting-scroll-site.md) | @himanshubuildss | [連結](https://x.com/himanshubuildss/status/2114611197572202754) | 待實作 |
| 18 | [Astro＋GSAP 的捲動像素轉場與圖片揭示](effects/18-astro-gsap-pixel-transition.md) | @codrops | [連結](https://x.com/codrops/status/2108591154279166073) | 待實作 |
| 19 | [HOUSE OF YELLOW：以動態為品牌的 GSAP 介面](effects/19-house-of-yellow-gsap.md) | @codrops | [連結](https://x.com/codrops/status/2100241749931135068) | 待實作 |
| 20 | [分層圖＋捲動視差與遮擋轉場](effects/20-layered-assets-parallax-occlusion.md) | @happycapyai | [連結](https://x.com/happycapyai/status/2100194873529991441) | [已實作](#4-分層視差) |
| 21 | [晶片 3D 首頁＋即時合成音效（Web Audio）](effects/21-chip-landing-web-audio.md) | @SammmAing | [連結](https://x.com/SammmAing/status/2105453590584205498) | 待實作 |
| 22 | [3D 迷因幣主題樂園網站（R3F＋GSAP ScrollTrigger）](effects/22-banana-land-r3f-scroll.md) | @Funshox01 | [連結](https://x.com/Funshox01/status/2126947060842733778) | 待實作 |
| 23 | [一件貨物從卡車到船、飛機、火車的捲動 3D 範本](effects/23-scroll-3d-logistics-template.md) | @EdokStudio | [連結](https://x.com/EdokStudio/status/2112521823233712639) | 待實作 |
| 24 | [Claude Code 寫出的單一 HTML 3D 場景（技能包）](effects/24-html-3d-scenes-claude-code.md) | @aifindr | [連結](https://x.com/aifindr/status/2123189844759511329) | 待實作 |
| 25 | [9 萬粒子 WebGL 隨捲動與滑鼠變形](effects/25-particle-scrolly-90000.md) | @himanshubuildss | [連結](https://x.com/himanshubuildss/status/2097155985756598402) | 待實作 |
| 26 | [水墨地球：滑鼠攪動的 WebGL 水墨地圖（台灣浮現）](effects/26-ink-earth-webgl-fluid.md) | Paul Kuo 郭曜郎 | [連結](https://paulkuo.tw/articles/ink-earth-claude-fable/) | 待實作 |
| 27 | [Pats-ASCII-Scroll：捲動驅動的 WebGL2 ASCII 影片視差](effects/27-ascii-scroll-video-parallax-skill.md) | Patonchain | [連結](https://github.com/Patonchain/Pats-ASCII-Scroll) | [已實作](#5-ascii-捲動動畫) |
| 28 | [dotmatter：圖片／文字變成會被游標推開的粒子場](effects/28-dotmatter-particle-field.md) | Tresnanda | [連結](https://github.com/Tresnanda/dotmatter) | [已實作](#7-文字粒子指標推開) |
| 29 | [ASCII 景深小世界（tilt-shift ASCII diorama）](effects/29-ascii-diorama-tiltshift.md) | JDhruv14 | [連結](https://skillsf.com/skills/jdhruv14/ascii-diorama) | 待實作 |
