"""Append the cafe departure to the colour reveal, matching the forward lean."""
from pathlib import Path
import subprocess
import tempfile
import wave

import numpy as np


here = Path(__file__).resolve().parent
ffmpeg = here.parents[5] / "openmontage/.local/bin/ffmpeg.exe"
opening = here / "M03_velvet_colour_question_v4.mp4"
departure = here / "M03_departure_take1.mp4"
output = here / "M03_velvet_departure_v5.mp4"
rate = 48000


def score_tail(path):
    # The old cue resolves at 16 s. Pick up its two-note phrase as she stands.
    mix = np.zeros(10 * rate)
    notes = [(0.30, 293.66), (1.10, 392), (2.50, 329.63), (3.18, 392),
             (4.55, 493.88), (4.89, 587.33), (5.67, 493.88), (6.42, 392),
             (7.61, 329.63), (8.18, 293.66), (8.91, 392)]
    for start, pitch in notes:
        pos = round(rate * start)
        t = np.arange(min(2 * rate, len(mix) - pos)) / rate
        phase = 2 * np.pi * pitch * t
        tone = np.sin(phase) + .24 * np.sin(2 * phase) * np.exp(-t / .13)
        mix[pos:pos + len(t)] += .13 * tone * (-np.expm1(-t / .012)) * np.exp(-t / .47)
    mix[-rate // 3:] *= np.linspace(1, 0, rate // 3)
    with wave.open(str(path), "wb") as track:
        track.setparams((1, 2, rate, 0, "NONE", ""))
        track.writeframes((32767 * mix).astype("<i2").tobytes())


with tempfile.TemporaryDirectory(dir=here) as temp:
    music = Path(temp) / "departure.wav"
    score_tail(music)
    # Opening frame 376 is the continuation image (raw frame 340).
    # On the rise a cutaway keeps the lagging camera tilt off the face.
    filters = [
        "[0:v:0]trim=end_frame=377,setpts=PTS-STARTPTS[v0]",
        "[1:v:0]split=4[rise][detail][laugh][exit]",
        "[rise]trim=start_frame=1:end_frame=17,crop=702:1248:1:0,scale=540:960,"
        "setsar=1,setpts=PTS-STARTPTS[v1]",
        "[detail]trim=start_frame=17:end_frame=65,crop=414:736:92:350,scale=540:960,"
        "setsar=1,setpts=PTS-STARTPTS[v2]",
        "[laugh]trim=start_frame=65:end_frame=216,crop=702:1248:1:0,scale=540:960,"
        "setsar=1,setpts=PTS-STARTPTS[v3]",
        "[exit]trim=start_frame=216:end_frame=241,crop=420:746:0:415,scale=540:960,"
        "setsar=1,setpts=PTS-STARTPTS[v4]",
        "[v0][v1][v2][v3][v4]concat=n=5:v=1:a=0[v]",
        "[0:a:0]atrim=end_sample=754000,afade=t=out:st=15.63:d=0.0783,"
        "asetpts=PTS-STARTPTS[a0]",
        "[a0][2:a]concat=n=2:v=0:a=1[a]",
    ]
    subprocess.run([str(ffmpeg), "-v", "error", "-n", "-i", str(opening),
                    "-i", str(departure), "-i", str(music), "-filter_complex",
                    ";".join(filters), "-map", "[v]", "-map", "[a]", "-r", "24",
                    "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
                    str(output)], check=True)
