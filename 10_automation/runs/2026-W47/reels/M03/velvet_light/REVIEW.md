# 《鞋面進光》｜W47 M03 L01

12/03｜使用者看過 v6 後指出，鞋子隨光線紅黑變換有趣，揭曉之後的段落平鋪直敘。此為整片觀看回饋。回看《窗框》時，12 秒材質辨認之後，腳步又讓觀眾看見同一外紗如何擺動，全身笑容才作結。鞋案的離場延長了人物戲，尚欠一個關於同一雙鞋的新發現；本次回查原作編排，未啟動下一版。[窗框原始提案與節拍](../../../../../workflow_audits/2026-11-26_Df6_nBeA1eq/CINEMATIC.md)。

## 12/03 固定機位、向右聊天離場 v6｜24.54 秒

v5 退回。使用者指出後段桌椅消失、場景飄移，要求沿用原本向右的視線，像聊天般走開，取消正面朝鏡頭推近。v5 的抽查看到了笑與走出畫面，漏掉家具在相鄰鏡頭間的變化。後續固定場景的接續，先比對窗框、桌面與支腳、椅背及椅腳，並分辨人物遮擋和物件消失。

沿用 v4 的前 377 格和原片第 340 格接點。從這個姿勢續拍：右側畫外朋友已經在說話，她轉向右側、坐著笑答、站起後直接從右邊走出去。鏡頭在原地等她離開。新拍畫面中坐著回話的側臉可讀，站起後頭部超出直幅上緣，保留連續步伐與椅子在身後重新露出的過程。離席到片尾連續取同一條原片的第 1 至 212 格，固定取景，配樂沿用 v5 並縮短末句。

新原片 `M03_right_exit_take2.mp4`，Grok 素材 `95a346cf-7f86-449c-ad93-ae8f9511da68`，SHA-256 `de41259130b50bc7e786f1000edea798e0f63626cb886c27d0e16eb9d54cbdc4`。[本機有聲 v6](M03_velvet_right_exit_v6.mp4)／[重製程式](render_right_exit.py)。輸出 540 × 960、589 格、24 fps、AAC 48 kHz，SHA-256 `05e8ec50d3b5e94a612e260481b761125cbeaf4d58356d0f42fe8574360c4f14`。全檔解碼通過。比對接點、側坐、站起、行走遮擋及清場畫面，另在 270 × 480 的 213 格中逐格比對局部紋理。前椅腳 213 格皆能對回開頭，桌腳與杯花區可匹配 195 與 186 格。未匹配時段另以畫面抽樣查看遮擋，末格木椅、後桌、桌腳及杯盤可見。使用者尚待觀看 v6。

## 12/03 燦笑離席 v5｜25.71 秒

使用者表示 v4「光影還可以」，指定延長人物起身後的表演，對鏡頭外的朋友燦笑並同行離開。v5 保留 v4 的雙鞋明暗揭曉及抬眼，直到成片第 376 格。接點使用既有 `M03_velvet_standing_extension.mp4` 的第 340 格（從 0 起算），擷取為 `M03_departure_join_f340.png`。該格即 v4 中前傾起身的姿勢。

Grok 以此格續拍一次，10 秒、720p、生成音訊關閉。導演指示是辨認畫面右外的朋友，站直、笑開、順著朋友走出右側，朋友始終在鏡外。實拍有一段視線接近鏡頭，之後才明確轉向右方；起身時攝影機抬得稍晚。剪輯在她離椅時切至手、包和膝部，站定後回臉部。露齒笑、轉頭與起步使用連續畫格。第二個人維持畫外，最後隨肩包離開畫面收在窗旁空椅。延伸原有樂句，收在走出的動作上。

[本機有聲 v5](M03_velvet_departure_v5.mp4)／[重製程式](render_departure.py)。續拍識別 `7428944b-7723-4046-beaa-e8bd4da45f20`，本機原片 `M03_departure_take1.mp4`，SHA-256 `2e27dce47d7eba44c196d65d0e7fb8dc359aa2203b35cf7794e1ab294891bb9d`。輸出 540 × 960、617 格、24 fps、AAC 48 kHz，峰值 −14.1 dB，SHA-256 `1d00c736e83ebb174629b9ea9b107e0c18de2fc33be885f4db40ddd4579deb61`。已完整影音解碼，抽查續拍每半秒及成片接點、笑容、右側離場和空椅末格。v5 待觀看。

## 12/02 色差揭曉 v4｜16 秒

使用者指出 v3 後來變成人物展鞋。最初誤認左右腳穿不同色，正是想看到答案的地方。v3 流暢度及封存決定仍有各自收據。v4 另剪一版，原色原速，未新增生成。開頭先取原片最強色差並讓兩鞋同框，接著給出更寬的地面光帶。讓觀眾重新從頭看見同一個鞋扣、亮起、退光，直到雙鞋並回陰影，最後才切抬眼。

原片沿用 v3 的 M03_velvet_standing_extension.mp4。從 0 起算，取 [86,140)、[18,318)、[318,348) 三段畫格。首鏡 2.25 秒先提問，中間 12.5 秒保留完整連續時序，兩鞋與光影界線同框。尾鏡 1.25 秒笑一下收住。無字幕、無局部調色，另配兩個提問音與短句回應。[16 秒試片](M03_velvet_colour_question_v4.mp4)／[重製程式](render_colour_question.py)。540 × 960，384 格，AAC 48 kHz，峰值 −14.1 dB，SHA-256 `edc29e4581e62d2acf7dd348fd3f80e1f9ff07ff553cea22acd5a3324e551b24`。完整解碼，逐半秒抽樣看見開場色差、同鞋明暗變化及最後兩鞋接近同色。首次觀看能否自行讀懂，待使用者審片。

## 12/02 加長試片 v3｜20 秒

使用者指示「這個先存。接著再做新的」。已在本機成片目錄封存 `output/reels/W47/M03_鞋面進光_20秒_v3.mp4`，逐檔核對 SHA-256 與 v3 相同。

使用者看過 v3 後回饋「影片很流暢」，並詢問本次焦點是否為鞋。導演判讀：開場跟著同一隻酒紅絲絨瑪莉珍進入窗光，絨面明暗是主題。中段的抬眼與起身吸引目光，片尾將九分褲與鞋一起入鏡，觀看重心延伸至穿搭。這次回饋確認的是 v3 的流暢度。

使用者看過 v2 後補充「10秒太短了」。v2 保留為已接受的鞋面揭曉段落，加長版另待觀看。20 秒是這一支的剪輯選擇。前 10 秒沿用 v2 的構圖、速度與配樂，後 10 秒用同一原片續拍。場景留在咖啡館，導演意圖是讓她回應畫外同伴後起身，讓觀眾再從站姿看一次雙鞋與九分褲。

實拍動作為抬眼、低頭收腳、身體前傾、站起，再移動靠窗的腳。續拍鏡頭固定，站直時人物頭部超出原畫幅。在 14.58 秒前傾起身時直接切至雙手、褲管和鞋，把移動中的雙手當作接點。停穩後保留片尾站姿，酒紅鞋頭再次入光。10 秒素材接續處保持全景。同一鋼琴音色續寫一段樂句，在起身時落下新和弦。

[本機 20 秒試片 v3](M03_velvet_reveal_v3.mp4)／[重製程式](render_standing_cut.py)。續拍素材 M03_velvet_standing_extension.mp4，20.04 秒，SHA-256 `6a54640e812d98af79442f07127d9cc3356772e586f83875abe7916538aa539f`。輸出 540 × 960、480 格、20.00 秒、AAC 48 kHz，SHA-256 `4c753b8d1c7be244783257cc98a132b7d66b49a9d2ee16ce75af503c934c0d4c`。完整影音解碼通過，峰值 −15.6 dB。每半秒檢視一次，並逐格核對兩處接點。原速觀看感受及使用者對加長版的回饋待補。

## 12/02 同一鞋尖入光，動態試剪 v2

12/02｜使用者看過本頁 10 秒有聲 v2 後回覆「可以」，本片以此版收剪。下次遇到同款單品因光線而像兩種顏色，可試著讓同一個辨識細節留在鏡內，再跟拍它進出光帶。本片使用搭帶與鞋扣。

使用者詢問暗鞋和亮鞋是否為兩款，隨後同意跟拍同一隻鞋進光、再回全身。M03 v3 咖啡館定裝 v1 沿用。Grok 以該圖為唯一首幀，10 秒、720p、關閉生成音訊，送出一次。導演要求畫面右鞋斜向前移一個鞋長、越過固定窗光再輕轉，保持搭帶和鞋扣可見，另一腳站定，之後抬眼回應畫外朋友。實際移動的是靠窗的畫面左鞋，絨面隨轉動變亮，再回暗。採用已發生的動作。

原片 M03_velvet_motion_take1.mp4，Grok 原片識別 6dc013e0-2283-419f-8989-4d7bf0e368dd，704 × 1248，24 fps，10.04 秒，SHA-256 7caef8be677147f6362d9907b882b77738053020d4531f6e28e62962c9340e71。初剪 v1 在鞋往右時鞋頭逼近畫邊。v2 提早跟隨腳尖並放寬近景，約 3–5 秒可見酒紅高光，收腳後連續拉回全身與抬眼微笑。明處偏鮮紅。全片同一段原速畫格，另配原創輕鍵音。

[10 秒試片 v2](M03_velvet_reveal_v2.mp4)／[重製程式](render_single_shoe.py)。540 × 960，240 格、AAC 48 kHz，SHA-256 5cde6faccb070d3f01a70d4e81911c667bc98444c6a8ddc86a925d2501d89c81。已完整解碼並每秒三格檢視，音訊峰值 −15.6 dB。整片原速主觀聽看、發布與使用者觀感另記。

2026-12-02 接續 W47 的九分褲與酒紅絲絨瑪莉珍提案。12/02 尚無 W49 週企劃，本片使用既有 W47 造型。新片沿用 B《窗框去哪了》的局部線索、揭曉、全身搭配。使用者指出 B 中段換鏡略卡，精確時間及成因未定位。

## 分鏡與第一版預演

0–3 秒從陰影中的鞋開始，鞋帶可辨、鞋面近黑。3–7 秒沿地面移向前方的另一隻鞋，窗光映出酒紅絨毛，九分褲露出兩條鞋帶。7–12 秒拉回全身，人物坐在窗旁，望向桌對面的人。兩段運鏡在 4.5–6.5 秒重疊，沒有中途停住再起步。首圖實際已呈現一明一暗，因此先用雙鞋對照兌現看點。正式動態可讓靠窗的鞋尖略轉入光，在同一段原片連續保留轉動和停穩，再回全身回應同伴。聲音構想為從開場延續的咖啡店底聲，腳掌停穩時帶一聲輕擦。此次預演無音軌。

首圖使用 M03 v3 核准臉部與全身參考，新生成一張[定裝候選](../../../generated_images/2026-W47-003/looks/2026-W47-003-L01/reel/M03_L01_velvet_light_v1.png)，SHA-256 `4b9bb582724b3b054bdbbb4074df9cd3a540e7d42b5b32c37477ad49cc949874`。圖中頭部與雙鞋完整，靠窗鞋的絨光及對側暗鞋可讀。使用者尚待確認本次人物與造型。

[運鏡預演](M03_velvet_camera_v1.mp4)由單張定裝圖連續取景，540 × 960、24 fps，共 288 格、12 秒。已完整解碼、核對六個時間點，從暗鞋到亮鞋的移動不靠切鏡。人物和鞋尚未實際運動；原速觀看感受及後續真人物動態的接點仍待審。[重製程式](render_previs.py)。預演 SHA-256 `b320e9b6e069a5515b346a7d423e39ab9be547b0252ad611a02055673f86577a`。

首圖提示詞：

Create a single native 9:16 vertical full-person photoreal editorial fashion Reel source still. Use the attached face portrait and standing full-body photograph solely to preserve the exact same fictional Taiwanese woman's identity, side-parted waves, natural build and proportions. Concept: a narrow band of afternoon light reveals the short directional pile on a pair of deep burgundy velvet Mary Jane flats. A candid moment in a small Taiwanese cafe with a tall left window, mellow oak chair, light warm-gray terrazzo floor and a small table to her right rear, clear sightline to BOTH shoes. She has just sat down, her face turning toward an off-screen friend across the table with a quiet, expectant smile. Navy lightweight tailored blazer worn open over a cream cotton crewneck, charcoal ankle-length straight trousers leaving ankle clear, matching wine velvet flats with one slender instep strap each, tiny silver studs and a small black shoulder bag tucked beside the chair. Her nearer foot rests at the shaded edge of a sun stripe, able to slide slightly forward into it without crossing legs. Both toe boxes visible. Natural photographic 50mm perspective, believable skin, airy tactile light. Keep entire head and shoes inside vertical composition. No letters, collage, graphics or logos.
