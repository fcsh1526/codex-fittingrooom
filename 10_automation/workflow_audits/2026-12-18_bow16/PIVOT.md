# 16B《再跳一次》R3｜12/18 紅毯與音樂盒中軸

## 觀眾回饋與範圍

使用者看過[第一輪試拍](GROK_TRIAL.md)，確認 16A 的臉有飄移，A 角色一致性退修，未重送。認為 B 很有趣，音樂盒在 1–2 秒就被認出，要求 1.5 秒後紅毯錯覺至少多留一秒，固定一腳繞轉軸旋轉。初版即使金鑰約 2.6 秒才入畫，圓台的邊緣已給出答案。觀眾何時猜到，與何時露出金鑰分開記。B 尚未整片接受。

## 拍攝與剪輯決策

1. 回看第一輪素材 B2 第 130 格前後，舞者轉至背面，兩鞋都跑到圓心左側。需要對照腳與台面之間的相對運動，畫面裡一直有鞋仍可能滑步。
2. 沿用已上傳 Grok 的[核准全景 v3](REVEAL.md)。本輪只補拍一段 6 秒、720p 設定、無聲、固定機位 B3，實檔 704 × 1248。先讓人物隨中軸轉整圈，取得可見的腳底支點，再用同段動態選取不同景別。腳落在小金盤上的那一隻是支撐腳，另一隻繞行。發條同步旋轉。
3. 0–1.5 秒為窗邊半身。第 36–75 格共 40 格，1.67 秒，改看仍在轉動的裙襬、黑鞋及紅絨地面。以同段絨面紋理暫遮金盤反光，避開曲邊與金框。第 76 格才開始拉遠，逐步恢復金盤。約 3.5 秒見金邊，約 4 秒認出音樂盒。紅毯是否騙過第一眼待使用者判斷。
4. 直接拼接到舊 B2，肩、腰結位置和金鑰亮度會跳。第 116–144 格改看轉軸和金鑰最後半轉，最後三格延用第 141 格的發條位置並延續推鏡。第 145 格回全景，接 B2 第 1–239 格。保留原有抬眼、碰指尖、共舞、屈膝與笑容，原有手指較早彎下的情況仍在。
5. 後段以 B2 腳跟及前掌做位移標記，整體平移舞者及舞伴，與下方固定台座合成，重新對位局部金盤、陰影及鞋底。未重生舞者或改變肢體比例。轉身經過背向時，支撐鞋留在小盤上。不是實體骨架鎖定，兩鞋重合、裙襬蓋住鞋時不能逐格確認同一接觸點，局部反光及陰影仍是試看重點。
6. 片長由 14 增至 16 秒，重新配樂，讓機械節拍延至盒體可辨後才進來。留住後段相碰與致意的時間。紅毯及發條為原生 704 寬影片中的局部取景，比全景柔。

## 檔案與驗收

本機 tmp/mira-16-grok/。僅以下版本送試看。未交付、未發布。用 Python、Pillow、NumPy 與 FFmpeg 執行 [pivot16.py](pivot16.py) MEDIA_DIR --movie，讀 B3、B2。省略 --movie 可看構圖和腳部抽樣。中間檔 Mira_16B_R3_16s.mp4 不採用。

|檔案|用途|SHA-256|
|---|---|---|
|Mira_16B_Pivot_16s.mp4|R3 有聲試看|792b28eb04fe98b308fd44a9d9ebd3443864bf2a26f654b6e1969df8981d0201|
|B3.mp4|本次固定鏡位|37b57b5336498f824d4c17d39a0197ee4a41979fc0bb4d8a8d96f27171f51d56|
|B2.mp4|第一輪指尖共舞|ffb610899126f31e57369d175452d647fe0973d784c5dcfb66dfe1bdf406edeb|

輸出放大至 1080 × 1920，24 fps，384 格，聲音 −16.9 LUFS，峰值 −3.7 dBTP。完整解碼、比例、時間戳和音軌檢查通過，無相鄰重複縮圖、字幕軌或固定文字警示。全段抽樣，另看第 36–75 格與第 242–297 格每格鞋底縮圖，聽完整輸出音軌。未做獨立原速連續觀看，未驗證首看答案。

## Grok 補拍原文

Locked tripod camera, one uninterrupted live action shot of this EXACT miniature clockwork dancer. The small gold spindle directly under the black shoe at the centre of the red velvet is her axle. That same shoe is mechanically fastened to the spindle at all times. Its sole turns in place like a compass needle, its centre NEVER translates or lifts. Keep her other foot extended behind her just off the velvet. A wind-up mechanism rotates her entire figure as ONE unit around that one shoe, one smooth complete revolution over six seconds, decelerating to the exact starting pose. Keep the elegant outstretched arms, serene smile, ivory dress with black bow on her back. Only the skirt and ribbon tails flutter gently with momentum. The entire ornate box, outer red velvet, window and camera are absolutely stationary. No dancing steps, no walking or foot switching, no cuts, no other people or hands, no text.
