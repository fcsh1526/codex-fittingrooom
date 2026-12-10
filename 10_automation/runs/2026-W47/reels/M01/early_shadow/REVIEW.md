# 試行 02｜《還有一張？》

12/10 定版｜使用者接受 H3 版並要求交接。[成片、文案與公開前注意事項](DELIVERY.md)。下方待比較狀態已結案。

## 12/10｜H3 重試第四張，保留 v1

使用者喜歡 12/09 的趣味，希望第四次快門更驚訝，指定改用 H3。使用者確認有權使用 H3_Cloud_Studio，並同意上傳笑臉尾格、投遞一支任務及使用 Colab GPU。先前 Grok 重試在開啟頁面時受用量審核阻擋，未另送 Grok。此次由主對話透過 Drive 交件與查收，Sol 負責後製。沒有操作本機瀏覽器。兩版均未獲發布授權。

### 本次實際流程

- 首幀取 take02/collar.mp4 第 144 格（從零起算）。原格 PNG 的 SHA-256 為 538832945e62e200b6da753987ba5331ce4d863430694e455eee16289f611e26。保留前三張，接回來後才依畫面調色。
- 任務 mira-booth-surprise-20261210-01。依成功任務使用 manifest.jobs，模式 frames，first 指向 assets 下的首幀，頂層 assets 留空。單支 5 秒、9:16、720P、intensity off、seed 1210。原始任務檔留本機 fourth_h3，不把可直接投遞的任務或私人素材放入公開庫。
- 12/10 台北時間 10:22 投遞，10:24 接單，10:40 開始，11:02 完成。G4、A100 無法分配，實際使用 L4。收據的 20.3 分鐘是 H3 執行時間，不能當成實際扣點。Drive 依資料夾直接列檔才能可靠看見 JSON 和 MP4，本次一般搜尋漏列這些檔案。running 包含等待時間，完成以 done 和輸出收據核對。
- 來源為該工作區 outputs 同名目錄內 surprise01.mp4，704 × 1280、24 fps、5.17 秒，SHA-256 2228b3986e9df91a492c61a413c1380c299d49b52790f433ae8091314b9acfb0。原版另存 fourth/one_more_v1.mp4。

### 表演指示

> One continuous fixed photo-booth portrait, starting exactly from the supplied frame. The fictional 25-year-old woman thinks the photo session is over. Her broad smile relaxes, her lips close. She leans forward slightly and tilts her head to inspect the lens, curious. At about 2.5 seconds the booth unexpectedly clicks again. She visibly startles: both eyebrows lift quickly, eyes widen and her lips open into a small round O. She freezes in that unmistakably surprised expression for a full half second, looking straight into the lens, before breaking into a warm embarrassed laugh. Let the surprise register clearly before the laugh. Natural playful acting. Keep her exact facial features, skin tone, hair, navy jacket, stationary red curtain and soft constant lighting. Hands stay down. Entire face stays in frame. No spoken words, camera movement, cut, visible flash or text.

這次把收笑、探看、眉眼突然張開、嘴成圓形和笑場分開寫，第四張更容易辨認。原片最大表情偏誇張，張嘴維持時間也偏長。這只支持本片選格，尚不能把差異全歸因於模型，兩版提示和生成方式都有改變。

### 剪接與驗收

[重製程式](fourth_h3/build_h3.py)沿用前三張配樂和相紙，捨棄 H3 原音。執行參數為 `--in-frame 0 --catch-frame 75 --out-frame 124 --native-flash-frame 71 --speed-range 79 103`。原片有短閃光，勿重疊第二次。第四聲對齊成片格 228（9.50 秒），相紙另取反應剛出現的格 232，較聲音晚 4 格。為保留臉部上下範圍，以暗酒紅補兩側。原片格 79–102 加速縮短張嘴，格 265 起出紙。下次可測試更小的嘴形和較短的停留。

本機 fourth_h3/one_more_h3.mp4 及私人 Drive 同一任務輸出夾內同名檔，大小均為 6640556 位元組。本機 SHA-256 3d9663c0c46e9adddc7e65d90d5a43a79afe8b1bfe994d0f4c9a35f4a869bcec。相紙 four_prints.png 和抽格 review_cut.jpg 留在本機。已核對 v1 雜湊不變。新版 720 × 1280、24 fps、16.04 秒、48 kHz AAC，385 格完整解碼，峰值 −3.9 dB。已抽看接點、表情、膚色與出紙，未完成連續原速視聽。待使用者比較兩版。

## 12/09｜《還有一張？》完整初剪 v1

使用者對前三張回覆「很好，繼續」。本次續接原近景，未另傳圖片。Grok 原片選單的「擴展」可續拍，「擴展影片」播放器按鈕只放大預覽。較長提示嘗試後未見可用成品，扣點未知。短提示得到[十二秒延長版](https://grok.com/imagine/post/b25d164d-709d-426c-9818-09d5a37d05e4?conversation=84f66595-f926-4365-9ee5-d2205cb5f4d2)。頁面曾延遲顯示新縮圖，應先查作品時長及歷史再決定是否重送。

> Same locked booth camera, same woman and warm light. Her smile relaxes. Thinking the photos are done, she tips her head sideways and leans closer to inspect the lens. A tiny light catches her attention. Still leaning in, she raises her eyebrows and parts her lips in a surprised little O, then laughs. Keep her face visible, hands down, no cut, no flash, no text.

表演只有輕微靠近和抿嘴，沒有明顯驚訝。採用第四聲無倒數、隨後笑開的反應。是否看得出「以為結束」待真人回饋。前三聲有提示音，第三聲後兩音收束。第 221 格突發快門，第 270 格切至模擬出紙口。四張取自同一批畫面，依序為前三張預覽格 48、105、154 和延長原片格 209 經調色。第四張裁得最近，最後從上方出現。保留出完後約 1.86 秒供閱讀。出紙口為製作的動畫，沒有另拍實景。

[重製剪輯、聲音及取格](booth_finish.py)讀取 wide01/three_photos.mp4 與 fourth/extended.mp4，使用 [strip_live.py](strip_live.py)。延長原片 289 格，SHA-256 a0a07af5f583de2f4be3e46cb3fdfe4a259cb24b9d532cd481a034585e62e267。只取格 145–257 接在預覽格 156 後。相紙另存 fourth/four_prints.png。

本機 fourth/one_more_v1.mp4 為 16.25 秒、720 × 1280、24 fps、H.264、48 kHz AAC 立體聲。SHA-256 9c5e6dd39949280a84a54326c27c18b37d921a000e7568c372e8033367b2a3ae。已完整解碼 390 格，音峰 −3.9 dB。檢視延長段表情、兩段接點、第四聲前後和出紙順序抽格。未完成全段一倍速視聽驗收。完整初剪待使用者回饋，未交付 Drive 或發布。Git 僅同步文字和程式，媒體留本機。

## 12/09｜全身已取回，前三張有聲預覽

使用者明確回覆「同意」採用 v6 並上傳 Grok 製作第二鏡，隨後指示繼續。先前待授權狀態解除。主對話使用內建瀏覽器，依下方英文提示送件一次。[作品](https://grok.com/imagine/post/67ad17d1-9bd8-4014-b8bb-de4c9208f3f6?conversation=657ef4e5-5629-45ff-ba38-a4ef65c1dbcc)。本機 wide01/wide.mp4 為 704 × 1248、24 fps、145 格、6.04 秒無聲。SHA-256 b62ec344472ec2449ace360dbd9910b998de61f7986927a471cf18a78fcef42a。

[剪接及聲音重製](wide01/three_photos.py)需本機原片。wide01/three_photos.mp4 為 720 × 1280、24 fps、165 格、6.875 秒、48 kHz 雙聲道。SHA-256 b15a46b6c3fe197e35a1dcaa1dca2eb5a4f5f2903afeb12ef56ec4bde7ac0dcd。只備份文字和重製程式至 Git。

- 近景 take02 格 40–90 接全身 wide01 格 10–66，略過起頭等待與後段鞋尖轉向。放領後仍有淡笑，第二張較端正。全身保留鞋底，依上次預覽調色。
- 接回 take02 格 103–144 笑開。自製撥弦、倒數及機械快門。閃光在輸出格 51、108、151，從 0 起算。末張短停是預覽收尾，正式版需鬆開表情再接意外快門。相紙取曝光前的乾淨原格，勿截白格。
- 已完整解碼兩片，檢視全身、手部與鞋位抽格、剪接兩側、片尾及臉部局部。初版尾格未完整輸出，修正後驗到 165 格且第三次閃光後回到笑臉。音峰 −3.9 dB。未完成連續一倍速視聽驗收。全身臉較小，近景較清楚。
- 下一段需她以為結束，笑意稍退，向前看機器，第四聲才意外拍到。接出紙揭露四張。可先評估 take02 末格為續拍來源。尚無本預覽、成片或發布核准。

## 12/09｜膚色確認，第二鏡未送件

使用者對膚色問題回覆「ok」。以 wide_cut_tone_v2_24.mp4 作為比對基準，保留原始 v6。自動權限審核拒絕將私人 v6 上傳 Grok，理由是本次回覆只明確涵蓋調色。待確認採用此全身圖並同意送至 Grok。零次生成。未核准成片或發布。

確認後僅送一次 v6，9:16、720p、6 秒、無聲。立即鬆領以便接上近景，手自然落下，收笑拍第二張。保留鞋底和紅簾位置。回片再依實際亮度調色並查閃光兩側動作，避免重複提領或停格。預備提示如下。

> Locked full-length photo booth shot, identical framing, face, outfit, soft frontal light and burgundy curtain throughout. Start in motion. She immediately releases both sides of her collar, letting her hands fall naturally to her sides, one just ahead of the other. The collar settles. Looking straight at the booth lens, she gently suppresses her smile, stands a little taller and holds a composed passport-photo expression for a beat. A tiny hint of amusement returns to her eyes. Natural breathing. Both shoes stay planted and fully visible. No zoom, cut, flash, text or sound.

## 12/09｜膚色連戲修正，待看預覽

使用者指出臉似乎變黑。取額頭中央及左右臉頰小區域，按 RGB 加權估算畫面亮度（0–255），用於同片比較。角度、陰影及取樣位置會影響結果。v4 約 187、192、194。take02 第 0 格接近，放領前及 v6 原圖已較暗，舊預覽全身約 174、180、178。剪接輸出只占部分差異。往後檢查臉部時一併比較起始圖、動作後和成片輸出的膚色，避免只看五官與構圖。

本機 take02/wide_cut_tone_v2_24.mp4 及 tone_final.jpg。保留原圖與原片。近景逐漸增加調色強度，全身沿用亮部曲線，稍減黃褐感，暗部盡量維持。這是整鏡調色，衣服亮處、手和背景也會受影響。全身抽格約 188、193、191，近景末段略亮。720 × 1280、24 fps、95 格、3.96 秒無聲。全段解碼及抽格檢查完成，未驗完整原速。SHA-256 35562ebbd685474b7025996c057df3432125b6a2df0ab1d8eddc4334d249f9c9。未生成新動態。全身仍為靜圖，待看調色與造型。正式動態到位後重新取樣，勿重複套色。

重製指令（專案根目錄）

```powershell
& ./openmontage/.local/bin/ffmpeg.exe -loglevel error -i 10_automation/runs/2026-W47/reels/M01/early_shadow/take02/collar.mp4 -loop 1 -framerate 24 -i 10_automation/runs/2026-W47/generated_images/2026-W47-001/looks/2026-W47-001-L02/reel/M01_booth_v6_candidate.png -filter_complex "[0:v:0]trim=start_frame=40:end_frame=91,setpts=PTS-STARTPTS,scale=720:1280:in_color_matrix=bt709,format=gbrp,setsar=1,split[n0][n1];[n1]curves=r='0/0 0.28/0.28 0.58/0.61 0.82/0.856 1/1':g='0/0 0.25/0.25 0.52/0.567 0.69/0.745 1/1':b='0/0 0.25/0.25 0.52/0.575 0.65/0.713 1/1'[ng];[n0][ng]blend=all_expr='A+(B-A)*min(1,0.45+N/40)',fade=t=out:s=49:n=2:color=white,format=gbrp[a];[1:v]crop=756:1344:92:104,scale=720:1280,format=gbrp,setsar=1,trim=end_frame=44,setpts=PTS-STARTPTS,curves=r='0/0 0.28/0.28 0.58/0.61 0.82/0.856 1/1':g='0/0 0.25/0.25 0.52/0.567 0.69/0.745 1/1':b='0/0 0.25/0.25 0.52/0.575 0.65/0.713 1/1',fade=t=in:s=0:n=3:color=white,format=gbrp[b];[a][b]concat=n=2:v=1:a=0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" -map "[v]" -an -r 24 -fps_mode cfr -c:v libx264 -crf 16 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -movflags +faststart 10_automation/runs/2026-W47/reels/M01/early_shadow/take02/wide_cut_tone_v2_24.mp4
```

## 12/09｜從放領前切到全身

使用者回覆「dk3u3」，按注音暫讀為「可以」，保留 take02 近景。未擴及全身、成片或發布。以第 90 格（3.75 秒，從 0 起算）為動作參照，接[全身 v6 候選](../../../generated_images/2026-W47-001/looks/2026-W47-001-L02/reel/REVIEW.md)。雙手高低及領型可接，微笑略收，待使用者看圖。

本機 take02/wide_cut_preview.mp4 為無聲構圖預覽。24 fps，取原片格 40–90，最後兩格轉白，接全身靜圖 44 格，從白色三格恢復。v6 取左上 (92,104) 寬 756 高 1344，輸出 720 × 1280。已抽看切點前、白格、全身，未驗完整原速。靜止只供看構圖。確認後從鬆領接起，手放下，收笑站好拍第二張，留第三張笑開、第四張意外快門。未送新動態。

## 12/09｜take02 近景已取回

以核准 v4 及下方提示送 Grok 一次。[作品](https://grok.com/imagine/post/1be7f9af-a9d9-4781-a787-df8fc6c01a70?conversation=84f66595-f926-4365-9ee5-d2205cb5f4d2)。Sol 無法連到主對話的內建瀏覽器，由主對話在內建瀏覽器完成。無本機桌面操作。原檔 take02/collar.mp4，SHA-256 88ca5ac4522c6dff702864673d0a4a1579d25dd8fa31536909d478232e6cb0a3。H.264、704 × 1248、24 fps、145 格、6.04 秒、無音軌。原片和對照圖留本機。

全段解碼完成。已看 24 格時間表 review.jpg 及 faces.jpg 的原圖與第 0、72、110、144 格局部。播放器一倍速連續擷取中斷，未完成全段原速驗收。抽格中起始與放手後較接近 v4，紅簾和拉鍊穩定。約 2.5–3.5 秒低頭上望，畫面左手貼頰，領角沒有明顯遮住笑，不能宣稱遮嘴後身份已驗證。約 4.25 秒放手後仍微笑，5.5 秒後才笑開。

導演保留近景候選，動態尚待使用者看過。可從約 1.7 秒起剪，縮短貼頰停留，快門後接同造型全身。若堅持藏笑，改設計起始姿態使領口靠近嘴角，勿拉長布料或照原提示重送。第四聲偷偷拍到的反應仍需另拍。無成片或發布核准。

## 12/09｜核准快照亭 v4 首幀

使用者回覆「v4 ok」。核准範圍為[這張近景](../../../generated_images/2026-W47-001/looks/2026-W47-001-L02/reel/REVIEW.md)作為故事 04 首鏡來源。保留原檔名及雜湊，取代 v2。take01 不沿用。全身接鏡要跟新圖的臉、袖扣、領型與紅簾一致。動態、成片及發布另審。

take02 預定直幅、6 秒、720p、無聲。先核對第 0 格，提領時看布料是否被拉長、手是否擋眼，放手與笑開後再對照五官。另看原速動作、停留長度及可用剪點。

> One continuous locked eye-level close portrait in this photo booth. Preserve her exact face, framing, navy jacket, cuffs, zipper and red curtain. She tries to stay serious for the photo. A tiny smile escapes. With her hands already holding opposite collar edges, she gives a small playful shrug and dips her chin just enough to briefly hide one corner of her smile behind the real collar. Her eyes smile. Hands stay apart, cheeks and eyes visible, fabric keeps its size. She releases the collar, straightens and tries to look composed again, then breaks into a warm spontaneous smile with time to see it. Natural subtle timing. No cut, zoom, flash, text or sound.

## 12/09｜首鏡停用，保留故事 04

使用者覺得影片臉孔很怪，懷疑首幀已偏。前次審查重視提領與節奏，漏做同尺度臉部對照。v2 的歷史核准保留，本片暫停沿用。take01 只留診斷，勿抽作相紙或下一鏡參照。

將 M01 v4 全身基準的正面臉、定裝 v1、v2 和原片抽格並列。24 fps 從格 0 起，檢視 0、8、17、36、72、82、90、107、119、131、140、144。對照圖 take01/face_comparison.jpg 在本機，僅裁切與縮放。v1 就有低頭上望、眼下陰影及嘴角偏挑的觀感。v2 擴圖延續，影片格 0 與 v2 接近但較糊。放領後 4.96 秒及 6 秒笑開時，眼形、臉頰和嘴寬觀感又變。姿勢、光線、表情及小臉解析度均有影響，無法由抽格單獨歸因於遮擋。這次沒有補做全段原速驗收。

[近景修正與核准狀態](../../../generated_images/2026-W47-001/looks/2026-W47-001-L02/reel/REVIEW.md)。只新增兩張靜態。建議看快照亭 v4，待使用者認可才繼續。保留四聲快門和最後出紙。先讓她平視想拍正經照，笑意才出來，雙手分開，讓領角短暫遮到嘴角即可。新全身鏡須與選定近景同臉、同袖口、同領型及簾褶。

後續靠臉部表演的片，送動態前先對照核准正面與每張實際起始圖的同尺度臉部。擴圖後重查。首輪回片比第 0 格、遮擋前後、放鬆與笑開，再看原速。服裝核准和臉部連戲分開記錄。

**12/08 第 4 步，Grok 第一鏡已取回。** 採用核准定裝 v2 和下方英文提示，送件一次。選直幅、720p、6 秒、關音訊。實際 H.264、704 × 1248、24 fps、145 格、6.04 秒、無聲。原片在本機 take01/collar.mp4，SHA-256 為 8efcea6869b7a3a96ab1eb6a2a0ae4c1a06cf20300ddadf485fb629d317ea9ba。Grok 作品 8233644e-d46b-4cbc-a131-467c57668fd8，對話 304f05a4-9603-4a8a-a39e-b128947d64ac。媒體未納入 Git。

完整解碼通過。18 格半身抽樣及 6 格全身抽樣可見她提領遮嘴、側望、放手、裝正經再笑開。簾褶、腳位與門框在抽樣中穩定。雙拳遮嘴較多，約 1–3 秒停留略久，笑開靠近結尾。剪輯先保留眼神偏移，核對相紙出現的節拍與尾笑留白。播放器確認一倍速，連續擷取中斷，只完成部分動態抽看，未判整段原速或手指逐格通過。此為首鏡候選，尚無使用者接受、成片或發布授權。

**12/08 回到原流程。** 使用者決定之後再測 Colab。續接第 4 步，沿用 04 故事、快照出紙設計和已核准的 M01_booth_v2.png。依下方原提示試拍一段 6 秒無聲直幅，目標 720p。先核對 Grok 是否可用。原速看提領藏笑與鬆手的因果，查手指、臉、拉鍊及簾褶，再決定後段。尚未核准動態或發布。

**12/08 筆記本 v4。** 實際分到 T4、系統 RAM 12.7 GB，已釋放。Sol 改為分階段載入，保留定裝 v2 與原鏡頭。[離線檢查與接續方式](../../../../../workflow_audits/2026-12-07_colab/README.md)。尚無動態可審。

**12/08 續試。** 使用者回報排隊後僅取得 T4。[Colab 筆記本 v3](../../../../../workflow_audits/2026-12-07_colab/README.md)改依資源調整，沿用定裝 v2。縮小預覽僅用來檢查流程與動作，後續須另看實際畫質。

**12/07 首次執行失敗，未生成影片。** L4 與核准圖確認成功，建立環境失敗。[試拍筆記本 v2](../../../../../workflow_audits/2026-12-07_colab/README.md)已修正，維持原故事及定裝。

**12/07 單段雲端試拍已同意。** [首次連線](../../../../../workflow_audits/2026-12-07_colab/README.md)停在分配 L4。尚無影片可審，原定裝 v2 和劇本維持。

**12/07 雲端備案已備妥。** [選型、授權與重跑紀錄](../../../../../workflow_audits/2026-12-07_colab/README.md)。使用者希望盡量在雲端運作。定裝 v2、Wan 試拍筆記本及 Flow 同題提示已存私人 Drive。離線流程通過，尚未啟動雲端生成。公開 IG 用途先避開 H3 開放權重的地域疑慮。Grok 等額度重置。下方早先評估保留供追溯。

**12/07 後續｜Grok 額度用盡，等重置。** 使用者詢問 Colab 自行運行影片模型的可行性。維持原故事和已核准定裝 v2。暫停 Grok 驗證與送件。本次只查文件，未切換正式製作工具，未啟動 GPU、上傳或扣點。

### 備用生成方式評估

- [Google AI Pro](https://support.google.com/googleone/answer/14534406?hl=zh-Hant)與 [Colab 說明](https://research.google.com/colaboratory/faq.html)列出符合資格者每月 200 CCU。需查實際分配的 GPU、顯示記憶體、系統記憶體、暫存空間及每小時耗點。外部 API 費用另計。
- [MiniMax H3](https://huggingface.co/MiniMaxAI/MiniMax-H3)公開權重，採社群授權。要固定起始畫面，選 FL2VA，僅載入該工作需要的元件。[Diffusers 硬體說明](https://huggingface.co/docs/diffusers/main/en/api/pipelines/minimax_h3)列出單張 80 GB 顯卡搭配系統記憶體，或 24–32 GB 顯卡搭配 int8 與分批載入。壓縮後權重仍可能需約 75 GB 主記憶體，另留執行空間和下載空間。採用前核對授權。
- 資源不足時先評估 [Wan2.2 TI2V 5B](https://github.com/Wan-Video/Wan2.2)，官方有 24 GB 顯卡設定。若要先完成本片，也可評估 [Flow 首圖生成](https://support.google.com/flow/answer/16353334)，額度另計。
- 建議先試一個短鏡頭。固定原圖、直幅、機位及動作，提領藏笑再放開。比較五官、指尖、領子與拉鍊、簾褶及眼神，分記下載、載入、生成耗時與實際扣點。待有可用鏡頭後再估每段可用素材成本。各模型結果尚未實測。

### 先前接續位置

**12/07｜第 4 步，已核准定裝 v2 及 04 故事，待 Grok 驗證。** 使用者對定裝及故事回覆「ok」，接著指示「繼續」。無須再請看同一張圖。只用 M01_booth_v2.png 試拍，尚未上傳或送出生成。W50 缺週發布結構，本案沿用 W47。尚無成片核准。

Sol 已做[四格相紙出紙鏡頭](strip_live.py)。主對話用[測試剪輯](test_strip.py)將線稿的四次快門放進紙條，沿用配樂。已核對開始、出紙中、出完及片尾四個畫面，第四格最後出現，停留時四格均可見。[05 有聲預演](05.mp4)是本機線稿，正式版要換成動態原片中實際選定的四格。SHA-256 `f780ae0882c1e890aaa931dca4578767f6edb3522577c3c896bfa1ad077d0006`。

下一步在 Grok Imagine 完成人機驗證後，以 720p、6 秒、關閉音訊試一次提領。先檢查自然遮嘴和手指，再決定是否延續靠近鏡頭。預定提示如下。

> A single continuous live-action fashion shot in a vintage photo booth. Fixed full-length camera, same woman and exact outfit. With both hands already holding the navy collar, she playfully tucks her chin down and draws the two collar edges together just enough to hide her smile. Her eyes crinkle with restrained amusement looking straight into the lens. Hold the peek for one beat. She then lifts her chin, lets the collar fall open to its original shape, releases it and lowers both arms naturally to her sides. She tries to compose a serious expression for the next photo, then breaks into a warm genuine smile. Natural real-time movement. Feet stay planted. Preserve zipper height, ivory top, hands, curtain folds, door frame and lighting throughout. No talking, no flashes, no cuts, no camera movement, no text.

### 初次送看

2026-12-04，第 4 步待看圖。請先看 [04 有聲線稿](04.mp4)和[定裝 v2](../../../generated_images/2026-W47-001/looks/2026-W47-001-L02/reel/M01_booth_v2.png)。導演選快照故事，目錄沿用競案時的暫名。M01 v4 身份已核准，新圖、劇本和成片尚無使用者回饋。本輪兩次靜態生成，Grok 零次。確認 v2 後先試抿笑、收下巴、提領再鬆開。只要看到嘴角被領邊短暫擋住且眼睛仍在笑即可。不要拉長衣領。下一位可直接照下表接手。

## 1–3｜競案與試看

[三案、來源與事前判斷](IDEAS.md)。主對話負責選題及改稿，Sol 製作兩支 16 秒無字線稿。另一位 Sol 只看去掉案名的六格，次序為 02、01。以下是模型試讀，不能代替真人原速試看。

- [01](01.mp4)／[六格](01.jpg)。試讀較想看影子，記住「第三格人把手放下、影子還舉著」，沒看懂後面立領和揮手的關係。導演另見腳影浮起，立領輪廓很難分辨。保留影子先動的點子，另找輪廓更清楚的服裝動作。
- [02](02.mp4)／[六格](02.jpg)。試讀想等下一個表情，前兩格相似，最記得「把領子拉高，只露出眼睛」。導演據此選快照，將最清楚的衣服動作提前。原本三張相紙重播已知姿勢，改成第三聲後讓觀眾誤以為結束，第四聲才拍到沒準備好的臉。
- [03 無聲](03.mp4)／[六格](03.jpg)由 Sol 依改稿重畫。主對話做 [04 有聲](04.mp4)，畫面與 03 相同。四支皆 450 × 800、24 fps。01、02 各 384 格，03、04 各 408 格。均完成解碼，已看抽格。04 為 48 kHz 立體聲，峰值 −2.8 dB。連續原速觀感、音樂聽感及改稿後獨立試看待驗。

## 4｜實拍安排

單套 W47 M01 L02。她在紅簾快照亭想拍一張正經的照片。機位固定正對人物，正面柔光，兩側米白門框與腳下棕地板作對位。只在最後往前探，維持目光看鏡頭旁指示燈。全片無台詞。線稿畫了機器上緣提示視角，實拍用快門與相紙交代，避免相機出現在自己的視野裡。

| 預演秒數 | 動作、機位和服裝 | 聲音及剪點 |
|---|---|---|
| 0–1.8 | 從試拍中段取近景，她雙手攏領、略低頭，嘴角藏住，眼睛先笑 | 兩聲提示，1.25 秒快門定格 |
| 1.8–5.1 | 借閃光切回同一動作放領。正式版退到全身約兩秒，露出米白內搭、外套下襬、炭灰褲及黑鞋。她收笑站好 | 4.50 秒第二張。只在快門後短停 |
| 5.1–8.2 | 同軸中近景，繃不住，嘴角先鬆，肩膀跟著落下 | 7.33 秒第三張，兩音收束，提示燈熄滅 |
| 8.2–12.1 | 她以為拍完，微偏頭靠近看機器。人靠近，鏡頭留在原位。燈又亮，眉毛略抬 | 留安靜空隙，11.16 秒機械輕響，11.33 秒突然第四張，不誇張瞪眼 |
| 12.1–17 | 固定出紙口。四張從成片同一批快門格截取，第一張在紙端先出，第四張最後出現在上方，停約 1.75 秒 | 紙輪聲帶回撥弦，出完停一下。比較直接收在意外快門和保留相紙兩剪 |

[定裝審查](../../../generated_images/2026-W47-001/looks/2026-W47-001-L02/reel/REVIEW.md)。線稿第二拍只有半身，正式版要補全身。開場不能靠全身圖大幅放大取得清晰眼神。先試本人提領的幅度及手指，再依需要補同光近景並逐圖送看。相紙用實際四格後製，避免生成第五張臉。先用簡單出紙口，若需要新實景圖另記。服裝連戲檢查拉鍊停點、領邊高度和袖長，場景檢查簾褶與門框，尤其檢查開場半秒和每個閃光前後有無意外停格。若同一提領方法兩次失敗，改成只遮半邊嘴角或退回第 3 步。若意外快門讀不懂，先檢查第三張過後有沒有真的放鬆。

## 重製與待驗

以 Python、Pillow、NumPy 和專案 FFmpeg 依序執行 [render.py](render.py)、[revision.py](revision.py)、[sound.py](sound.py)。[核對值](SHA256SUMS.txt)以檔名列出，PNG 在定裝目錄，其餘媒體在本目錄。GitHub 保存文字、程式和核對值，媒體留在本機。第 5–6 步待實拍，尚無發布授權或成效。
