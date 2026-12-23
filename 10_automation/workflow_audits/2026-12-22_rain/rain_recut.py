"""Recut G1 from the clean master. Use only existing motion, no simulated spray."""
import os,sys,hashlib,subprocess as sp
from pathlib import Path
import numpy as np
root=Path(sys.argv[1])
ff=os.getenv("FFMPEG","ffmpeg")
src=root/"Mira_Rain_M01_Grok_G1.mp4"
assert hashlib.sha256(src.read_bytes()).hexdigest()=="5ebb8c2be531cf0cf28e67bdea0571775a8d9b30d482f7a88c6937948904dbf9"
dest=root/"Mira_Rain_M01_G1c.mp4"
def ramp(q):
    p=np.clip(q,0,1)
    return p*p*(3-2*p)
def suppress(a,n):
    # Only reduce the narrow bright track well below the eyelid. Preserve expression.
    keys=[190,194,198,202,207,211,215,219,223,227,231,235,239,243,248,251]
    x=np.interp(n,keys,[268,251,238,224,212,199,196,202,212,231,250,260,264,273,279,283])
    y=np.interp(n,keys,[625,609,584,575,556,537,529,549,571,596,613,626,633,639,640,642])
    X,Y=np.meshgrid(np.arange(128,394)-x,np.arange(480,910)-y)
    center=np.interp(Y,[-28,0,58,80,140,166],[20,13,0,6,17,20])
    m=ramp((47-abs(X-center))/17)*ramp((Y+30)/26)*ramp((173-Y)/22)*ramp((251-n)/9)
    region=a[480:910,128:394]
    base=region.astype('f')
    adj=np.stack([np.roll(base,i,1) for i in (-8,-6,-4,4,6,8)])
    ref=np.partition(adj,2,axis=0)[2]
    k=m*ramp((base[:,:,2]-ref[:,:,2]-1)/11)
    region[:]=np.uint8(np.clip(base+.5+(ref-base)*k[:,:,None],0,255))
def emphasize(a):
    # A small high-frequency luma lift, confined to bright moving flecks against dark glass.
    b=a[762:1330,585:1088]
    d=b.astype('f')
    r,g,bl=d.transpose(2,0,1)
    yy,xx=np.mgrid[762:1330,585:1088]
    l=.25*r+.55*g+.20*bl
    low=sum(np.roll(l,(y,x),axis=(0,1)) for x,y in [(4,0),(-4,0),(0,4),(0,-4),(3,3),(-3,3),(3,-3),(-3,-3)])/8
    mask=ramp((xx-590)/110)*ramp((yy-770)/34)*ramp((1300-yy)/70)
    mask*=ramp((bl-r+10)/20)*ramp((106-low)/44)*ramp((low-20)/13)
    detail=np.clip((l-low-4)*1.7,0,70)*mask
    b[:]=np.uint8(np.minimum(255,d+.5+detail[:,:,None]))
# half-open master ranges and native 9:16 portrait crops. No repeats or retiming.
cuts=[(0,30,810,188,480),(30,99,1080,4,0),(99,115,594,494,788),
      (115,137,1080,4,0),(155,191,612,476,768),(191,360,1080,4,0)]
def build():
    # pipe a single ordered sequence, so the eye jet and its immediate aftermath never reach the encoder
    split='[0:v]split='+str(len(cuts))+''.join(f'[i{i}]' for i in range(len(cuts)))
    filters=[split];p=0
    for i,(start,end,w,x,y) in enumerate(cuts):
        q=p+end-start
        filters.append(f'[i{i}]trim=start_frame={p}:end_frame={q},setpts=PTS-STARTPTS,crop={w}:{w*16//9}:{x}:{y},scale=1080:1920:flags=lanczos:out_color_matrix=bt709,format=yuv420p,setsar=1[o{i}]')
        p=q
    filters.append(''.join(f'[o{i}]' for i in range(len(cuts)))+f'concat=n={len(cuts)}:v=1:a=0[out]')
    decoder=sp.Popen([ff,'-v','error','-i',str(src),'-frames:v','360','-pix_fmt','rgb24','-f','rawvideo','pipe:1'],stdout=sp.PIPE)
    encoder=sp.Popen([ff,'-y','-v','error','-f','rawvideo','-s','1088x1920','-pix_fmt','rgb24','-framerate','24','-i','pipe:0','-filter_complex',';'.join(filters),'-map','[out]','-an','-r','24','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','15','-preset','veryfast','-movflags','+faststart',str(dest)],stdin=sp.PIPE)
    for n in range(360):
        data=decoder.stdout.read(1088*1920*3)
        if not any(s<=n<e for s,e,*_ in cuts):continue
        if 99<=n<137 or 191<=n<251:
            img=np.frombuffer(data,dtype='uint8').reshape(1920,1088,3).copy()
            if n<137:emphasize(img)
            else:suppress(img,n)
            data=img.tobytes()
        encoder.stdin.write(data)
    encoder.stdin.close()
    if decoder.wait() or encoder.wait():raise RuntimeError("render failed")
if __name__=="__main__":build()
