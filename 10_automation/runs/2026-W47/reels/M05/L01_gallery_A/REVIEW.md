# A《幫朋友留個位子》展廳首圖 v1

## 12/01 A 線 v5 已交付 Drive

使用者指定將 A 線上傳到 Drive。[12 秒 v5 成片](https://drive.google.com/file/d/1JktfmRk267dZf79mqROq7gx_5XoiawRB/view) 與 [IG 文案](https://docs.google.com/document/d/1NSlX-Wd9Fqlgf-X7I61EQno2IIT9nSFfAGk5JXuV59k/edit) 已核對位於 W47 資料夾。雲端影片與本機同為 3,610,283 位元組，文案已回讀。IG 狀態為可發布，尚未發文。

和朋友約看展，莓紅紗裙配一件黑色薄針織就夠了。

平底鞋和小方包也選黑色，全身留一個亮點，視線自然會落在透光的裙襬。

## 12/01 開場接點 v5

使用者看 v4 後指出開頭約半秒有卡接感。逐格核對，實際切點在 0.75 秒，第 17 格到第 18 格（從 0 起算）從裁切中景跳至同姿勢全身，並從另一支素材起點重新起動。v5 移除這個接點，開場連用朋友入鏡原片的前 66 格，到 2.75 秒才切 M05 回應的中景。反應鏡從原片第 18 格接起，3.5 秒後與 v4 使用相同畫格及剪點，兩版壓縮音軌雜湊一致。本次未新增生成。[重製方式](render_gallery_v4.py)使用參數 `--version v5`。

已完整解碼 288 格、12 秒，核對原接點及新接點相鄰畫格。以 144 × 256 縮圖量測原接點相鄰畫格平均亮度絕對差，v4 為 43.95，v5 為 0.23。新版匯出 `M05_L01_gallery_full_v5.mp4`，SHA-256 `33e85f8cabd49b81f735ad150d1e37aa37bc9e76af34585dc777913c6e761307`。12/01 使用者收到此版後回覆「ok」，A 線以 v5 為目前確認的剪輯版。使用者隨後明確表示「A線也可以發IG」，核准此 12 秒 v5 發布至 IG，待手動發文。Drive 上傳未通過自動授權審查，本次未交付。

## 11/30 展廳互動 v4，12 秒剪輯已確認

使用者在收到本版影片及修正說明後回覆「OK」。確認對象為下列 v4 匯出；A 的 IG 發布及 Drive 交付另待指示。

使用者肯定 v3 的概念及朋友從右側入場，指出 M05 身後原本留白的牆多出一幅畫、手指碰到左側畫布，前半段轉身過大，來人看似從身後變到側面。要求把朋友定在鏡頭側的右前方，M05 朝近正面回應，維持看展時愉悅而克制的神情。朋友可只露肩背。這些是本案的修正；不以固定 90 度作所有影片的表演規則。

從畫布內已核准的首圖 21865d7d-38bc-4719-9880-7d2d97896be0 單次補拍 10 秒。原片 M05_L01_gallery_friend_v2.mp4，識別 3cc84282-3e8d-42a9-b3fe-405f4ea3ffb4，SHA-256 96f86ebec6213b4b56a19acfe7b5ce35d0a96457ebd5dd07a0fa8dc1e2e18055。朋友一律從鏡頭右前側出現，雙手留低，小黑包由主角右手提著。眼神先由左畫轉近正面，短暫微笑，之後回看左畫。採用的鏡頭看得到微笑，朋友多數時間只剩前景輪廓，對話感仍淡。

開場 0–0.75 秒呈現看畫視線，0.75–3.50 秒沿用前一支補拍最前面朋友走入右側的 66 格，在抬手與牆面改變前離開。後段用新拍攝的同一段動作連續切中景、全身與表情，再回全身。剪接檢查時排除先見肩、肩頭消失又重新入場的版本。已比對各接點的牆面、手、臉和朋友來向，未見新掛畫或碰畫；右側遠處既有作品在首圖已存在。影片 720 × 1280，24 fps，12 秒，完整解碼 288 格，配樂及腳步沿用 v3 音軌，峰值 −12.4 dB。檢視方式為原片抽格及匯出接點對讀，整片連續原速聽看待複核。M05_L01_gallery_full_v4.mp4 SHA-256 5240ac4d6b6b43530cf62a8e17b3ff34b8f3153a2334f8dd646ba3d62474ac2f。[精確切點與輸出](render_gallery_v4.py)

11/30｜交付 4.33 秒回望修剪 v2 後，使用者先回「好」，隨即澄清「不是，A線太短了」。v2 留作中間段，先前將「好」記為接受的判讀撤回。

## 展廳 12 秒 v3

沿用 Grok 畫布上原先已上傳的展廳首圖，識別 21865d7d-38bc-4719-9880-7d2d97896be0。補拍一次朋友從右側入場、在畫前互動的原速 10 秒素材。沒有重新傳送先前被擋下的第 46 格擷取圖。新原片識別 8e760ed3-f0f7-49c5-81a1-85a500136d07，下載 10.04 秒，241 格，SHA-256 da993e4d1eb1157c2e434c305619ba21a3ad14e19cf9313973fa90e402429c5e。

12 秒剪輯採 v2 的 104 格，再接新片的 184 格，右側肩背出現後兩人伸手指畫，切回裙襬與鞋，再以全身收尾。保留右側腳步音效及新增原創配樂。補拍中 M05 自己也指畫、包包換手，實際換手過程不清楚。完整解碼 288 格，720 × 1280，24 fps；已抽查視覺與音軌峰值，整片原速聽看待複核。匯出 M05_L01_gallery_full_v3.mp4，SHA-256 c6e0b44372e00f89ebc0bdbf44b39563d6f7aa9cea34ff6b3b73f63c86b0a21b，待使用者審片。[選段、裁幅及聲音](render_gallery_full.py)

## 11/30 回望修剪 v2

使用者喜歡 v1 前約兩秒；回望後像對空氣演戲，整身轉向也顯得僵硬。這項回饋適用於本鏡，取代先前對回望微笑可用範圍的判讀。

本機試剪 `M05_L01_gallery_reaction_cut_v2.mp4`，4.33 秒、720 × 1280、24 fps／104 格，SHA-256 `81c7314ee225e18f76acf8dcc3454591848f8c69387f3aceb1a520b2441c31c3`。前 46 格保留原大全身，從 1.92 秒起同源原速切到裙襬與鞋，剪去原版長時間側身微笑的尾段。右聲道先出現來客腳步，右下地面局部加入接近的淡影。學習重點是觀眾須先察覺來人，角色才有回應對象；保留的原素材仍只有小步騰挪。已完整解碼、抽查接點與音軌峰值，原速整體聽看與使用者回饋待補。[匯出與音效、投影設定](render_reaction_cut.py)

原擬用 v1 第 46 格接拍，傳送新擷取圖到 Grok 的動作未通過自動審核。未上傳，未送出新生成。此版使用既有影片本機剪輯與合成。

## 11/30 第一次展廳動態

已下載 `M05_L01_gallery_motion_v1.mp4`（SHA-256 `b58a5bfc9677dd4191538a852531da4167355d2de8e07ec9da349aeece156103`），完整解碼 145 格，6.04 秒，720 × 1280，24 fps，含 AAC 立體聲。畫布的「製作影片」直接送出預設 Animate this，當下已停止；Grok 回報當時只讀圖。確認單一首圖後依指定分鏡出片一支，首圖識別 `21865d7d-38bc-4719-9880-7d2d97896be0`、影片 `f5d6932a-aca8-417a-a29b-55f809b5c443`。

每半秒抽格對照左牆與鞋位。開頭看畫，約 1.5–2.5 秒轉向右邊，笑意和回應畫外人的動機可讀。她有往畫面左側移一些位置，但肩、髖和雙鞋也一起轉成朝右的側身，留出站位的意圖較弱。後段雙鞋站定、裙形變化小，外紗慢半拍落下的服裝重點不明顯。原片可作回望朋友的表演素材。播放器確認為 1 倍速，未取得完整連續原速審看，以上以下載原片抽格為據。待使用者看這版。若補鏡，優先用腰到鞋的固定構圖，只拍側挪、收腳、停穩，把回望留給本次原片。

11/30 使用者看過這張展廳首圖後回覆「ok」，確認以此精確版本開始讓位動態試拍。採固定全身鏡，先看右方來人，再向畫面左方讓半步；觀察雙腳站穩後外紗的餘動。

2026-11-30，接續 W47 的 Mira 導演路線。使用者的「繼續」接在 B 成片交付後，本輪依原雙片計畫推進仍在走位預演的 A。對照[兩案及同造型預演](../../../../../workflow_audits/2026-11-26_Df6_nBeA1eq/READOUT.md)。

**首圖。** 本機檔案 `M05_L01_gallery_opening_v1.png`，941 × 1672，SHA-256 `7b6ce9cf1ec45c5f791ea9e8780211f3329562c002bfa37ecd988ace73a2a607`。以 M05 v1 臉部、全身參考及已核准的 L01 莓紅裙全身定裝生成一張。畫作位於左側牆面，M05 位在畫面中央稍右、站定看畫，右側留有展廳通道。黑色薄針織、莓紅內外裙、右手方包和兩隻平底鞋可辨。實際人物約佔畫高 82%，比設定的 78% 更近。

**分鏡用途。** 原先的開場中景可從這張全身構圖取景。下一拍讓朋友的腳步從右邊傳來，她先轉眼，再往左讓出半步。鞋停後以同一段動作裁近，觀察外紗是否自然多晃一下。這張只呈現看畫的起點，使用者逐圖核准及動態效果均待確認。本輪 Grok 用量為零。

**生成提示原文**

Create one photorealistic portrait 9:16 full-person first frame for a contemporary Taiwanese fashion film. First two references define M05's face, side-parted short dark bob and proportions. Third defines the exact costume: black fine-knit boat neck top, dark berry gathered chiffon midi skirt with matching shorter opaque knee lining and translucent lower hem, black bow ballet flats, small structured black handbag hanging from her own right hand, tiny silver studs. Preserve this entire look. A candid quiet moment in a real contemporary art gallery. At left edge a framed muted abstract painting on a return wall seen obliquely, with the painted surface and slim wood frame visibly in her sightline. She is near centre, slightly right of centre, torso gently angled left and face in readable three-quarter, eyes absorbed in that painting. Natural soft expression, feet gently apart, weight settled, no fashion pose, not mid-step. An open band of walkable pale stone floor on either side so she can later shift a half-step left to make room for a friend arriving from screen right. No other person visible. Eye level, 45mm editorial photography, complete head and both shoes with breathing room, human scale about 78 percent of frame height. Warm chalk walls, subtle afternoon side light through off-camera skylight catching the sheer edge, authentic fabric color and detail, restrained museum atmosphere, no labels, text, watermark or graphic overlays.
