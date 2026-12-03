"""Build the second bookstore cut and its original plucked-score sketch."""

from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import wave

import numpy as np

from render import FFMPEG, FPS, HEIGHT, HERE, ROOT, WIDTH

RATE = 48_000
TIMES = (0, 42, 105, 150, 195, 246, 285, 309, 360, 420, 495)
XS = (0, 384, 766, 1150)
YS = (0, 683, 1367)


def score(path):
    duration = TIMES[-1] / FPS
    mix = np.zeros(round(RATE * duration))
    rng = np.random.default_rng(20261203)

    def add(at, signal):
        start = round(at * RATE)
        end = min(start + len(signal), len(mix))
        mix[start:end] += signal[:end - start]

    # The final note before the mismatch resolves into a pause. The motif returns
    # with the navy reveal and gains a bass note under the side-by-side.
    melody = (
        (0.16, 72), (0.63, 76), (1.40, 79), (1.77, 76), (2.19, 74),
        (2.74, 72), (3.50, 67), (3.95, 72), (4.44, 76), (5.00, 74),
        (5.43, 77), (5.94, 71),
        (10.30, 72), (10.74, 76), (11.13, 79), (11.56, 76),
        (12.00, 74), (12.47, 72), (13.04, 67), (13.48, 71),
        (14.00, 76), (14.44, 79), (14.89, 74), (15.35, 72),
    )
    bass = (
        (0.16, 48), (1.40, 48), (2.74, 53), (3.50, 55),
        (5.00, 50), (5.94, 55), (10.30, 48), (12.00, 53),
        (14.00, 55), (15.35, 48),
    )
    for notes, gain, decay in ((melody, 0.14, 0.155), (bass, 0.085, 0.19)):
        for at, midi in notes:
            end = min(at + 0.82, 6.5 if at < 6.5 else 16.4)
            time = np.arange(round((end - at) * RATE)) / RATE
            pitch = 440 * 2 ** ((midi - 69) / 12)
            phase = 2 * np.pi * pitch * time
            tone = np.sin(phase) + 0.25 * np.sin(phase * 2) * np.exp(-time / 0.11)
            attack = np.minimum(time / 0.008, 1)
            release = np.clip((end - at - time) / 0.079, 0, 1)
            add(at, gain * attack * release * np.exp(-time / decay) * tone)

    # Seeded noise creates tightly cued paper flicks, with no sampled audio.
    for at, length, gain in (
        (1.35, 0.19, 0.11), (4.91, 0.20, 0.105), (6.44, 0.13, 0.085),
        (9.45, 0.23, 0.135), (13.92, 0.18, 0.095),
    ):
        samples = round(length * RATE)
        time = np.linspace(0, 1, samples, endpoint=False)
        air = rng.normal(0, 1, samples + 1)
        fibers = np.diff(np.convolve(air, np.ones(9) / 9, mode="same"))
        envelope = np.sin(np.pi * time) ** 2 * (0.8 + 0.2 * np.sin(15 * np.pi * time))
        add(at, gain * envelope * fibers * 2.5)

    # Leave clean space during the wrong-colour reaction and quiet air at the end.
    with wave.open(str(path), "wb") as handle:
        handle.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        handle.writeframes(np.round(mix * 10 ** (4 / 20) * 32767).astype("<i2").tobytes())


def render(audio, output):
    source = HERE / "02.mp4"
    panel_graph = ["[1:v]format=yuv444p,split=6[p0][p1][p2][p3][p4][p5]"]
    for shot, (start, end) in enumerate(zip(TIMES[3:9], TIMES[4:10])):
        row, col = divmod(shot, 3)
        x, y = XS[col] + 2, YS[row] + 2
        width, height = XS[col + 1] - x - 2, YS[row + 1] - y - 2
        panel_graph.append(
            f"[p{shot}]crop={width}:{height}:{x}:{y}:exact=1,"
            f"scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase,"
            f"crop={WIDTH}:{HEIGHT},setsar=1,"
            f"tpad=stop={end - start - 1}:stop_mode=clone,"
            f"format=yuv420p[v{shot}]"
        )
    panel_graph.extend((
        "[0:v]split=2[first][last]",
        "[first]trim=end_frame=150,setpts=PTS-STARTPTS[head]",
        "[last]trim=start_frame=270:end_frame=345,setpts=PTS-STARTPTS[tail]",
        "[head][v0][v1][v2][v3][v4][v5][tail]"
        f"concat=n=8:v=1:a=0,settb=1/{FPS},setpts=N[out]",
    ))
    subprocess.run(
        [str(FFMPEG), "-hide_banner", "-loglevel", "error", "-y",
         "-filter_complex_threads", "2", "-i", str(source),
         "-framerate", str(FPS), "-i", str(HERE / "board02b.png"), "-i", str(audio),
         "-filter_complex", ";".join(panel_graph), "-map", "[out]", "-map", "2:a:0",
         "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "18",
         "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(output)],
        check=True,
    )


def contact_sheet(video):
    directory = ROOT / "tmp/mira_blind_1203"
    directory.mkdir(parents=True, exist_ok=True)
    midpoints = [(start + end) // 2 for start, end in zip(TIMES, TIMES[1:])]
    selected = "+".join(f"eq(n,{frame})" for frame in midpoints)
    subprocess.run(
        [str(FFMPEG), "-hide_banner", "-loglevel", "error", "-y", "-i", str(video),
         "-vf", f"select='{selected}',scale=216:384,tile=5x2", "-frames:v", "1",
         "-q:v", "2", str(directory / "03_all.jpg")],
        check=True,
    )


if __name__ == "__main__":
    with TemporaryDirectory(dir=HERE) as scratch:
        audio = Path(scratch) / "score.wav"
        pending = Path(scratch) / "03.mp4"
        score(audio)
        render(audio, pending)
        contact_sheet(pending)
        pending.replace(HERE / "03.mp4")
