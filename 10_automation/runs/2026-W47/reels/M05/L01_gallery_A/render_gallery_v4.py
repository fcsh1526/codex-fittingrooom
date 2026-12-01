"""Cut the full gallery take around a same-side entrance and a shared smile."""
from pathlib import Path
import argparse
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--version", choices=("v4", "v5"), default="v4")
version = parser.parse_args().version
folder = Path(__file__).resolve().parent
root = next(p for p in folder.parents if (p / "CURRENT_STATUS.md").exists())
ffmpeg = root / "openmontage/.local/bin/ffmpeg.exe"

# The sole insert shows the visitor entering the right foreground. The lead's
# reaction, weight shift and return of gaze all come from one continuous take.
opening = [("intro", 0, 18, "crop=540:960:14:72,scale=720:1280,")] if version == "v4" else []
reaction_start = 36 if version == "v4" else 18
shots = opening + [
    ("guest", 0, 66, ""),
    ("smile", reaction_start, 101, "crop=450:800:270:102,scale=720:1280,"),
    ("step", 101, 153, ""),
    ("exchange", 153, 195, "crop=450:800:260:92,scale=720:1280,"),
    ("ending", 195, 240, ""),
]
primary = [label for label, *_ in shots if label != "guest"]
primary_outputs = "".join(f"[{label}]" for label in primary)
filters = [f"[0:v]split={len(primary)}{primary_outputs}", "[1:v]null[guest]"]
for label, first, end, framing in shots:
    filters.append(f"[{label}]trim=start_frame={first}:end_frame={end},"
                   f"{framing}setsar=1,setpts=PTS-STARTPTS[{label}_out]")
sequence = "".join(f"[{label}_out]" for label, *_ in shots)
filters.append(sequence + f"concat=n={len(shots)}:v=1:a=0[out]")
subprocess.run([
    str(ffmpeg), "-hide_banner", "-loglevel", "error", "-xerror", "-n",
    "-i", str(folder / "M05_L01_gallery_friend_v2.mp4"),
    "-i", str(folder / "M05_L01_gallery_friend_v1.mp4"),
    "-i", str(folder / "M05_L01_gallery_full_v3.mp4"),
    "-filter_complex", ";".join(filters), "-map", "[out]", "-map", "2:a:0",
    "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "24",
    "-fps_mode", "cfr", "-video_track_timescale", "24000", "-c:a", "copy",
    "-movflags", "+faststart", str(folder / f"M05_L01_gallery_full_{version}.mp4"),
], check=True)
