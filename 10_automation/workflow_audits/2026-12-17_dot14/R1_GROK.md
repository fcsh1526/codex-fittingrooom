# 14B 窗台重拍 R1｜2026-12-17 試看版

使用者「這張可以，繼續用Grok重做14B」核准 [新窗台定裝](RESHOOT_R1.md) 及 Grok 動態。R1 由兩支新原片構成。未採用 Dot v2、舊凳位或其聲軌。第 5 步完成試剪，進入第 6 步待首看。未核准發布。

## 拍攝順序

1. 貼臉先拍。M03 v3 的新全景原圖為唯一首幀。10s、720p、無聲，H.264 704×1248，24 fps，241 格。她先等，貓靠向她的側臉，最後她閉眼笑。圍巾隨身體前移離開窗台。
2. 拉遠後拍。取貼臉鏡第 0 格的核准近景視窗（x333 y299 寬279 高496），末幀指定同一張全景原圖。使用 Grok 首尾兩格控制生成新的真實動作，沒有以全景影片數位拉遠取代近景。6s、720p、9:16、無聲，H.264 720×1280，24 fps，145 格。白爪碰到巾布並向右提起，連帶流蘇擺動。實際撥到布面多於單獨抓穗。窗框旁只露紅布，約 3–5 秒才見衣領和人臉。誤認窗簾仍須由首看者判斷。

兩個鏡頭各送一次，保留原始輸出。本機 tmp/mira-14B-window-reshoot/。在有兩個對應檔案的目錄用 [window_film.py](window_film.py) 重製，命令為 python window_film.py MEDIA_DIR --final。程式需 Python、Pillow、NumPy 和 FFmpeg。不要直接覆寫已交付檔。

## 取捨與驗收

第一剪在 8.67 秒切近，省略部分俯身過程，人物位移突兀。第二剪保留過程，均勻變速令快速移動的爪子出現殘影。試看版保留開場原速，以第一鏡 137–139 和第二鏡 0–2 三格交疊，在全景自然換鏡。後段平順加速，連續保留人低頭、稍停、貓主動蹭臉、相依的結尾。原創撥弦、布摩擦、和弦及合成呼嚕，第一次完整和弦約 4.1 秒。無字幕、無解說。IG 文案不在本次範圍。

成片 1080×1920 為後製放大，視訊 14.000 秒、24 fps、336 格、H.264/AAC。全解碼及時間戳檢查通過，無相鄰重複縮圖、字幕軌。固定文字候選 [0,54) 逐格縮圖複看是窗戶背景，未見文字。抽查接點、全片分段與結尾，另聽完整音軌。−17.5 LUFS，真峰值 −3.3 dBTP。尚無獨立真人原速聲畫首看。下次從本版回饋接續。

| 檔案 | SHA-256 |
|---|---|
| R1_reveal.mp4 | 873922ea4de6b10ec6838c28c9717b9d1646be53d8c71f4479a24aa03466c071 |
| R1_nuzzle.mp4 | 8a50b4549167745024504a8eb5f156ebb404a906b855ae889a3fba0d13e4a80b |
| Mira_14B_Window_14s.mp4 | e1931b9581f75600668ec050f9aa2d66b50a87d458641d88e959805901e95334 |

## 實際提示｜貼臉

One intimate live-action fashion film, a single continuous shot starting exactly in this full-body composition. First two seconds: the small tuxedo cat sets its lifted paw down on the same wooden window ledge, looks up into the woman's eyes. She notices, smiling softly. Both boots stay planted. Then the camera gently dollies closer into a waist-up two-shot, keeping BOTH faces and the cat's paws in frame. She bends naturally toward the seated cat, turns her cheek toward it and pauses just shy of contact. The CAT initiates the last movement, lifting its chin and rubbing its forehead against the side of her cheek. She closes her eyes, smiles with closed lips and stays cheek-to-fur with the cat, breathing softly through the final two seconds. End together. No kissing, no contact with lips, no standing back up, no looking at lens. Keep her exact identity, hairstyle, cocoa coat, single red scarf end, cat markings, window geometry and golden light consistent. No cuts, no speech, no typography, captions, graphic overlays or watermarks.

## 實際提示｜開場

One uninterrupted cinematic pullback from the exact first to the exact last frame. The little tuxedo cat is sitting on the wooden windowsill throughout. Hold the opening close framing for a full TWO seconds. Only the cat, the window and the hanging red wool are visible. Cat looks down and gently hooks a couple of red tassels with its raised white paw, draws them toward itself a few centimeters, releases. The threads swing and settle. Then on a second playful reach, dolly back smoothly and briskly, slightly left, following the SAME fabric up to reveal it was the end of the woman's scarf all along. The woman was standing still just outside the framing. Reach the supplied full-body view smoothly at the end. She notices the paw and smiles down at the cat. Exact same face, coat, paws, window frame and daylight. No extra fabric, no actual curtain, no walking, no cuts, morphs, split screens, speech, text, captions or graphics.
