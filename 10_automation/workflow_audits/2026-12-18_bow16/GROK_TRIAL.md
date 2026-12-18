# 16A、16B｜12/18 Grok 有聲試看版

使用者核准[16B 近景 v4 及揭曉 v3](REVEAL.md)，指定先用 Grok 試拍 [16A v1](OPENINGS.md)，再做 16B。三張輸入已核對原檔雜湊。16A v1 僅記為指定試拍，沒有 M04 真人臉孔定裝可供首幀辨識。W51 本機 review_sheet.csv 已更新。以下三鏡各送一次。未再生圖、未用 H3、未交付或發布。尚待整片試看。

## 試拍結果與取捨

1. A1。以 A v1 單圖做 15 秒無聲直幅，右手捏結、拉遠、回頭、轉身現盒、朋友收禮一次拍完。實際第一隻手未見袖口，接禮才見綠袖。首次露臉時已偏成熟，與 M04 v3 有差異。故事可供試看，角色一致性未過。若需修，先以同服裝、同場景、手捧禮物藏在身前的 M04 右肩回望圖鎖定揭曉點，核准後再拍。把 B 伸展雙臂的圖借作 A 中間幀會讓盒子失去藏身處。
2. B1。以核准 v4 起、v3 終，6 秒。實拍轉了不只一圈。原片很早出現紅色台面，剪輯先收取景再放開，約 2.1 秒露台、2.6 秒可辨發條。畫面中發條旋轉並不清楚，不能視為拍到發條耗盡。高速轉身時尾帶會甩到前側，前後服裝細節、表情及鞋型仍須看動態。
3. B2。重用 v3 當首幀，10 秒。她看到手指、抬手相碰、轉圈、屈膝、抬頭笑。指尖接近她的額頭，手指在她起身前就開始彎，收尾像輕握拳。可讀成一起謝幕，未精準拍成預演中有先後的回禮。先看此版再決定要不要另補尾拍。
4. 共同首尾幀仍有尺度差。B 硬接時第 121 至 122 格在 360 × 640 灰階的平均絕對差約 13.7。檢查底座和窗框，兩者垂直位移方向相反。逐步校正前段垂直尺度約 1.2%，九格交疊改善了背景但裙襬有重影。改為第 120–123 格四格交疊，原接點差值約 2.1，前後格相近。這只協助定位，無法代替觀眾原速觀看。
5. [trial16.py](trial16.py) 延用 14B 自製樂器音色重新作曲，降低試剪版布料聲。A 在小禮物出現時回到開場三音，B 圓舞曲減速停頓，指尖相遇時續奏，末尾兩記高低音。兩支均完整聽過輸出音軌。

## 交接

本機 tmp/mira-16-grok/。使用 Python、Pillow、NumPy、FFmpeg，對含三支原片的新資料夾執行 python trial16.py MEDIA_DIR。下列前兩支供試看，排除檔名含 trial 或較早的 B 無 v2 版本。原檔和試看影片只留本機。

|檔名|用途|SHA-256|
|---|---|---|
|Mira_16A_14s.mp4|試看，−16.3 LUFS，−2.0 dBTP|aa7c6e9223a97a60fd344e3480bc948f31ecaed553799ede380f48ff053e4ed7|
|Mira_16B_14s_v2.mp4|試看，−17.0 LUFS，−3.7 dBTP|a1e397eadedcb0df8a3698fa83ea3f1a99f9c02902ffd30f54fe4aff009253a4|
|A1.mp4|704 × 1248|8017814CE1102B8A274F2BA44291E30E78699CF6CB1DD77AA37AB0D03F9A4B4E|
|B1.mp4|720 × 1280|4C034498961BBA8B9F1904490C16F740B7C8D732C534DF1B4415B0B7B0908750|
|B2.mp4|704 × 1248|FFB610899126F31E57369D175452D647FE0973D784C5DCFB66DFE1BDF406EDEB|

兩支後製輸出放大到 1080 × 1920，24 fps，14 秒各 336 格，H.264/AAC。全片解碼與時間戳通過，無相鄰重複縮圖或字幕軌。分段抽查含開場、揭曉、手勢與片尾。B 第 132–136 格文字警示複看為窗景與人物，沒看到文字。尚無獨立原速聲畫首看或使用者整片接受。

## Grok 送出原文

### A1

One continuous fifteen second live-action fashion film, vertical frame, an elegant visual joke. First hold this very tight detail. From the RIGHT a friend's feminine hand in a dark green cuff reaches in, pinches the RIGHT velvet loop as if about to unwrap a present. One tiny tug, the bow stays tied, the fabric shifts away and the hand retreats. Now dolly smoothly back following that same bow to reveal it is tied at the BACK waist of a living woman's long-sleeved ivory tea-length flared dress. Warm golden light, tall dark teal arched window, snow outside, soft holiday lights. She is an elegant East Asian woman with a straight side-parted dark brown chin-length bob, early forties appearance, oval face, gold stud earrings. Her elbows are bent, both hands holding something out of sight in FRONT of her body all along. She glances over her right shoulder toward the friend, amused, then turns gracefully to her right, skirt swaying. This reveals a small ivory gift box already resting on her two palms, tied with its own tiny matching black velvet bow. She gives the offscreen friend a playful knowing smile, offering the box to screen right. The same green-cuffed friend reaches in and takes the box. Hold her warm smile. Stay on her, natural movement, no talking, no writing or graphics, no cuts.

### B1

A single unbroken graceful LIVE ACTION shot. First two seconds KEEP CLOSE, only an apparently life-size woman dancing in the warm window light. She makes one fluid twirl with arms extended. The bob swishes, ivory hem and two black ribbon tails trail with natural inertia. At two seconds smoothly dolly back and a little down as she turns, surprising us with the true scale: she is a tiny living woman dancing on the red velvet turntable of the exact ornate music box in the end frame. Only now see the large brass winding key rotating slowly, winding down to rest as her turn comes to a gentle stop. End precisely on the supplied wide image. The box and snowy window stay solid and stationary, her right black pump pivots over the gold disc, her other matching shoe lands gently beside it. Same adult face, identity, clothes, two normal legs and two same-size shoes. No other hands yet, no cuts, no dissolves, no talking, no text or graphics.

### B2

Single continuous ten second live action shot. A tiny living woman on a stationary music box and a real adult hand become dance partners. The brass key stays still throughout. She slows to a stop, looking up toward the upper right with curiosity. A single giant human hand enters from upper right, index finger pointing down, other fingers loosely curled away. The fingertip waits just above and to the right of her, NEVER touching her head. She notices, smiles and lifts her own hand to touch the offered fingertip herself. They dance: her raised hand follows the fingertip overhead as she twirls once under it, skirt swinging, feet pivoting on velvet, stays centered. Their fingers part. She faces the hand and dips into a graceful curtsy. WAIT until she rises. Then the large index finger bends deeply in a little answering bow and straightens. She smiles at her partner. Keep both partners in view. Warm window light, same face, black bow on back only, same shoes and scale. No talking, text, graphics, cuts or camera jumps.
