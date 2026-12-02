"""Reframe a continuous take and score the cafe reveal, without retiming it."""
from pathlib import Path
import subprocess
import tempfile
import wave

import numpy as np
from PIL import Image

here = Path(__file__).resolve().parent
ffmpeg = here.parents[5] / "openmontage/.local/bin/ffmpeg.exe"
source = here / "M03_velvet_motion_take1.mp4"
output = here / "M03_velvet_reveal_v2.mp4"
width, height = 704, 1248
frames, fps = 240, 24


def smooth(t, start, end):
    u = min(1, max(0, (t-start)/(end-start)))
    return u*u*(3-2*u)


def score(path):
    rate = 48000
    mix = np.zeros(rate * 10)
    # Sparse felt-key voicings leave space around the foot movement and gaze.
    for start, notes in [(0.02, (146.83, 220, 329.63)), (2.50, (174.61, 261.63)),
                         (3.35, (349.23, 440)), (5.70, (196, 293.66, 392)),
                         (8.15, (146.83, 220, 329.63, 440))]:
        for j, hz in enumerate(notes):
            offset = round(rate * (start + j*.065))
            t = np.arange(min(rate*3, len(mix)-offset)) / rate
            env = (1-np.exp(-t/.019))*np.exp(-t/.70)
            mix[offset:offset+len(t)] += .056*env*(np.sin(2*np.pi*hz*t)
                 + .28*np.sin(4*np.pi*hz*t)*np.exp(-t/.30))
    mix[-rate//2:] *= np.linspace(1, 0, rate//2)
    with wave.open(str(path), "wb") as audio:
        audio.setparams((1, 2, rate, 0, "NONE", ""))
        audio.writeframes((mix*32767).astype("<i2").tobytes())


with tempfile.TemporaryDirectory(dir=here) as tmp:
    music = Path(tmp) / "score.wav"
    score(music)
    decoder = [str(ffmpeg), "-v", "error", "-i", str(source), "-an", "-frames:v",
               str(frames), "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    encoder = [str(ffmpeg), "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt",
               "rgb24", "-s", "540x960", "-r", str(fps), "-i", "-", "-i", str(music),
               "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a",
               "aac", "-b:a", "128k", "-movflags", "+faststart", str(output)]
    with subprocess.Popen(decoder, stdout=subprocess.PIPE) as dec, subprocess.Popen(
            encoder, stdin=subprocess.PIPE) as enc:
        for n in range(frames):
            t = n/fps
            data = dec.stdout.read(width*height*3)
            im = Image.frombytes("RGB", (width, height), data)
            wide = smooth(t, 4.9, 9.35)
            track = smooth(t, 1.25, 2.65) - smooth(t, 5.1, 6.7)
            cx = (.435 + .117*track)*(1-wide) + .5*wide
            h = height*(.395 + .605*wide)
            w = h*9/16
            x0 = max(0, min(width-w, cx*width-w/2))
            view = im.transform((540, 960), Image.Transform.EXTENT,
                                (x0, height-h, x0+w, height), Image.Resampling.BICUBIC)
            enc.stdin.write(view.tobytes())
        enc.stdin.close()
        if enc.wait() or dec.wait():
            raise SystemExit("Rendering failed")
