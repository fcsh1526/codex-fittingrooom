# 16B｜12/18｜先舞者、再音樂盒、最後回禮

使用者指出[後補腳的 v2](OPENINGS.md)看起來較小，並詢問[預演 R1](README.md)開頭是否已露底。取出原片第 0 格確認，當時已見紅色圓台、盒體與金色雙環發條。原設計只把「她可以自己選擇跳舞」留到後面。寫實版的發條比圖案更容易辨識。本次增加先隱藏她尺寸的揭曉，使用者尚未看過修訂結果並確認。

- 尺度檢查須看兩腳在畫面上是否像同一雙鞋。v2 抬起的後腳朝下，透視與角度不同，不能由單張斷定真實鞋碼，觀感偏小仍需修。v3 一起重排雙腿改為落步，同朝右。兩鞋橫向各約 115 像素，右腳踩銅軸，後腳落在絨面，保留裙襬動勢。實拍若要繼續轉，後腳應先卸重，別讓雙腳貼地滑行。
- v4 只見窗、側臉、腰結和舞動的裙子。與 v3 是兩個候選構圖，細部布紋、髮絲與窗景略有差異。實拍需驗證拉遠連續性，勿直接硬接兩張。M04 正面一致性仍待驗。
- [boards16.py](boards16.py) 加 --reveal --movies 可重建 R2，不加 --reveal 仍可重建 R1。只改 16B。抽查編碼後第 0、50–68 格，約 2.2 秒才見台緣，約 2.6 秒開始見金鑰，3.2 秒全貌停住。之後保留邀舞和回禮。分鏡只測資訊出現順序，不用它驗寫實足部、臉或實拍接點。
- 本機 tmp/mira-bow16/16B_R2.mp4，14 秒 336 格，540 × 960，靜音。時間、解碼、字幕軌通過。偵測標示 228–234 格，與 R1 相同段落。未做原速首看。SHA-256 48966b7f4983e49f06ee50c22c0e44fede2c22a538643a413844d54842f6d204。
- 10_automation/runs/2026-W51/generated_images/16/looks/16_M04/reel/ 內含 review_sheet.csv 及兩張 941 × 1672 原圖，兩張仍待目視確認。無 Grok、H3 或發布動作。16A 未變更。

|用途|檔名|SHA-256|
|---|---|---|
|先看|16B_M04_reel_opening_v4.png|5EDAF799542C7BFF19D15595F06C5BE44944C13D60ACCA1F84172B67F98D5268|
|拉遠|16B_M04_reel_reveal_v3.png|61BFE02AB3F11EAA695B77AA48AA8DF5ACD647AD42D71393877D210B857F9339|

## 全景修改提示，參考 v2

Make a precision photographic edit to this exact portrait frame. Preserve the woman's face, torso, dress, bow, outstretched arms, setting, velvet turntable, key, camera distance, crop and lighting as closely as possible. Correct the anatomy of BOTH lower legs and matching pair of shoes together below the skirt. The small raised shoe on the left looks shrunken. Repose the legs into a clear natural mid-turn step with BOTH pumps in side profile pointing toward screen right. The supporting foot remains on the small central gold disc, pointing right. The other foot is only a little farther left, close beside the supporting one, almost level with it, heel just slightly raised and toes grazing red velvet, shoe angled just slightly down to the right. Keep the shoes separate, side by side in the same plane and fully visible, leaving a little air between their silhouettes. The two black leather pointed pumps MUST have the same apparent heel-to-toe length, toe box, heel height, thickness, shape, and adult scale. Two anatomically matching lower legs of equal calf thickness taper smoothly into matching ankles. No stretching the dress to hide feet. One still realistic photograph, native vertical 9:16. No text.

## 開場修改提示，參考 v3

Photographic edit. Create the EARLIER close camera shot of the same continuous film as this reference. A native 9:16 vertical medium shot from the crown of the head to mid-skirt ONLY. Push the camera physically close, so this is a real life-sized woman dancing at a tall snowy arched window. The image MUST END halfway down the skirt before the hem, with folds and tails continuing out of frame. Her entire head is comfortably inside at the upper third, warm rim light on bob, face in soft right profile, the velvet bow at midframe, arms floating out in a relaxed graceful turn (forearms can run out of the sides), creamy fabric swirling at the bottom edge. Fill the screen with the dancer. Same adult woman and hairstyle, camera axis, dark green window with warm golden holiday lights and snow outside, dress, rear black bow, beautiful black velvet pile, two tails, skin, natural light direction. Match the reference as a live-action film still. Perfectly normal, intimate, impulsive moment of joy. The ONLY thing behind her is a blurred snow-covered street through the tall window. No feet or floor, no pedestal or music box or key, no foreground objects or giant hand, no text or graphics.
