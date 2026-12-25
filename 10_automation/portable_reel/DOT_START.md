# Dot 開工｜Mira Reel v1.4

新題先看[週報接手](guide/trend-intake.md)。在包根執行 `python -B -X utf8 scripts/check.py --live --out research-01`，每次改用新輸出目錄。回報查閱日期、LIVE 或 SNAPSHOT、最新研究週和前四期、資料缺口。離線不可聲稱已連線。選案用 choices.json 核對單品與畫面，再按照[六步](guide/six-steps.md)及[第一筆試拍](guide/first-trial.md)。

第 17 支為獨立導演測試。從週報和外部研究自行提五案，選兩案交 17A、17B 可播無字靜音預演，自評與答案分檔。已有提案先查造型依據，保留有效創意。只做研究與預演，不送正式圖、Grok、H3 或發布。15A/B 已交回測，G5b 已交付，勿重開。下方 14A/B 僅供環境測試。

先回報讀到的包版本、跨週交接最上方的片號與版號、目前步驟、可讀的原片、可否執行 Python 與 FFmpeg。文件、工作區檔案、雲端帳號及 GPU 分開核實。沒有原片就列缺件。不得拿預演當成片，也不要啟動付費任務測連通性。

## 在雲端先不生成

執行 `python -X utf8 scripts/check.py`，含試拍範圍回歸測試。選案後保留 brief.json，按實際首輪試拍內容另填 trial.json。送出前執行 `python -X utf8 scripts/trial.py brief.json trial.json`。先報漏拍和誤讀風險。LISTED_ONLY 仍需看片。下列無字排查用於已有影像時。

若沒有私人原片，先以 `python scripts/boards14.py trial14 --movies` 重建 14A 和 14B 無聲示意片，再對兩片各跑 `python scripts/qa.py trial14/14A.mp4 --frames 336 --vertical`（第二支替換片名）。需要已安裝 requirements.txt 與 FFmpeg 的工作區。兩片各 540×960、24 fps。只驗證執行、編碼與檢查。此步不涉及登入、真人圖、生成服務或 GPU。

1. 在包根執行 `python -X utf8 scripts/check.py`。預設只驗完整性與離線組圖。讀 [六步](guide/six-steps.md) 及[即時交接](https://github.com/fcsh1526/codex-fittingrooom/blob/main/10_automation/MIRA_EDITORIAL_HANDOFF.md)。依最新核准的片號與版號接手。
2. 先拿一支已有問題的試片，保留原始下載檔 raw.mp4、Dot 剪輯版 edit.mp4 及首圖。記下首度出字的秒點、文字位置與對應原片時間。若經變速或剪切，按相同動作配對。缺原片只報現象。
3. 在兩個檔案各執行 `python scripts/qa.py 檔名.mp4 --fps 實際格率`。24 fps 可省略格率。字幕軌失敗會返回非零狀態。另看 fixed_text_candidates，逐段檢視前後各半秒。此欄用 NumPy 找連續五格固定的淺色深邊細筆畫，依輸入格率估計秒點。固定花紋也可能被標記，暗字、短字、淡入淡出及移動字幕容易漏掉。它不讀字，也看不到播放平台另外加的字。technical_check 通過仍須目視檢查。
4. 關閉播放器 CC，完整看兩檔，核對同一動作的原生解碼畫面。可用 `ffmpeg -n -i raw.mp4 -ss 2.5 -frames:v 1 raw-check.png` 查指定秒點。另取剪輯版對應格。看首尾及每次切換，記錄查過的範圍。

| 看到的現象 | 最省額度的處理 |
|---|---|
| 原片解碼畫面已有字 | 先比對首圖、實際送出提示和原始輸出。若首圖無字，再查生成與輸出設定。保留乾淨區間，必要才提補拍。 |
| 只有剪輯版解碼畫面有字 | 從原片移除文字圖層、模板或自動字幕後重剪，不必再生成。 |
| 解碼畫面乾淨，檔內有字幕軌 | 另存新檔，用 `ffmpeg -n -i edit.mp4 -map 0:v:0 -map 0:a? -sn -c copy clean.mp4` 並複驗。此法不會抹除燒入文字。 |
| 解碼畫面乾淨，無字幕軌，僅播放器顯示 | 查播放器的即時字幕、平台字幕與外掛字幕，切換 CC 比對。保留母檔。 |

## 從發想到交接

無字、靜音也要看懂第一眼、第二次發現與人物反應。若敘事必須靠字才成立，退回分鏡。使用 [單鏡模板](prompts/TEMPLATES.md)，首圖不要帶標題，剪輯不套字幕或解說卡。配樂及原創音效可另做。IG 文案只寫入獨立文件。原片、粗剪、成片各自查驗。預設不排程、不發布、不自動重試。

回傳證據格式為「包版本／片號版號／目前步驟／離線檢查結果／原片與剪輯檔名／兩檔字幕軌／解碼畫面首次出字時間／CC 開關差異／已確認與仍待確認／下一步」。另依[交片收據](assets/HANDOFF.md)保留來源、授權和原速視聽證據。
