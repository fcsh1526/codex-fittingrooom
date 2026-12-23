"""G3b trial. Locked-off split composite, same take. No audio or generated frames."""
from pathlib import Path
import os, subprocess as sp
import numpy as np
from PIL import Image
root=Path(__file__).resolve().parent
ff=[os.environ['FFMPEG'],'-loglevel','error','-y','-threads','3']
a=sp.Popen(ff+['-i',str(root/'Mira_Rain_M01_G3_Grok_6s.mp4'),'-map','0:v:0','-vf','scale=in_color_matrix=bt709','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
b=sp.Popen(ff+['-f','rawvideo','-pix_fmt','rgb24','-s','1088x1920','-r','24','-i','-','-vf','crop=1080:1920:4:0,scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-threads','4','-crf','16','-preset','veryfast','-an','-movflags','+faststart',str(root/'Mira_Rain_M01_G3b_6s.mp4')],stdin=sp.PIPE)
y,x=np.ogrid[600:1920,440:1088]
def ramp(z):return np.clip(z,0,1).astype(np.float32)
bound=np.interp(y,[600,700,820,900,922,960,1000,1180,1240,1310,1520,1920],[674,640,585,538,521,475,461,456,456,506,566,593])
width=np.interp(y,[600,860,930,990,1240,1330,1920],[62,38,27,45,39,48,52])
alpha=(ramp((x-bound)/width)*ramp((y-600)/100))[...,None]
dog={}
for n in range(145):
    raw=a.stdout.read(1088*1920*3)
    f=np.frombuffer(raw,np.uint8).reshape(1920,1088,3).copy()
    roi=f[600:,440:]
    if n<=74:dog[n]=Image.fromarray(roi)
    t=np.interp(n,[0,65,81,96,115,132,144],[0,30,44,57,66,72,74])
    i=int(t)
    if i:
        dog.pop(i-1,None)
    src=np.array(Image.blend(dog[i],dog[min(n,i+1,74)],t-i))
    mix=alpha
    roi[:]=np.rint(src*mix+roi*(1-mix)).astype(np.uint8)
    b.stdin.write(f.tobytes())
a.stdout.close()
b.stdin.close()
assert a.wait()==0 and b.wait()==0
