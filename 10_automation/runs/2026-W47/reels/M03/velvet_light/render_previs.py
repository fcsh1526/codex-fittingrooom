"""Camera-only previs from the seated wardrobe candidate at 24 fps."""
from pathlib import Path
import subprocess

from PIL import Image

here = Path(__file__).resolve().parent
week = here.parents[2]
project = week.parents[2]
still = week / "generated_images/2026-W47-003/looks/2026-W47-003-L01/reel/M03_L01_velvet_light_v1.png"
output = here / "M03_velvet_camera_v1.mp4"
fps = 24
# Overlap the sideways reveal and pullback so the middle has no stop/restart.
def ease(time, start, end):
    phase = min(1, max(0, (time-start)/(end-start)))
    return phase * phase * (3 - 2 * phase)

with Image.open(still) as im:
    source = im.convert("RGB")
    width, height = source.size
    command = [str(project / "openmontage/.local/bin/ffmpeg.exe"), "-v", "error",
               "-n", "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size",
               "540x960", "-framerate", str(fps), "-i", "-", "-c:v", "libx264",
               "-pix_fmt", "yuv420p", "-crf", "17", "-movflags", "+faststart", str(output)]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        for frame in range(12 * fps):
            time = frame / fps
            reveal = ease(time, 0, 6.5)
            widen = ease(time, 4.5, 11.5)
            x = .69 - .24 * reveal + .05 * widen
            size = .31 + .16 * reveal + .53 * widen
            y = 1 - size/2
            w = min(width, height * 9/16) * size
            h = w * 16/9
            x0 = min(max(0, x*width-w/2), width-w)
            y0 = min(max(0, y*height-h/2), height-h)
            view = source.transform((540, 960), Image.Transform.EXTENT,
                                    (x0, y0, x0+w, y0+h), Image.Resampling.BICUBIC)
            encoder.stdin.write(view.tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise SystemExit("Video encoding failed")
