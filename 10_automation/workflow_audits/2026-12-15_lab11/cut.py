"""Mira study 11. Local decoding only. Pass an empty output directory."""
from pathlib import Path
import hashlib, runpy, sys, subprocess as sp
import numpy as np
from PIL import Image, ImageDraw

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
M=runpy.run_path(str(HERE.parent/'2026-12-14_fashion_films_02/edit.py'))
FF,view,ease,score,output=[M[k] for k in ('FF','view','ease','score','output')]
out=Path(sys.argv[1])
out.mkdir(exist_ok=True,parents=True)
output.__globals__['folder']=out
W,H=540,960
def read(name,digest,w=720,h=1280):
    p=ROOT/'10_automation/runs/2026-W47/reels'/name
    if hashlib.sha256(p.read_bytes()).hexdigest()!=digest:raise ValueError(name)
    b=sp.check_output([FF,'-v','error','-xerror','-i',str(p),'-map','0:v:0','-an','-pix_fmt','rgb24','-f','rawvideo','-'])
    return np.frombuffer(b,np.uint8).reshape(-1,h,w,3)

# The metal pull travels along a shallow V, so the closed look is always below it.
def zipcut(a,b,t):
    # Never splice two faces. Switch the whole upper frame when the pull reaches the collar.
    if t>=.9:return b
    y=int(H+65-(H+65-464)*(t/.9))
    mask=Image.new('L',(W,H))
    g=ImageDraw.Draw(mask)
    g.polygon([(0,y-54),(270,y),(540,y-54),(540,H),(0,H)],fill=255)
    im=Image.composite(b,a,mask)
    g=ImageDraw.Draw(im)
    for s in [-1,1]:
        g.line((270,y,270+270*s,y-54),fill='#323235',width=6)
        for i in range(6,270,10):
            x=270+s*i
            yy=y-int(i*.2)
            g.line((x,yy-3,x+s,yy+3),fill='#e6dcc6',width=4)
    g.rounded_rectangle((255,y-15,285,y+17),radius=7,fill='#c0b7a5',outline='#34302e',width=3)
    g.rounded_rectangle((259,y-5,281,y+38),radius=6,fill='#f5eeda',outline='#46423b',width=3)
    g.rounded_rectangle((265,y+6,275,y+28),radius=3,fill='#514e49')
    return im

def music(n,notes,beats,zips=()):
    a=np.frombuffer(score(n,12,notes,beats,1),'<i2').reshape(-1,2).astype(float)
    rng=np.random.default_rng(1512)
    def mix(k,x):
        p=k*2000
        a[p:p+len(x)] += x[:,None]*np.array([1,.92])
    if zips:
        for j,(k,d) in enumerate(zips):
            t=np.arange(2000*d)/48000
            x=t/(d/24)
            ramp=1 if j%2==0 else -1
            phase=2*np.pi*(53*t+ramp*14*t*x)
            teeth=(.5+.5*np.sin(phase))**5
            grit=np.diff(rng.normal(size=len(t)+1))
            mix(k,(760*grit+1450*np.sin(phase*5))*teeth*np.sin(np.pi*x)**.6)
        for k,d in [(0,48),(81,39),(154,26)]:
            t=np.arange(d*2000)/48000
            x=np.convolve(rng.standard_normal(t.size),np.ones(100)/10,'same')
            mix(k,1550*x*np.sin(np.pi*t/(d/24))**1.8)
    else:
        for j,k in enumerate(beats):
            t=np.arange(5600)/48000
            mix(k,(3100*np.sin(2*np.pi*(195+75*(j%3))*t)+1350*rng.normal(size=len(t)))*np.exp(-t*47))
    return (a*(24700/np.max(abs(a)))).astype('<i2').tobytes()

def wind():
    a=read('M01/full_edit_v1/wind.mp4','0ae07c7ef17161a420b1a353e8cf2b64027ff14532d8ccbbfba41979652b4508')
    b=read('M01/S01_closed_collar_trial_01/source.mp4','8cd326c19c0d38f79f9c521cfff47deb38d29e694896e67348e8b33c74b24dd7')
    c=read('M01/full_edit_v1/greeting.mp4','1ecdb49fb146879fca185c6453eca4bbac969b508cfa259dcf7c8ebaf64e2fae')
    # No held action at either side of a moving cut.
    clips=[(0,a,14,1.47),(48,b,9,1.47),(84,a,60,1.18),(120,b,56,1.18),
           (156,a,96,1.55),(180,b,98,1.55)]
    zips=[(40,16),(77,14),(114,12),(151,10),(175,10)]
    def shot(j,f):
        at,src,base,z=clips[j]
        return view(src,base+f-at,.5,.331,z)
    def frames():
        for f in range(276):
            if f>=204:
                yield view(c,8+f-204)
                continue
            for j,(k,d) in enumerate(zips):
                if k<=f<k+d:
                    u=(f-k+.5)/d
                    u=.55*u+.45*ease(u)
                    one,two=shot(j,f),shot(j+1,f)
                    yield zipcut(one,two,u) if j%2==0 else zipcut(two,one,1-u)
                    break
            else:
                yield shot(max(i for i,cut in enumerate(clips) if f>=cut[0]),f)
    notes=[(0,67),(18,70),(36,74),(48,76),(66,71),(84,67),(102,70),(120,76),
           (138,71),(156,67),(168,70),(180,76),(198,79),(204,74),(222,71),(240,72),(252,76)]
    output('11A',frames(),276,music(276,notes,[48,84,120,156,180,240],zips))

def shoes():
    a=read('M03/velvet_light/M03_velvet_motion_take1.mp4','7caef8be677147f6362d9907b882b77738053020d4531f6e28e62962c9340e71',704,1248)
    def band(i):
        return view(a,i,.505,.872,1.15,(540,320))
    def frames():
        for f in range(279):
            if f<48:
                # Isolate the shoes, then let the second one enter the frame.
                yield view(a,32+f,.562-.064*ease(f/47),.84,1.69-.26*ease(f/47))
            elif f<84:
                yield view(a,80+f-48,.49,.25,1.63)
            elif f<195:
                # A three-part canon; the outer strips slide over the same central take.
                u=f-84
                main=view(a,32+u,.50,.84,1.28)
                for j in range(3):
                    delta=(j-1)*27
                    amount=ease((u-7*j+1)/9)
                    y=int((j-1)*320*(2-amount)+320)
                    if j==1:
                        y=320
                    strip=band(41+u-delta)
                    if j==1 and u<9:
                        strip=Image.blend(main.crop((0,320,540,640)),strip,ease(u/9))
                    main.paste(strip,(0,y))
                    if 0<y<960:ImageDraw.Draw(main).line((0,y,540,y),fill='#f8edda',width=3)
                yield main
            else:
                yield view(a,152+f-195,.50,.5,1.0)
    taps=[12,24,42,54,84,98,116,129,143,156,170,183,197,204,228,252]
    notes=[(0,64),(12,67),(24,71),(42,76),(54,72),(72,67),(84,64),(96,67),
           (108,71),(116,76),(129,72),(143,79),(156,76),(170,83),(183,79),(204,72),(228,67),(246,71),(264,76)]
    output('11B',frames(),279,music(279,notes,taps))

if __name__=='__main__':
    wind()
    shoes()
