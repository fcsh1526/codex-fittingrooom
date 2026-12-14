"""Compare the W47 window cut without changing the approved master."""
import argparse
import hashlib
from pathlib import Path
import subprocess


MASTER = "bbf274af150049b51bc184251898ff00a049d32f0de4f97899575c8e9ee1681a"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--ffmpeg", default="ffmpeg")
    args = parser.parse_args()
    if hashlib.sha256(args.source.read_bytes()).hexdigest() != MASTER:
        parser.error("Expected M05_L01_window_and_hem_v1.mp4 from the 11/27 delivery")
    # Each pass is 180 frames. A and C share the same image, A and B the same sound.
    filters = [
        "[0:v]split=3[orig][lead][tail]",
        "[orig]trim=start_frame=216:end_frame=396,setpts=PTS-STARTPTS,split=2[av][cv]",
        "[lead]trim=start_frame=186:end_frame=258,setpts=PTS-STARTPTS[short]",
        "[tail]trim=start_frame=288:end_frame=396,setpts=PTS-STARTPTS[step]",
        "[short][step]concat=n=2:v=1:a=0[bv]",
        "[0:a]asplit=3[original][first][second]",
        "[original]atrim=start=9:end=16.5,asetpts=PTS-STARTPTS,asplit=2[aa][ba]",
        "[first]atrim=start=9:end=12,asetpts=PTS-STARTPTS[fade]",
        "[second]atrim=start=12:end=17,asetpts=PTS-STARTPTS[music]",
        "[fade]afade=t=out:st=2.5:d=0.5[outgoing]",
        "[music]afade=t=in:st=0:d=0.5,adelay=2500[incoming]",
        "[outgoing][incoming]amix=inputs=2:duration=longest:normalize=0[ca]",
        "color=c=black:s=720x1280:r=24:d=0.5,split=2[g1][g2]",
        "anullsrc=r=48000:cl=mono:d=0.5,asplit=2[s1][s2]",
        "[av][aa][g1][s1][bv][ba][g2][s2][cv][ca]concat=n=5:v=1:a=1[v][a]",
    ]
    subprocess.run([
        args.ffmpeg, "-v", "error", "-n", "-i", str(args.source),
        "-filter_complex", ";".join(filters), "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "24",
        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(args.output)
    ], check=True)


if __name__ == "__main__":
    main()
