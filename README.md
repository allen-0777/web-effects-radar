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

## 8. 捲動驅動的 3D 地球

![捲動驅動的 3D 地球](assets/css-globe-scroll.gif)

水平與垂直捲動分別轉動一顆點組成的地球，只畫朝向前方的半球。

原理：球面點旋轉（偏航 = 水平捲動、俯仰 = 垂直捲動）後做透視縮放，z < 0 的點不畫；赤道上的點放大。

```
做一個單一 HTML：用 CSS scroll-driven animation，隱形捲動區的兩軸捲動分別驅動 3D 球的 rotateY 與 rotateX，只建構朝前的半球，赤道上的項目放大。
```

出處：[@jh3yy](https://x.com/jh3yy/status/2116321049851908266)

## 9. 磁吸按鈕

![磁吸按鈕](assets/magnetic-button.gif)

游標靠近時，按鈕朝游標偏移、文字偏移更多，離開後彈回。

原理：距離小於半徑時，目標偏移 = (游標 − 中心) × 強度；按鈕與文字用不同強度，用 lerp 追目標，離開後目標歸零。

```
做一個單一 HTML 的磁吸按鈕：游標進入 150px 內，按鈕往游標偏移 35%，文字偏移更多，離開後彈回；點擊範圍跟著按鈕，觸控裝置停用。
```

出處：[@kodzadev](https://x.com/kodzadev/status/2125952737741345028)

## 10. 游標驅動的 3D 傾斜卡片

![3D 傾斜卡片](assets/tilt-card.gif)

游標在 3×3 感應格的哪一格，卡片就往哪個方向傾斜。

原理：游標偏移對應傾斜角，卡片四個角點做透視投影；角度用 lerp 平滑。純 CSS 做法是用隱形格子配 `:has()` 判斷位置，再用 `@property` 讓角度動畫化。

```
用純 CSS（不用 JS）做 3D 傾斜卡片：9 個隱形感應格，用 :has() 判斷游標在哪格，@property 動畫化 rotateX/rotateY，加 perspective。
```

出處：[@elalemanyo](https://x.com/elalemanyo/status/2119892883364835420)

## 11. 故障文字

![故障文字](assets/glitch-text.gif)

文字隨機爆發出 RGB 錯位與切片位移，然後歸位。

原理：爆發期間 R、B 通道往相反方向平移，隨機挑幾條水平切片左右位移，疊掃描線；強度隨時間衰減。

```
用 GSAP 做故障文字：三個錯位圖層（紅、藍、白），進場用帶狀遮罩掃過，hover 時偏移加大，點擊換下一句。支援 reduced motion。
```

出處：[@fygura_studio](https://x.com/fygura_studio/status/2119527736217845985)

## 12. 游標跟隨漸隱圖形

![游標跟隨漸隱圖形](assets/cursor-trail-fade.gif)

游標一動，就拖出一串慢慢變大、變透明的圖形，不用點擊。

原理：每一格在游標位置生成圖形並記下出生時間；圖形隨年齡變大、變淡，壽命到了移除。

```
做一個單一 HTML：游標移動時每格生成一個菱形外框，14 格內放大並淡出後移除。觸控裝置停用，支援 reduced motion。
```

出處：[yuchirabbit（Threads）](https://www.threads.com/@yuchirabbit/post/DUCevgwE-0d)

## 13. 尾焰扭曲標題文字

![尾焰扭曲標題文字](assets/text-flame-distort.gif)

物體飛過標題，身後的文字被熱浪扭曲並染上暖色。

原理：在尾焰區域（物體後方一段距離內）把每個像素的取樣 y 加上 sin 波偏移，偏移量隨離物體距離衰減；同區域顏色往橘色混合。

```
做一個單一 HTML：大標題用 canvas 繪製，一個小物體從左飛到右；物體身後 220px 內，標題像素的取樣 y 加上 sin 位移並漸變成橘色。
```

出處：[@sundyme](https://x.com/sundyme/status/2127792604372979958)

## 14. 捲動逐字亮起

![捲動逐字亮起](assets/scroll-text-reveal.gif)

捲到哪，文字就亮到哪；往回捲會再變暗。

原理：捲動進度對應「已讀到第幾個字」，每個字的亮度 = clamp((進度 × 字數 − 字序) / 軟邊寬)。純 CSS 可用 `animation-timeline: view()` 與 `animation-range`。

```
用純 CSS 做捲動逐字亮起：把每個字包成 span，animation-timeline: view()，animation-range 讓字依序從暗變亮；用 @supports 包起來，不支援時直接顯示亮的文字。
```

出處：[@gkurttech](https://x.com/gkurttech/status/2122638812736029133)

## 15. 巢狀 3D 旋轉層

![巢狀 3D 旋轉層](assets/nested-layers-scroll.gif)

一疊巢狀方框隨捲動逐層旋轉，遠處淡出。

原理：每層旋轉角 = 捲動進度 × 層序 × 係數，透視投影；亮度依深度遞減，等於一個淡出遮罩。

```
用純 CSS 做：十幾層巢狀方框，用 scroll-driven animation 讓每層 rotate 依序遞增，transform-style: preserve-3d，加一個 mask 淡出遠處。
```

出處：[@BalintFerenczy](https://x.com/BalintFerenczy/status/2116147301823688781)

## 16. View Transitions 換頁轉場

![View Transitions 換頁轉場](assets/view-transition.gif)

列表卡片放大成詳情頁標題區，其餘內容淡入淡出。

原理：新舊頁面各拍快照；相同 view-transition-name 的元素在兩張快照間插值位置與尺寸，其餘交叉淡化。

```
用原生 View Transitions API 做換頁轉場：給卡片與詳情標題相同的 view-transition-name，document.startViewTransition 包住 DOM 切換，不支援時直接切換。
```

出處：[@sardor201316](https://x.com/sardor201316/status/2101656285196292336)

## 17. 點陣解碼 hover 揭示

![點陣解碼 hover 揭示](assets/dot-matrix-reveal.gif)

滑過圖片時，從中心擴散的點陣解碼露出第二張圖。

原理：畫面切成格；每格距離加隨機抖動，半徑掃過時邊緣先出現縮放的圓點，之後整格換成圖 B。

```
用 canvas 或 WebGL 做點陣 hover 揭示：圖 A 上疊圖 B，格子 10px，從游標處擴散，邊緣格以圓點大小漸變，離開時反向。
```

出處：[HAOQI.DESIGN 介紹頁](https://tokenfly.club/en/products/haoqidesign)

## 18. 捲動扭曲圖片

![捲動扭曲圖片](assets/scroll-distortion.gif)

捲動越快，圖片越彎、色差越大，停下後回正。

原理：捲動速度平滑後當作 uniform；每列位移 = 速度 × sin(位置)，R、B 通道朝相反方向多位移。

```
用 Three.js 或 OGL 做捲動扭曲：把圖貼在平面上，fragment shader 依平滑後的捲動速度彎曲並分離 RGB，停止捲動後衰減回零。
```

出處：[Studio DOT（Awwwards）](https://www.awwwards.com/sites/studio-dot-2)

## 19. 雙層游標追隨

![雙層游標追隨](assets/two-layer-cursor.gif)

小點幾乎即時、外輪較慢，停在連結上時外輪變形包住連結。

原理：每格 pos += (目標 − pos) × 係數，點 0.6、輪 0.14（等同 gsap.quickTo 短／長 duration）；hover 時輪的目標改成連結矩形。

```
用 GSAP quickTo 做雙層游標：小點 duration 0.1、外輪 0.5，外輪 pointer-events:none；hover 連結時外輪變成包住連結的圓角框。觸控裝置停用。
```

出處：[CodeQuest.work 教學](https://codequest.work/gsap-threejs-mouse-stalker/)

## 20. 齒輪鏈條捲動

![齒輪鏈條捲動](assets/gear-chain-scroll.gif)

捲動時兩個齒輪與環繞的鏈條轉動，內容章節跟著切換。

原理：捲動進度決定齒輪角度與鏈節沿環形路徑的偏移；章節 = floor(進度 × 章數)。

```
用 Three.js 或 SVG 做捲動演出：兩個齒輪與一圈鏈節，捲動進度驅動旋轉與鏈節偏移，進度過 1/3、2/3 時切換章節文字。
```

出處：[@TONASY99](https://x.com/TONASY99/status/2114643234903454121)

## 21. 背靠背翻書

![背靠背翻書](assets/dos-a-dos-book.gif)

一本兩面都是封面的書，翻轉 180 度後換到另一面。

原理：書沿垂直軸旋轉 θ，寬度 = cosθ × 原寬、近側略高做透視；過 90 度後改畫另一面封面。

```
用 CSS 3D 做背靠背菜單書：兩個封面背對背，點擊時 rotateY(180deg)，perspective 800px，backface-visibility: hidden，兩面各是一份菜單。
```

出處：[@nono_ai_archive](https://x.com/nono_ai_archive/status/2126247158265319757)

## 22. 游標群組逐塊組裝頁面

![游標群組逐塊組裝頁面](assets/swarm-page-build.gif)

多個帶名牌的彩色游標，把虛構網站的區塊由上而下組裝出來。這是我們的原創示意，不是套件畫面。

原理：每個區塊依序經過游標飛入、畫出帶尺寸標籤的選取框、再揭示內容；頁面自動捲動，讓正在組裝的區塊留在視窗中段。底部列顯示建造者數量與完成進度。

```
做一個單一 HTML：空白的虛構個人網站，由十來個帶名牌的彩色箭頭游標由上而下組裝。游標沿曲線飛到區塊，畫出藍色選取框與像素尺寸，然後真實 HTML 內容出現、框消失。頁面自動捲動讓正在組裝的區塊留在中間。底部列顯示建造者數量、區塊進度、預覽模式與速度。內容要虛構，不要用真實人物或品牌。
```

出處：[@93.70.21（Threads）](https://www.threads.com/@93.70.21/post/Dgekw9QGHdP)

## 23. 飄落楓葉與光暈

![飄落楓葉與光暈](assets/maple-fall-bloom.gif)

秋天的楓葉一邊旋轉、擺動一邊落下，亮的葉子帶有柔和光暈。這是我們的原創示意，不是原作畫面。

原理：每片葉子有位置、下落速度、旋轉與左右擺動；先畫在暗背景上，把偏亮的像素做高斯模糊後再加回畫面，形成光暈。葉子形狀用多邊形畫出。

```
做一個單一 HTML：用 canvas 或 three.js 畫夜晚裡飄落的楓葉粒子，每片有漂移與旋轉，顏色從黃到紅。把亮的部分模糊後疊回畫面做 bloom。葉子形狀用程式畫，不要用別人的貼圖或模型。
```

出處：[Allen 自己的作品『楓葉季』](https://github.com/allen-0777/three2blender)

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
| 31 | [捲動驅動的 3D 地球（兩軸 CSS scroll-driven animation）](effects/31-css-scroll-globe.md) | @jh3yy | [連結](https://x.com/jh3yy/status/2116321049851908266) | [已實作](#8-捲動驅動的-3d-地球) |
| 32 | [磁吸按鈕（按鈕與文字分別朝游標偏移）](effects/32-magnetic-button.md) | @kodzadev | [連結](https://x.com/kodzadev/status/2125952737741345028) | [已實作](#9-磁吸按鈕) |
| 33 | [純 CSS 的游標位置 3D 傾斜按鈕（:has() 感應格）](effects/33-css-3d-tilt-button.md) | @elalemanyo | [連結](https://x.com/elalemanyo/status/2119892883364835420) | [已實作](#10-游標驅動的-3d-傾斜卡片) |
| 34 | [GSAP 故障文字（錯位圖層、hover 加強）](effects/34-gsap-glitch-text.md) | @fygura_studio | [連結](https://x.com/fygura_studio/status/2119527736217845985) | [已實作](#11-故障文字) |
| 35 | [游標跟隨、慢慢變透明的圖形](effects/35-cursor-follow-fading-shape.md) | yuchirabbit | [連結](https://www.threads.com/@yuchirabbit/post/DUCevgwE-0d) | [已實作](#12-游標跟隨漸隱圖形) |
| 36 | [飛行物尾焰直接扭曲標題文字（概念首屏）](effects/36-text-wake-distortion.md) | @sundyme | [連結](https://x.com/sundyme/status/2127792604372979958) | [已實作](#13-尾焰扭曲標題文字) |
| 37 | [捲動逐字亮起（animation-timeline: view()）](effects/37-scroll-driven-text-reveal.md) | @gkurttech | [連結](https://x.com/gkurttech/status/2122638812736029133) | [已實作](#14-捲動逐字亮起) |
| 38 | [不用 canvas 的 3D CSS 巢狀旋轉層（捲動驅動）](effects/38-css-3d-nested-layers-scroll.md) | @BalintFerenczy | [連結](https://x.com/BalintFerenczy/status/2116147301823688781) | [已實作](#15-巢狀-3d-旋轉層) |
| 39 | [原生 View Transitions API 的頁面轉場](effects/39-view-transitions-page.md) | @sardor201316 | [連結](https://x.com/sardor201316/status/2101656285196292336) | [已實作](#16-view-transitions-換頁轉場) |
| 40 | [Motion Library：327 種網頁動態效果收藏](effects/40-motion-library-collection.md) | Hannah | [連結](https://free.com.tw/motion-library/) | 待實作 |
| 41 | [HAOQI.DESIGN：點陣解碼 hover 揭示＋捲動速度彎折圖片](effects/41-dot-matrix-hover-reveal.md) | Haoqi Wen | [連結](https://tokenfly.club/en/products/haoqidesign) | [已實作](#17-點陣解碼-hover-揭示) |
| 42 | [Studio DOT：WebGL 捲動扭曲與拖曳扭曲](effects/42-webgl-scroll-distortion.md) | Studio DOT 團隊 | [連結](https://www.awwwards.com/sites/studio-dot-2) | [已實作](#18-捲動扭曲圖片) |
| 43 | [雙層游標追隨（小點先到、外輪慢慢追、hover 變形）](effects/43-two-layer-cursor-follower.md) | CodeQuest.work | [連結](https://codequest.work/gsap-threejs-mouse-stalker/) | [已實作](#19-雙層游標追隨) |
| 44 | [Motion Pieces 033 Drivetrain：捲動轉動齒輪與鏈條並切換內容](effects/44-gear-chain-scroll.md) | @TONASY99 | [連結](https://x.com/TONASY99/status/2114643234903454121) | [已實作](#20-齒輪鏈條捲動) |
| 45 | [背靠背（dos-à-dos）菜單書翻轉互動](effects/45-dos-a-dos-menu-book.md) | @nono_ai_archive | [連結](https://x.com/nono_ai_archive/status/2126247158265319757) | [已實作](#21-背靠背翻書) |
| 46 | [54 種有名稱的故障／影像特效，直接套在自己的照片上](effects/46-named-glitch-effects-54.md) | @grokcodex | [連結](https://x.com/grokcodex/status/2122355560473641375) | 待實作 |
| 47 | [游標群組由上而下組裝頁面（瀏覽器套件 Swarm Rebuild）](effects/47-swarm-page-build.md) | @93.70.21 | [連結](https://www.threads.com/@93.70.21/post/Dgekw9QGHdP) | [已實作](#22-游標群組逐塊組裝頁面) |
| 48 | [飄落楓葉與光暈（楓葉季）](effects/48-maple-fall-bloom.md) | 作者本人 | [連結](https://github.com/allen-0777/three2blender) | [已實作](#23-飄落楓葉與光暈) |
