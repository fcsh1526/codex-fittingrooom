# 12A《誰學誰？》｜同框動作試拍 01

2026-12-15 第 4 步。使用者看過[定裝 A](hero.md)後原話「這張可以，繼續用 Grok 試拍 12A」。接受的是 M02 與小狗同框 v1，首圖 SHA-256 1e4759545d46cac1d1f4478fdb62a164dd85498e55a886f80193efa7a1d344be。只傳這張到 Grok Imagine。內建瀏覽器一次送出，未重試，沒有動用 H3 或 Colab。作品識別 6cf4fddd-837d-456f-8edf-799cac96df7a。無發布或新圖核准。本機 tmp/mira-scarf12/12A/motion/grok01/，影片不進公開庫。

## 實際設定與提示

選直式 9:16，720p，6 秒，關閉影片音訊，只有起始畫格。

One locked-off full-body fashion film shot. A playful imitation in two distinct beats. First the seated spaniel alone cocks its head noticeably toward screen right, ears flopping softly, and holds the tilt. The woman keeps her own head upright as she glances down at the dog. Half a second AFTER the dog stops, she looks back to camera and gently copies its head tilt toward screen right. A delighted small smile grows as they hold the matching pose together. Keep bodies still, paws on the bench, boots planted, hands as shown. Preserve her exact face, both red triangle scarves with ivory V edges, bench, window and sunlight. No camera movement, cuts, speech or text.

## 兩版試看

- source.mp4，Grok 下載原片，704 × 1248。SHA-256 f9751467b9337d66fabd00cddff49c77650ab60993df3aae07df902189f90fa0。小狗起初轉臉看畫面右邊，約 1.5 秒她低頭看牠，牠回正時耳朵擺動。約 3.5 秒人先歪頭、4.0 秒左右狗才跟上。側轉和歪頭要分開記。這段自然變體也值得保留。櫥窗下緣短暫有車影掠過，鞋、長椅和兩個三角仍在。原片没有照指定的歪頭順序。
- 12A_dog_first_v2.mp4，702 × 1248。SHA-256 0bc6d60cbd494f5c71c646a7924061346e54cf8728ecb29587b88313b8ce4780。[剪輯重製](dog_first.py)以單一原片重排。前 51 格跟人，接第 51 至 81 格的狗，再接 63 格全身。全身中人的來源為 [51,114)，小狗取 [82,145)，在無人物的藍牆和椅面邊界柔化接合。各自原速。小狗約 4 秒歪頭，M02 在 4.7 秒左右跟上，留兩者同向結尾。v1 合成出現雙影，棄用。v2 直接逐色彩平面混合，抽樣未見前版雙影。近景是原片裁切，毛髮細節有限。這個時間調整適合兩個主體分離、固定機位且背景穩定的畫面，不能推廣到彼此遮擋的鏡頭。
- 兩片均為 24 fps、145 格、6.04 秒、無聲。完整解碼，逐格比對時間順序與 126 × 224 縮圖，無跳號或連續相同縮圖。原片每六格取樣，歪頭段每兩格對照，另查試剪近景接點、同框邊界和收尾。動作時間為抽樣估計，未做人工全片原速驗收。

## 下一步

先看哪個順序比較像兩個角色互相學。若可讀，保留該段作反應結尾，再安排前段同形紅巾轉場與聲音。若只有時間差不對，先調整本機素材。若看不懂模仿，退回第 3 步。這輪僅試同框反應，並非 14 秒完整版，也未開始發文。
