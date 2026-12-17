# H3｜可驗證的界線
動作提示依 [單鏡模板](../prompts/TEMPLATES.md) 製作。執行後先保留未剪 MP4，再按 [無字流程](../DOT_START.md) 查核原片。歷史範例與 notebook 的預設值保留作對照，勿將 IG 正文加進工作。
- 2026-12-10 的 [Mira 製作紀錄](https://github.com/fcsh1526/codex-fittingrooom/blob/main/10_automation/runs/2026-W47/reels/M01/early_shadow/REVIEW.md) 與私人 Drive done、receipt.json、surprise01.mp4 對應。只摘錄不含帳號等資訊的 [history.json](history.json)。G4、A100 當時未取得，實際為 L4。歷史工作以 h3run.py 為入口，收據顯示退出碼 0、單鏡完成。5 秒、9:16、720P、seed 1210、intensity off 的原始輸出為 704×1280、5.17 秒。交接時沿用未核實公開使用許可的暫緩狀態。
- 沒有找到可證明當時執行的 .ipynb。原執行環境版本也未記錄。Mira_H3_Colab.ipynb 把相同工作格式移到可手動開啟的 Colab，沿用 [dseditor 的 Runner](https://github.com/dseditor/h3-colab-skill) 所用的遠端程式架構。未把 Wan、Toybox 或一般範例冒作原檔。嵌入文字檔含上游 MIT 授權與各來源 Git blob ID，涵蓋 remote_job.py、h3graph.py、三種 API 工作流及 selftest_graph.py。只選取影片路徑。外部 ComfyUI、模型、節點及套件於執行時取得，各有條款且版本可能改變。
- [example.json](example.json) 保留成功的單鏡參數，將首幀路徑改為 first.png、年齡描述泛化。只可作為範例，不可直接投遞到 Drive。這是歷史鏡頭設定，不代表有新一輪使用 GPU 或發布的授權。

## 最短測試
1. 在 Colab 開啟本包 notebook。預設 RUN_ON_GPU=False。先用 CPU 依序執行，確認 Graph checks passed。這只是組圖測試，無需圖像，也不會載入模型。
2. 真實生成前確認授權、可用額度與素材用途。選空白 GPU 執行階段，重新執行設定與離線格。引擎要求 CUDA compute capability 至少 8.0，T4 不足；沒有鎖定特定卡號。確認可下載大模型、磁碟充足、驅動相容。Google 帳號及 GPU 配置由操作者處理。此路線不需要登入桌面 Colab CLI 或公開代理網址。
3. 在 Colab 檔案面板手動上傳直式 PNG 至 /content/first.png。沒有原首幀時可用另一張已核准的 PNG 測流程，不能宣稱為原作復現。按任務改提示詞後再預檢。確認後才把 RUN_ON_GPU 改 True。不要授予包含私人金鑰的執行環境。未啟用 Drive 掛載，模型下載用匿名模式。
4. 生成格在本次 Colab 內啟動本機迴圈位址的 ComfyUI。查看 /content/h3job/status.json 的單鏡狀態和 out/ 成品，失敗勿自動再開機。驗證下載、聲畫、SHA-256、實測格數與回讀後手動中斷並刪除執行階段。暫存檔不會自動回 Drive。遇套件、匿名下載限制或顯存不足，記錄實際報錯再決定改案。
5. GPU 驗收缺口為一支真實影片的完成狀態、下載與播放、解析度及時間證據。只在有新授權時執行。分享修改版時清空輸出、執行計數、私人路徑與資料。不要把舊收據改成本次執行證據。
