# Mira 雲端試拍選型｜2026-12-07

## 12/08 依實際 GPU 調整試拍

使用者昨日排隊後只有 T4 可用。舊版即使在 Colab 選到 T4，也會因程式檢查 L4 名稱和 BF16 而提早退出。v2 曾送出排隊，原 Chrome 已由使用者關閉。12/08 查核時 Drive 只有初版失敗收據，無法確定 v2 停在哪一步。這次接續 W47 快照亭，保留核准定裝、提領藏笑的動作和單次試拍範圍。

v3 預選 T4，使用者可在 Colab 改選可用的 GPU。程式依實際能力和記憶體調整，不自動升級機型或購點。先確認帳戶沒有同一鏡頭在執行。分別記錄硬體取得、雲端硬碟掛載、權重載入成功、開始推論、寫回影片及原速審查。單看模型名稱或排隊狀態無法判定已載入。其他專案的 [T4 實驗](https://github.com/unslothai/unsloth/pull/12476)使用不同環境及短片規格，本案另行驗證。

使用者希望節省主模型用量。優先交由次級模型負責程式、測試、操作判斷與收據判讀，瀏覽器僅用對話內建分頁，不操作本機桌面。這次 Sol 和 Terra 子代理均未取得內建分頁，主對話僅轉接必要操作。能從 Drive 查核時優先讀簡短狀態。若 Google 要求授權，交由使用者在 Google 畫面完成。以下 12/07 記錄保留當時設定。

## Chrome 首跑與修正 v2

12/07 後續已取得 L4。先前顯示「正在分配」時尚無可見工作階段，不能由此認定無法連線。一般 Chrome 中的首次執行已通過硬體、編碼、Drive 掛載與核准圖雜湊檢查。Python 3.13.16、L4 顯示記憶體 22 GiB、可用 RAM 50.85 GiB、磁碟 235.58 GiB。

私人 takes/20261207T072807Z_ffa9c1 只有失敗收據。36.1 秒是程式執行到失敗的時間。Colab 畫面顯示建立 venv 的子程序回傳 1，底層訊息未保存。未下載模型或生成影片，無從判斷表演與成本。GPU 已釋放，另開的 CPU 連線測試也已結束，確認零作用中工作階段。帳戶餘額變化混合不同機型且可能延遲，不當作單片成本。

[當時的筆記本 v2](https://github.com/fcsh1526/codex-fittingrooom/blob/fa8fe3c/10_automation/workflow_audits/2026-12-07_colab/Mira_Wan_Colab.ipynb) 已在原私人 Drive 檔更新並逐位元核對。只用專屬 Colab 暫時機器，沿用其 Python 和 Torch，另開處理程序驗證套件再載入模型。補上各階段、失敗摘要及釋放測試。保持 L4、定裝 v2、原動作、種子與規格。離線檢查通過，實際試片待核對。若原分頁還顯示舊版，重新載入並確認標題 v2，勿直接重跑舊程式。

## 第一次連線紀錄

12/07 使用者同意以已核准的快照亭 v2 試拍一段約 5 秒的 Wan 草稿。選 L4、大量 RAM，勾選單次試拍與完成後釋放。內建瀏覽器一直顯示「正在分配執行階段」。重開及單獨連線後，管理頁仍顯示沒有作用中工作階段，畫面餘額未變。未見硬體檢查輸出、Drive 授權或生成結果。原因未明，無法由此推算單片成本或判斷模型品質。

已取消單次試拍勾選並關閉等待中的分頁。接續在一般瀏覽器登入後，先查有無遲到的工作階段、核對 L4 與餘額。確認沒有既有試拍在跑再勾選並執行一次。若要掛載 Drive，由使用者在 Google 頁面確認權限。完成後查工作階段、餘額、影片與紀錄。

[快照亭工作表](../../runs/2026-W47/reels/M01/early_shadow/REVIEW.md)已確認第一張定裝。Grok 等額度重置。目標是先交一個能用的提領鏡頭，同時建立免本機安裝、換電腦也能重跑的試拍方式。此處是文件查核、程式準備與離線驗證，尚無實際 GPU 速度、費用或畫質排名。

## 選擇

- 單次趕片先用 [Flow 起始畫格](https://support.google.com/flow/answer/16353334?hl=en)和[同題提示](Flow.txt)。省去環境和權重下載。依當天介面核對模型、直幅、長度、浮水印及扣點。[Flow 額度](https://support.google.com/flow/answer/16526234?hl=en)和 Colab 分開。
- 要消化 Colab 點數和保留可重現參數，用 [Mira 筆記本](Mira_Wan_Colab.ipynb)試 [Wan2.2 TI2V 5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers/tree/b8fff7315c768468a5333511427288870b2e9635)，模型頁標示 Apache 2.0。選擇依據是可用核准首圖、單卡方案及發布用途。素材、人物、音樂和平台揭露仍按原流程檢查。
- H3 的視覺效果未在本案比較。[MiniMax 授權](https://huggingface.co/MiniMaxAI/MiniMax-H3/raw/main/LICENSE)第 I、V.4 節限制美國、歐盟、英國與韓國，亦涵蓋輸出使用、散布與展示。附件 A.12 要求公開內容明顯揭露機器生成。一般 Colab 主機位置與全球可見 IG 的地域適用性尚未釐清。取得適用許可或確認代管服務條款前，公開發布線先不採這組權重。這是製作取捨，沒有認定所有 IG 使用都違規。

## 查核 dseditor 及其他做法

查閱 [h3-colab-skill 固定版本](https://github.com/dseditor/h3-colab-skill/tree/8d4bbb18c3a0bc53d0bfcd8a730aa829699f22c2)的介紹、登入和派工程式、遠端執行、工作流組裝、影片圖及排錯。它在本機安裝工具、保存登入狀態、管理遠端工作並收回輸出。借用單次開機共用下載、先檢查成本、存版本和停機的思路。未安裝或執行該專案。Mira 版沒有外部控制服務、公開隧道、常駐本機計時器或貼授權碼步驟，也沒有無人值守派工。瀏覽器需有人起動和授權。

作者另有[直接開 Colab 的版本](https://github.com/dseditor/minimax-h3-colab)。其縮小模型、特定工作流與附加權重改變了資源需求，能解釋為何 L4 有實作案例。桌面專案列過 L4 約 160 秒產出 5 秒 480p 參考影片，這是作者特定配置的單例，不能套到原版、首圖模式或 Wan。[ComfyUI 原生 H3 文件](https://docs.comfy.org/tutorials/video/minimax/minimax-h3)也列出較小的權重及不同首圖與參考圖工作流。之前提到的約 75 GB 主記憶體只適用於 [Diffusers 特定壓縮配置](https://huggingface.co/docs/diffusers/main/en/api/pipelines/minimax_h3)。任何衍生權重另核各自授權。

[Google 台灣方案說明](https://support.google.com/googleone/answer/14534406?hl=zh-Hant)列符合資格的 Pro 每月 200 CCU。作者表中的約 400 點與費率不能當帳戶保證。[Colab FAQ](https://research.google.com/colaboratory/faq.html)說明資源浮動、額度合併及執行限制。操作前讀實際餘額與耗點速度。

## 私人 Drive 與重跑

| v3 自動模式 | 畫面與步數 | 執行方式 |
|---|---|---|
| 可用顯示記憶體 10 至不足 20 GiB，如一般 T4 | 288 × 512，12 步 | 先在 CPU 處理文字，再分批將模型移入 GPU |
| 可用顯示記憶體至少 20 GiB | 480 × 864，30 步 | 支援原生 BF16 時依模型切換 CPU 與 GPU，否則沿用分批方式 |

兩者皆為 121 格、24 fps，約 5 秒。仍須通過運算能力、系統 RAM、磁碟及實際運算檢查。低記憶體版先看流程及動作，勿把預覽畫質當正式成片。權重只快取在本次雲端機器，釋放後須重新下載。

私人資料夾名為 Mira Colab Studio。定裝 v2、提示和筆記本已放入，逐檔核對 SHA-256 及未共用狀態。私人連結留在交付對話。公開庫保存無輸出、無金鑰的程式和作法。換帳號要先將核准的 M01_booth_v2.png 放入「我的雲端硬碟」下同名目錄。不要公開含預覽或登入資訊的副本。

1. 用同帳號在 Colab 開啟私人筆記本，或從 [GitHub 版本開啟](https://colab.research.google.com/github/fcsh1526/codex-fittingrooom/blob/main/10_automation/workflow_audits/2026-12-07_colab/Mira_Wan_Colab.ipynb)。確認標題 v3，在專屬工作階段選可用 GPU，開啟大量 RAM（若可選），勾 start_one_take 後執行一次。按 Google 提示授權掛載 Drive，這會讓執行階段可讀寫雲端硬碟。程式指定讀取核准檔及寫入本次輸出，模型在 VM 執行。套件站和 Hugging Face 供下載，未將照片送進外部生成 API。
2. [Wan 官方](https://github.com/Wan-Video/Wan2.2)有 24 GB 顯卡方案。Mira 使用 [Diffusers 的首圖管線](https://github.com/huggingface/diffusers/blob/v0.36.0/src/diffusers/pipelines/wan/pipeline_wan_i2v.py)，由[試拍筆記本](Mira_Wan_Colab.ipynb)檢查實際資源。第一次需下載約 34 GB。T4 先測較小的直幅預覽，較大顯卡可保留原草稿規格。實際畫幅與步數見各次收據。
3. 每次建立 takes 下的新目錄，存 take.mp4、review.jpg、receipt.json。安裝與生成共 60 分鐘逾時，包含下載。授權、排隊、寫回等時間另計。預設嘗試釋放專屬執行階段。瀏覽器中斷、寫回失敗、意外停止都須查看「管理工作階段」。要連拍才保留 GPU，同次可重用下載快取。關閉後下次重新下載。
4. [離線測試](check_notebook.py)用假 GPU、假 Drive、代用畫格及真 FFmpeg，驗證預設不送件、機型和容量檢查、錯圖拒收、編解碼、六格抽樣、收據與釋放呼叫。離線結果無法證明實機能成功載入或生成。

## 決定是否繼續

第一輪每條實測路線各取一段提領。保持同圖、機位、動作和無字，分記實際秒數及解析度。先看眼神與衣領動作，再查臉、手、拉鍊、鞋和簾褶。記每輪前後餘額、等待時間、可剪秒數與退件原因。各自計算包含失敗在內的耗點除以可用秒數，零可用時記失敗。不同種類點數分開，跨服務比較等候時間、可用秒數及是否需額外付費。首鏡可用才排後續。
