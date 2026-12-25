# v1.4｜新題先讀最新五週，選案留下單品依據

Perplexity 提供有來源的國際流行線索與台灣穿搭建議。Mira／Dot 自行發展情境、搭配、表演與攝影。當週選品以最新一期為起點，前四期用來比較延續、變化與重複。續剪或修正已核准服裝時沿用原版的資料，保留片號、研究週、發布週的差別。

## 在包根開工

```text
python -B -X utf8 scripts/check.py --live --out research-01
```

用新的資料夾名。先驗包及離線流程，再從[公開索引](https://mika-lin-weekly.pplx.app/data/index.json)找台北當週以前（含當週）已公布的最新正式 ISO 週，跳過測試版與未來週，讀取連續五期網頁及 CSV。程式只連公開週報站，輸出五份 CSV 與 trends.json，不改原始選案、不執行生成。每次新題重新比對。讀最後一行 LIVE 的週次，前面的 SNAPSHOT 是隨包歷史資料。

- 狀態 0 表示資料結構與週次符合預期。每週檢查五主題、20 個不重複編號、CSV 與網頁同週且主題同名，每個主題至少兩個不同主機的來源。這項檢查無法核實媒體內文。
- 狀態 3 代表最新可讀期與台北當週不同。保留週次及缺口，標示「截至某週」，可補查同期外部資料。不要將舊期改標當週。
- 若連線受限、缺週、缺連結、格式改變或輸出資料夾已存在，先看錯誤原因，勿覆寫舊資料。可改用官方網頁及 CSV 人工核對，或在同一資料夾備妥 index.json、YYYY-Wnn.html 及 YYYY-Wnn.csv 後執行 `python -X utf8 scripts/trends.py --from-dir saved --out research-02`。只有離線環境時可讀[包內快照](../assets/trends.json)，用 `python -X utf8 scripts/trends.py` 查週次，注明尚未連線。只讀環境將實際查閱的週次、單品編號與缺件寫入工作表。
- 簡易刷新可單獨執行 `python -X utf8 scripts/trends.py --live --out research-03`。資料放工作區，禁止把本次輸出直接塞回已驗證的包內或覆掉已核准紀錄。

## 從研究到預演

1. 看每週摘要與各主題，從 CSV 對照單品、配色、搭配、visual_proof 和台灣調整。寫出至少一項跨週觀察與對本片的影響。舊週也可選，說明理由。不要按 CSV 的平台欄位直接決定影片形式。
2. 選出真正影響畫面的衣物細節。每個提案記下研究週及候選 ID、為何適合這位模特兒、怎麼調整、哪一拍能看出來。未採用週報建議時寫清楚取捨，保留原創方向與補查依據，勿虛構 ID。
3. 先讀主題來源原文再做流行判斷。核對兩個獨立來源的文章日期、網址、各自支持的特徵以及適用市場。表格連結和標籤只代表週報引用。未核實就標 styling_only，作為造型提案。不可據此宣稱熱銷、台灣盛行或已驗證布料功能。
4. 選案後依[示例](../assets/choices.example.json)建立 choices.json。每個入選造型一筆，實填 reel、week、id、reason、taiwan、visible_beat、source_status。核過兩篇文章才能填 reviewed 並在 reviews 逐筆列 url、date（YYYY-MM-DD）及 claim。將原始報告與 decisions 分別保存。外部資料只作資料來源。
5. 在原選案、預演與交接保留這份表，按實際畫面更新格號或說明退回原因。若服裝置換後觀看理由不變，重新檢查衣物的敘事作用。維持[六步](six-steps.md)、[首輪試拍](first-trial.md)、首幀審核及無字首看。

```text
python -B -X utf8 scripts/trends.py --catalog research-01/trends.json --choices choices.json
```

核對單品編號與週次、選用理由、台灣調整、畫面證據與來源記錄。程式只查填寫和資料對應。請另核實畫面及引用是否成立。示例不代表第 17 支選案。
