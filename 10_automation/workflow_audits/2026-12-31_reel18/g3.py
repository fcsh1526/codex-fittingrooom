"""18A G3 review. Usage: python g3.py <g2 folder> <g3 folder>. Requires FFmpeg, numpy."""
import os
import subprocess as sp
import sys
from hashlib import sha256
from pathlib import Path

import numpy as np

g2, g3 = map(Path, sys.argv[1:3])
lead = g2 / "Mira_18A_G12.mp4"
src = g3 / "Mira_18A_G3.mp4"
def digest(f):
    return sha256(f.read_bytes()).hexdigest()

if digest(src) != "d3125aca72a102b711be96e2bb295dd23a78a30956ed17cf4af66667a1286aee" or digest(lead) != "38e754c5be0f48c55bd985fd539e69492abc33699afbb927018ceb6dca495f31":
    raise ValueError("Unexpected source")

ff = [os.getenv("FFMPEG", "ffmpeg"), "-v", "error", "-y"]
enc = ["-an", "-map_metadata", "-1", "-pix_fmt", "yuv420p", "-r", "24",
       "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-colorspace", "bt709",
       "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart"]
# Follow the red pennant and keel through the generated camera move.
keys = [57, 61, 65, 70, 75, 81, 85]
left = [198, 226, 248, 273, 282, 286, 286]
top = [69, 104, 139, 176, 190, 216, 218]
# Only decode the upper detail used in the insert.
import tempfile
close = {}
with tempfile.TemporaryDirectory(dir=g3) as scratch:
    raw = Path(scratch) / "detail.rgb"
    sp.run(ff+["-nostdin","-i",str(src),"-map","0:v:0","-vf",
               "trim=start_frame=57:end_frame=145,setpts=PTS-STARTPTS,crop=680:1200:160:0,scale=in_color_matrix=bt709",
               "-pix_fmt","rgb24","-f","rawvideo",str(raw)],check=True,timeout=25)
    with raw.open("rb") as reader:
        for n in range(57,145):
            f = np.frombuffer(reader.read(680*1200*3),np.uint8).reshape(1200,680,3)
            x, y = [round(np.interp(n,keys,k)) for k in (left,top)]
            close[n] = f[y:y+960,x-160:x+380].copy()

# Inside Grok's dissolve only, use the clean lower lapel and resting hand
# from the same take behind the changing hull, with a feathered seam.
Y, X = np.mgrid[:960,:540]
edge = np.interp(X, [0,96,108,130,150,182,234,271,294,320,373,420,448,476,540],
                    [470,492,548,560,588,614,648,668,675,674,650,617,581,547,464])
edge = np.minimum(edge - 14, 613 - 0.0022*(X-290)**2)
alpha = np.clip((Y-edge+16)/48,0,1)
alpha = (alpha*alpha*(3-2*alpha)).astype(np.float32)[:,:,None]
for n in range(57,82):
    bg = close[82 + (n-57)//6]
    weight = alpha * min(1,(82-n)/5)
    close[n] = np.rint(close[n]*(1-weight)+bg*weight).astype(np.uint8)

if "--inspect" in sys.argv[3:]:
    show = [57,60,64,67,70,73,76,78,81,83,86,106]
    sp.run(ff+["-f","rawvideo","-pix_fmt","rgb24","-s","540x960","-i","-",
               "-vf","scale=270:480,tile=4x3","-frames:v","1","-q:v","1",str(g3/"proof.jpg")],
               input=b"".join(close[i].tobytes() for i in show),check=True)
    raise SystemExit()

take = g3 / "Mira_18A_G3_detail.mp4"
cut = g3 / "Mira_18A_G123.mp4"
# Retain real time through contact and release, shorten only the small hold.
frames = [n for n in range(57,145) if not (86 <= n < 116 and n % 2)]
with tempfile.TemporaryDirectory(dir=g3) as scratch:
    insert = Path(scratch) / "brooch.rgb"
    with insert.open("wb") as w:
        for n in frames:
            w.write(close[n].tobytes())
    graph = ("[0:v:0]trim=end_frame=57,crop=1080:1920:4:0,settb=1/24,setpts=N,setsar=1[a];"
             "[1:v]scale=1080:1920:flags=lanczos:out_color_matrix=bt709,format=yuv420p,"
             "settb=1/24,setpts=N,setsar=1[b];"
             "[a][b]concat=n=2:v=1:a=0,settb=1/24,setpts=N[out]")
    sp.run(ff+["-i",str(src),"-f","rawvideo","-pix_fmt","rgb24","-s","540x960","-r","24",
               "-i",str(insert),"-filter_complex",graph,"-map","[out]",*enc,str(take)],check=True)
# Join at the approved G2 exit, dropping the repeated G3 start frame.
graph = ("[0:v]settb=1/24,setpts=N,setsar=1[a];"
         "[1:v]trim=start_frame=1,settb=1/24,setpts=N,setsar=1[b];"
         "[a][b]concat=n=2:v=1:a=0,settb=1/24,setpts=N[out]")
sp.run(ff+["-i",str(lead),"-i",str(take),"-filter_complex",graph,
           "-map","[out]",*enc,str(cut)],check=True)
for file in (take,cut):
    print(file.name,digest(file))
