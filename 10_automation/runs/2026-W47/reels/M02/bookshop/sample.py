"""Extract half-second contact sheets and native frames around a join."""

import argparse
import math
from pathlib import Path
import subprocess
from tempfile import mkdtemp


ROOT = Path(__file__).resolve().parents[6]
FFMPEG = ROOT / "openmontage/.local/bin/ffmpeg.exe"
OUTPUT = ROOT / "tmp/bookshop_review"
THUMBNAIL = "scale=180:320:force_original_aspect_ratio=decrease," \
    "pad=180:320:(ow-iw)/2:(oh-ih)/2,setsar=1"


def extract(ffmpeg, source, filters, pattern):
    subprocess.run(
        [
            str(ffmpeg), "-hide_banner", "-loglevel", "error", "-nostdin",
            "-xerror", "-n", "-i", str(source), "-map", "0:v:0", "-an",
            "-vf", filters, "-fps_mode", "passthrough", "-q:v", "3", str(pattern),
        ],
        check=True,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Source video")
    parser.add_argument("--join", action="append", type=float, default=[],
                        help="Join time in seconds, measured from the first video frame. Repeatable.")
    parser.add_argument("--radius", type=float, default=0.25,
                        help="Seconds to keep on each side of each join (default: 0.25)")
    parser.add_argument("--ffmpeg", type=Path, default=FFMPEG)
    args = parser.parse_args()
    source = args.source.resolve()
    ffmpeg = args.ffmpeg.resolve()
    if not source.is_file():
        parser.error(f"Video not found: {source}")
    if not ffmpeg.is_file():
        parser.error(f"FFmpeg not found: {ffmpeg}")
    if not math.isfinite(args.radius) or args.radius <= 0:
        parser.error("--radius must be a finite positive number")
    if any(not math.isfinite(join) or join < 0 for join in args.join):
        parser.error("--join must be finite and nonnegative")

    OUTPUT.mkdir(parents=True, exist_ok=True)
    output = Path(mkdtemp(prefix=f"{source.stem}_", dir=OUTPUT))
    print(f"Review images: {output}", flush=True)
    try:
        extract(ffmpeg, source,
                f"setpts=PTS-STARTPTS,fps=fps=2:start_time=0:round=up:eof_action=pass,"
                f"{THUMBNAIL},tile=6x4:margin=6:padding=4",
                output / "half_second_%03d.jpg")
        for index, join in enumerate(args.join, start=1):
            start, end = max(0, join - args.radius), join + args.radius
            prefix = f"join_{index:02d}_{join:.3f}s"
            extract(ffmpeg, source,
                    f"setpts=PTS-STARTPTS,trim=start={start:.9f}:end={end:.9f},{THUMBNAIL}",
                    output / f"{prefix}_%04d.jpg")
            if not any(output.glob(f"{prefix}_*.jpg")):
                print(f"No video frames at {start:.3f}–{end:.3f}s")
    except subprocess.CalledProcessError:
        parser.exit(1, f"FFmpeg extraction failed. Partial output may be in {output}\n")


if __name__ == "__main__":
    main()
