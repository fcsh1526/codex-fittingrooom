"""Render either bookstore storyboard, or both, with the bundled FFmpeg."""

import argparse
from pathlib import Path
import struct
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
FFMPEG = ROOT / "openmontage/.local/bin/ffmpeg.exe"
WIDTH, HEIGHT, FPS = 720, 1280, 30
TIMINGS = {
    "01": (0, 51, 105, 168, 246, 303, 402),
    "02": (0, 42, 105, 150, 201, 270, 381),
}
# Interior panel boundaries, measured on the delivered boards.
GRIDS = {
    "01": ((0, 355, 727, 1149), (0, 684, 1368)),
    "02": ((0, 384, 766, 1151), (0, 683, 1366)),
}


def render(case):
    board = HERE / f"board{case}.png"
    xs, ys = GRIDS[case]
    with board.open("rb") as source:
        header = source.read(24)
    if struct.unpack(">II", header[16:24]) != (xs[-1], ys[-1]):
        raise ValueError(f"Board dimensions changed. Update GRIDS for {board.name}.")

    timings = TIMINGS[case]
    filters = ["[0:v]format=yuv444p,split=6[p0][p1][p2][p3][p4][p5]"]
    for shot, (start, end) in enumerate(zip(timings, timings[1:])):
        row, col = divmod(shot, 3)
        x, y = xs[col] + 2, ys[row] + 2
        width = xs[col + 1] - x - 2
        height = ys[row + 1] - y - 2
        duration = end - start
        panel = f"[p{shot}]crop={width}:{height}:{x}:{y}:exact=1"

        if case == "02" and shot == 0:
            # Begin on brown cloth, then reveal the fingertips and page edge.
            progress = "clip((on-6)/29,0,1)"
            zoom = f"2.45-1.45*({progress})*({progress})*(3-2*({progress}))"
            filters.append(
                f"{panel},scale=1440:2560:force_original_aspect_ratio=increase,"
                f"crop=1440:2560,zoompan=z='{zoom}':x=0:y=0:d={duration}:"
                f"s={WIDTH}x{HEIGHT}:fps={FPS},setsar=1[v{shot}]"
            )
            continue

        # Retain the complete panel, including shoes on the two full-body shots.
        filters.append(f"{panel},split=2[back{shot}][front{shot}]")
        filters.append(
            f"[back{shot}]scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase,"
            f"crop={WIDTH}:{HEIGHT},gblur=sigma=25[fill{shot}]"
        )
        filters.append(
            f"[front{shot}]scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=decrease"
            f"[fit{shot}]"
        )
        filters.append(
            f"[fill{shot}][fit{shot}]overlay=(W-w)/2:(H-h)/2:format=yuv444,"
            f"tpad=stop={duration - 1}:stop_mode=clone,setsar=1[v{shot}]"
        )

    inputs = "".join(f"[v{shot}]" for shot in range(6))
    filters.append(f"{inputs}concat=n=6:v=1:a=0,settb=1/{FPS},setpts=N,format=yuv420p[out]")
    output = HERE / f"{case}.mp4"
    pending = output.with_suffix(".tmp.mp4")
    try:
        subprocess.run(
            [str(FFMPEG), "-hide_banner", "-loglevel", "error", "-y",
             "-filter_complex_threads", "2", "-framerate", str(FPS), "-i", str(board),
             "-filter_complex", ";".join(filters), "-map", "[out]", "-an",
             "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "18",
             "-movflags", "+faststart", str(pending)],
            check=True,
        )
        pending.replace(output)
    finally:
        pending.unlink(missing_ok=True)
    return output


def make_stills(case, video):
    directory = ROOT / "tmp/mira_blind_1203"
    directory.mkdir(parents=True, exist_ok=True)
    timings = TIMINGS[case]
    frames = [(start + end) // 2 for start, end in zip(timings, timings[1:])]
    select = "+".join(f"eq(n,{frame})" for frame in frames)
    for name, filters in (
        ("open", "select='eq(n,6)',scale=360:640"),
        ("all", f"select='{select}',scale=240:426,tile=3x2"),
    ):
        subprocess.run(
            [str(FFMPEG), "-hide_banner", "-v", "error", "-y", "-i", str(video),
             "-vf", filters, "-frames:v", "1", "-q:v", "2",
             str(directory / f"{case}_{name}.jpg")],
            check=True,
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=TIMINGS, nargs="?")
    parser.add_argument("--stills", action="store_true")
    args = parser.parse_args()
    for selected in (args.case,) if args.case else TIMINGS:
        video = render(selected)
        if args.stills:
            make_stills(selected, video)
