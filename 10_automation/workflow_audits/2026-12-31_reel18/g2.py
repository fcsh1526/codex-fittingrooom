"""Make the 18A silent G2 take and G1/G2 review cut. Pass G1 and G2 directories."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys


def checked(path, digest):
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Unexpected source: {path.name}")
    return path


def render(sources, graph, output):
    args = [os.getenv("FFMPEG", "ffmpeg"), "-v", "error", "-y"]
    for source in sources:
        args.extend(["-i", str(source)])
    subprocess.run(args + [
        "-filter_complex", graph, "-map", "[out]", "-map_metadata", "-1",
        "-an", "-r", "24", "-c:v", "libx264", "-crf", "15", "-preset", "fast",
        "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-colorspace", "bt709",
        "-color_trc", "bt709", "-movflags", "+faststart", str(output)
    ], check=True)
    print(output.name, hashlib.sha256(output.read_bytes()).hexdigest())


if __name__ == "__main__":
    g1, g2 = map(Path, sys.argv[1:])
    lead = checked(g1 / "Mira_18A_G1_pullback.mp4",
                   "5b9de933b903351620a41a2c64b1cd62d69d25025bb310d99efa5eea5cb2d56f")
    lift = checked(g2 / "Mira_18A_G2.mp4",
                   "15e051be69eaea9a11fd7d12e924a8bc76cac93a7ac5d70a4f60a795c993e5f8")
    crop = "crop=1080:1920:4:0,settb=1/24,setpts=N,setsar=1"
    render([lift], f"[0:v:0]trim=end_frame=144,{crop}[out]", g2 / "Mira_18A_G2_take.mp4")
    render([lead, lift],
           "[0:v:0]trim=end_frame=143,settb=1/24,setpts=N,setsar=1[a];"
           f"[1:v:0]trim=start_frame=5:end_frame=133,{crop}[b];"
           "[a][b]concat=n=2:v=1:a=0,settb=1/24,setpts=N[out]",
           g2 / "Mira_18A_G12.mp4")
