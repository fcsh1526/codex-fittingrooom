# 11｜把品牌手法和選衣依據放回剪輯決定

2026 年 12 月 15 日。以下外片以品牌、媒體文字和 FrameThrower 公開的帶時間畫格描述交叉閱讀。原圖連結在此環境無法開啟，沒有連續看片或聽原聲。時間是索引位置，不能推定準確剪點或景別停留長度。只採用導演問題，沒有取用外片影像、標誌或配樂。

## 三支片，三個可以測的決定

| 參考與資料記載 | 美術和表演解讀 | 這次怎麼試，如何判斷失敗 |
|---|---|---|
| [LOEWE 官方《Decades of Confusion》](https://www.loewe.com/eur/en/stories/how-to-pronounce-loewe.html)以拼字賽換年代。[時間索引](https://framethrower.ai/commercials/loewe-decades-of-confusion-2025) 0:16 麥克風對桌子，1:55 墨鏡、短髮、綠包，2:06 大捲髮與綠色皮裝仍在麥克風前。 | 固定人物的任務與位置，服裝和髮型才有比較基準。反覆回到熟悉的東西，可把下一次停留縮短。 | 11A 保留灰色走廊與灰外套，開合越來越急，每次只看下顎附近的輪廓、散髮與表情。若只記得圖形就刪減轉場。 |
| [Diesel《Keep the World Flawed》報導](https://www.thedrum.com/news/ad-the-day-diesel-s-unorthodox-love-story-celebrates-romance-big-ears-and-misshapen)與[時間索引](https://framethrower.ai/commercials/diesel-keep-the-world-flawed-2018)。0:18 男主角在燈下，0:26–0:31 洗衣店藍紅服裝，1:14 孩子笑著抬頭，開場的外觀線索又出現。 | 讓小線索在後段改變意義。借用回收方式，跳過外貌評價。 | 11A 在兩次收拾整齊後又被風吹亂。11B 讓開頭的一次亮紅在三排重現。若第一個變化就已給完答案，第二個變化要帶來新的節奏。 |
| [Gucci《The Gucci Lido Campaign》時間索引](https://framethrower.ai/commercials/gucci-the-gucci-lido-campaign-2026) 0:11 腳與濕沙，0:30–0:32 逆光門、室內紅裙、海面，0:38 與 0:46 兩度出現剖開的李子，中間有一滴水。 | 大小與材質輪替。鞋、裙擺或果肉可用動作決定回看的時機。單一飽和色留在暗處會讓觀眾自己找。 | 11B 取暖灰地板、深藍外套及酒紅鞋。鞋面受光後接她往下看，再把同一腳步編成錯拍。若無聲只像排版展示，優先改動作時差。 |

## 兩套實查與搭配決定

這次對照 W47-P001、P009 的單品類別。素材取自 W47 同類實拍試片，列號是研究線索，無意認定確切商品、成分或購買紀錄。每條證據只支持相應特徵。

### 立領短外套

- 秀場與街頭。[ELLE 2026 秋冬整理](https://www.elle.com/fashion/shopping/a70836261/best-funnel-neck-jackets-trend/)列出伸展台高領及巴黎、柏林街拍示例。剪裁才是可借用的特徵。
- 編輯與零售。[Vogue，2026-11-20](https://www.vogue.com/article/winter-coat-predictions-2026)討論包覆頸部的剪裁，[Who What Wear，2026-12-09](https://www.whowhatwear.com/best-zara-hm-fashion-items)列出高領選品。兩者都無法決定台灣應穿多厚。
- 在地比對。[UNIQLO 台灣 484709](https://www.uniqlo.com/tw/zh_TW/product-detail.html?productCode=u0000000053001)有防風立領類別。通勤走到室內的情境，選可開合的薄外層、淺色內搭與深直筒褲。在下顎與內搭之間留對比。剪輯讓風跟著開合停下是喜劇處理，沒有實測抗風效果。

### 酒紅繫帶平底鞋

- 穿搭照片與款式。[British Vogue，2026-11-14](https://www.vogue.co.uk/article/velvet-ballet-flats-trend)收錄藍色絨面瑪莉珍穿搭，[美版 Vogue，2026-11-02](https://www.vogue.com/article/burgundy-ballet-flats-trend)支持酒紅平底鞋與搭帶款式。兩個網站同屬 Vogue，僅算一個編輯體系。沒有找到足以支持該組合本地普及度的資料。
- 在地比對。[CHARLES & KEITH 台灣](https://www.charleskeith.com/tw/CK1-70920205_BURGUN.html)有多帶酒紅平底鞋，[HERLS](https://www.herls.com.tw/products/js2609wr)有牛皮雙帶酒紅鞋。不能推成同款單帶絲絨鞋。以乾燥的咖啡店為場景，深色九分褲露出腳背和細帶，鞋面穿越窗光。若改皮革，要重新試反光。兩案均無在地銷量或品牌背書。

## 怎麼把下一期週報接上

[週報指示](../../../03_research/perplexity_task_prompt_day1.md)維持原有 CSV 欄位。每筆 notes 留下來源直連、文章日期、各自支持的特徵、台灣調整、畫面動作。[匯入器](../../import_perplexity_export.py)會提示需補證據的列號，保留歷史資料相容性。此處只改 Mira 庫內範本與匯入器，尚未變更外部 Perplexity 排程。

在專案根目錄執行 `python 10_automation/check_trend_notes.py 10_automation/runs/2026-W47/source_perplexity.csv --as-of 2026-12-15`，20 筆全數需要補充。原檔不變。改用[兩筆示範](evidence.csv)則兩列皆通過格式檢查。示範是補證明細，不能取代完整週報。程式只查欄位、網址外形、網域及日期，沒有驗證內容、時效、來源獨立性或銷量。人工逐條看完再寫下「能說到哪裡」與「決定改哪一拍」，否則留作造型提案。
