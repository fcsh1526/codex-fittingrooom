# 16B《再跳一次》｜M01 v7 試拍

使用者確認 [v7](OPENING_V7.md) 較像 M01，指定繼續用 Grok 試拍 16B。只傳核准的 v7 單圖，沒有另外傳角色定裝照或使用 M04 片段。單片已剪成有聲試看版，待評估動態臉型及旋轉支點。沒有交接 Drive 或發布。

## 拍攝

Grok Imagine，單張首幀，1080p，15 秒，關閉音訊。第一次送出後回首頁，重載媒體紀錄未出現新項目，介面已使用比例仍為 78%。選回同一張已上傳圖，以同樣設定和提示再次送出。後續顯示 79%，自動跳到影片頁。下載後再載入歷史只見一筆新作品 Music Box Fashion Film Prompt，無法核定扣點次數。往後遇到送出即回首頁，先等結果頁和用量更新，短時間查無紀錄不能據以判定送出失敗。

## 實拍與剪輯

1. v7 近景起拍，先輕眨眼、偏頭笑，再切腳。起始髮頂緊，隨即有空間。原片第 52–76 格自動疊化，臉與鞋重疊。改用第 0–51、77–360 格，讓笑容接到第 52 格的音符和鞋子。人臉維持實拍尺度，兩側各裁 4 像素。
2. 原片鞋子首次出現時就能看見台座。鞋部特寫以寬 830 像素起剪，保留紅絨、小金盤與金色繡紋，約 1.4 秒後放開取景。實際能否先看成紅毯待首看。兩鞋一起隨小盤轉，片尾落在原地，但沒有明確拍出右鞋單點固定、左腳懸空。金盤在低角度轉動時仍可見。
3. 她見指尖抬眼，雙手觸指、再轉、鞠躬。指尖在她起身前已開始彎，下半身站位較穩。尾段人物臉比首鏡小，正面與側面尚待使用者驗收。音樂採用 [R3](PIVOT.md) 自製音色，按切鞋、發條、停下、碰指尖和謝幕重排。沒有字幕。
4. [重製程式](m01_v7.py) 使用 Python、Pillow、NumPy、FFmpeg，傳入原片所在目錄。兩檔留本機 tmp/mira-16-grok/。影片不進公開庫。

|檔案|規格|SHA-256|
|---|---|---|
|Mira_16B_M01_v7_Grok_15s.mp4|無聲原片 1088 × 1920，24 fps，361 格|6ef25084cbca27f35325c73e868fb62cb2cf5a3f2c4b7c9c24e8ba875ce2c966|
|Mira_16B_M01_v7_14s.mp4|有聲試看 1080 × 1920，24 fps，336 格|55bffc647cba57d04af6b98421d459527c7a114d45802381b243f92ac1240ec1|

試看檔全片解碼、時間戳及音軌通過。無相鄰重複縮圖或字幕軌。固定文字警示第 163–335 格，複看該段抽樣未見文字。檢查切點及全片抽格，完整聽過輸出音軌，−17.0 LUFS，−3.2 dBTP。未做獨立原速連續觀看。

## Grok 提示原文

15-second photoreal live action fashion film, one playful visual surprise. Keep the SAME woman's exact face, low bun, ivory tea-length silk dress, black velvet sash tied in a bow on her back, and snowy arched window throughout. 0–2s: ease back just enough for headroom. In this intimate framing she turns with a little knowing smile, loose strands catching warm light. 2–4s: cut on motion to a tight low detail of two matching black pumps and the flaring hem over what looks like a rich red velvet carpet. A tiny flat brass disc under her RIGHT shoe is visible from the FIRST glimpse. Keep the edge of the carpet out of frame. 4–7s: smoothly pull straight back to reveal she's a tiny living woman atop an exquisite dark green cylindrical music box, gold filigree around the red velvet top, large turning brass winding key on its front. Her right shoe is permanently fastened to the center disc. She turns in place on that ONE fixed axle, left toe trailing just above the velvet. No steps, no sliding. The key winds down. She stops facing us. 7–15s: keep her full body and the same stationary box in view. A single giant human index fingertip enters from upper right and waits. She looks UP, breaks into a delighted smile, reaches up to touch it and twirls once under the offered finger on that pinned right foot. She releases, dips in a small curtsy, rises smiling. The finger curls in a tiny answering bow. Hold her reaction. Never touch her head. No dialogue, no writing, no graphics.
