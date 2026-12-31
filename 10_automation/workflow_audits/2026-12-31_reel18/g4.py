"""18A reaction + sailboat edit. Run with G3 and G4 folders. FFmpeg via FFMPEG."""
from hashlib import sha256
import os
from pathlib import Path
import subprocess as sp
import sys

base, folder = map(Path, sys.argv[1:3])
lead = base / "Mira_18A_G123.mp4"
source = folder / "Mira_18A_G4.mp4"
take = folder / "Mira_18A_G4_tail.mp4"
joined = folder / "Mira_18A_G1234.mp4"

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

if digest(source) != "2ae3e08cdcb64a810ae8543690c2d70c793649b8b466275306271ee9e415f1eb" or digest(lead) != "1de58432049d33ff66f9b1e67ab77f0a264ef162aa74e6001629f454bfa06673":
    raise ValueError("Unexpected input")

ff = [os.getenv("FFMPEG","ffmpeg"), "-v", "error", "-nostdin", "-y"]
enc = ["-an", "-map_metadata", "-1", "-r", "24", "-pix_fmt", "yuv420p",
       "-c:v", "libx264", "-preset", "fast", "-crf", "15", "-colorspace",
       "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart"]

# The Grok close-up is a moving clip with changing specular highlights.
# Give just the pin region a damped roll. Positive = clockwise in image space.
# Rotate about (360,720). Keep the background locked outside the matte.
angle = "-0.127*sin(2*PI*t/1.5)*exp(-0.91*t)*clip((1.5-t)*3,0,1)"
# Soft transition around the hull, sails and flag. All distances in source pixels.
dist = ("min(min(Y-min(367,301+0.56*max(0,X-328)),1020-Y),min("
        "X-max(91+0.31*max(Y-791,0),253-0.4*(Y-364)),"
        "min(657-0.58*max(Y-849,0),485+0.47*max(Y-453,0))-X))")
mask = f"255*clip(min(min(({dist})/14,(X-108+0.12*max(0,798-Y))/7),(X-104-min(76,max(0,Y-799+N*24)*1.35))/7),0,1)"
graph = (
    "[0:v:0]split=2[portrait][detail];"
    "[portrait]trim=start_frame=15:end_frame=89,settb=1/24,setpts=N,"
    "eq=brightness=0.022:saturation=0.97,setsar=1[face];"
    "[detail]trim=start_frame=106:end_frame=145,settb=1/24,setpts=N,"
    "format=yuv444p,setsar=1,split=3[clean][motion][matte];"
    f"[motion]pad=720:1440:0:0,rotate=angle='{angle}':bilinear=1,crop=720:1280:0:0[turn];"
    f"[matte]trim=end_frame=2,geq=lum='{mask}':cb='{mask}':cr='{mask}',"
    "split=2[first][last];"
    "[first]trim=end_frame=1,loop=loop=17:size=1:start=0,settb=1/24,setpts=N[m1];"
    "[last]trim=start_frame=1,loop=loop=20:size=1:start=0,settb=1/24,setpts=N[m2];"
    "[m1][m2]concat=n=2:v=1:a=0,settb=1/24,setpts=N[alpha];"
    "[clean][turn][alpha]maskedmerge=planes=7,format=yuv420p[pin];"
    "[face][pin]concat=n=2:v=1:a=0,settb=1/24,setpts=N[out]"
)
sp.run(ff+["-i",str(source),"-filter_complex",graph,"-map","[out]",*enc,str(take)],check=True)
print(take.name,digest(take),flush=True)
if "--tail" in sys.argv:
    raise SystemExit()

full = ("[0:v]settb=1/24,setpts=N,setsar=1[p];"
        "[1:v]scale=1080:1920:flags=lanczos,setsar=1,settb=1/24,setpts=N[q];"
        "[p][q]concat=n=2:v=1:a=0,settb=1/24,setpts=N[out]")
sp.run(ff+["-i",str(lead),"-i",str(take),"-filter_complex",full,
           "-map","[out]",*enc,str(joined)],check=True)
print(joined.name,digest(joined))
