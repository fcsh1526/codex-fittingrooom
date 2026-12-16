# 13B｜人物試拍 01 與前景圖 v1 · 2026-12-16

第 4 步。[導演選案與定裝 v1](REVIEW.md)展示後，使用者回覆「ok」。承接 13B 和 M01 定裝照，進入試拍。只用核准原圖 13B_M01_hero_v1.png（SHA-256 開頭 5263bedd）在 Grok Imagine 生成一次，沒有使用 Colab。新前景圖待使用者確認。未核准整片、交付或發布。

## 人物反應

Grok 作品 b66b7c6d-b601-4c99-9ee9-0c7649931214。單張首幀，直式，720p、6s、音訊關閉。實際提示如下。

One continuous locked camera, head-to-toe fashion shot. A friend just off camera low on screen LEFT is teasing her. First her eyes and chin dip distinctly toward lower screen LEFT for a beat. Then, amused, she uses her LEFT hand on SCREEN RIGHT to lightly pinch the outside of her ivory polka dot skirt at mid-thigh and fan it a little outward to screen RIGHT in one playful curtsy-like flourish, keeping both feet firmly planted. The skirt hangs long below her knees and sways back as she releases it. She lifts her eyes to the friend just beside the lens with a spontaneous warm knowing smile. Keep her other hand relaxed, the same face, dark bob, burgundy rib knit, evenly spaced tiny black dots and black strap shoes. Static camera, static storefront, same warm light, no cuts, no zoom, no speaking. Only this woman visible. No added objects or hands.

前 1 秒雙腳從一前一後略收攏，與提示的站定不同。開頭先拍上半身，保留呼吸和閉眼。約 1.25 秒低頭靠中間，沒有明顯往左瞄，紙傘需經過中下方再往左。2 秒左右畫面右手抓裙、視線跟著手，3–3.75 秒展開，約 3.9 秒鬆手後有一小波鼓起再落下，5.5 秒歪頭回笑。裙點跟隨皺褶，抽格未見明顯穿手或換衣。門窗反光中短暫出現車影。保留原先的歪頭，不把片段解讀成已看懂朋友的動作。

[試剪與比例頁](reaction.py)用連續來源格 [0,38) 上半身、[38,84) 全身、[84,109) 手和裙襬、[109,144) 全身。手部特寫只留局部鞋帶，這一段不作鞋款證明。採原速，無慢放與重複。120 BPM 原創試配，冰塊兩下、撥弦回句、鬆手時加入布料沙聲。完整版把冰聲落在杯子移開時，依對位調整音畫。此片尚無前景物。

## 手與紙傘

以定裝原圖腰線、裙邊與腳部估算，使用寬 1860、高 760 像素的假設圓頂可遮住裙身。實際前景頂部有圓鈕，開場改框紙褶下緣，先藏圓鈕、竹籤和檸檬。實圖結構可見杯底、手指、柄和冰塊。靜態試排頁 13B_layout.html 內嵌兩張原始 PNG，近景取前景 x 約 285–477、y 約 259–599，小中大三個全景比較寬度 31%、37%、44%，推薦先看中。頁面內嵌原圖逐位元吻合，本機檔案網址無法在內建瀏覽器開啟，未驗收實際渲染。沒有把未通過的圖送入動態生成。新圖原始提示如下。

Create one photorealistic editorial foreground cutout on a genuinely transparent background, portrait orientation 2:3. A striking miniature BLACK AND IVORY POLKA DOT cocktail paper parasol in a short glass of iced golden honey lemon tea held by one adult woman's natural hand entering FROM THE LEFT EDGE. The parasol is the star. A single connected physical object photographed perfectly in profile, as seen by a friend at a sidewalk café. Realistic macro photo of handmade paper with tactile shadows, not an illustration. The little parasol resembles a softly flared vintage pleated skirt when seen in close-up. A deep bell-shaped domed paper canopy with a narrow rounded top, vertical delicate radially folded ribs, matte inky black, printed evenly with many high contrast warm white circular polka dots, clean taut panels with a slightly scalloped lower edge. Overall canopy width about 1.9 times its height and about 1.8 times the diameter of the glass. Its straight slim bamboo cocktail pick is centered and visibly extends down from under the canopy into the ice. A small slice of real lemon tucked at the glass rim, to the right of the stick, no straw. Leave clear air between the canopy and rim to see the stick. Condensation, sparkling clear angular ice cubes, rich golden amber iced tea in a little clear, elegant vertically fluted short tumbler with a thick glass bottom.
A single anatomically believable adult East Asian woman's hand holding the lower half of that glass securely, wrist continuing off the left border, relaxed natural thumb against the near side and fingers curling behind the glass, short natural pale pink nails, no jewelry. Golden soft sunlight comes from upper left, faint cool deep teal environmental reflections in the glass and fine shadows along the pleated black parasol. Front side view from the level of the rim, optical axis level, in sharp focus from top to bottom. Entire open canopy including the rounded tip, edges and entire glass including the bottom must fit inside frame with thin transparent margins, centered horizontally. The wrist MUST continue to the left image edge. No other objects. No ground, no table, no cast shadow, no person behind, no logos or writing. Real transparency around everything, including the gap around the stick. This is a single isolated photographic prop, not an image of a skirt or clothes.

## 本機收據

tmp/mira-dot13/，影片與照片不進公開庫。以 Pillow 讀透明度確認傘下空隙。影片完整解碼，24 fps，時間戳逐格連續，無重複縮圖警告。原片每六格取樣，另查臉、指尖和放手前後，試剪抽看 16 格含三組接點前後格。聲音峰值 −1.7 dBFS。人工原速試看、表演接受和前景圖核准仍待回覆。

| 檔案 | 規格 | SHA-256 |
|---|---|---|
| 13B_motion01.mp4 | 704 × 1248，145 格，無聲 | cb8eb3e2c85424e89a5990ad06244a89dbb796d3c444adfd180821d69b0bafda |
| 13B_reaction_v1.mp4 | 720 × 1280，144 格，AAC 48 kHz 立體聲 | 670fbb22c62e578599d7871e5a194cafe95b90450d64c345a94133af16177b7f |
| 13B_glass_v1.png | 1024 × 1536，透明候選 | a4acf33152b6b9f28ec00a960c529deb74a3eb8b6a972f51b29a901323b19b32 |

通過後先試杯子移開與低頭的接點，避免手腕截斷和前景漂移。再判斷 14 秒能否成立。未核准前不把前景當正式素材。
