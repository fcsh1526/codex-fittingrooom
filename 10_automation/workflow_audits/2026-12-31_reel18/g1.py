"""18A G1 framing test. Run with folder containing the unmodified approved-input Grok take."""
from pathlib import Path
from PIL import Image
from hashlib import sha256
import os,sys,math,subprocess as sp
d=Path(sys.argv[1])
src=d/'Mira_18A_G1.mp4'
dst=d/'Mira_18A_G1_pullback.mp4'
assert sha256(src.read_bytes()).hexdigest()=='f8db0ffe1bd68d9b8b25d3231786ef78095af19cf6eb87faf9e3a0c8a4e9e587'
ff=[os.getenv('FFMPEG','ffmpeg'),'-loglevel','error','-y']
r=sp.Popen(ff+['-i',str(src),'-map','0:v:0','-vf','scale=in_color_matrix=bt709','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
w=sp.Popen(ff+['-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,setsar=1','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','15','-preset','veryfast','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-movflags','+faststart',str(dst)],stdin=sp.PIPE)
for n in range(145):
    f=Image.frombytes('RGB',(1088,1920),r.stdout.read(1088*1920*3))
    if n>=78:
        frame=f.crop((4,0,1084,1920))
    else:
        p=max(0,min(1,(n-29)/49))
        p=p*p*(3-2*p)
        width=143*(1080/143)**p
        s=(width-143)/(1080-143)
        x=544+(331-1.03*n)*(1-s)
        y=960+(307-.26*n)*(1-s)
        rect=(x-width/2,y-width*8/9,x+width/2,y+width*8/9)
        frame=f.resize((1080,1920),Image.Resampling.LANCZOS,box=rect)
    w.stdin.write(frame.tobytes())
w.stdin.close()
if r.wait() or w.wait():raise RuntimeError('decode or export')
print(sha256(dst.read_bytes()).hexdigest())
