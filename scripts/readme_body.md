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
