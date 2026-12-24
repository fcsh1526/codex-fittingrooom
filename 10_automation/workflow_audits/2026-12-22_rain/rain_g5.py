"""Reaction study. Run with the local media directory. No new remote generation."""
from pathlib import Path
import sys, os, subprocess as sp, random, math, hashlib
import numpy as np
base=Path(sys.argv[1]); ff=os.getenv("FFMPEG","ffmpeg")
g1=base/"Mira_Rain_M01_Grok_G1.mp4"
g3=base/"Mira_Rain_M01_G3b_6s.mp4"
g4=base/"Mira_Rain_M01_G4B_16s.mp4"
for path,h in zip([g1,g3,g4],['5ebb8c2be531cf0cf28e67bdea0571775a8d9b30d482f7a88c6937948904dbf9','c73f6ff702a6831904c0ad0a7981b3d9273332393a8c200391cbac9fa2acc0da','69cf71c0fd6bef14328728547fdc134e8747315d2ef0ba01aea3f69fa8fd10da']):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=h:raise ValueError(path)
pre=[ff,'-loglevel','error','-y','-threads','3']
slow=base/'g5slow.mkv'
if not slow.exists() or 'rebuild' in sys.argv:
    sp.run(pre+['-ss','4.208333','-i',str(g1),'-an','-vf','crop=864:1536:218:150,minterpolate=fps=48:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:me=epzs:mb_size=16:vsbmc=1:scd=none,trim=start_frame=4:end_frame=32,setpts=N/(24*TB)','-frames:v','28','-r','24','-c:v','ffv1','-threads','3',str(slow)],check=True)
# Positions are defined on the original camera plate, in pixels. Time in half-speed frames.
rng=random.Random(47293)
u=rng.uniform
def sat(x):return min(1,max(0,x))
def face(t):
    tt=[14,18,20,22,24,26,28]
    return np.interp(t,tt,[31,23,18,13,8,3,-2]),np.interp(t,tt,[27,21,17,12,9,4,0])
drops=[]
for i in range(1220):
    key=i<62
    medium=i<244
    hit=key or (medium and i%6==0)
    front=i%15==0 and not key
    origin=u(2.8,8.5) if i%3 else u(6.3,10.7)
    x0=np.interp(origin,[2,4,6,8,11],[783,844,910,874,785])+rng.gauss(0,33)
    y0=np.interp(origin,[2,4,6,8,11],[1015,1026,1040,1030,959])+rng.gauss(0,18)
    if hit:
        # Cheek, hair line, upper bridge and near jaw, not the eyes or nostrils.
        end=u(20.6,28.5)
        if i%4==1: x1,y1=u(402,557),u(574,660)
        elif i%9==0: x1,y1=u(496,518),u(732,753)
        else:
            x1,y1=u(348,478),u(738,839)
            if x1>438:y1-=26
        dx,dy=face(end); x1+=dx; y1+=dy
        life=end-origin
    else:
        life=u(10,18)
        x1=x0+u(-470,160)
        y1=y0+u(-436,-92)
        if front:x1,y1=u(130,310),u(530,921)
    g=u(.5,2.1)
    vx=(x1-x0)/life;vy=(y1-y0)/life-.5*g*life
    radius=u(1.3,3.85) if key else u(.85,2.1) if medium else u(.32,1.05)
    opacity=u(.71,.95) if key else u(.40,.86) if medium else u(.23,.57)
    if front:radius*=2.45;opacity*=.44
    drops.append((origin,x0,y0,vx,vy,g,life,radius,opacity,hit,front,u(.13,.28),u(0,6.28)))
def draw(D,x,y,r,vx,vy,shutter,amount,stuck):
    x-=218;y-=150
    speed=math.hypot(vx,vy)
    length=0 if stuck else speed*shutter
    c,s=(1,0) if stuck else (vx/speed,vy/speed)
    w=int(2.1*r+length*abs(c)*.5+2)
    h=int(2.1*r+length*abs(s)*.5+2)
    l=max(0,int(x)-w);rr=min(864,int(x)+w+1)
    t=max(0,int(y)-h);b=min(1536,int(y)+h+1)
    if rr<=l or b<=t:return
    Y,X=np.ogrid[t:b,l:rr]
    a=(X-x)*c+(Y-y)*s
    z=(Y-y)*c-(X-x)*s
    p=a-np.clip(a,-length*.5,length*.5)
    d=np.sqrt((p*p+z*z)/(r*r))
    patch=D[t:b,l:rr]
    if stuck:
        shade=np.exp(-((X-x-.05*r)**2+(Y-y-.32*r)**2)/(1.08*r*r))
        rim=np.exp(-((d-.85)/.19)**2)
        top=np.exp(-((X-x+.26*r)**2+(Y-y+.43*r)**2)/(.14*r*r))
        glint=top+rim*(.10+.63*np.clip((Y-y)/r,0,1))
        patch*=1-(.31*amount*shade)[:,:,None]
        patch+=(255-patch)*(np.minimum(1,glint*amount)[:,:,None])
    else:
        shine=.28*np.exp(-d*d*.68)+.75*np.exp(-((z+.34*r)**2+p*p)/(.49*r*r))+.35*np.exp(-((d-.86)**2)/.11)
        shine*=amount*(.87+.17*np.tanh(a*.6))
        patch*=1-(amount*.38*np.exp(-d*d*1.9))[:,:,None]
        patch+=(np.array([237,250,255])-patch)*np.minimum(1,shine)[:,:,None]
def plate(im,n):
    D=im.astype(np.float32)
    for start,x0,y0,vx,vy,g,life,r,opacity,hit,front,sh,phase in drops:
        age=n-start
        if age<=0:continue
        stuck=hit and age>=life
        if stuck:
            dx,dy=face(n); hx,hy=face(start+life)
            x=x0+vx*life+dx-hx
            y=y0+vy*life+.5*g*life**2+dy-hy
            draw(D,x,y,r*1.30,0,0,0,opacity,True)
            continue
        x=x0+vx*age;y=y0+vy*age+.5*g*age**2
        weight=sat(age/.9)*opacity*(.86+.14*math.sin(phase+age*.86))
        if not hit:
            weight*=sat((life+1.5-age)/4.0)
            if not front:weight*=sat((x-598)/68)
        weight*=1-.5*sat((650-x)/173)
        if weight>.035:draw(D,x,y,r,vx,vy+g*age,sh,weight,False)
    return np.clip(D+.5,0,255).astype('uint8')
splash=base/'g5impact.mkv'
if 'edit' not in sys.argv:
    dec=sp.Popen(pre+['-i',str(slow),'-vf','scale=in_color_matrix=bt709','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
    enc=sp.Popen(pre+['-f','rawvideo','-s','864x1536','-pix_fmt','rgb24','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-c:v','ffv1','-threads','3',str(splash)],stdin=sp.PIPE)
    for n in range(28):
        im=np.frombuffer(dec.stdout.read(864*1536*3),np.uint8).reshape(1536,864,3)
        enc.stdin.write(plate(im,n).tobytes())
    enc.stdin.close()
    if dec.wait() or enc.wait():raise RuntimeError('splash')
# Human starts gently, the next shots follow her boots and the dog's eyeline.
parts=[
    (g1,0,17,1080,4,0),
    (g1,17,61,792,216,512),
    (g1,61,87,522,556,946),
    (g1,87,103,1080,4,0),
    (splash,0,25,612,98,192),
    (g3,19,145,1080,0,0),
    (g4,230,384,1080,0,0)]
args=pre[:];graph=[]
for i,(path,s,e,w,x,y) in enumerate(parts):
    args+=['-threads','2','-ss',f'{s/24:.8f}','-i',str(path)]
    graph.append(f'[{i}:v:0]trim=end_frame={e-s},setpts=N/(24*TB),crop={w}:{w*16//9}:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p[k{i}]')
graph.append(''.join(f'[k{i}]' for i in range(len(parts)))+f'concat=n={len(parts)}:v=1:a=0,setpts=N/(24*TB)[v]')
out=base/'Mira_Rain_M01_G5_17s.mp4'
sp.run(args+['-filter_complex_threads','2','-filter_complex',';'.join(graph),'-map','[v]','-an','-c:v','libx264','-r','24','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-threads','5','-crf','15','-preset','veryfast','-movflags','+faststart',str(out)],check=True)
print(out.name,hashlib.sha256(out.read_bytes()).hexdigest())
