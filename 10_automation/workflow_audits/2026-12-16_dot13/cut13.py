"""Mira 13B. Offline film assembly; inputs are approved media, no generation calls.
Usage: python cut13.py path/to/media --test (or --out filename.mp4).
"""
from pathlib import Path
import sys, hashlib, subprocess as sp, math, os, argparse, tempfile
import numpy as np
from PIL import Image,ImageFilter
p=argparse.ArgumentParser()
p.add_argument("path",type=Path)
p.add_argument("--out",default="13B_14s_v2.mp4")
p.add_argument("--test",action="store_true")
arg=p.parse_args()
D=arg.path
F=os.getenv("FFMPEG","ffmpeg")
def take(name,key):
    buf=D/name
    assert hashlib.sha256(buf.read_bytes()).hexdigest()==key, name
    return buf
src=take("13B_motion01.mp4","cb8eb3e2c85424e89a5990ad06244a89dbb796d3c444adfd180821d69b0bafda")
still=Image.open(take("13B_M01_hero_v1.png","5263bedd7e29591b32e555d0c5b51d36ebf99e869204f0b91de1387c5bc34d8d")).convert('RGB')
glass=Image.open(take("13B_glass_v1.png","a4acf33152b6b9f28ec00a960c529deb74a3eb8b6a972f51b29a901323b19b32")).convert("RGBa")
mips=[glass]
for i in (1,2,3):mips.append(mips[-1].resize((1024>>i,1536>>i),Image.Resampling.LANCZOS))
arr=np.frombuffer(sp.check_output([F,'-v','error','-i',str(src),'-map','0:v:0','-vf','crop=702:1248:0:0,scale=720:1280:flags=lanczos:in_color_matrix=bt709','-pix_fmt','rgb24','-f','rawvideo','-']),np.uint8).reshape(145,1280,720,3)
sin,cos,pi=math.sin,math.cos,math.pi
def ease(a,b,x):
    u=max(0,min(1,(x-a)/(b-a)))
    return u*u*(3-2*u)
def path(t,keys):
    # Shape preserving interpolation of timed camera and hand positions.
    if t<=keys[0][0]:return keys[0][1:]
    if t>=keys[-1][0]:return keys[-1][1:]
    j=next(i for i,q in enumerate(keys) if q[0]>t)
    a,b=keys[j-1],keys[j]
    h=b[0]-a[0];x=(t-a[0])/h
    def slope(i,c):
        if i==0 or i==len(keys)-1:return 0
        l,m,r=keys[i-1:i+2]
        u=(m[c]-l[c])/(m[0]-l[0]);v=(r[c]-m[c])/(r[0]-m[0])
        return 2*u*v/(u+v) if u*v>0 else 0
    return [a[c]+(b[c]-a[c])*x*x*(3-2*x)+h*x*(1-x)*((1-x)*slope(j-1,c)-x*slope(j,c)) for c in range(1,len(a))]
W=270 if arg.test else 720
H=W*16//9
S=W/720
size=W,H
def camera(im,x,y,w,soft=0):
    h=w*16/9
    q=im.width/720
    l=min(max(0,(x-w*.5)*q),max(0,im.width-w*q))
    u=min(max(0,(y-h*.5)*q),max(0,im.height-h*q))
    b=(l,u,min(im.width,l+w*q),min(im.height,u+h*q))
    o=im.resize(size,Image.Resampling.LANCZOS,box=b)
    return o.filter(ImageFilter.GaussianBlur(soft*S)) if soft>.25 else o
def vid(f):return Image.fromarray(arr[max(0,min(144,f))])
def actor(f):
    if f<30:return camera(vid(144),360,640,720,5)
    if f<66:
        t=(f-30)/36
        return camera(vid(f-30),344-6*t,1065-4*t,390+30*t,1.45-t)
    if f<90:
        return camera(vid(f-66),356,241,252+32*(f-66)/24)
    if f<156:
        x,y,w,b=path(f,[(90,331,761,315,7),(112,357,765,364,6),(125,376,706,420,4),(144,369,697,443,3),(156,357,682,452,2)])
        return camera(still,x,y,w,b)
    n=f-156
    if 222<=f<258:
        return camera(vid(n),496,770,414)
    if 258<=f<276:
        return camera(vid(n),360,640,720)
    if 156<=f<180:
        return camera(still,436+0.9*(f-156),745,283,2.1)
    return camera(vid(n),360,640,720,5*ease(298,304,f))
def pose(f):
    # f, projected bamboo x, y at mid-canopy, pixels per source pixel, roll, defocus.
    if f>=276 or f<30:
        t=f if f>=276 else f+336
        return path(t,[(276,-217,1400,.56,-.11,6),(297,-135,1120,.49,-.075,4),(305,138,796,.59,-.026,1),(311,310,601,.80,.025,0),(316,373,571,1.04,.032,0),(324,637,604,2.38,.018,1),(332,667,642,3.94,-.028,0),(345,718,670,4.35,-.051,0),(356,577,677,4.14,.009,0),(367,495,709,3.87,.037,0)])
    if f<66:
        return path(f,[(29,850,881,3.18,.022,0),(40,787,897,3.10,.002,0),(54,753,873,3.04,-.011,.3),(67,826,866,3.09,.007,0)])
    if f<90 or f>221:return None
    return path(f,[(89,525,706,3.76,.03,0),(99,650,673,3.88,.008,0),(105,881,660,3.45,-.036,0),(115,531,549,1.86,-.05,.1),(124,275,389,.85,-.015,0),(133,277,340,.643,.004,0),(145,293,332,.624,.033,.1),(151,263,391,.594,.01,.4),(155,200,462,.573,-.004,.6),(156,34,2,1.65,-.052,.1),(167,-66,48,1.73,.011,0),(174,-120,98,1.70,.038,.1),(179,-250,194,1.65,.012,.8),(180,142,743,.348,.002,1.4),(183,134,749,.339,-.01,1.25),(191,117,746,.341,-.033,.62),(198,108,769,.321,-.026,1),(206,57,825,.35,.002,1.8),(220,-230,985,.39,.038,3)])
def plane(f):
    z=pose(f)
    if not z:return
    x,y,s,r,blur=z
    # Stabilize mid-panel closeup by measuring along the same bamboo pick.
    # Premultiplied mipmaps preserve the thin rim and edges at portrait size.
    i=max(0,min(3,int(math.log2(1/(s*S)))))
    a=cos(r)/(s*S);b=sin(r)/(s*S)
    ry=365 if f<30 or f>=276 or f>=90 else 550
    transform=np.array((a,b,550-(a*x+b*y)*S,-b,a,ry-(-b*x+a*y)*S))/(2**i)
    out=mips[i].transform(size,Image.Transform.AFFINE,transform,Image.Resampling.BICUBIC)
    if blur>.35:out=out.filter(ImageFilter.GaussianBlur(blur*S))
    return out
def render(f):
    bg=actor(f)
    layer=plane(f)
    if layer is None:return bg
    if not arg.test and (103<=f<=131 or 146<=f<=154 or 157<=f<=178 or 201<=f<220 or 285<=f<=332 or 0<=f<29):
        # Integrate sub-frame motion; accelerate only behind the lens.
        count=13 if 105<=f<=125 or 300<=f<=328 else 5
        arc=.125 if count>5 else .093
        n=1
        for j in range(1,count//2+1):
            dt=arc*j/(count//2)
            pair=Image.blend(plane(f-dt),plane(f+dt),.5)
            layer=Image.blend(layer,pair,2/(n+2))
            n+=2
    layer=layer.convert('RGBA')
    bg.paste(layer,mask=layer.getchannel('A'))
    return bg
def sample():
    marks=[0,16,29,30,40,50,65,66,89,90,104,111,116,121,126,133,145,151,155,156,165,179,187,193,203,211,221,222,244,257,258,275,276,287,296,301,303,304,307,310,315,320,324,329,335]
    for j in range(3):
        img=Image.new('RGB',(5*180,3*320))
        for k,f in enumerate(marks[j*15:j*15+15]):
            img.paste(render(f).resize((180,320),Image.Resampling.LANCZOS),(k%5*180,k//5*320))
        img.save(D/f'layout{j}.jpg',quality=94)
if arg.test and __name__=='__main__':
    sample()
    sys.exit(0)
def score():
    R=48000
    rng=np.random.default_rng(13016)
    bus=np.zeros((14*R,2))
    def add(t,a,pan=0,room=.1):
        for dt,g,u in [(0,1,pan),(.049,.59*room,-pan),(.089,.4*room,pan),(.157,.31*room,-pan),(.212,.21*room,pan)]:
            k=int((t+dt)*R)%len(bus)
            amp=g*np.sqrt([.5*(1-u),.5*(1+u)])
            n=min(len(bus)-k,len(a))
            bus[k:k+n]+=a[:n,None]*amp
            if n<len(a):bus[:len(a)-n]+=a[n:,None]*amp
    def time(d):return np.arange(int(R*d))/R
    def tone(t,m,g=.14,d=.6,pan=0,mode="lead"):
        v=time(d)
        freq=440*2**((m-69)/12)
        ph=2*pi*freq*(v+.00035*(1-np.exp(-75*v)))
        partials={'lead':[(1,1),(2,.46),(3.009,.14),(4.012,.03)],'bass':[(1,1),(2,.54),(3,.22),(4,.064)],'jazz':[(1,.88),(1.003,.21),(2,.16),(3.01,.07)],'bell':[(1,1),(2.72,.23),(4.14,.19),(5.3,.065)],'wood':[(1,1),(1.993,.21),(3.94,.23),(5.98,.08)]}[mode]
        if mode=='jazz':ph+=.6*np.sin(2*ph)*np.exp(-9*v)
        a=sum(val*np.sin(h*ph)*np.exp(-(3.5+h*.79)*v/d) for h,val in partials)
        a+=.06*rng.standard_normal(len(v))*np.exp(-170*v)
        a*=g*np.minimum(1,v*(165 if mode=='jazz' else 590))*np.minimum(1,(d-v)*60)
        add(t,a,pan,.34 if mode in ['lead','bell'] else .10)
    def brush(t,kind,g,pan):
        v=time(.27)
        w=rng.standard_normal(len(v))
        air=np.diff(w,prepend=0)
        if kind=='kick':a=np.sin(2*pi*(59*v+1.33*(1-np.exp(-41*v))))*np.exp(-19*v)+.07*w*np.exp(-90*v)
        elif kind=='rim':a=(np.sin(2*pi*498*v)+.45*np.sin(2*pi*1107*v)+.47*w)*np.exp(-88*v)
        elif kind=='hat':a=(air*.28+.085*np.sin(2*pi*7532*v))*np.exp(-62*v)
        elif kind=='step':a=(np.sin(2*pi*242*v)+.39*np.sin(2*pi*919*v)+.42*w)*np.exp(-60*v)
        else:a=(.2*air+.34*np.sin(2*pi*186*v))*np.exp(-32*v)
        add(t,a*g*np.minimum(1,v*1900),pan)
    changes=[(38,[53,60,64,69]),(43,[53,59,62,69]),(36,[52,59,62,67]),(45,[55,61,65,70]),(38,[53,60,64,69]),(43,[53,59,64,69]),(36,[52,57,62,67])]
    for bar,(bass,ch) in enumerate(changes):
        q=bar*2
        for beat in range(8):
            t=q+beat*.25+(beat%2)*.022
            if 4.46<t<5.36 or 6.40<t<7.43 or 12.38<t<13.33:continue
            if beat in (0,5):
                tone(t,bass+(7 if beat else 0),.218,.825,0,'bass')
                brush(t,'kick',.137,0)
            if beat in (2,6):
                brush(t,'rim',.104,-.19)
                brush(t+.01,'snare',.085,.22)
            brush(t,'hat',.065 if beat%2 else .037,.42)
            if beat in (1,4,7) and not (beat==7 and bar%2==0):
                for j,n in enumerate(ch):
                    tone(t+.009*j,n,.055 if beat!=7 else .032,.85 if beat!=7 else .47,(j-1.5)*.24,'jazz')
    for t,n in [(0,76),(.275,81),(.5,77),(1.26,72),(1.54,69),(2,71),(2.27,74),(2.77,79),(3.5,76),(3.77,74),(4,79),(4.26,83),(5.48,76),(5.77,79),(6,81),(7.54,76),(7.77,73),(8,69),(8.28,72),(8.52,76),(9,77),(9.28,81),(9.53,84),(10,83),(10.28,79),(10.75,76),(11.02,74),(11.5,71),(12,72),(12.26,79),(13.5,74),(13.78,77)]:
        tone(t,n,.133,.64,.15*cos(t*4),'wood' if t<4.4 else 'lead')
    # Irregular ice impacts, glass partials and a short wet rattle.
    for t,pan,pile in [(4.96,-.17,[0,.034,.116,.146,.224]),(6.55,-.32,[0,.016,.064,.21,.268,.305]),(12.89,-.23,[0,.052,.071])]:
        for j,dt in enumerate(pile):
            u=time(.34)
            pitch=rng.uniform(1140,1920)
            tap=sum(a*np.sin(2*pi*h*pitch*u)*np.exp(-k*u) for a,h,k in [(1,1,54),(.76,1.57,81),(.63,2.71,95),(.21,4.82,145)])
            tap+=.9*np.sin(2*pi*3225*u)*np.exp(-22*u)
            tap+=rng.normal(size=len(u))*.66*np.exp(-248*u)
            tap+=1.6*np.sin(2*pi*462*u)*np.exp(-93*u)
            add(t+dt,tap*(.044 if j==0 else rng.uniform(.014,.032))*np.minimum(1,u*2400),pan,.16)
        for dt in [.07,.14,.19,.246]:
            u=time(.09)
            freq=rng.uniform(410,760)
            add(t+dt,.021*np.sin(2*pi*freq*(u+2*u*u))*np.exp(-88*u)*np.minimum(1,u*1300),pan)
        if t<6:tone(t+.31,84,.061,.66,.13,'jazz')
    tone(6.24,73,.081,.74,.14,'jazz')
    tone(7.20,76,.073,.41,-.31,'wood')
    tone(12.75,76,.075,.67,.24,'jazz')
    tone(13.05,72,.10,.46,-.22,'wood')
    for t in (1.55,2.03):brush(t,'step',.094,-.11)
    for t,d,g,pan in [(1,.39,.024,-.3),(4.20,.83,.052,-.25),(8.62,.64,.025,.36),(10.10,.73,.041,.56),(13.05,.7,.043,.13)]:
        v=time(d)
        a=rng.standard_normal(len(v))
        a=np.convolve(a,np.ones(14)/14,'same')-np.convolve(a,np.ones(102)/102,'same')
        add(t,.33*g*a*np.sin(pi*v/d)**4,pan)
    bus=np.tanh(bus*1.32)
    return (bus*.81/np.max(np.abs(bus))).astype('<f4').tobytes()
def encode():
    from concurrent.futures import ThreadPoolExecutor
    out=D/arg.out
    with tempfile.TemporaryDirectory(dir=D) as td:
        audio=Path(td)/'score.f32'
        audio.write_bytes(score())
        cmd=[F,'-v','error','-n','-f','rawvideo','-s','720x1280','-framerate','24','-pix_fmt','rgb24','-i','pipe:0','-f','f32le','-ar','48000','-ac','2','-i',str(audio),'-vf','scale=out_color_matrix=bt709,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:v','libx264','-preset','fast','-threads','3','-crf','15','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out)]
        with sp.Popen(cmd,stdin=sp.PIPE) as proc, ThreadPoolExecutor(3) as pool:
            with proc.stdin as pipe:
                for j in range(0,336,12):
                    for im in pool.map(render,range(j,j+12)):pipe.write(im.tobytes())
            if proc.wait():raise RuntimeError("encode failed")
    print(out,hashlib.sha256(out.read_bytes()).hexdigest())
if __name__=='__main__':encode()
