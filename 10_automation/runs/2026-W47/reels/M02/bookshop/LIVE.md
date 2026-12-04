# 《再試一次》動態首剪 v1｜2026-12-04

**後續選片**　使用者選定雙人對望版。見[核准與 Drive 交付](DELIVERY.md)。以下保留送看當時的製作與檢查紀錄。

使用者已接受 03 的故事方向和三張指定定裝。主對話操作 Grok、選段、剪輯及核對輸出，Sol 協作整理核准紀錄、抽格工具和作曲。Sol 在後段遇到用量上限，主對話接手調整聲音、重製與檢查。未發 IG，未交 Drive。兩剪待使用者看片。

## 第 4 步｜實際生成

Grok Imagine 各送一次，介面選影片、720p、6 秒、關閉音訊。三檔皆為 704 × 1248、24 fps、145 格、約 6.04 秒，無聲。三次均取得原片。先看錯配反應每半秒抽格，能讀出拉衣料、抬眼、舉指與提書，才繼續拍另兩套。沒有先做連續原速觀感審查，這項仍待補。原檔與定裝核對值在 [SHA256SUMS.txt](SHA256SUMS.txt)。

### reaction_v1.mp4

來源 M02_L01_blue_book_reaction_v1.png。下載識別 3c4a2f25-42de-4c19-a856-5cd892eed1da。

One continuous silent fashion shot, locked full-length camera. She notices the navy blue book does not match her brown sweater. Looking down from the book to her sweater, she briefly touches the brown knit near her shoulder with her free right hand (screen left). A beat of puzzled recognition. She looks up at us with a playful little smile and briefly raises that same index finger to say 'one moment'. Then she lowers the finger, takes the book with both hands and starts lifting its front cover toward us. Natural timing, no speaking, feet planted. The two-tone book stays rigid, front facing, navy above ivory, held by her left hand on screen right. Same brown sweater throughout, same face, bookstore and light. No cuts, zoom or text.

### navy_v1.mp4

來源 M02_L02_blue_book_v1.png。下載識別 6e772bb2-385a-472f-9923-2b8b32b2a1e2。

One continuous silent six-second fashion shot, locked full-body view. With both hands she quickly lifts the two-tone navy and ivory book up in front of her face, cover facing us, hiding her face briefly. Then she lowers it smoothly back to her waist on screen right, aligning the color boundary with the waistband. She checks the match, looks up with a delighted little smile, then turns her eyes and head slightly to screen LEFT toward the window and shares a warm grin with a friend off screen. Hold that side glance at the end. Keep both feet planted, navy sweater, ivory jeans, rigid two-tone cover, same woman and fixed bookstore throughout. No talking, walking, camera movement, cuts or text.

### cocoa_v1.mp4

來源 M02_L01_book_v2.png。下載識別 6416852e-a7e0-4cb4-a5be-c2b9e87425d3。

A playful silent fashion film, one continuous locked full-length shot. She promptly lifts the closed book with both hands, its brown and ivory front cover facing the camera, up to her nose. She peeks mischievously over the top edge with smiling eyes. Then she lowers it smoothly back to the original spot at her waist on screen right, lines up the two colors with her brown sweater and ivory jeans, and looks down to check the match. Finally she turns her head and eyes toward screen RIGHT, toward the bookshelves, and shares a warm, spontaneous smile with someone off camera. Hold the sideways look at the end. Feet planted. Keep the cover rigid, blank and brown over ivory throughout. No dialogue, no wardrobe change, no other people, no camera movement or cuts.

## 第 5 步｜取捨與重製

影片按 24 fps、從零起算，以下含起始格、不含結束格。人物皆用原速正放。書封特寫沿用預演板的局部，沒有把模特兒分鏡靜格插回動態。無字、直式 720 × 1280，立體聲 AAC 48 kHz。

| 成片格號 | 畫面與來源 |
|---|---|
| 0–30 | board02 左上布紋拉開，出現頁邊與指尖 |
| 30–64、64–114 | cocoa_v1 [39,73) 露眼近景，再接 [73,123) 全身放書。保留同一動作的連續格 |
| 114–132 | board02b 左上藍書。讓觀眾有時間猜第二套 |
| 132–265 | reaction_v1 [0,133) 看書、拉衣、舉指再試。含錯配停樂與短撥弦 |
| 265–298、298–342 | navy_v1 [22,55) 接舉書與放下，[55,99) 全身。單人版在這裡收尾 |
| 342–390 | 雙人版左右各取 cocoa_v1 與 navy_v1 [99,145)，最後停留兩格。右側接前鏡的下一格，兩人各自側望 |

試過靜態插入和直接切在舉書動作上。前者像閃一下，後者兩側手位與拿書高度有跳動。選用順著舉書方向掠過的封面特寫，覆蓋第 265 格的切換。封面來自 board02b，裁掉原先邊緣指尖，採移動遮幅。原片的書沒有直接遮滿鏡頭。實際落書後兩套都沒有精確停在定裝的褲腰線，墨藍書也斜向身側。保留自然動作及末段對望。若觀看時未能理解配色，優先改善落書對位。

先執行 [score_live.py](score_live.py) 一次，再加 --short 執行一次，分別生成兩個收尾樂句。以 [cut_live.py](cut_live.py) 重製兩版。需 Python、NumPy、本機 FFmpeg、兩張分鏡板及三條原片。--match 可比對無遮幅版，--insert 可試短插鏡。[sample.py](sample.py) 可抽查指定接點。媒體只在本機，GitHub 保存文字與程式。

## 第 6 步｜先交片再收反應

首選 duet_sweep_v1.mp4，390 格。single_sweep_v1.mp4 共 342 格。兩版完整解碼，峰值均約 −3.4 dB。核對三段原片抽格、全片代表格、切點相鄰格、書封遮擋與雙人頭鞋範圍。抽格可見主要書架、窗框與站位維持，沒有把這項核對記作原速連看。音樂實際聽感、換裝是否順、最後兩秒是否值得保留、真人首次觀看及發布核准均待驗。
