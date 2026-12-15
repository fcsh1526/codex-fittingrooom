"""Local 12A timing comparison. Decode the one trial, keep each performance running forward at 24 fps."""
from pathlib import Path
import hashlib
import os
import subprocess as sp
import numpy as np

import argparse
parser=argparse.ArgumentParser(description='Rebuild only the original 12A comparison')
parser.add_argument('source',type=Path)
parser.add_argument('target',type=Path)
args=parser.parse_args()
FF = os.environ.get('FFMPEG', 'ffmpeg')
src = args.source
if hashlib.sha256(src.read_bytes()).hexdigest() != 'f9751467b9337d66fabd00cddff49c77650ab60993df3aae07df902189f90fa0':
    raise ValueError('Wrong source trial')

# The dog is separated from the woman by a strip of clear blue wall. Feather only the wall outside its ears and paws.
# In the final two-shot the dog's frame 82 accompanies her frame 51.
# Hold off the wider shot until both faces will be visible without overlap.
g = ('[0:v:0]split=2[portrait][puppy];'
     '[portrait]trim=start_frame=0:end_frame=51,crop=414:736:38:16,scale=702:1248:flags=lanczos,setsar=1,settb=1/24,setpts=N[a];'
     '[puppy]trim=start_frame=51:end_frame=82,crop=306:544:396:370,scale=702:1248:flags=lanczos,setsar=1,settb=1/24,setpts=N[b];'
     '[1:v:0]trim=end_frame=63,crop=702:1248:0:0,setsar=1,settb=1/24,setpts=N[c];'
     '[a][b][c]concat=n=3:v=1:a=0[out]')
# Mask for each of the Y, U and V planes, including non-neutral values on the chroma planes.
buf = bytearray()
for s in (1,2,2):
    y,x=np.mgrid[0:1248:s,0:704:s]
    ramp=np.minimum(np.clip((x-401)/26,0,1),np.clip((y-516)/20,0,1))
    ramp=np.minimum(ramp,np.clip((882-y)/37,0,1))
    buf.extend(np.uint8(np.round(255*ramp*ramp*(3-2*ramp))).tobytes())
alpha=np.frombuffer(buf,np.uint8).astype(np.uint16)
raw=sp.check_output([FF,'-v','error','-xerror','-i',str(src),'-map','0:v:0','-pix_fmt','yuv420p','-f','rawvideo','pipe:1'])
frames=np.frombuffer(raw,np.uint8).reshape(145,-1)
dst=args.target
with sp.Popen([FF,'-nostdin','-n','-v','error','-xerror','-i',str(src),
               '-f','rawvideo','-pix_fmt','yuv420p','-s','704x1248','-framerate','24','-i','pipe:0',
               '-filter_complex',g,'-map','[out]','-an','-r','24','-fps_mode','cfr','-c:v','libx264',
               '-crf','15','-preset','fast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709',
               '-color_trc','bt709','-movflags','+faststart',str(dst)],stdin=sp.PIPE) as proc:
    with proc.stdin as pipe:
        for f in range(82,145):
            blended=(frames[f-31]*(255-alpha)+frames[f]*alpha+127)//255
            pipe.write(blended.astype(np.uint8).tobytes())
    if proc.wait():raise RuntimeError(dst)
print(hashlib.sha256(dst.read_bytes()).hexdigest())
