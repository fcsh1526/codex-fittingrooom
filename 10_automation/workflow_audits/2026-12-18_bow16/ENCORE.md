# 16B《再跳一次》｜M01 v10 連戲重拍

2026-12-21。使用者確認 [v9](GAZE.md) 有碰到指尖，退修原因為後段數個剪接跳轉。接續 M01 v8 已核准全身首幀，單片研究延續，未建立 W52 發布排程。這版只供試看，未核准交付。

## 這次怎麼拍

- 觀眾先以為模特兒在紅毯上，直到看到發條和底座。發條停下，指尖過來邀她再跳一次。衣料沉下、重新張開、跟著行禮收回，三個過程不能跳過。
- Grok 原本的額度用盡提示已消失。從媒體庫取 16B_M01_reel_reveal_v8.png，1080p 10 秒，關音訊，只送一次並取得新片。沒有使用 H3。
- 第 0–115 格沿用 v8 的 M01 開場與第一次轉身。116–143 格改為靠近發條，遮掉兩段不同的站姿。從第 144 格起按新片 0–239 格原順序原速使用，整段保留，取消 v9 的反轉、跳接和借第一圈代替第二圈。碰觸時稍推近，旋轉時退開。
- 新片的紅絨面出現額外金孔，用同鏡紅絨修掉。音樂盒下緣和發條沿用 R4 與 v8 的處理。謝幕時手指原本留在腰邊，把這次拍到的指尖分離，跟著起身上移，以舊全景窗外局部作背景。這段有合成，窗外行人可能略變。M01 的視線與伸手接觸使用本次連續實拍式生成動作。
- 碰觸約在 10.3 秒，之後手放開，看到背後黑蝴蝶結，轉回正面並行禮。雙腳會併攏，行禮時裙襬遮鞋，不能宣稱右腳從頭到尾完全鎖死。單次試看片不等於方法驗證。

## 追溯

- 新原片 Mira_16B_M01_v10_Grok_10s.mp4，1088 × 1920，SHA-256 `ae6a1d0a230b48cbebb7fe1550733cad3d56f1669475e47caebb9dbf4717b025`。
- [重製腳本](m01_v10.py) 參照 [v8](m01_v8.py)，執行時傳入包含 v8 四個來源與新片的資料夾。MP4 留在本機 tmp/mira-16-grok/，未上傳 GitHub、Drive 或 IG。
- 看片用 **Mira_16B_M01_v10_OneTake_16s_v2.mp4**，SHA-256 `dc26af5fab0935d9bee65db4ffc7bcde5c09667aede5c5095d91dee59d82ad28`。v2 縮緊發條特寫並修正金孔遮罩邊界。1080 × 1920，24 fps，384 格。全片解碼與時間戳通過，無字幕軌，音軌封包與 R4 相同。110–115 及 144–151 格固定文字提示看過逐格縮圖，未見字。
- 輸出片縮為 180 × 320 灰階，對第 146–383 格各自與上一格求平均絕對亮度差。v9 五個切點為 60.88–79.80，v10 最大 16.67 在第 303 格旋轉時。抽看接點、碰觸、支點、窗邊與裙襬，尚未獨立原速連看。差值只用來找突變，順暢感仍待使用者看片。

## 本次 Grok 提示

One uninterrupted live-action full-body shot, locked tripod. The same elegant adult woman is a living music-box dancer. Her RIGHT black pump (screen left at start) is mechanically pinned to the small brass disc. It pivots on that spot. The free foot trails just off the velvet. Stationary box, brass key and snowy window. 0–2 seconds: her ivory skirt settles. A giant human index finger slowly enters from screen RIGHT and waits at her eye level just to the RIGHT of her face. She turns her head right and visibly focuses her eyes on its tip, smiling. 2–4 seconds: still watching the tip, she lifts her nearest hand until the two fingertips gently touch. Hold the contact for a beat. 4–7 seconds: the finger lifts away to the right, cueing her to spin exactly once, a graceful continuous 360 degree turn on the fixed spindle. Show her BACK with black sash bow halfway round, skirt flaring, then face front again. 7–10 seconds: the skirt settles as she dips into a curtsy, rises, smiles up at the fingertip as it nods back. Same face and adult proportions, low bun. No steps, no head contact, no zooms, no cuts, no speech or text.
