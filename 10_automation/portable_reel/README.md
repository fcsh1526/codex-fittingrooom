# Mira Reel｜Dot 雲端接手包

**2026-12-26 · v1.4** [Dot 開工](DOT_START.md) → [Perplexity 五週研究與單片選用](guide/trend-intake.md) → [六步](guide/six-steps.md)。新題先執行 `python -B -X utf8 scripts/check.py --live --out research-01`。內附 W48–W52 [離線快照](assets/trends.json)。下列舊版紀錄保留供追溯。

**2026-12-25 · v1.3** 從 [Dot 開工](DOT_START.md) 進入，先看[第一筆試拍與兩案回測](guide/first-trial.md)。新增選案對試拍檢查、連續動作接點定位及[實測紀錄](TESTS.md)。舊版背景如下。
**2026-12-17 · v1.2** 先讀 [Dot 開工與無字試片檢查](DOT_START.md)。預設原片、預演、粗剪與交片均不加字幕、片頭字卡或解說。IG caption 是貼文正文，獨立存放。切換工具時隨片交接原片與剪輯版的證據。下方為初版基準。

2026-12-15 · v1 · 文件與程式以 Mira main 的 5868d00 為基準。這份包可在具備檔案與終端機的雲端工作區使用。若 Dot 只能讀檔，請先核對素材、做分鏡和寫剪輯表，將需要執行的步驟移交可執行 Python 或 Colab 的環境。先讀[即時製作狀態](https://github.com/fcsh1526/codex-fittingrooom/blob/main/10_automation/MIRA_EDITORIAL_HANDOFF.md)及[發片交接](https://github.com/fcsh1526/codex-fittingrooom/blob/main/10_automation/IG_HANDOFF.md)。

## 五分鐘接手
1. 下載解壓 ZIP，或從 Mira GitHub 的 main 取得整個 10_automation/portable_reel 目錄。進入本 README 所在目錄。在可寫目錄使用 Python 3.10 以上，測試版 3.12。執行 `python -X utf8 scripts/check.py`。這會驗證檔案、解析腳本並執行內含的 H3 離線測試，不讀私人媒體、不連網、不呼叫生成服務。只有查看文件時不用安裝。
2. 影片環境需要 FFmpeg（libx264、AAC、showinfo）與 Python 套件。僅在雲端工作環境執行 `python -m pip install -r requirements.txt`，安裝系統 FFmpeg 或設定環境變數 FFMPEG 指向可執行檔。Colab 另需 ffprobe。不要把本機的 Python 或 FFmpeg 路徑寫死。
3. [素材清單](assets/index.csv) 登記五位主模特兒的十張識別參考、12A 五項素材、快照亭三份輸入、W47 四組成片及文案共 26 筆。位置是索引，無媒體內嵌。GitHub 參考圖可點 Raw，Google 文件直接開啟。private_not_bundled 由素材保管人另交，無法從成片還原。先執行 `python -X utf8 scripts/check.py --assets PATH_TO_MEDIA` 比對目錄中同名檔的 SHA-256；列出缺件不表示本案全部都需要。Google 文件另行回讀。
4. [H3 notebook](h3/Mira_H3_Colab.ipynb) 可單獨上傳 Colab，內含程式與工作流，無需桌面端監看。先看[驗證範圍](h3/README.md)。**已跑通的紀錄屬 Runner 任務，這份重建的 notebook 只通過離線測試。**
5. 準備 [導演表](assets/director-sheet.template.md)、[提示詞](prompts/TEMPLATES.md)、[後製與驗收](guide/POST.md) 與 [交付收據](assets/HANDOFF.md)。預設不開外部帳號、不發布、不消耗生成額度。

## 歷史範例與最新狀態

12A 和 [13B v4](https://github.com/fcsh1526/codex-fittingrooom/blob/main/10_automation/workflow_audits/2026-12-16_dot13/DELIVERY.md) 已交接，勿重跑。第 14 支見[工作表](https://github.com/fcsh1526/codex-fittingrooom/blob/main/10_automation/workflow_audits/2026-12-17_dot14/README.md)。以即時製作狀態決定接手點。

12A 請在私人 Drive 列出 006-Mira/12A_誰學誰_製作素材_勿發布。00_START_12A.txt 內有檔案直達連結。B 版不能播放時可先讀 12A_B_v2_frames.jpg。分鏡在 Drive 改名 12A_storyboard_ONLY_14s.mp4，原本機 ZIP 仍叫 boards/12A.mp4。12B 預演仍只在原本機媒體包。

[12A《誰學誰？》](https://github.com/fcsh1526/codex-fittingrooom/blob/main/10_automation/workflow_audits/2026-12-15_scarf12/DELIVERY.md) 已核准 14 秒有聲 v1，指定 Muse 依 W51 正式交接發布。6.04 秒 B 試剪與 14 秒預演均非發布檔。請勿重送試拍或重複發文。

## 六步與依賴
| 步驟 | 交付、工具 | 桌面依賴 | 登入、人工或其他環境 |
|---|---|---|---|
| 1 發想 | 服裝來源日期、IG 秒點、Mira 成敗例、五種觀看理由 | 公開研究可雲端；現有私人 IG 分頁留在原瀏覽器 | 受限參考需帳號或使用者提供資料，勿任開新 IG 分頁 |
| 2 選案 | 三層觀看目的，兩個入選案與淘汰理由 | 無 | 選案有重大歧義再請使用者裁決 |
| 3 預演 | 兩份直幅無聲影片，挑最困難接點先試 | 無，Python、FFmpeg 可雲端 | 私有素材需先取得讀取權，示意圖不可當真片 |
| 4 定裝與生成 | 身分錨點、視線、場景、運鏡、聲音、單鏡試拍 | 歷史佇列依賴外部監看主機；本包 Colab 路線不需要 | 新圖逐張看過。Grok 需登入與額度。Colab 需 Google 登入、適合的 GPU、人工放入首圖與啟動，結束釋放資源 |
| 5 剪輯與驗收 | 至少兩種剪法或收尾，輸出直式 MP4 及 QA | 無，雲端可剪；原片須另取 | 具備播放能力者原速看完、核對聲音與缺陷；使用者選版 |
| 6 試看、交付、回填 | 先看片再解說，記原話與成效 | 無固定桌面 | Drive 及 IG 各自登入，獲准後由 Muse 直接發布，避免重複；GitHub 寫入需權限 |

開放新題才從 1 開始。週產基準五主題、五位固定模特兒、每人兩套，共十套、五支 Reel。每片同一人，依內容取一套或多套。每套準備直式全身、穿搭證據、輪播全身／情境／配件。參閱[六步](guide/six-steps.md)、[方法庫](guide/mira_reel_method_catalog.md)、[表演](guide/performance-and-reference.md)、[路線](guide/route-previs.md)、[影像](guide/image-standard.md)、[剪輯](guide/directing-to-edit.md)、[檢查](guide/production-checkpoints.md)及[文案](guide/mira_instagram_caption_sop.md)。舊案例依其當時範圍解讀，最新單片收據優先。

## 執行例
在包根目錄複製範例為工作檔，將其中的路徑換成相對於該 JSON 的實際素材。避免修改受校驗的模板。先建計畫，再補足腳本要求的欄位，空白稿回報 incomplete 屬正常。

```text
python scripts/plan.py init draft.json
python scripts/plan.py validate draft.json
python scripts/plan.py validate draft.json --for-generation
python scripts/animatic.py board.json preview.mp4
python scripts/cut.py edit.json rough.mp4
python scripts/qa.py rough.mp4 --frames 336 --vertical --audio
```

[board.json 範例](assets/board.example.json) 使用靜幀和格數，animatic.py 可另傳 --ffmpeg。[edit.json 範例](assets/edit.example.json) 用兩段 24 fps 來源、零起算左閉右開格號，輸出 60 格無聲直切；最後一行的 336 格及 --audio 僅適用 14 秒有聲版。mix 改為事先配好並取得使用權的音軌才會有聲。看片後再做交接。見 [實測結果](TESTS.md)。

## 同步邊界
GitHub 保存可重建的文件與程式。核准成片和 Google 文件交至 [800.Codex IG](https://drive.google.com/drive/folders/1hFZQo0CI6noDgrawSnx9xqtq6RVO3DH_) 的內容週。Drive 權限、Grok 工作階段、Google 登入、GPU 與平台憑證均不隨包轉移。H3《還有一張？》沿用[暫緩發布紀錄](https://github.com/fcsh1526/codex-fittingrooom/blob/main/10_automation/runs/2026-W47/reels/M01/early_shadow/DELIVERY.md)。勿把已交片當成待發清單。
