"""Keep the shoe reveal and finish on one fixed view of the cafe."""
from pathlib import Path
import subprocess


here = Path(__file__).resolve().parent
ffmpeg = here.parents[5] / "openmontage/.local/bin/ffmpeg.exe"
opening = here / "M03_velvet_colour_question_v4.mp4"
exit_take = here / "M03_right_exit_take2.mp4"
score = here / "M03_velvet_departure_v5.mp4"
output = here / "M03_velvet_right_exit_v6.mp4"

# Frame 376 in v4 supplies the starting pose for frame 0 of the new take.
# Skip that repeated pose. End on the empty chair shortly after the last foot clears.
opening_frames, last_exit_frame = 377, 212
duration = (opening_frames + last_exit_frame) / 24
filters = ";".join([
    f"[0:v:0]trim=end_frame={opening_frames},setpts=PTS-STARTPTS[first]",
    f"[1:v:0]trim=start_frame=1:end_frame={last_exit_frame + 1},"
    "crop=702:1248:1:0,scale=540:960,setsar=1,setpts=PTS-STARTPTS[last]",
    "[first][last]concat=n=2:v=1:a=0[v]",
    f"[2:a:0]atrim=end_sample={(opening_frames + last_exit_frame) * 2000},"
    f"afade=t=out:st={duration - .55:.6f}:d=0.55[a]",
])
subprocess.run([str(ffmpeg), "-v", "error", "-n", "-i", str(opening),
                "-i", str(exit_take), "-i", str(score), "-filter_complex", filters,
                "-map", "[v]", "-map", "[a]", "-r", "24", "-c:v", "libx264",
                "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a",
                "128k", "-movflags", "+faststart", str(output)], check=True)
