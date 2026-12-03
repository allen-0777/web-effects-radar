# web-effects-radar：網頁視覺效果巡禮

把 X 與 Threads 上看到的網頁視覺效果，**自己用原創程式重做一個小版本**，直接放在這裡給你看。
下面每個效果都有動圖、原理、怎麼用 Claude 重現，最後附原始貼文當出處與致謝。

- 查證日期：2026-12-03（台北時間）。動圖都是我們用原創程式產生的**示意版**，不是原作者的畫面，也不代表原作的品質。
- 所有程式在 [`demos/`](demos/)，Python 3 + Pillow + numpy 就能跑（選用 ffmpeg 讓 GIF 色彩更穩）：`cd demos && python3 char_particles.py whale`。
- 不搬運他人的影片、圖片或程式碼；只借用公開貼文裡講明的技術原理。
- README 無法執行 JavaScript，所以用動圖；若想要可互動版本，建議之後把 demo 改成 HTML canvas 並放到靜態網站（目前沒有開 GitHub Pages）。

## 1. 字元粒子拼出形狀（鯨魚、漩渦、資料庫）

![字元粒子拼成鯨魚](assets/char-whale.gif)
![字元粒子拼成漩渦](assets/char-vortex.gif)
![字元粒子拼成資料庫](assets/char-database.gif)

**一句話**：上千個英數字元從亂飛的位置飛進來，拼成鯨魚、漩渦或資料庫圓柱，停一下再散開。

**原理**：每個字元都有起點、目標點與延遲，位置 = 起點 + (目標 − 起點) × ease(進度)。目標點由簡單幾何產生（鯨魚是填色遮罩內的隨機取樣；漩渦是旋轉的螺旋臂；資料庫是三層橢圓與直線）。顏色與亮度隨進度變化。

**怎麼用 Claude 重現**（範例 prompt）：
```
用 Python + Pillow 做一個 GIF：900 個等寬字元粒子從隨機位置飛入，拼成一隻鯨魚的剪影。
每個粒子有起點、目標點、延遲；用 smoothstep 緩動；停留後散開，可循環。
目標點用程式畫出的遮罩隨機取樣，不要使用任何外部圖片。完成後輸出前中後三張截圖檢查。
```
**出處與致謝**：靈感來自 [Pradeep Kapoor 的貼文](https://x.com/pradeepXkapoor/status/2127874867366449265)（以程式碼字元拼成鯨魚與教堂的 40 秒影片）。他的做法是離線算圖的影片，我們這裡只是縮小成示意動圖。詳見 [效果 01](effects/01-char-code-film-source.md)。

### 關於頭貼版
我們自己做過把頭貼拼成字元的版本，但頭貼與取樣資料屬於本人素材，這個 repo 不放。上面三個是全新原創、不含任何人像資料的替代示範。

## 3. 滑鼠移過顯露墨線稿

![滑鼠移過顯露墨線稿](assets/ink-hover.gif)

**一句話**：游標經過的地方，彩色插圖像被墨水滲透，露出下面的墨線稿；游標離開後退回彩色。

**原理**：準備兩層完全對齊的圖（彩色版、墨線稿版，同尺寸）。遮罩 = 沿游標軌跡累加的高斯斑點，每格衰減並乘上噪點，做出破碎的墨暈邊緣；輸出 = 彩色 × (1 − 遮罩) + 墨線稿 × 遮罩。觸控裝置用點擊代替；為無障礙再提供鍵盤切換鈕。

**怎麼用 Claude 重現**：
```
做一個單一 index.html：兩張同尺寸對齊的圖（彩色、墨線稿）疊在同一個容器，
滑鼠位置驅動一個柔邊的 alpha 遮罩（高斯斑點加噪點）露出墨線稿，移開後緩慢退回。
觸控用點擊，提供鍵盤切換按鈕，prefers-reduced-motion 時直接顯示最終狀態。
```
**出處與致謝**：靈感來自 [MengTo 的 Threads 貼文](https://www.threads.com/@mengto/post/Dgc18SDBekQ)中的 reveal-ink-on-hover 技能說明；另有相近的 [@____pambudi 的墨水暈開懸停](https://x.com/____pambudi/status/2113240717963518171)。詳見 [效果 03](effects/03-ink-on-hover-reveal.md)。

## 4. 墨線山水捲動繪製

![墨線山水捲動繪製](assets/ink-landscape.gif)

**一句話**：背景插圖先由毛筆般的筆觸露出墨線，再讓淡彩暈染進來。

**原理**：事先算一張「筆刷抵達時間」圖（每個像素記錄何時被畫到，由數道帶噪點邊緣的寬筆觸構成）。進度增加時，墨線層用進度 p、彩色層用延遲的 p；抵達時間大於進度的地方保持紙色。可只播一次，也可把進度綁到捲動距離。

**怎麼用 Claude 重現**：
```
做一個單一 HTML：同一張插圖有墨線稿與彩色兩層。先算一張 canvas 筆刷抵達時間圖（5 道橫向寬筆觸，邊緣用噪點），
進入視窗時播放：先露出墨線，延遲一點再露出淡彩，播完停止並丟掉遮罩。支援 reduced motion 直接顯示完成圖。
```
**出處與致謝**：靈感來自 [MengTo 的 Threads 貼文](https://www.threads.com/@mengto/post/Dgc18SDBekQ)中的 animate-ink-landscapes 技能說明。詳見 [效果 02](effects/02-ink-landscape-scroll-reveal.md)。

## 5. 分層視差

![分層視差](assets/parallax.gif)

**一句話**：天空、遠山、近山、前景樹木各自以不同比例位移，產生景深。

**原理**：位移 = 指標（或捲動）偏移 × 層深係數，遠層小、近層大；每一層畫得比畫面寬，位移時不露邊；只動 transform／opacity，手機最省。

**怎麼用 Claude 重現**：
```
做一個單一 HTML：4 層透明 PNG（遠山、中山、近山、前景樹）疊在一起，
滑鼠水平位置乘上各層係數 0.15、0.35、0.7、1.2 做 translateX；每層比畫面寬 120px。
觸控裝置改用陀螺儀或不啟用；支援 prefers-reduced-motion。
```
**出處與致謝**：靈感來自 [@happycapyai 的貼文](https://x.com/happycapyai/status/2100194873529991441)（用圖像模型產生場景與分層素材，再做捲動視差與遮擋）。詳見 [效果 20](effects/20-layered-assets-parallax-occlusion.md)。

## 6. ASCII 捲動動畫

![ASCII 捲動動畫](assets/ascii-scroll.gif)

**一句話**：捲動到哪、場景就播放到哪（這裡是日出），整個畫面由字元組成。

**原理**：每個字元格取一個亮度（原作用影片取樣，這裡用程式生成的日出場景代替），依亮度對應到字元階梯 `' .:-=+*#%@'`，顏色隨高度變化；場景時間 = 捲動進度，用 lerp 平滑，所以往上捲會倒放。

**怎麼用 Claude 重現**：
```
做一個單一 HTML：全螢幕 canvas，把一段影片逐格取亮度後畫成等寬字元（亮度階梯 ' .:-=+*#%@'）。
影片時間綁捲動進度並用 lerp(0.08) 平滑，往上捲倒放。暗部透明，支援 reduced motion。
```
**出處與致謝**：原理參考 [Pats-ASCII-Scroll（MIT）](https://github.com/Patonchain/Pats-ASCII-Scroll) 的公開說明，以及 [@srbh_here 的影片轉 ASCII](https://x.com/srbh_here/status/2116093591831667135)。我們沒有使用其程式碼。詳見 [效果 27](effects/27-ascii-scroll-video-parallax-skill.md)。

## 7. ASCII 極光夜景

![ASCII 極光夜景](assets/ascii-aurora.gif)

**一句話**：用字元畫出極光與雪山，游標一動極光就跟著扭，還有流星。

**原理**：極光亮度 = 數個正弦帶（相位隨時間與游標位置偏移）；山脊是一維高度函數；亮度對應字元階梯，綠到紫的色相隨高度漸變。純 2D 繪製，不需要 WebGL。

**怎麼用 Claude 重現**：
```
用純 HTML5 Canvas 與原生 JS（不用 WebGL 或函式庫）做一個 ASCII 夜景：
極光是多條正弦帶，游標靠近時相位被扭曲；山脊用高度函數；點擊出流星；數字鍵切換配色。
```
**出處與致謝**：靈感來自 [@sunset_evm 的貼文](https://x.com/sunset_evm/status/2126327374140641315)。詳見 [效果 09](effects/09-ascii-aurora-peaks.md)。

## 8. 文字粒子＋指標推開

![文字粒子推開](assets/text-particle-repel.gif)

**一句話**：一個字被拆成上千個點，游標一靠近就被推開，離開後彈回原位。

**原理**：把文字畫到隱藏畫布，每隔幾個像素取樣成目標點；每個粒子受到回位彈簧力與游標半徑內的推力，速度乘 0.85 阻尼；顏色依速度變化。

**怎麼用 Claude 重現**：
```
做一個單一 index.html：把文字 "RADAR" 畫到離屏 canvas，用 getImageData 每 3 px 取樣成粒子目標點。
每個粒子用彈簧回位（加速度 = 0.06 × 位移），游標 70px 內向外推，速度乘 0.85。顏色依速度變化。
```
**出處與致謝**：原理參考 [dotmatter（MIT）](https://github.com/Tresnanda/dotmatter) 的公開說明，沒有使用其程式碼。詳見 [效果 28](effects/28-dotmatter-particle-field.md)。

---

## 全部 30 個效果索引
標「待實作」的尚未做出我們自己的示意版；每筆的完整欄位（出處、作者、技術、授權、難度、手機風險）在各自的 `effects/` 檔案。
