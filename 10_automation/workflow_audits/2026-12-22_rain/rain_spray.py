"""Mira Rain G1b. Restore eye/air from same take and light a short ear-to-cheek spray."""
from pathlib import Path
import os,sys,hashlib,subprocess as sp,random,math
import numpy as np
from PIL import Image,ImageFilter
base=Path(sys.argv[1]); ff=os.getenv('FFMPEG','ffmpeg')
src=base/'Mira_Rain_M01_Grok_G1.mp4'
dst=base/'Mira_Rain_M01_G1b.mp4'
if hashlib.sha256(src.read_bytes()).hexdigest()!='5ebb8c2be531cf0cf28e67bdea0571775a8d9b30d482f7a88c6937948904dbf9':raise ValueError('wrong original')
def ease(t):
    t=np.clip(t,0.,1.)
    return t*t*(3.-2.*t)
def rgb(A):return np.uint8(np.clip(A+.5,0,255))
def find(plate,current,xy,initial,search=9):
    x0,y0,x1,y1=xy
    a=plate[y0:y1:2,x0:x1:2,1].astype('f')
    b=current[:,:,1].astype('f')
    ox,oy=np.rint(initial).astype(int)
    def cost(x,y):
        q=b[y0+y:y1+y:2,x0+x:x1+x:2]
        return float(np.minimum(abs(a-q),31).mean())
    _,x,y=min((cost(i,j),i,j) for i in range(ox-search,ox+search+1,2) for j in range(oy-search,oy+search+1,2))
    u,x,y=min((cost(i,j),i,j) for i in range(x-1,x+2) for j in range(y-1,y+2))
    def fine(a,b):return np.clip(.5*(a-b)/max(.001,a+b-2*u),-.5,.5)
    return np.array([x+fine(cost(x-1,y),cost(x+1,y)),y+fine(cost(x,y-1),cost(x,y+1))])
def lerp(a,b,alpha):return a+(b-a)*alpha[...,None]
def lookup(frame,x,y):
    x=np.clip(x,0,1086);y=np.clip(y,0,1918)
    i=x.astype(int);j=y.astype(int)
    return lerp(lerp(frame[j,i],frame[j,i+1],x-i),lerp(frame[j+1,i],frame[j+1,i+1],x-i),y-j)
def blur(a,r):return np.asarray(Image.fromarray(rgb(a)).filter(ImageFilter.GaussianBlur(r)),dtype='f')
def restore(a,n,plate,pos):
    # source coordinates, zero based. Register eyelid and hood separately.
    p=plate.astype('f')
    eye=find(plate,a,(497,586,573,664),pos[0])
    hood=find(plate,a,(566,580,633,741),pos[1])
    pos[:]=eye,hood
    Y,X=np.mgrid[570:950,430:1088].astype('f')
    view=a[570:950,430:1088]
    t=ease((X-555-eye[0])/52)
    u=X-eye[0]*(1-t)-hood[0]*t
    v=Y-eye[1]*(1-t)-hood[1]*t
    patch=lookup(p,u,v)
    dest=view.astype('f')
    m=ease((u-476)/34)*ease((v-598)/35)*ease((777-v)/56)*ease((665-u)/40)
    m*=1-ease((n-146)/6)
    # restore just the outer corner and the short strip of fabric.
    m*=np.maximum(ease((u-553)/20),ease((711-v)/32))
    dest=lerp(dest,patch,m)
    # Remove the outgoing plume in front of the dark teal window, respecting the dog silhouette.
    noseY=np.interp(n,[138,142,145,148,151,154],[760,768,778,803,823,849])
    edge=np.interp(X,[550,580,600,630,656,710,760,850,905,1088],[noseY+94,noseY+56,noseY+18,noseY+1,noseY-3,noseY+41,noseY+46,noseY+49,noseY+85,noseY+174])
    zone=ease((u-602+(v-695)*.38)/13)*ease((edge-Y+4)/6)*ease((Y-615)/40)
    # Local normalized convolution estimates pane color from pixels outside streaks.
    intensity=dest[:,:,2]
    weight=ease((94-intensity)/21)*ease((65-dest[:,:,0])/25)
    reference=blur(dest*weight[:,:,None],12)/np.maximum(blur(weight*255,12)/255,.05)[:,:,None]
    reference=np.where((reference[:,:,2]<30)[:,:,None],np.array([20,46,50]),reference)
    matte=ease((intensity-reference[:,:,2]-1)/6)*zone
    dest=lerp(dest,reference,matte)
    view[:]=rgb(dest)
    if not full:print(n,np.round(eye,1),np.round(hood,1))

# Each drop moves in screen space under gravity using a narrow shutter and soft glints.
rng=random.Random(140);U=rng.uniform
def glint(D,x,y,vx,vy,r,opacity):
    speed=max(math.hypot(vx,vy),.1)
    length=speed*(.148+.073*math.sin(x*.03+y*.021))
    c,s=vx/speed,vy/speed
    if speed<=.1:c,s=0,1
    w=int(abs(c*length)+4*r+3);h=int(abs(s*length)+4*r+3)
    x0=max(0,int(x)-w);x1=min(1088,int(x)+w+1)
    y0=max(0,int(y)-h);y1=min(1920,int(y)+h+1)
    if x1<=x0 or y1<=y0:return
    Y,X=np.ogrid[y0:y1,x0:x1]
    l=(X-x)*c+(Y-y)*s
    k=(Y-y)*c-(X-x)*s
    z=l-np.clip(l,-.5*length,.5*length)
    b=np.exp(-(k*k+z*z)/(r*r*1.9))
    highlight=np.exp(-((k-.49*r)**2+(z+.13*r)**2)/(.68*r*r))
    alpha=opacity*(.42*b+.92*highlight)*(.81+.56*np.tanh(3*l/max(length,1)))
    region=D[y0:y1,x0:x1]
    tint=np.array([248,248,241]) if speed<10 else np.array([221,238,243])
    region[:]=region*(1-.33*opacity*b[:,:,None])+(tint-region)*alpha[:,:,None]
# x and y correspond to crown and ear fur measured on the 1088-wide original.
drops=[]
for frame,x,y,total in [(108.1,804,981,142),(112.4,880,950,72),(118.6,834,915,88),(123.3,813,890,67)]:
    for i in range(total):
        start=frame+U(-.75,1.9)
        x0=x+U(-44,56);y0=y+U(-24,35)
        hero=i%8==0
        life=U(5.6,8.2)
        x1=U(408,562) if hero else U(310,785)
        y1=U(720,813)-(frame-108)*4 if hero else U(550,1030)
        g=U(6,11)
        r=U(1.15,2.32) if hero else U(.56,1.44)
        drops.append((start,x0,y0,(x1-x0)/life,(y1-y0)/life-.5*g*life,g,life,r,U(.63,.94) if hero else U(.25,.67),hero))
# Small beads stay attached to the cheek rather than emerging from the eyes.
beads=[(U(114.7,121),U(-28,33),U(-16,32),U(.91,2.2),U(14,46)) for _ in range(12)]
def soften(D,n):
    if n<143 or n>169:return
    # Attenuate long parallel highlights below both eyes, without smoothing skin or eyelids.
    y1=np.interp(n,[143,151,159,169],[663,662,655,631])
    x1=np.interp(n,[143,151,159,169],[401,383,384,381])
    y,x=np.mgrid[610:862,248:590]
    A=D[610:862,248:590]
    delta=np.stack([np.roll(A,i,axis=1) for i in [-7,-5,-3,3,5,7]])
    mid=np.percentile(delta,37,axis=0)
    wide=ease((x-x1+102+.4*(y-y1))/22)*ease((x1+51-x-.35*(y-y1))/22)
    side=ease((x-x1-109)/19)*ease((x1+181-x)/17)
    mask=np.maximum(wide,side)*ease((y-y1)/12)*ease((y1+184-y)/59)
    mask*=ease((A[:,:,2]-mid[:,:,2]-3)/13)*ease((169-n)/10)*.91
    A[:]=lerp(A,mid,mask)
def spray(a,n):
    D=a.astype('f'); soften(D,n)
    for start,x,y,vx,vy,g,life,r,op,hero in drops:
        dt=n-start
        if 0<dt<life:
            px=x+dt*vx;py=y+dt*vy+.5*g*dt*dt
            weight=ease(dt/.94)*ease((life-dt)/(1.25 if hero else 2.7))
            if px<577 and py<698:weight*=ease((py-640)/58)
            glint(D,px,py,vx,vy+g*dt,r,op*weight)
    cx=np.interp(n,[114,120,125,132,138,146,152,159],[469,444,430,409,396,384,375,369])
    cy=np.interp(n,[114,120,125,132,138,146,152,159],[785,748,733,713,703,700,698,690])
    for start,x,y,r,dy in beads:
        dt=n-start
        if 0<dt<35:
            glint(D,cx+x,cy+y+dy*(dt/35)**1.8,0,min(dt*.25,6),r,.57*ease(dt/2)*ease((35-dt)/10))
    a[:]=rgb(D)

full='--movie' in sys.argv
seq=sp.Popen([ff,'-loglevel','error','-i',str(src),'-vf','trim=start_frame=103:end_frame=170,setpts=PTS-STARTPTS','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
if full:
    out=sp.Popen([ff,'-y','-loglevel','error','-i',str(src),'-f','rawvideo','-pix_fmt','rgb24','-s','1088x1920','-framerate','24','-i','pipe:0','-filter_complex',
    '[0:v]split=3[f][m][l];[f]trim=end_frame=30,setpts=PTS-STARTPTS,crop=810:1440:188:480,scale=1080:1920:flags=lanczos,setsar=1[a];[m]trim=start_frame=30:end_frame=103,setpts=PTS-STARTPTS,crop=1080:1920:4:0,setsar=1[b];[1:v]crop=1080:1920:4:0,setsar=1,format=yuv420p[c];[l]trim=start_frame=170:end_frame=360,setpts=PTS-STARTPTS,crop=1080:1920:4:0,setsar=1[d];[a][b][c][d]concat=n=4:v=1:a=0,format=yuv420p[v]','-map','[v]','-an','-c:v','libx264','-preset','veryfast','-crf','15','-r','24','-movflags','+faststart',str(dst)],stdin=sp.PIPE)
pos=[(0,0),(0,0)]
for n in range(103,170):
    frame=np.frombuffer(seq.stdout.read(1088*1920*3),np.uint8).reshape(1920,1088,3).copy()
    if n==137:plate=frame.copy()
    if 138<=n<=152:restore(frame,n,plate,pos)
    if 107<=n<156:spray(frame,n)
    if 156<=n<170:
        D=frame.astype('f');soften(D,n);frame[:]=rgb(D)
    if full:out.stdin.write(frame.tobytes())
    else:Image.fromarray(frame[480:1200,168:1068]).save(base/f'q{n}.jpg',quality=96)
if seq.stdout.read() or seq.wait():raise RuntimeError('decode or frame count mismatch')
if full:
    out.stdin.close()
    if out.wait():raise RuntimeError('encode')
