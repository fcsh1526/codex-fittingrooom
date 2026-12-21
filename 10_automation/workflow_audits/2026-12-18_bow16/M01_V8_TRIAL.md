# 16B《再跳一次》｜M01 v8 全景試拍，R4 節奏

使用者核准三張對照圖右側的 [v8 全景](REVEAL_V8.md)，要求用 Grok 試拍並維持 [R4](CONTACT.md) 的 16 秒節奏。此版待整片回饋，未送 Drive、Muse 或 IG。前次 [v7 試拍](M01_TRIAL.md) 送件時只有一筆結果可見，本次開啟時側欄已顯示兩筆同名 Music Box Fashion Film Prompt，無法從名稱確認先前扣點次數。這次只送一次，留在原頁等自動跳轉至結果。

Grok Imagine 已使用 99% 的提示下，以 v8 唯一首幀提交 15 秒 1080p、關閉音訊。未加購。原生下載等待逾時，從同一個可見播放器保存新片。檔案留在本機 tmp/mira-16-grok/。

## 素材與剪輯

- 原片 Mira_16B_M01_v8_Grok_15s.mp4，1088 × 1920，24 fps，361 格。SHA-256 `ab4b6ba1d7facf1d85f6ea06ac6c132a9af646b96327be454f4344ff90c7d716`。
- 試看 **Mira_16B_M01_v8_R4_16s_v2.mp4**，1080 × 1920，24 fps，384 格，SHA-256 `62f833af50365f0a99b85c806d140b1c1fc8760e5e0125174bfc898407031c8b`。重製用 [m01_v8.py](m01_v8.py) 加素材目錄和 --movie，需 Pillow、NumPy、FFmpeg。四個來源均核對雜湊。
- 沿用 R4 原音軌。0–35 格用 M01 v7 Grok 近景。36–75 格看 v8 黑鞋、小金盤和紅絨，76 格起拉遠，116–144 格發條，145 格回全景邀舞，後段跟隨手勢推近、謝幕、抬眼。第一剪第 113–115 格已有手指一角，回到全景重複入畫。v2 減速接發條，手指只在回全景後出現。
- 新原片的發條與金飾橫移出畫，取 R4 來源 B3 的盒身及旋轉發條，沿紅絨前緣合成，發條轉停後固定盒身。兩段人物皆為 M01。動態全景維持長裙和成年身形。第一圈雙鞋有交疊，後段可見一腳在盤上，另一腳抬起。未能確認全程同一右足釘死。她碰指尖後側身行禮，沒有第二次完整轉圈。手指隨她俯下，未獨立延後回禮。保留抬眼與笑容。
- 完整解碼、時間戳和音軌通過，無重複縮圖警示或字幕軌。音訊與 R4 位元流一致。抽看全片、腳底、各接點，固定文字警示 110–115、145–164 格逐格縮圖複查未見字。未做獨立原速連續觀看。

## Grok 提示原文

Locked tripod, a single live-action shot. Keep this exact adult woman, face, slender adult proportions, low bun, ankle-length ivory skirt and black bow at the BACK. Her right black pump (viewer left) is permanently bolted to the tiny gold disc at the center. It pivots there without ever lifting or sliding. Her free left foot trails just off the velvet. The velvet, box and snowy window stay absolutely still. 0-5s: Already turning, she makes one smooth full revolution on that spindle, arms open, skirt and ribbon billowing. The big brass key rotates and winds down. She slows to rest facing slightly right. 6-9s: a real giant human index fingertip enters from upper right, waits above and beside her. She looks UP at it, lights up and reaches ONE hand to touch its tip. 9-11s: led by that finger she twirls once on the same brass pivot, skirt swirling. 11-15s: hands part. Without moving her feet she dips into a graceful curtsy, then rises. Only THEN the giant finger bends once in a little answering bow. She smiles warmly up at it. Keep her whole body in frame throughout. No head contact, no stepping, no cuts or zooms, no speech or text.
