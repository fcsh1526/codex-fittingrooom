# 01 黃雨衣與小狗｜G1b 第一次甩水修正

2026-12-23，接 [G1 試拍](G1.md)。第 4 步局部修正，待使用者看片。沒有新增生成、移交或發布。原片保留。

使用者指出第一次看不清狗甩出的水，反而像人物眼睛噴水。原先抽看有甩耳就低估問題。逐格回查原片，先有濕毛朝畫右的細霧，約第 138–139 格開始，畫右眼角向狗的方向冒出較亮的水，之後雙頰有長水線。這會讓觀眾把反方向的水柱當成主要動作。後續遇到潑濺要追第一滴、移動方向、落點與反應的先後，另看有沒有更醒目的錯向水花。

## 本機版本

- [重製腳本](rain_spray.py) 從同一 G1 來源第 137 格取乾淨的眼角和帽邊，分別追蹤，局部消除向外噴的水和窗前殘影。削弱長水痕，保留微小水珠。依濕毛位置分批合成具重力、動態模糊的細滴，由右往左飛。位置與強度僅適用本鏡。第二次拉繩沒有收緊的缺口仍在。後製效果不可計為 Grok 原生成功。
- 執行 `python 10_automation/workflow_audits/2026-12-22_rain/rain_spray.py tmp/mira-rain22 --movie`，需 NumPy、Pillow、FFmpeg。保留 G1 試看的 30 格近景與原速。處理窗 [103,170)，原始素材雜湊寫在腳本內。
- 本機 tmp/mira-rain22/Mira_Rain_M01_G1b.mp4，1080 × 1920，24 fps，360 格，15 秒。SHA-256 `74a0108145929dcfe993741b5c56611cbf7cb51629bb91ca8968827d26b29339`。
- 同目錄 Mira_Rain_FirstShake_Compare.mp4，原試看左，G1b 右。取 [96,174) 同步放大，以 12 fps 播 78 格，6.5 秒。SHA-256 `eb76c4779c181ab6566206a11e9c528afb6d3bf7962e3d3af513f0ab5a823bb4`。
- 兩檔完整解碼、格數、時間戳皆通過。無聲、無字幕軌。抽看修補前後、表情與段落接點，未作獨立原速盲看。待確認手機尺寸下水滴是否夠清楚。

```powershell
ffmpeg -v error -y -i tmp/mira-rain22/Mira_Rain_M01_G1_trial.mp4 -i tmp/mira-rain22/Mira_Rain_M01_G1b.mp4 -filter_complex "[0:v]trim=start_frame=96:end_frame=174,setpts=PTS-STARTPTS,crop=912:846:160:404[left];[1:v]trim=start_frame=96:end_frame=174,setpts=PTS-STARTPTS,crop=912:846:160:404[right];[left][right]hstack=inputs=2:shortest=1,settb=1/12,setpts=N[v]" -map "[v]" -an -r 12 -fps_mode cfr -c:v libx264 -pix_fmt yuv420p -crf 16 -preset veryfast -movflags +faststart tmp/mira-rain22/Mira_Rain_FirstShake_Compare.mp4
```
