"""Render three internal readings of the same bookshop beat, retaining the score."""
from pathlib import Path
import argparse
import hashlib
import subprocess


def graph():
    # Take 01 is the unchanged first 9.5 seconds. Keep the same audio on all takes.
    filters = [
        "[0:v]trim=end_frame=228,settb=1/24,setpts=N,split=3[v1][b][c]",
        "[0:a]atrim=end_sample=456000,asetpts=PTS-STARTPTS,asplit=3[a1][a2][a3]",
        "[0:v]trim=start_frame=106:end_frame=107,setpts=PTS-STARTPTS,"
        "crop=540:480:90:336,scale=720:640,tpad=stop_mode=clone:stop=60,"
        "settb=1/24,setpts=N[top]",
        "[0:v]trim=start_frame=132:end_frame=192,crop=720:640:0:406,"
        "settb=1/24,setpts=N[bottom]",
        "[top][bottom]vstack=shortest=1,drawbox=x=0:y=637:w=iw:h=6:"
        "color=0xF3ECD9:t=fill,settb=1/24,setpts=N,split=2[p2][p3]",
    ]
    for i, src, end in [(2, "b", 187), (3, "c", 156)]:
        filters.extend([
            f"[{src}]split=2[l{i}][r{i}]",
            f"[l{i}]trim=end_frame=132,setpts=PTS-STARTPTS[pre{i}]",
            f"[p{i}]trim=end_frame={end - 132},setpts=PTS-STARTPTS[mid{i}]",
            f"[r{i}]trim=start_frame={end},setpts=PTS-STARTPTS[post{i}]",
            f"[pre{i}][mid{i}][post{i}]concat=n=3:v=1:a=0,setsar=1[v{i}]",
        ])
    filters.extend([
        "color=black:s=720x1280:r=24:d=0.5,split=2[g1][g2]",
        "anullsrc=r=48000:cl=stereo:d=0.5,asplit=2[z1][z2]",
        "[v1][a1][g1][z1][v2][a2][g2][z2][v3][a3]concat=n=5:v=1:a=1[v][a]",
    ])
    return ";".join(filters)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--ffmpeg", default="ffmpeg")
    args = parser.parse_args()
    if hashlib.sha256(args.source.read_bytes()).hexdigest() != (
        "ee8e64506fa23309fa0b97f9711833010bd2647b9d1eae22737cebf33d24c9d2"
    ):
        parser.error("Use the W47 duet_sweep_v1.mp4 master")
    subprocess.run([
        args.ffmpeg, "-v", "error", "-n", "-i", str(args.source),
        "-filter_complex", graph(), "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "24",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(args.output)
    ], check=True)
