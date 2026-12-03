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

## 索引
