# 16A、16B｜12/18 寫實首幀

[雙案預演與分鏡](README.md)之後，使用者認為 16A 比較有趣，16B 也不錯，尚不確定跟原意是否相同，隨後指定兩支都做。保留 A 優先及 B 並行，兩張分別待目視確認。尚無使用者對 B 故事的具體解讀。這是 W51 跨週企劃，並未制定整週造型表。

## 拍攝取捨

- 16A v1 只見象牙色布和黑絲絨。故意切掉左環一部分，右環有少量空間供手伸入。看不見腰線、手或環境。要測的是會不會先想到包裝。動態時鏡頭及早向右讓位，指尖只捏右環，不能把結拆開。抽離後另需同衣真人大小的背影與正面捧盒，不能直接拿 B 的底座當 A 的背景。
- 16B 先用 M04 v3 雙參考與 A 的布料。v1 只見一條腿，起轉時有肢體消失風險。v2 局部重做，後腳向畫左伸，兩鞋分開，支撐腳在銅軸。以 v2 取代 v1。保留側後臉與右上空間。側臉不足以核定正臉一致性，下一次轉正再對 v3。裙襬、尾帶與鞋尖轉過支點需逐格檢查。
- B 的故事要靠時間差讀懂。發條與人一起停，指尖伸來停在她碰得到的地方。她抬眼、自己伸手，發條保持靜止，兩人把舞跳完。她先屈膝起身，再由手指彎下回禮。若被理解成手指按下重啟，應先修動機及接觸時間再放大製作。
- 腰帶只在背後放大，正面留乾淨腰線。造型需另驗實際穿著時尾帶不妨礙步伐。本輪只做開場，兩案未送動態、未交接發布。

## 本機候選與品檢

原始直幅均為 941 × 1672，近 9:16，未裁切、未拉伸。僅本機 10_automation/runs/2026-W51/generated_images/16/looks/16_M04/reel/，含 review_sheet.csv。以下順序為 A v1、B v1、B v2。

```text
5DB5679D2F7F39CF13E9B2831E4B4CCBEFE13AE6C2AA2D8F17B50F55EFF2BCCC
05ED220D23FA362BD7887BB7B4C8CC0BBBC4DD6186286388B05FC675E51D2BC2
DADDF6D5F6951E6F90DFA67CBBE0B351E4ED08C4DE055884B7C45C7859D083B4
```

```csv
file,model_consistency,body_proportion_consistency,reader_relatability,outfit_clarity,ai_realism,commerce_value,scene_lighting_integration,outfit_continuity,expression_liveliness,pose_variation,canva_frame_fit,publishable,status,notes
16A_M04_reel_opening_v1.png,NA,NA,NA,NA,5,4,5,4,NA,NA,NA,no,pending_visual_approval,Extreme close-up only. No face or body. Preserve right loop for pinch.
16B_M04_reel_opening_v1.png,3,2,3,4,3,4,5,4,4,4,NA,no,superseded,Second foot fully hidden. Do not animate this version.
16B_M04_reel_opening_v2.png,3,4,3,5,4,4,5,4,4,4,NA,no,pending_visual_approval,Both feet visible and one on pivot. Profile only. Validate frontal identity and turning contact separately.
```

## 原始提示

### A v1

Create ONE vertical 9:16 photographic opening frame for a playful fashion short, edge to edge, natural light, extraordinary tactile beauty. The entire photograph is a tight straight-on macro of one generous sculpted TRUE BLACK SILK VELVET RIBBON BOW tied around a warm ivory silk mikado surface. At first glance it reads as a beautifully wrapped mysterious ivory present. The secret is this is a dress sash seen VERY close from behind, but no clue to a body shape or garment outline may be visible. The ivory fabric fills the whole image all the way to all edges. The horizontal black velvet band vanishes out both sides. Place the compact wrapped central knot just LEFT of centre at 44% width, 47% height. Two sumptuous dimensional softly folded black loops with dark charcoal highlights in the velvet pile, right loop fully in view with a little space for a finger to reach in later; two distinct long broad tails drop naturally out the bottom, very slightly splaying. Fine ivory woven grain with restrained soft creases under the knot, no gathered waist, no seams, absolutely flat expanse above. Beautiful late afternoon golden sidelight from upper left grazing the velvet, rich real contact shadows, soft falloff, understated Parisian holiday editorial, photograph with optical detail. Only bow and fabric. No people or hands, no box edges or surrounding background, no typography, no border, no collage.

### B v1｜參考順序為 M04 v3 臉、全身、A v1

Make a single vertical native 9:16 live-action fashion photograph. A delightful practical illusion: a tiny living adult woman mid-turn atop a large antique wind-up music box, a snowy department store window beyond. Use reference 1 for her exact facial identity, reference 2 for body proportions only, and reference 3 for the black velvet bow and ivory fabric. Same elegant East Asian woman, early 40s look, side-parted dark brown chin-length bob, tiny gold earrings. Full length, three-quarter BACK view turning to the right, face visible in gentle near-profile, her attention on the dance. Both arms open lightly below shoulder height, fingers soft. Fitted ivory silk mikado long-sleeve dress, defined waist, wide black velvet belt with that exact prominent bow at centre BACK and two long loose tails. Fluid calf-length flared skirt caught swinging, black kitten heels, one foot grounded at the central pivot.
The round music box has a crimson velvet turntable, deep teal enamel body, fine gilded celestial inlay and one unmistakable large brass figure-eight winding key protruding horizontally on the front. Show the whole key. Camera level, lifelike skin, real cast shadows. Warm light from upper left, deep peacock green arched window, soft golden holiday bokeh. Woman fills 59% height, generous empty space above and upper right. No giant hand yet, no text, logos, plastic doll or illustration.

### B v2｜沿用 B v1

Edit this exact existing photograph, preserving its native 9:16 framing, same subject, identical face and pose, light, dress, ribbon, all details and entire music box. Correct only the missing second lower leg under the skirt. Leave the current visible supporting leg and black shoe on its central brass pivot unchanged. Show her other calf emerging clearly from behind the hem just to the LEFT of the supporting calf, extending diagonally back toward frame LEFT, with a slightly bent knee hidden inside the skirt and a pointed downward toe in a matching black low kitten-heel court shoe suspended in air, a graceful mid-turn dance gesture. Both feet must be distinctly visible and anatomically natural with a clean triangular space between the legs. There must be two legs and exactly two matching black shoes. Keep the left toe a little higher than the planted shoe, silhouettes separate against the warm background. No other changes, preserve the original photograph.
