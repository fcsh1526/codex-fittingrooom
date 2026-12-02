"""Cut the ceramic-gallery turn at native speed and add an original chamber cue."""
from pathlib import Path
import subprocess
import tempfile
import wave

import numpy as np


here = Path(__file__).resolve().parent
ffmpeg = here.parents[5] / "openmontage/.local/bin/ffmpeg.exe"
source = here / "M04_ceramic_take_extended.mp4"
output = here / "M04_ceramic_curve_v1.mp4"
rate = 48000
length = 19


def score(path):
    time = np.arange(rate * length) / rate
    rng = np.random.default_rng(47)
    # Soft gallery room tone and a three-note motif in a ceramic-like timbre.
    room_times = np.arange(length * 100 + 1) / 100
    room = np.interp(time, room_times, rng.normal(0, .0018, len(room_times)))
    mix = room + rng.normal(0, .0006, len(time))
    phrases = [(0.20, 293.66), (1.52, 369.99), (2.55, 440),
               (4.64, 246.94), (5.78, 329.63), (7.36, 440),
               (9.36, 369.99), (10.85, 293.66), (12.54, 220),
               (14.40, 293.66), (15.54, 369.99), (17.07, 440)]
    for start, pitch in phrases:
        offset = round(start * rate)
        t = time[:min(3 * rate, len(mix) - offset)]
        phase = 2 * np.pi * pitch * t
        envelope = -np.expm1(-t / .012) * np.exp(-t / .70)
        tone = np.sin(phase) + .19 * np.sin(2.71 * phase) * np.exp(-t / .18)
        mix[offset:offset + len(t)] += .125 * envelope * tone
    mix[:rate // 5] *= np.linspace(0, 1, rate // 5)
    mix[-rate:] *= np.linspace(1, 0, rate)
    with wave.open(str(path), "wb") as track:
        track.setparams((1, 2, rate, 0, "NONE", ""))
        track.writeframes((mix * 32767).astype("<i2").tobytes())


with tempfile.TemporaryDirectory(dir=here) as temp:
    music = Path(temp) / "gallery.wav"
    score(music)
    # Keep consecutive source frames across both edits. Punch in as the feet
    # finish their pivot, return to full length on the new weight transfer.
    filters = ";".join([
        "[0:v:0]split=3[first][seam][last]",
        "[first]trim=start_frame=6:end_frame=149,crop=702:1248:1:0,"
        "scale=540:960,setsar=1,setpts=PTS-STARTPTS[a]",
        "[seam]trim=start_frame=149:end_frame=350,crop=450:800:60:444,"
        "scale=540:960,setsar=1,setpts=PTS-STARTPTS[b]",
        "[last]trim=start_frame=350:end_frame=462,crop=702:1248:1:0,"
        "scale=540:960,setsar=1,setpts=PTS-STARTPTS[c]",
        "[a][b][c]concat=n=3:v=1:a=0[v]",
    ])
    subprocess.run([str(ffmpeg), "-v", "error", "-n", "-i", str(source),
                    "-i", str(music), "-filter_complex", filters, "-map", "[v]",
                    "-map", "1:a", "-r", "24", "-c:v", "libx264", "-crf", "17",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
                    "-movflags", "+faststart", str(output)], check=True)
