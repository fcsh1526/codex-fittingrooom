"""Mira 17A G1. python g1.py <Grok source> <trial.mp4>. Set FFMPEG if needed."""
import os, sys, subprocess as sp, math
import numpy as np
from PIL import Image, ImageFilter
from hashlib import sha256
from pathlib import Path

ff=os.getenv("FFMPEG","ffmpeg")
source,dest=sys.argv[1:]
if sha256(Path(source).read_bytes()).hexdigest() != "7e5ec79e4f19f5b6eaad70ad505c76a4cd59989933644f10204fbc0916ecc085":
    raise ValueError("This shot uses frame-specific holdouts. Check G1 source.")
cmd=[ff,"-hide_banner","-loglevel","error"]
read=sp.Popen(cmd+["-i",source,"-map","0:v:0","-vf","crop=972:1728:90:0,scale=in_color_matrix=bt709","-pix_fmt","rgb24","-f","rawvideo","-"],stdout=sp.PIPE)
write=sp.Popen(cmd+["-y","-f","rawvideo","-pix_fmt","rgb24","-s","972x1728","-r","24","-i","-","-vf","scale=1080:1920:flags=lanczos:out_color_matrix=bt709,setsar=1","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-an","-c:v","libx264","-crf","15","-preset","fast","-pix_fmt","yuv420p","-movflags","+faststart",dest],stdin=sp.PIPE)
# Local stone coordinates, before the 90px horizontal crop.
Y,X=np.mgrid[1010:1430,604:1044].astype("f")
x=X-796
y=(Y-1206)/.78
u=x-.075*y
v=y+.035*x
def sm(q):
    t=np.clip(q,0.,1.)
    return t*t*(3-2*t)
def blur(a,r):
    return np.asarray(Image.fromarray((a*255).astype("uint8")).filter(ImageFilter.GaussianBlur(r)),dtype="f")/255
def oval(cx,cy,rx,ry,ang=0):
    dx,dy=u-cx,v-cy
    c,s=math.cos(ang),math.sin(ang)
    return (1-np.sqrt(((dx*c+dy*s)/rx)**2+((dy*c-dx*s)/ry)**2))*min(rx,ry)
# Four toes point toward camera. Rounded, lobed pad.
dist=oval(0,-23,49,39)
for args in [(-37,-48,29,29),(37,-48,29,29),(0,-58,26,29)]:
    other=oval(*args)
    dist=np.maximum(dist,other)+np.maximum(0,14-abs(dist-other))**2/56
for args in [(-77,24,19,29,-.48),(-29,58,22,32,-.16),(29,58,22,32,.16),(77,24,19,29,.48)]:
    dist=np.maximum(dist,oval(*args))
shape=sm((dist+1.7)/3.4)
bloom=blur(shape,11)
spill=blur(shape,39)
grain=np.random.default_rng(17).normal(0,1,x.shape).astype("f")
def tint(r,g,b):
    return np.array([r,g,b],dtype="f")
def paw(im,f):
    patch=im[1010:1430,514:954]
    base=patch.astype("f")
    # Hold the print behind the curved leading edge of the right ballet flat.
    bottom=np.interp(f,[48,55,62,67,68,69,70,71,72,73,74,75,76,77,78,79,82],
                     [1246,1250,1254,1257,1254,1243,1232,1221,1208,1194,1178,1153,1134,1116,1097,1078,1040])
    w=135-26*sm((f-66)/9)
    center=802+28*sm((f-66)/10)
    edge=bottom-94*(1-np.sqrt(np.maximum(0,1-((X-center)/w)**2)))
    visible=sm((Y-edge-1)/4)
    if f>80:visible=1
    a=sm((f-49)/9)
    flare=np.exp(-((f-76)/5)**2)
    gold=sm((dist+1)/7)
    intensity=sm((dist-3)/14)*.44+.44*np.exp(-((dist-3)/2.)**2)
    shimmer=np.exp(-((u+v*.36-(f-83)*16)/23)**2)*sm((f-73)/6)
    light=np.clip(intensity+.48*shimmer+.1*flare+.045*grain,0,1)
    ink=tint(215,104,21)+gold[...,None]*tint(37,63,12)+light[...,None]*tint(26,93,170)
    texture=(base[:,:,0]-base[:,:,0].mean())*.08
    ink+=texture[...,None]
    haze=(spill*.69+bloom*.67)*(1+.75*flare)
    # Soften the moving patch of overexposed light just beneath the raised toe.
    shaded=base*(1-(.56*sm((base[:,:,0]-78)/160)*np.exp(-((x/155)**2+((y+42)/125)**2)))[...,None])
    color=shaded+(255-shaded)*np.minimum(1,haze[...,None]*tint(1,.53,.11))
    color+=shape[...,None]*.94*(ink-color)
    for cx,cy,beat in [(-85,31,62),(55,-63,79),(-35,66,86)]:
        size=math.exp(-((f-beat)/3.2)**2)
        if size<.02:continue
        dx,dy=abs(x-cx),abs(y-cy)
        star=np.exp(-(dx/2+dy/18)/size)+np.exp(-(dy/2+dx/15)/size)
        color+=star[...,None]*tint(235,226,172)
    falloff=sm((X-604)/83)*sm((1043-X)/86)*sm((Y-1010)/68)*sm((1429-Y)/77)
    patch[:]=np.clip(base+(color-base)*(visible*a*falloff)[...,None],0,255)
# Use native cadence on both movements. Compress only the planted rest.
keep=list(range(4,31))+[31,33,36,40,44,47,49]+list(range(50,100))
count=0
for f in range(145):
    buf=read.stdout.read(972*1728*3)
    if len(buf)!=972*1728*3:raise ValueError(f)
    if f not in keep:continue
    frame=np.frombuffer(bytearray(buf),dtype=np.uint8).reshape(1728,972,3)
    if f>=50:paw(frame,f)
    write.stdin.write(frame.tobytes())
    count+=1
write.stdin.close()
assert not read.wait() and not write.wait() and count==84
print(count,sha256(Path(dest).read_bytes()).hexdigest())
