"""Finish the seated reveal with the new standing take and a second musical phrase."""
from pathlib import Path
import subprocess
import tempfile
import wave

import numpy as np


here = Path(__file__).resolve().parent
ffmpeg = here.parents[5] / "openmontage/.local/bin/ffmpeg.exe"
seated = here / "M03_velvet_reveal_v2.mp4"
extension = here / "M03_velvet_standing_extension.mp4"
output = here / "M03_velvet_reveal_v3.mp4"


def standing_score(path):
    rate = 48000
    mix = np.zeros(10 * rate)
    chords = [
        (0.17, (174.61, 261.63)), (2.34, (220, 349.23)),
        (4.55, (196, 293.66, 392)), (6.50, (174.61, 261.63)),
        (8.17, (146.83, 220, 329.63)),
    ]
    for beat, notes in chords:
        for index, pitch in enumerate(notes):
            start = round((beat + index * .065) * rate)
            t = np.arange(min(3 * rate, len(mix) - start)) / rate
            envelope = -np.expm1(-t / .019) * np.exp(-t / .70)
            phase = 2 * np.pi * pitch * t
            tone = np.sin(phase) + .28 * np.sin(2 * phase) * np.exp(-t / .30)
            mix[start:start + len(t)] += .056 * envelope * tone
    mix[-rate // 2:] *= np.linspace(1, 0, rate // 2)
    with wave.open(str(path), "wb") as audio:
        audio.setparams((1, 2, rate, 0, "NONE", ""))
        audio.writeframes((mix * 32767).astype("<i2").tobytes())


with tempfile.TemporaryDirectory(dir=here) as temporary:
    music = Path(temporary) / "standing.wav"
    standing_score(music)
    # The wide follows the accepted cut. Cut on the rise before her head leaves frame.
    filters = ";".join([
        "[0:v:0]setsar=1[v0]",
        "[1:v:0]split[wide][detail]",
        "[wide]trim=start_frame=240:end_frame=350,setpts=PTS-STARTPTS,"
        "crop=702:1248:1:0,scale=540:960,setsar=1[v1]",
        "[detail]trim=start_frame=350:end_frame=480,setpts=PTS-STARTPTS,"
        "crop=450:800:160:448,scale=540:960,setsar=1[v2]",
        "[v0][v1][v2]concat=n=3:v=1:a=0[v]",
        "[0:a:0]atrim=end=10,asetpts=PTS-STARTPTS[a0]",
        "[a0][2:a:0]concat=n=2:v=0:a=1[a]",
    ])
    subprocess.run([
        str(ffmpeg), "-v", "error", "-n", "-i", str(seated), "-i", str(extension),
        "-i", str(music), "-filter_complex", filters, "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac",
        "-b:a", "128k", "-movflags", "+faststart", str(output),
    ], check=True)
