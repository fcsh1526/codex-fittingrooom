# 第 13 支｜12/16 預演與定裝 v1

[五個概念與聲音構想](README.md) · [原創預演程式](boards13.py) · [前五案回看](../2026-12-03_creative/REVIEW.md#五案結算與下輪)

## 第 3 步 · 導演選 B，使用者尚未選案

A 追白點落地、鞋尖回彈、耳邊回收。剪到全身時白點變小，在花紋和地面間容易跟丟。B 改變整片黑白面積，第一眼把前景當裙子，下一眼看清桌上飲料，最後人物用真的裙襬回應。偏好 B 是導演對手機易讀性的預測。若第一眼就認出傘，先改開場遮幅。若最後只記得飲料，改拍手指捏裙的對位近景。兩案仍待首看反應。

B 第一稿杯與傘錯開移動，像在飄。最新版整杯共用位移與縮放，柄連到杯口，移開時保留兩層輪廓。預演省略朋友的手，實拍要看得到持杯支撐，避免道具自走。

兩片本機 tmp/mira-dot13/，均為 14 秒、540 × 960、24 fps、H.264、無聲原創插畫。解碼各 336 格、時間戳完整，無時間警告或重複縮圖警告。另查編碼後每秒抽格及接點圖。未經人工原速試看，不能據此驗收人物動態。重建時由本目錄執行 `python boards13.py 新輸出目錄 --movies`，需 Pillow、FFmpeg，影片拒絕覆寫。

| 本機檔案 | SHA-256 |
|---|---|
| 13A.mp4 | 8171065879da2bda0301c00dbc6a2d9139df3ec369299e4ce3ff7f8d1cc908d0 |
| 13B.mp4 | 43bd98e1c6cbfd0304b39743cdb6fdb8579af88fdfc67d1eba1cba14c58c6c4c |
| 13B_M01_hero_v1.png | 5263bedd7e29591b32e555d0c5b51d36ebf99e869204f0b91de1387c5bc34d8d |

## 第 4 步 · B 定裝候選，待目視確認

以現行 M01 v4 face + full 兩張參考，生成一張 941 × 1672 原圖。臉型、眼鼻與比例對照 v4，刻意把收起的頭髮改為下顎短髮。表情已有淺笑，回應時留一點眼神與笑意的變化。色彩與剪裁符合企劃。裙長落至小腿下段，兩鞋同色，前腳下方餘量約 4.5%，全身景勿再裁掉鞋尖。前景無道具，這張用於人物、場景和造型，片頭另做遮擋。

若核准，本輪只測「人看懂朋友的玩笑後，用衣服回應」能否看懂。鏡頭固定正面，人物位置不變。先用一組實際大小的前後景對位驗算，再進動態。

1. 0–3.6 秒只框黑底大白點與傘緣，藏起傘尖、傘柄和杯緣。定裝腰寬約佔畫面 25%，錐形傘頂直接拼腰容易露餡。保留輕轉，讓人懷疑是裙襬。
2. 3.6–5.85 秒朋友的手連杯往畫面左下移，這時才拉寬亮出腰線。手、杯、冰塊、檸檬與紙傘先做一組前景。驗證握點、景深、接桌影子及黑白兩層分離。固定店門、燈和地磚。
3. 5.85–11.8 秒 M01 先看向左下方紙傘，再輕提畫面右側裙邊，模仿一次小擺。抬眼看朋友，笑意略加，避免突然正臉推近。檢查指尖、點距和布料重量。
4. 11.8–14 秒朋友舉杯遮回，尾首對齊同一顆白點與速度。對位失敗就收在她回應後的笑。先驗證一次接點。

額外素材為朋友手持飲料及紙傘的近景、人物反應動態、音樂與冰塊聲。此時只有插畫和定裝，未送 Grok、H3、Drive 發布區或 Muse。12A 交付不變。

## 定裝原始提示詞

Create ONE beautifully observed, photorealistic vertical 9:16 fashion photograph for an independent Taiwanese fashion short. A native 9:16 upright full-body frame. Use the same fictional adult East Asian model M01, aged 25 with a youthful early-twenties look, from both references. The first image is the facial identity, the second is the same person's proportions, build and frontal facial geometry. Match her eyes, natural brows, nose, lips, jaw, real skin, dark brown eyes, and fine dark hair precisely. Change clothes, styling and setting. Hair worn down in a silky natural chin-length espresso bob with an easy part, one side tucked behind her ear, very small pearl studs.

A candid little moment just outside a beautifully aged deep teal painted café in Taipei. A friend is lining up a photograph. She watches that friend near the lens with a glint of curiosity and a tiny, barely starting closed-lip smile, warm and alive. Facing us squarely, relaxed shoulders, natural slight weight shift, feet a hand's width apart and one toe a little forward, both arms hanging comfortably, fingers individually relaxed by her outer hips, clear of her waist. Show head all the way to both shoes on the ground with headroom and pavement below. One person only.

Look: fine compact ribbed dark cherry burgundy long-sleeve knit crewneck cut just to the natural waist, fitted and softly skimming, clean neat hem meeting the top of the skirt with no exposed midriff. A warm ivory, fully lined matte fluid crepe midi skirt with classic neat small black polka dots, each about 1 cm round, spaced about 4 cm apart. A narrow clean waistband, smooth across hips then gently flared bias-cut A-line with a beautifully weighted flowing drape ending just below the fullest part of her calves, revealing ankles. Slim elegant silhouette, no gathers, no stiff pleats, no volume or petticoat. Black leather Mary Janes with a single slim strap, low block heels and soft square toes. The two shoes match.

Centered composition with precisely visible level waistline, head about 8 percent from the top, heels about 10 percent from bottom, both feet clear. Level camera at waist height, natural 50mm perspective, clean silhouette. Behind her, faded petrol-green wooden storefront, softly reflected trees in glass, warm globe sconce off to the side, just a sliver of scalloped striped cream and terracotta awning high in frame, warm pale worn tile at her feet. No line or door frame growing from her head. Open uncluttered foreground, especially lower left for later staging. Absolutely no objects in front of her, no parasol, glass, table, bag or other people. Soft directional afternoon winter sunlight reflected from pale buildings, gentle real shadows, luminous warm natural face without excess retouching. Analog editorial color, fine detail in knit and hair, tactile and believable. No writing, branding, graphics, borders or collage.
