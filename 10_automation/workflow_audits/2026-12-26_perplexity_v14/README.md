# 2026-12-26｜Perplexity 回補與 Dot v1.4

[開工入口](../../portable_reel/DOT_START.md) · [五期工作流](../../portable_reel/guide/trend-intake.md) · [檢查紀錄](../../portable_reel/TESTS.md) · [單品與來源索引](../../portable_reel/assets/trends.json) · [主資料表](../../../04_prompts/item_prompt_database.csv)

## 為什麼調整

公開週報更新到 W52，專案的每週原始檔停在 W47，第 17 支開工指示只提一般外部研究。v1.4 將最新一期與前四期的比較放回選案之前，加入週次、單品 ID、在地取捨、選用理由與預演畫面紀錄。Dot 繼續自行選題，尚無 17A/B 的核准造型或新實拍授權。[前次兩案驗收](../2026-12-22_dot15/V13_REVIEW.md)仍保留。

## 回補收據

- [公開索引](https://mika-lin-weekly.pplx.app/data/index.json)中 W48–W52 皆有 HTML 和 CSV。每份保留原欄位及週次，逐週存入 runs。主資料表原有 233 筆，本次僅合併指定五期 100 筆 draft，合計 333 筆。逐欄核對歷史資料及新資料，暫存表重匯一次無重複。W42–W47 的歷史 CSV 已在各週保存，未擴大本次主表匯入範圍。
- 網頁表格與 CSV 以同週、完整同名主題配對。五期 25 組主題，50 次引用，去重 36 個網址。五份 CSV 的 notes 都沒有直接網址，原匯入器把 100 筆都列待補證。下列來源保留週報標籤與連結，未逐篇獨立驗證，使用時需查日期、主張與市場。未將原始提案提升為已驗證流行趨勢。
- 獨立下載與 Python 線上讀取相符，離線快照、七項研究測試、五項試拍測試、示例核對及過期提示通過。H3 僅離線組圖，當次本機未找到 ffprobe，研究檢查不依賴它。
- 此批為研究資料，不建立 W48–W50 虛構發布結構，不改 W51、W52 交付收據。沒有更改 Perplexity 站台、排程、已發布內容或私人 Drive。今後每次新題執行連線檢查，資料先放新目錄，主庫更新以核對後的提交為準。

## 跨週觀察

W48、W49 都有減輕西外結構、圖案集中於上身及紅色點綴的提案。W50、W51 都將微光澤長褲配霧面針織。W52 把高辨識度圖案縮到鞋面，紫色與絨面也有多種單品。這些是週報的編輯取向，不能藉此推斷銷量。17A/B 可從服裝影響動作或構圖的地方發展各自的觀看理由，保留獨立創作空間。

## 五週索引

下列編號省略所在週的前綴。完整編號及穿搭規則見上方單品索引。

### [2026-W48](https://mika-lin-weekly.pplx.app/weeks/2026-W48.html) · [原始 CSV](../../runs/2026-W48/source_perplexity.csv)

| 編號 | 週報主題 | 網頁列出的參考 |
|---|---|---|
| P001、P002、P003、P004 | 柔化剪裁配薄層，通勤不必穿厚外套 | [vogue.com](https://www.vogue.com/article/fall-winter-2026-fashion-trends) · [net-a-porter.com](https://www.net-a-porter.com/en-us/porter/article-c99dca08ba956cfc/fashion/art-of-style/fw26-fashion-trends) |
| P005、P006、P007、P008 | 格紋襯衫只留一件，層次不打架 | [glamourmagazine.co.uk](https://www.glamourmagazine.co.uk/article/autumn-winter-2026-fashion-trends-to-know) · [vogue.com](https://www.vogue.com/fall-2026-shopping-list) |
| P009、P010、P011、P012 | 黑灰穿膩了，用酒紅點一處 | [vogue.com](https://www.vogue.com/article/fall-2026-color-trends) · [net-a-porter.com](https://www.net-a-porter.com/en-us/porter/article-c99dca08ba956cfc/fashion/art-of-style/fw26-fashion-trends) |
| P013、P014、P015、P016 | 圖案針織配素色下身，視覺不會亂 | [vogue.com](https://www.vogue.com/fall-2026-shopping-list) · [joor.com](https://www.joor.com/insights/womens-fall-fashion-trend-report) |
| P017、P018、P019、P020 | 暗花上衣配直筒褲，平日也能穿 | [thezoereport.com](https://www.thezoereport.com/fashion/fall-2026-fashion-print-trends) · [vogue.com](https://www.vogue.com/article/fall-winter-2026-fashion-trends) |

CSV SHA-256（LF） `697a57c9b12d24ac6a82febf37c1c760d64c3902846600e5d7d5e2e3e16e8dad`

### [2026-W49](https://mika-lin-weekly.pplx.app/weeks/2026-W49.html) · [原始 CSV](../../runs/2026-W49/source_perplexity.csv)

| 編號 | 週報主題 | 網頁列出的參考 |
|---|---|---|
| P001、P002、P003、P004 | 透膚疊穿配不透內搭，平日也有層次 | [vogue.com](https://www.vogue.com/article/fall-winter-2026-fashion-trends) · [marieclaire.com](https://www.marieclaire.com/fashion/winter-fashion/resort-2027-winter-fashion-trends/) |
| P005、P006、P007、P008 | 柔肩西外配直筒丹寧，上班不必穿整套 | [vogue.com](https://www.vogue.com/article/fall-winter-2026-fashion-trends) · [vogue.co.uk](https://www.vogue.co.uk/article/autumn-winter-2026-fashion-trends) |
| P009、P010、P011、P012 | 提花針織只留上身，花色不用全身配 | [marieclaire.com](https://www.marieclaire.com/fashion/winter-fashion/resort-2027-winter-fashion-trends/) · [whowhatwear.com](https://www.whowhatwear.com/fashion/winter/winter-fashion-trends-2026) |
| P013、P014、P015、P016 | 莓紅配件點一處，黑灰衣櫃有新色 | [whowhatwear.com](https://www.whowhatwear.com/fashion/winter/winter-fashion-trends-2026) · [marieclaire.com](https://www.marieclaire.com/fashion/winter-fashion/resort-2027-winter-fashion-trends/) |
| P017、P018、P019、P020 | 深底花襯衫配直筒褲，花卉平日也能穿 | [vogue.com](https://www.vogue.com/article/fall-winter-2026-fashion-trends) · [irishtimes.com](https://www.irishtimes.com/life-style/fashion/2026/11/24/10-ways-to-refresh-your-wardrobe-for-winter-2026/) |

CSV SHA-256（LF） `acd2e411e440a4519e2552b9188d59155e1ef0c2cc5c1d0f16175e2d57015285`

### [2026-W50](https://mika-lin-weekly.pplx.app/weeks/2026-W50.html) · [原始 CSV](../../runs/2026-W50/source_perplexity.csv)

| 編號 | 週報主題 | 網頁列出的參考 |
|---|---|---|
| P001、P002、P003、P004 | 紫色針織配巧克力棕長褲，冬衣加一個亮點 | [independent.co.uk](https://www.independent.co.uk/celebrity-news/clare-chambers-stylists-saoirse-ronan-chanel-bottega-veneta-b3071262.html) · [whowhatwear.com](https://www.whowhatwear.com/fashion/winter/winter-fashion-trends-2026) |
| P005、P006、P007、P008 | 花樣針織配素色下身，圖案不會太滿 | [marieclaire.com](https://www.marieclaire.com/fashion/winter-fashion/the-winter-2026-sweater-trends-defining-the-season/) · [whowhatwear.com](https://www.whowhatwear.com/fashion/jumpers-sweaters/winter-sweater-trends-2026) |
| P009、P010、P011、P012 | 微光澤長褲配霧面針織，白天晚餐都能穿 | [instyle.com](https://www.instyle.com/nyc-cool-girl-winter-trends-2026-12166015) · [tmcnet.com](https://www.tmcnet.com/usubmit/-faux-fur-sat-and-statement-prints-shaping-december-/2026/12/03/10491009.htm) |
| P013、P014、P015、P016 | 斑點印花放在小包，日常不必整身換風格 | [glamourmagazine.co.uk](https://www.glamourmagazine.co.uk/article/pony-hair-animal-print-fashion) · [whowhatwear.com](https://www.whowhatwear.com/fashion/shopping/what-to-buy-in-december-2026) |
| P017、P018、P019、P020 | 仿毛圍巾只留一處，外套照穿平日款 | [whowhatwear.com](https://www.whowhatwear.com/fashion/trends/faux-fur-fashion-trend-2026) · [elle.com](https://www.elle.com/fashion/shopping/a74577875/winter-2026-2027-coat-trends/) |

CSV SHA-256（LF） `66ced54bcfb7dca5a993c2b2c66d5004aed5bd7ebc2aa3d1ba49faf755693dec`

### [2026-W51](https://mika-lin-weekly.pplx.app/weeks/2026-W51.html) · [原始 CSV](../../runs/2026-W51/source_perplexity.csv)

| 編號 | 週報主題 | 網頁列出的參考 |
|---|---|---|
| P001、P002、P003、P004 | 燈芯絨直筒褲配薄針織，冷天換下牛仔褲 | [whowhatwear.com](https://www.whowhatwear.com/fashion/pants-trousers/best-cord-trousers-2026) · [marieclaire.com](https://www.marieclaire.com/fashion/winter-fashion/under-350-winter-fashion-finds-december-2026/) |
| P005、P006、P007、P008 | 短外套疊薄針織與白上衣，出門溫差好調整 | [harpersbazaar.com](https://www.harpersbazaar.com/fashion/trends/a74314163/best-winter-outfits/) · [marieclaire.com](https://www.marieclaire.com/fashion/winter-fashion/under-350-winter-fashion-finds-december-2026/) |
| P009、P010、P011、P012 | 微光澤長褲搭霧面針織，白天晚餐都能接 | [marieclaire.com](https://www.marieclaire.com/fashion/winter-fashion/taffeta-pants-trend/) · [cosmopolitan.com](https://www.cosmopolitan.com/style-beauty/fashion/a74604306/satin-outfit-ideas-winter/) |
| P013、P014、P015、P016 | 紅色絲巾留在領口，黑灰衣櫃多一個重點 | [harpersbazaar.com](https://www.harpersbazaar.com/fashion/trends/a74314163/best-winter-outfits/) · [whowhatwear.com](https://www.whowhatwear.com/fashion/winter/winter-fashion-trends-2026) |
| P017、P018、P019、P020 | 單枚胸針別在翻領，基本外套不必換新款 | [marieclaire.com](https://www.marieclaire.com/fashion/anatomy-of-a-season-winter-dressing/) · [facesmag.com](https://facesmag.com/fashion-en/winter-accessories-trends-2026/) |

CSV SHA-256（LF） `0d4cce66d861b04edd30655da7b402fc11d82f046f70c75c0033d92d445f34ba`

### [2026-W52](https://mika-lin-weekly.pplx.app/weeks/2026-W52.html) · [原始 CSV](../../runs/2026-W52/source_perplexity.csv)

| 編號 | 週報主題 | 網頁列出的參考 |
|---|---|---|
| P001、P002、P003、P004 | 寬鬆直筒丹寧配合身上衣，褲量感就不壓身 | [elle.com](https://www.elle.com/fashion/shopping/a74642831/2027-denim-trends/) · [whowhatwear.com](https://www.whowhatwear.com/fashion/trends/loose-jeans-outfit-ideas-2027) |
| P005、P006、P007、P008 | 中薄刷毛外層配薄內搭，室內外都好調整 | [instyle.com](https://www.instyle.com/editor-loved-fleece-jackets-12236851) · [womenshealthmag.com](https://www.womenshealthmag.com/style/a74640226/lightweight-winter-coats-2026/) |
| P009、P010、P011、P012 | 深梅紫針織只加一件，黑灰衣櫃有色彩焦點 | [cosmopolitan.com](https://www.cosmopolitan.com/style-beauty/fashion/a74724282/plum-winter-fashion-trend/) · [independent.co.uk](https://www.independent.co.uk/celebrity-news/clare-chambers-stylists-saoirse-ronan-chanel-bottega-veneta-b3071262.html) |
| P013、P014、P015、P016 | 動物紋平底鞋配素色長褲，印花只留一處 | [instyle.com](https://www.instyle.com/cool-winter-trends-los-angeles-new-york-12338831) · [elle.com](https://www.elle.com/fashion/shopping/a74679606/2027-fashion-trends/) |
| P017、P018、P019、P020 | 天鵝絨留一件作主角，年末聚餐不必全身亮片 | [marieclaire.com](https://www.marieclaire.com/fashion/celebrity-style/black-velvet-holiday-dressing-winter-trend-2026/) · [glamour.com](https://www.glamour.com/story/how-to-style-the-velvet-trend-for-the-holidays-and-beyond) |

CSV SHA-256（LF） `dacaddb0bd1961cd88eb5644eaa917d3bf36d58a353c226d6bd7d1a5bb567839`
