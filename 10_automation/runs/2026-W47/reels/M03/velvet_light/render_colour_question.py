"""Re-edit existing footage around the apparent mismatch between the two shoes."""
from pathlib import Path
import subprocess
import tempfile
import wave

import numpy as np


here = Path(__file__).resolve().parent
ffmpeg = here.parents[5] / "openmontage/.local/bin/ffmpeg.exe"
source = here / "M03_velvet_standing_extension.mp4"
output = here / "M03_velvet_colour_question_v4.mp4"
rate = 48000
# (first frame, exclusive end frame, crop). All shots play forward at 24 fps.
shots = [
    (86, 140, "234:416:294:832"),  # Both toe boxes, strongest mismatch.
    (18, 318, "360:640:184:608"),  # Keep the shadow edge and the same buckle throughout.
    (318, 348, "702:1248:1:0"),    # She looks up just before standing.
]


def write_music(path, duration):
    mix = np.zeros(round(duration * rate))
    notes = [(0.05, 392), (0.39, 466.16), (2.30, 196), (3.34, 293.66),
             (5.02, 392), (5.37, 466.16), (7.92, 392), (8.24, 349.23),
             (10.58, 261.63), (12.05, 293.66), (14.15, 196),
             (14.75, 392), (15.08, 493.88)]
    for onset, hz in notes:
        start = round(onset * rate)
        t = np.arange(min(2 * rate, len(mix) - start)) / rate
        phase = 2 * np.pi * hz * t
        tone = np.sin(phase) + .24 * np.sin(2 * phase) * np.exp(-t / .13)
        mix[start:start + len(t)] += .14 * tone * (-np.expm1(-t / .011)) * np.exp(-t / .47)
    mix[-rate // 3:] *= np.linspace(1, 0, rate // 3)
    with wave.open(str(path), "wb") as sound:
        sound.setparams((1, 2, rate, 0, "NONE", ""))
        sound.writeframes((32767 * mix).astype("<i2").tobytes())


with tempfile.TemporaryDirectory(dir=here) as temporary:
    track = Path(temporary) / "score.wav"
    write_music(track, sum(end - start for start, end, _ in shots) / 24)
    streams = ["[0:v:0]split=3[s0][s1][s2]"]
    for i, (start, end, crop) in enumerate(shots):
        streams.append(f"[s{i}]trim=start_frame={start}:end_frame={end},"
                       f"setpts=PTS-STARTPTS,crop={crop},scale=540:960,setsar=1[v{i}]")
    streams.append("[v0][v1][v2]concat=n=3:v=1:a=0[v]")
    subprocess.run([str(ffmpeg), "-v", "error", "-n", "-i", str(source), "-i", str(track),
                    "-filter_complex", ";".join(streams), "-map", "[v]", "-map", "1:a",
                    "-r", "24", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(output)],
                   check=True)
