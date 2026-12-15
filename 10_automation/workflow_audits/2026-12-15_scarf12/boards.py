"""Two original motion storyboards. No portrait or generated image is animated."""
from PIL import Image,ImageDraw
import math as m, os, subprocess as sp,sys
from pathlib import Path
root=Path(__file__).resolve().parents[3]
ff=os.environ.get("FFMPEG",str(root/'openmontage/.local/bin/ffmpeg.exe'))
out=Path(sys.argv[1])
out.mkdir(exist_ok=True,parents=True)
paper='#ffedce'; red='#cb2024'; ink='#242031'; walnut='#522e29'; gold='#e6aa53'; skin='#f3ad83'
def ramp(t,a,b):
    p=max(0,min(1,(t-a)/(b-a)))
    return p*p*(3-2*p)
def anchor(x=0,y=0,r=0):
    global ox,oy,s,c
    ox,oy,s,c=x,y,m.sin(r),m.cos(r)
def pt(x,y):
    return (round(540+z*(ox+x*c-y*s-cx)),round(960+z*(oy+x*s+y*c-cy)))
def line(cl,w,*a):
    D.line([pt(x,y) for x,y in zip(a[::2],a[1::2])],fill=cl,width=max(1,round(w*z)),joint='curve')
def poly(cl,*a):
    D.polygon([pt(x,y) for x,y in zip(a[::2],a[1::2])],cl)
def oval(cl,x,y,w,h):
    p=pt(x,y)
    D.ellipse((p[0]-w*z,p[1]-h*z,p[0]+w*z,p[1]+h*z),cl)
def box(cl,x,y,w,h):
    poly(cl,x,y,x+w,y,x+w,y+h,x,y+h)
def scarf(x,y,k,q):
    anchor(x,y)
    poly('#921e27',-47*k,3,45*k,1,3*k,58*k)
    poly(red,-46*k,0,45*k,0,q+2*k,54*k)
    for j in range(-9,10):
        line('#dc3530',.65*k,j*4*k,4*k,q+(j*4)*k*.92,(1-abs(j)/11)*45*k)
    line(paper,2*k,-39*k,4*k,q+2*k,48*k,39*k,4*k)
    poly('#ed4133',-46*k,0,-28*k,-8*k,27*k,-7*k,46*k,0,15*k,6*k,-20*k,7*k)
    line('#991a24',1.2*k,-39*k,2*k,4*k,9*k,38*k,1*k)
def shop(t):
    anchor()
    box('#a6c7c6',-450,-120,1260,700)
    for x in range(-425,720,150):
        box('#709da1',x-6,-35,148,474)
        box('#355e68',x,0,136,410)
        box('#406e72',x+2,3,132,205)
        box('#e6c594',x+4,182,128,7)
        for j in range(3):
            oval('#e89d4c',x+26+j*40,172,17,10)
            line('#ffc888',2,x+19+j*40,168,x+17+j*40,174)
        poly('#588187',x+4,59,x+131,11,x+131,43,x+4,86)
        box('#82aaad',x,207,136,203)
        box('#629097',x+12,218,112,168)
        box('#95bbba',x+14,220,108,163)
    box('#668689',-450,453,1250,52)
    box('#edd8b9',-450,505,1250,285)
    for x in range(-420,800,120):
        line('#d1b59b',1,x,505,(x-180)*1.45+180,765)
    for y in [530,575,638]:line('#d1b59b',1,-450,y,820,y)
    poly('#f8dca3',-20,-200,400,-200,400,5,-20,90)
    for i in range(-7,15):
        x=i*42
        col=['#ffedce','#f3c794'][i%2]
        box(col,x,-80,42,100)
        oval(col,x+21,19,21,17)
def bench():
    anchor()
    oval('#c49e84',282,538,104,11)
    for x in [221,331]:
        box('#533c31',x,418,9,116)
        box('#b87945',x,418,4,115)
    box('#6f402c',190,421,218,14)
    box('#c57e40',190,413,218,11)
    line('#f1b873',2,191,414,395,414)
def girl(x,y,t,r,look,smile,step):
    anchor(x,y)
    hair='#422a2a'; brown='#ae6034'
    oval('#d3ad92',0,393,86,10)
    oval(hair,0,-41,44,70)
    box(hair,-42,-55,85,88)
    for side in [-1,1]:
        dx=side*(28+step)
        lift=max(0,side*step)*.64
        poly('#2b3545',side*45,130,side*3,132,dx-side*19,366-lift,dx+side*24,366-lift)
        line('#495568',1.3,side*27,150,dx+side*16,355-lift)
        poly('#402524',dx-12,364-lift,dx+15,364-lift,dx+17,376-lift,dx+22+side*7,385-lift,dx+23+side*7,394-lift,dx-18,394-lift)
        line('#1d1720',3,dx-18,394-lift,dx+23+side*7,394-lift)
        hx=side*59-step*.45
        line('#834425',27,side*41,13,side*57,78,hx,146)
        line(brown,22,side*41,13,side*57,78,hx,146)
        oval(skin,hx,158,8,16)
    box(skin,-13,-38,26,43)
    box(paper,-30,0,60,136)
    box(ink,-33,126,66,10)
    box(gold,-8,126,16,10)
    box(walnut,-6,128,12,6)
    for side in [-1,1]:
        poly(brown,side*45,-1,side*54,25,side*47,138,side*15,141,side*6,27)
        poly('#d38a51',side*21,-8,side*46,0,side*33,28,side*42,36,side*15,77,side*6,29)
        line('#6a3927',2,side*24,108,side*44,96)
    for j in range(3):oval('#63352a',-21,76+22*j,2,2)
    anchor(x,y-15,r)
    oval(hair,0,-47,37,48)
    oval(skin,0,-43,30,38)
    poly(hair,-36,-49,-27,-80,3,-91,30,-79,37,-49,19,-58,5,-73,-14,-58)
    for i in [-1,1]:
        oval(hair,i*33,-30,6,32)
        line('#6f3931',1.4,i*7,-51,i*19,-52)
        oval('#ee8a70',i*19,-33,5,2.5)
        if any(abs(t-v)<.065 for v in [2.04,5.8,10.6,12.34]):
            line(ink,1,i*8,-41,i*17,-41)
        else:
            oval('#fff3dc',i*12,-43,5,3.1)
            oval(ink,i*12+look*2,-43+max(0,look)*1.9,2.6,3.2)
            oval('white',i*12+look*2+.7,-44+max(0,look)*1.9,.7,.7)
    line('#bc654b',1,0,-41,-2,-35,1,-34)
    line('#ad383f',1.8,-7,-25-smile*2,0,-24+smile*2,7,-25-smile*2)
    scarf(x,y,1,2*m.sin(t*3))
def puppy(t):
    anchor()
    light='#ffe7c1'; fur='#d4833b'
    oval('#955832',273,410,50,6)
    line(fur,14,307,394,320,390,330+5*m.sin(t*9),380+10*m.cos(t*9))
    oval(fur,273,367,39,42)
    oval(light,273,371,22,36)
    for i in [-1,1]:
        line(light,14,273+14*i,376,273+16*i,408)
        oval(light,273+16*i,408,11,6)
    rr=.30*ramp(t,6.6,7.18)-.30*ramp(t,8.75,9.1)-.31*ramp(t,9.4,9.87)+.31*ramp(t,12.1,12.43)
    anchor(273,337,rr)
    for i in [-1,1]:
        oval('#88411e',i*31,-21,14,24)
        oval('#b05524',i*30,-24,12,23)
    oval(fur,0,-29,34,33)
    poly(light,-3,-60,4,-60,8,-24,0,-16,-8,-24)
    for i in [-1,1]:
        oval('#211c20',i*14,-31,4.5,5.8)
        oval('white',i*14-1,-33,1.5,1.5)
    oval('#602e25',0,-11,9,7)
    if t>11:oval('#f28b79',0,-5,4,6)
    for i in [-1,1]:oval(light,i*7,-16,9,7)
    oval('#312328',0,-21,7,5)
    scarf(273,335,.62,1)
def frame(v,f):
    global D,cx,cy,z
    t=f/24
    im=Image.new('RGB',(1080,1920),paper)
    D=ImageDraw.Draw(im)
    if v=='A':
        cx,cy=111,191
        q=ramp(t,0,2.65)
        cy-=34*q
        zoom=6.4-4.65*q
        if t>=3.1:
            dive=ramp(t,3.1,3.75)
            cy+=34*dive
            zoom+=4.65*dive
        if t>=3.75:
            q=ramp(t,3.8,6.42)
            cx,cy,zoom=273,351-12*q,10.32-7.52*q
        if t>=7.42:
            q=ramp(t,7.42,9.15)
            cx,cy,zoom=180,275+45*q,1.42-.42*q
        if t>=11.3:
            zoom+=.32*ramp(t,11.3,13.6)
            cy-=67*ramp(t,11.3,13.6)
        z=3*zoom
        shop(t);bench()
        tilt=.16*ramp(t,2.3,3.3)-.16*ramp(t,8.8,9.3)-.31*ramp(t,10.2,10.7)+.31*ramp(t,12.4,13.05)
        girl(111,166,t,tilt,ramp(t,2.2,3)-ramp(t,9,9.4),.23+.77*ramp(t,10.7,11.5),0)
        puppy(t)
    else:
        q=ramp(t,2.5,4.7)
        cx,cy=180,197+123*q
        z=3*(1.46-.46*q)
        shop(t)
        x=180+109*ramp(t,1.65,3.65)-120*ramp(t,5.25,7.4)+11*ramp(t,7.7,8.12)+300*ramp(t,9.5,12.1)
        u=sum(m.sin(4*m.pi*ramp(t,a,b)) for a,b in [(1.65,3.65),(5.25,7.4),(9.5,12.1)])
        girl(x,166-abs(u)*3,t,-.16*ramp(t,4,4.45)+.16*ramp(t,6.7,7.4),-ramp(t,4,4.35)+ramp(t,7,8),ramp(t,7.55,8.7),16*u)
        anchor()
        for j in [-2,-1,1,2]:
            x=180+103*j
            line(walnut,1,x-53,166,x+53,166)
            dx=m.sin(3*t+j*.15)*4
            col='#ffedcd' if abs(j)==1 else '#eea02e'
            poly(col,x-45,166,x+45,166,x+dx,221)
            line('#d5a56e',1,x-39,170,x+dx,215,x+39,170)
        if q<1:
            box('#254b54',-200,-610,850,775-760*q)
            box('#254b54',-200,227+630*q,850,780)
            line('#dcaf74',1,-10,163-760*q,380,163-760*q)
            line('#dcaf74',1,-10,229+630*q,380,229+630*q)
    return im.resize((540,960),Image.Resampling.LANCZOS)
for v,n in [('A',336),('B',288)]:
    dst=out/f'12{v}.mp4'
    with sp.Popen([ff,'-v','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s','540x960','-r','24','-i','pipe:0','-c:v','libx264','-crf','16','-threads','3','-pix_fmt','yuv420p','-movflags','+faststart',str(dst)],stdin=sp.PIPE) as p:
        with p.stdin as fp:
            for i in range(n):fp.write(frame(v,i).tobytes())
        if p.wait():raise RuntimeError(dst)
    print(dst,flush=True)
