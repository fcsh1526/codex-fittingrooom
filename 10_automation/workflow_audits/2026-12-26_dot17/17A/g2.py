"""17A. Run with G2 source, accepted G1 mp4, output directory. Requires Pillow, NumPy, FFmpeg."""
from pathlib import Path
import sys, os, subprocess as sp
from hashlib import sha256
from math import sin, cos
import numpy as np
from PIL import Image, ImageFilter

src,first,dest=map(Path,sys.argv[1:])
dest.mkdir(exist_ok=True,parents=True)
for path,digest in [(src,'f098b43580562449a7c637dce968506aef69a063b6cb17c415cee5660541de11'),
                    (first,'d1de666224ee22d00c7033fc22a9f68bc98a95b1f745e44f7f10cc5a233b4359')]:
    if sha256(path.read_bytes()).hexdigest()!=digest:raise ValueError('Wrong source: '+path.name)
ff=[os.getenv('FFMPEG','ffmpeg'),'-hide_banner','-loglevel','error','-y']
def smooth(z):
    z=np.clip(z,0,1)
    return z*z*(3-2*z)
def soften(mask,r):
    return np.asarray(Image.fromarray((255*mask).astype('uint8')).filter(ImageFilter.GaussianBlur(r)),dtype='f')/255
# Same pad shape as g1.py on a smaller, perspective-compressed floor patch.
H,W=146,200
Y,X=np.mgrid[0:H*3,0:W*3].astype("f")/3
X+=466
Y+=1496
x=(X-569)/.296
y=(Y-1566)/.213
u,v=x-.075*y,y+.035*x
def oval(cx,cy,rx,ry,a=0):
    dx,dy=u-cx,v-cy
    c,s=cos(a),sin(a)
    return (1-np.sqrt(((dx*c+dy*s)/rx)**2+((dy*c-dx*s)/ry)**2))*min(rx,ry)
dist=oval(0,-23,49,39)
for args in [(-37,-48,29,29),(37,-48,29,29),(0,-58,26,29)]:
    other=oval(*args)
    dist=np.maximum(dist,other)+np.maximum(0,14-abs(dist-other))**2/56
for args in [(-77,24,19,29,-.48),(-29,58,22,32,-.16),(29,58,22,32,.16),(77,24,19,29,.48)]:
    dist=np.maximum(dist,oval(*args))
shape=smooth((dist+1.7)/3.4)
halo=soften(shape,10)*.72+soften(shape,34)*.86
shine=smooth((dist-3)/14)*.49+.39*np.exp(-((dist-3)/2.)**2)
gold=np.array([216,105,18])+smooth((dist+1)/7)[...,None]*[37,65,18]+shine[...,None]*[24,97,171]
# Use the toe contour as a holdout. Stationary footprint, light disappears on contact.
def effect(frame,f):
    tile=frame[1496:1496+H,466:466+W]
    base=np.repeat(np.repeat(tile,3,axis=0),3,axis=1).astype('f')
    tip=1480+np.interp(f,[4,18,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43,45],
                        [-9,0,14,22,27,32,39,45,51,58,65,71,77,82,87,92,96,99,101,103,105,107])
    cx=np.interp(f,[4,22,26,30,32,34,36,39,43],[601,605,598,585,575,568,562,558,558])
    rx=34+6*smooth((f-31)/7)
    edge=tip-27*(1-np.sqrt(np.maximum(0,1-((X-cx)/rx)**2)))
    cover=smooth((Y-edge-.4)/2.0)
    if f<24:cover=1
    energy=(1-smooth((f-36)/8))*(1-.12*smooth((f-17)/13))
    beam=np.exp(-((x+90+.38*y)/145)**2-((y+32)/142)**2)
    # Carry the oblique pool of reflected light across the change of scale.
    # Feather before the left flat and let the returning shoe block the light.
    streak=np.exp(-((x+150+.61*y)/86)**2-((y-12)/268)**2)
    streak*=smooth((X-483)/19)*smooth((Y-1496)/28)*smooth((1640-Y)/28)
    light=(halo+beam*.38+streak*.58*(1-smooth((f-21)/19)))*energy
    lit=base+(255-base)*np.clip(light[...,None]*[1,.65,.24],0,1)
    lit+=(gold-lit)*shape[...,None]*.96*energy
    a=np.asarray(cover)[...,None]
    layer=np.clip((lit-base)*a+base,0,255).reshape(H,3,W,3,3).mean(axis=(1,3))
    tile[:]=np.rint(layer).astype('uint8')
decode=sp.Popen(ff+['-i',str(src),'-map','0:v:0','-vf','scale=in_color_matrix=bt709','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
plate=dest/'G2_composite.mkv'
enc=sp.Popen(ff+['-f','rawvideo','-pix_fmt','rgb24','-s','1152x1728','-r','24','-i','-','-vf','scale=out_color_matrix=bt709','-pix_fmt','yuv420p','-an','-c:v','libx264','-crf','10','-preset','veryfast',str(plate)],stdin=sp.PIPE)
for f in range(145):
    buf=decode.stdout.read(1152*1728*3)
    if len(buf)!=1152*1728*3:raise ValueError(f)
    if f<4 or f>=144:continue
    if f<44:
        frame=np.frombuffer(bytearray(buf),dtype='uint8').reshape(1728,1152,3)
        effect(frame,f)
        buf=frame.tobytes()
    enc.stdin.write(buf)
enc.stdin.close()
assert not decode.wait() and not enc.wait()
wide="crop=972:1728:90:0"
portrait="crop=504:896:220:18"
def edit(ranges,out):
    fc="[0:v:0]settb=1/24,setpts=N,setsar=1[opening];"
    names="[opening]"
    for j,(a,b,crop) in enumerate(ranges):
        fc+=f"[1:v:0]trim=start_frame={a-4}:end_frame={b-4},settb=1/24,setpts=N,{crop},scale=1080:1920:flags=lanczos,setsar=1[g{j}];"
        names+=f"[g{j}]"
    fc+=names+f"concat=n={len(ranges)+1}:v=1:a=0,settb=1/24,setpts=N[v]"
    path=dest/out
    sp.run(ff+['-i',str(first),'-i',str(plate),'-filter_complex',fc,'-map','[v]','-r','24','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart','-an',str(path)],check=True)
    print(path.name,sha256(path.read_bytes()).hexdigest())
edit([(4,144,wide)],'Mira_17A_G12_A.mp4')
edit([(4,21,wide),(21,51,portrait),(51,144,wide)],'Mira_17A_G12_B.mp4')
