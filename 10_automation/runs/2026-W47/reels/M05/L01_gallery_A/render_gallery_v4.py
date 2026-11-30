"""Cut the full gallery take around a same-side entrance and a shared smile."""
from pathlib import Path
import subprocess

folder = Path(__file__).resolve().parent
root = next(p for p in folder.parents if (p / "CURRENT_STATUS.md").exists())
ffmpeg = root / "openmontage/.local/bin/ffmpeg.exe"

# The sole insert shows the visitor entering the right foreground. The lead's
# reaction, weight shift and return of gaze all come from one continuous take.
shots = [
    ("intro", 0, 18, "crop=540:960:14:72,scale=720:1280,"),
    ("guest", 0, 66, ""),
    ("smile", 36, 101, "crop=450:800:270:102,scale=720:1280,"),
    ("step", 101, 153, ""),
    ("exchange", 153, 195, "crop=450:800:260:92,scale=720:1280,"),
    ("ending", 195, 240, ""),
]
filters = ["[0:v]split=5[intro][smile][step][exchange][ending]", "[1:v]null[guest]"]
for label, first, end, framing in shots:
    filters.append(f"[{label}]trim=start_frame={first}:end_frame={end},"
                   f"{framing}setsar=1,setpts=PTS-STARTPTS[{label}_out]")
sequence = "".join(f"[{label}_out]" for label, *_ in shots)
filters.append(sequence + "concat=n=6:v=1:a=0[out]")
subprocess.run([
    str(ffmpeg), "-hide_banner", "-loglevel", "error", "-xerror", "-n",
    "-i", str(folder / "M05_L01_gallery_friend_v2.mp4"),
    "-i", str(folder / "M05_L01_gallery_friend_v1.mp4"),
    "-i", str(folder / "M05_L01_gallery_full_v3.mp4"),
    "-filter_complex", ";".join(filters), "-map", "[out]", "-map", "2:a:0",
    "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "24",
    "-fps_mode", "cfr", "-video_track_timescale", "24000", "-c:a", "copy",
    "-movflags", "+faststart", str(folder / "M05_L01_gallery_full_v4.mp4"),
], check=True)
