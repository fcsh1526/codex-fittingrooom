# 10B《到家了》｜2026-12-15 三回試剪

第 5 步，收到試看回饋。12/15 展示揭曉版與全身版 v2 後，使用者回覆「還不錯」。記為這次試剪的正面評價。未指明版本或具體喜歡的段落，也未確認達到《窗框》的趣味。兩版都保留，尚未定版或核准發布。

導演後續可再測「重複兩次回家動作，第三次改變配件出現的位置」。若要驗證延後揭曉的效果，需另問觀眾在哪一拍看懂，這次回饋無法區分剪法的效果。

使用者先前就[第三天 5 秒表演及接拍前兩回](10B_motion.md)回覆「ok」。沿用[三套核准圖](10B.md)，前兩套以 Grok Imagine 各送一次，第三天沿用原片。未重啟 H3。W51 缺發布結構，屬跨週研究。

## 試看順序

本機 tmp/mira-home10/10B/trio_v2/。先看 10B_reveal_v2.mp4，問「第三天哪一刻你看懂她跟前兩天有什麼不同？」再看 10B_wide_v2.mp4，比較哪一個切點打斷動作。兩版同音樂、同長、同一組來源格，第二次觀看已知道笑點。

沿用[預演 10B](README.md)「第三天她等不及先換好了」的笑點。只驗關門後這一段。三回都讓包留在左手，以右手動作連起日常。進門、放包和滑坐未拍。第一天摘鏡吐氣，第二天摘帽帶動頭髮，第三天手中已是高跟鞋。先讓她笑著提鞋，再讓觀眾看到兩隻兔拖，最後站直併腳。前兩天的疲態靠眼神和肩膀，沒有演出累到坐下的程度。

## 素材

三支均為單張首幀，選直式 9:16、720p、6 秒、關閉音訊。下載原片均為 704 × 1248，24 fps，145 格。存在 tmp/mira-home10/10B/motionNN/grok01/source.mp4。首幀與原片各自留在私人環境。

| 天 | Grok 作品識別 | 原片 SHA-256 | 片段觀察 |
|---|---|---|---|
| 01 | bac751e4-325f-40aa-8b44-e69431fe3d38 | 970da9f0f100fc19082106142a2624fde86ffd6c372594e44944ed24a3bc85a9 | 墨鏡從鼻梁下移，右手放到腿側，摘下後眼睛多半閉著，眼型比對有限。 |
| 02 | d83fb567-a027-4d2c-b637-3e583f0aef75 | 9a797dc2b7deac3c6cc1d5885d962151b958aeeccd324d65a0500e476cf7cdcc | 帽子帶起頭髮，甩出時短暫越過左畫邊，再回到右手腿側。 |
| 03 | 33356400-b252-4b32-822d-6a0297fcc867 | 7cf5dc4dcd3d323cce2901ca94fa721664063102d3dd84e11820ca937ca38028 | 同前次核准的 5 秒範圍。她看鏡頭後垂眼微笑，未明確看向雙腳。 |

### 01 實際提示

One uninterrupted locked tripod shot, head to boots. Finally home after work. She immediately raises her right hand on screen left, pinches the outer edge of her sunglasses, pulls them forward off her face and lowers them smoothly to her right thigh, still holding them. Her eyes drift shut for a tired beat and her shoulders sink as she exhales. Her left hand keeps the handbag low on screen right. Both boots stay planted and fully visible. Preserve her face, skin tone, clothes, closed green door, knob and light. No steps, zoom, cuts, speech or text.

### 02 實際提示

One continuous locked tripod shot, full figure including shoes. Finally home, even more tired today. Her right hand on screen left reaches straight up, grasps the edge of her burgundy beret, lifts it clear of her hair and sweeps it down to hang beside her right thigh in one fluid arc. Her hair falls naturally. She closes her eyes and lets both shoulders sag with a long relieved sigh, chin dipping. Her left hand keeps the brown bag low on screen right. Both loafers stay planted. Same face, skin, outfit, closed green door, knob and light. No smile, steps, zoom, cuts, speech or text.

## 剪輯及聲音

[重製程式](trio.py)讀三支原片，核對雜湊，使用 [Mira 配樂函式](../2026-12-14_fashion_films_02/edit.py)及這次寫的旋律。需 NumPy、Pillow 及 FFmpeg，使用空的輸出目錄。兩版均原速，無字幕，三段起訖格從 0 計、不含末格，依次為 [10,114)、[15,119)、[3,123)。共 328 格，13.67 秒，702 × 1248，24 fps，立體聲 AAC 48 kHz。

- 全身版只在第 104、208 格切換日期。門、地墊和兩手的位置可直接比較。第三天第一格已可見兔拖。
- 揭曉版前兩回在第 52、156 格由中景切回全身。第三回讓觀眾多等一拍。v1 第 273 格她還在看鏡頭就切腳，維持 26 格，腳幾乎沒動。v2 等到垂眼才於第 286 格切腳，維持 19 格，第 305 格回全身接併腳。從同一原片連續取格，避免重做動作。局部放大會犧牲細節。
- 音樂每 13 格一拍，兩個八拍建立重複感，第三回在第 273 格壓低音量，第 286、292 格兩個亮音，再以第 305、312 格的兩個低音接腳步。音效為合成。

完整解碼原片和輸出，抽查手、臉、帽沿、髮絲、門、鞋與每個接點前後，兩版輸出逐格檢查時間順序及 90 × 160 縮圖，無跳號、無連續相同縮圖。音訊峰值均為 −4.1 dB。未完成人工原速聽看，未取得個別剪點的回饋。此例先記錄為同場跨日剪輯測試。

| v2 | SHA-256 |
|---|---|
| 10B_reveal_v2.mp4 | be8fc4dd16cc5614e76ce71b14e327732fdbea3c8da33f46618b613e01a7602d |
| 10B_wide_v2.mp4 | 2652acb2888005898f341d56dfda2536febdfdad2019943b3b93d627f6c1465c |
