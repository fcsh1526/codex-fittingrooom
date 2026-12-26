"""Mira 17A G4. Args: previous 15s edit, folder with cat.mp4 and woman.mp4."""
import os, sys, subprocess as sp
from hashlib import sha256
from pathlib import Path
import numpy as np
prev,d=map(Path,sys.argv[1:3])
cat,face=d/'cat.mp4',d/'woman.mp4'
for path,key in [(prev,'467047ab8815294c9a299f5f50752449949da0ce419f759ed8c31d352edd1c68'),
                 (cat,'e1442e7090deead2a67f49a10c2120656d7b5f48f043d2402af124df645b072d'),
                 (face,'18d8d327f02c0d1b01f71d9bf3da48481a32d380f39fec5a3bd55e621dc9b0cf')]:
    if sha256(path.read_bytes()).hexdigest()!=key:raise ValueError(str(path))
ff=[os.getenv('FFMPEG','ffmpeg'),'-loglevel','error','-y']
graded=d/'cat_grade.mkv'
def smooth(t):
    t=np.clip(t,0.,1.)
    return t*t*(3-2*t)
def grade():
    # Hold the change of exposure to the head, leaving shoes and cream pant leg alone.
    y,x=np.mgrid[640:1350,348:868].astype('f')
    broad=smooth((x-398)/76)*smooth((845-x)/115)*smooth((y-691)/110)*smooth((1334-y)/200)
    read=sp.Popen(ff+['-i',str(cat),'-map','0:v:0','-frames:v','112','-vf','scale=1080:1920:flags=lanczos:in_color_matrix=bt709,setsar=1','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
    write=sp.Popen(ff+['-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,setsar=1','-c:v','libx264','-crf','11','-preset','veryfast','-pix_fmt','yuv420p',str(graded)],stdin=sp.PIPE)
    for i in range(112):
        f=np.frombuffer(bytearray(read.stdout.read(1080*1920*3)),dtype='uint8').reshape(1920,1080,3)
        z=f[640:1350,348:868].astype('f')
        r,g,b=z.transpose(2,0,1)
        # Smooth ramp for the rising wave. Backlit ear edges stay brighter than the fur.
        change=smooth((i-2)/18)
        level=smooth((r-62)/150)
        warm=smooth((r-b-24)/89)*smooth((r-g-3)/45)
        lum=(r*.3+g*.59+b*.11)[:,:,None]
        z+=(lum-z)*(.23*warm*change*broad)[:,:,None]
        z*=(1-(.18+.10*warm)*change*level*broad)[:,:,None]
        f[640:1350,348:868]=np.clip(z+.5,0,255)
        write.stdin.write(f.tobytes())
    write.stdin.close()
    if read.wait() or write.wait():raise RuntimeError("cat grade")
def render(key,clips):
    code=[]
    total=0
    for j,(k,a,b,crop) in enumerate(clips):
        total+=b-a
        spatial=f',crop={crop},scale=1080:1920:flags=lanczos' if crop else ''
        code.append(f'[{k}:v:0]trim=start_frame={a}:end_frame={b},settb=1/24,setpts=N{spatial},setsar=1[v{j}]')
    code.append(''.join(f'[v{j}]' for j in range(len(clips)))+f'concat=n={len(clips)}:v=1:a=0,settb=1/24,setpts=N[out]')
    out=d/f'Mira_17A_G4_{key}.mp4'
    sp.run(ff+['-i',str(prev),'-i',str(graded),'-i',str(face),'-filter_complex',';'.join(code),'-map','[out]','-an','-r','24','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-movflags','+faststart',str(out)],check=True)
    print(key,total,sha256(out.read_bytes()).hexdigest(),flush=True)
if '--reuse' not in sys.argv: grade()
portrait='810:1440:236:44'
# On the first cut let the kitten finish changing. Its slow blink answers her double take.
render('A',[(0,0,346,''),(1,1,59,''),(2,31,61,portrait),(1,81,112,'540:960:320:516'),(2,91,142,portrait)])
# Same approved opening, but the first reaction comes when the paw lifts away.
render('B',[(0,0,318,''),(2,22,50,portrait),(0,328,346,''),(1,1,62,''),(2,86,141,portrait)])
