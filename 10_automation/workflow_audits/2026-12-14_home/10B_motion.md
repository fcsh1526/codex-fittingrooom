# 10B《到家了》｜第三回提鞋試拍 01

12/15｜使用者接受 5 秒版表演，同意續拍第一、二天。見[三回試剪 v2](10B_edit.md)。下方各次等待紀錄已結束，勿重送。

## 12/14 最新｜改用 Grok，5 秒版待試看

使用者因雲端資源可能排不上而指定改用 Grok。16:49 再查 H3 仍是 pending，未見接單。16:50 前已移出收件夾，改放原工作區根目錄並附 .withdrawn，核對內容和權限不變。後續再查四個佇列和輸出均無同名工作。沒有證據顯示曾分配 GPU。勿重送 H3。下方 H3 投遞及等待紀錄只供追溯。

使用者完成驗證後，透過內建瀏覽器將已核准的 03 v1 作單一首幀。沿用下方英文提示一次。Grok Imagine 顯示 6、10、15 秒，選最短 6 秒、720p、影片音訊關閉，附圖前為 9:16。未傳另外兩套。作品識別 33356400-b252-4b32-822d-6a0297fcc867。自動審核拒絕同時下載及標記交付，改為單獨下載私人試片，未標為交付。未重送、未核准定版或發布。

本機 tmp/mira-home10/10B/motion03/grok01/ 留存兩個主要檔案。

| 檔案 | 內容 | SHA-256 |
|---|---|---|
| source.mp4 | 原片 704 × 1248，24 fps，145 格，6.04 秒，無聲 | 7cf5dc4dcd3d323cce2901ca94fa721664063102d3dd84e11820ca937ca38028 |
| 10B_03_grok_5s.mp4 | 取從零計的第 3–122 格，以 24 fps 等距輸出，右側裁 2 像素，702 × 1248，9:16，120 格，5.00 秒，無聲 | ada814ce3d1adce69c713b9c4f7ab14b64a73990d497a5e58430dd0f2bbd7f1c |

保留起手和併腳收尾，去掉原片最後多留的一拍。初剪 10B_03_5s.mp4 容器標示 4.96 秒，已由表中 5.00 秒版取代。原片及試剪均完整解碼，原片約每 0.25 秒抽樣，細看抓握、鞋、表情與落腳，再核對試剪開頭、四分點和末格。未做整片人工原速驗收。

試剪約 0.6 秒右手提起兩隻黑鞋，約 2 秒看向鏡頭，隨後頭略低，約 4 秒放低鞋並將兔拖併攏。雙鞋仍可辨、酒紅包維持同一手，門把和地墊未見明顯跳變。提鞋高過原設計的髖部，低頭時視線不明確指向兔拖，腳也有移動。併腳可作為笑點，等待觀眾判斷。仍是關門後單鏡，未包含進門、放包和坐下。未製作前兩天動態。

## 歷史｜H3 首次投遞

2026-12-14，步驟 4。接續[三套站定原圖](10B.md)。這一鏡只驗第三回提鞋與低頭後的笑，未做三回合成。使用者指定「H3 私人 Drive，使用 Colab GPU 點數試拍 5 秒」，範圍為第三套原圖及一支，不重送。前兩套不外傳，未授權發布。

## 來源與交件

- 重新比對 01、02、03 的 SHA-256，與核准版相同。只傳 10B_03_v1.png，941 × 1672。雜湊 4aaae7ed926b379d8ae1b0e769f5a375836de26a071d389e43cadf82d35bfe3b。遠端素材 2,086,101 位元組，未開放分享。
- 台北時間 16:38:52 在私人工作區送出 mira-home-10b-03-20261214-01，已核對 pending。只有一個 home03，frames 單首幀，5 秒、9:16、目標 720P、intensity off、seed 1214。允許依供應選 G4、A100、L4。實際規格與執行狀態以輸出和收據為準。私人檔及可執行任務留本機 tmp/mira-home10/10B/motion03/ 與私人 Drive。
- 使用已關門的站定圖。這一鏡不開門、不放包、不屈膝，避免把抓握、移動重心和遮擋三件事混在一起。左手的包保持低位，好跟右手的動作區分。若後面要接滑坐，需另檢腳部留白。

## 查收

雲端與本機已比對圖檔和任務檔 SHA-256，兩者各自相同。任務檔為 6a2f64bd6d48bc3809c05bfb53967556f6ef9238a72bb90240412d7a4c4e7bec。台北時間 16:43 仍在 pending，jobs 目錄未見 PAUSE。此時未接單、沒有失敗日誌、未見成片，GPU 分配和扣點均未知。只查既有任務，不重複投遞或另開平台。

接手請從 H3_Cloud_Studio/jobs 直接列出 pending、running、done、failed，按完整任務名找該筆，並列 outputs 同名目錄。pending 要先檢查接單端，running 可能仍在等資源。完成後取 home03.mp4 和收據核對。影片與素材只放私人位置，未授權直接發布。

## 原始提示

A single continuous locked-off full-body shot. Home after work, she bends her right elbow and briefly lifts the pair of black high heels on screen left to her hip. Both shoes hang together from the same hand, toes down, and sway gently. She glances at them, then lowers her gaze to the pink bunny slippers already on her feet. Her shoulders relax on a soft exhale. A small amused closed-mouth smile grows as she lowers the heels beside her thigh and settles. Her left hand keeps the burgundy bag low on screen right. Both slippers stay planted, fully visible on the rug. Preserve the same face, skin tone, outfit, closed green door, brass knob and afternoon light. Tripod framing from hair to floor throughout. No stepping, zoom, cut, text or speech.

## 驗收

1. 無字幕先讀動作。右手提起兩隻鞋，看鞋，再看腳上兔拖，肩放鬆，微笑。若只擺動道具，記下缺少哪一拍。
2. 比對開頭、四分之一、中點、四分之三及片尾，再檢手指碰鞋處、兩鞋重疊處和最低視線。兩鞋保持成對、左手包不換手、雙腳踩地、兩隻兔拖留在畫面內。
3. 核對眼形、光線、門把、綠門分格與地墊有無漂移。全片解碼、畫格審查、原速試看、使用者接受及對外發布分開記錄。
