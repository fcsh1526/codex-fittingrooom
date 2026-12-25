"""17A / Mira, independent animated storyboard. Pillow + ffmpeg, no external assets."""
from PIL import Image,ImageDraw,ImageFilter,ImageColor
import os,sys,math,random,subprocess
from pathlib import Path
from functools import lru_cache
from math import sin,cos,pi,exp,sqrt
W,H=540,960
N=360
S=2
def sat(a):return min(max(a,0.),1.)
def E(a,b):
    q=sat((t-a)/(b-a))
    return q*q*(3-2*q)
def gate(a,b,c,d):return E(a,b)*(1-E(c,d))
def lerp(a,b,q):return a+(b-a)*q
def cam(x,y,z):
    global X,Y,Z
    X,Y,Z=x,y,z
def pt(x,y):return (round(S*(270+Z*(x-X))),round(S*(480+Z*(y-Y))))
@lru_cache(None)
def rgb(c):return ImageColor.getrgb(c)
def mix(a,b,q):
    return tuple(round(lerp(v,w,sat(q))) for v,w in zip(rgb(a),rgb(b)))
def C(c):return rgb(c) if isinstance(c,str) else c
def poly(c,*p):
    d.polygon([pt(*v) for v in p],fill=C(c))
def line(c,w,*p):
    if w*Z*S<.41:return
    d.line([pt(*v) for v in p],fill=C(c),width=max(1,round(w*Z*S)),joint='curve')
def oval(c,x,y,a,b=None):
    if b is None:b=a
    if a<=0 or b<=0:return
    d.ellipse([pt(x-a,y-b),pt(x+a,y+b)],fill=C(c))
def box(c,x,y,u,v):
    d.rectangle([pt(x,y),pt(u,v)],fill=C(c))
def curve(p,n=12):
    out=[p[0]]
    for j in range(1,len(p),3):
        (x,y),(a,b),(v,w),(u,r)=p[j-1:j+3]
        for i in range(1,n+1):
            q=i/n;l=1-q
            out.append((l*l*l*x+3*l*l*q*a+3*l*q*q*v+q**3*u,l**3*y+3*l*l*q*b+3*l*q*q*w+q**3*r))
    return out
def bez(c,w,*p):
    points=curve(p)
    if w:line(c,w,*points)
    else:poly(c,*points)
def seg(c,w,*pts):
    line(c,w,*pts)
    for a,b in pts:oval(c,a,b,w/2)
def glint(x,y,r,c='#fff2bb'):
    if r<.5:return
    poly(c,(x-r*.72,y),(x-r*.19,y-r*.18),(x,y-r),(x+r*.18,y-r*.18),(x+r*.72,y),(x+r*.18,y+r*.18),(x,y+r),(x-r*.19,y+r*.18))
def aura(x,y,r,color,alpha=.5):
    if alpha<.02 or r<.4:return
    p=pt(x,y);a=max(2,round(r*Z*S))
    g=halo.resize((a*2,a*2),Image.Resampling.BILINEAR).point(lambda k:round(k*alpha))
    im.paste(C(color),(p[0]-a,p[1]-a,p[0]+a,p[1]+a),g)
halo=Image.new('L',(120,120))
halo.putdata([int(244*exp(-((x-60)**2+(y-60)**2)/940)) for y in range(120) for x in range(120)])
ink='#131829';black='#11131f';amber='#f1ae51';gold='#ffdb84';white='#fff1c0'
skin='#efab80';shine='#ffd2a1';tan='#c1755f';hair='#261c2a';ruby='#be2441';red='#8a1e3c'
def scene():
    global im,d
    cam(270,480,1)
    im=Image.new('RGB',(W*S,H*S),'#172636');d=ImageDraw.Draw(im)
    rng=random.Random(113)
    for i in range(652):
        d.line((0,i*S,W*S,i*S),fill=mix('#0a1934','#bd776b',min(1,i/590)**1.8),width=S)
    oval('#f9c988',391,194,44);aura(391,194,132,'#fba855',.35)
    for i in range(52):
        x=rng.randrange(540);y=rng.randrange(90,390)
        oval('#ffc891',x,y,rng.uniform(.4,1.1))
    for j in range(2):
        for x in range(-25,555,26+j*21):
            y=rng.randint(342,494)+j*39
            col=['#434059','#203148'][j]
            box(col,x,y,x+33+j*21,661)
            if rng.random()<.3:box(col,x+8,y-24,x+10,y)
            for a in range(x+6,x+25+j*21,9):
                for b in range(y+10,630,17):
                    if rng.random()<.39:box(rng.choice(['#c08a62','#f7c881','#9e785e']),a,b,a+3,b+6)
    for x in [20,268,513]:
        box('#112435',x-19,0,x+19,655)
        box('#2b5559',x-10,0,x+11,651)
        box('#1b404a',x-1,0,x+8,651)
        for w in [-13,12]:line('#ae8156',1.5,(x+w,0),(x+w,650))
        for w in [0,9,18]:box('#b4885d',x-18,582+w,x+18,584+w)
    for x in (144,390):
        for a in [-1,1]:
            bez('#162e39',17,(x,16),(x+a*109,88),(x+a*114,173),(x+a*114,306))
            bez('#cd9d6a',1.8,(x,38),(x+a*97,113),(x+a*98,170),(x+a*98,322))
            line('#b5885a',1.3,(x+a*98,322),(x+a*98,620))
        line('#172c3a',6,(x-113,314),(x+113,314))
        for j in [-1,1]:
            line('#172c3a',4,(x+j*71,87),(x+j*71,619))
    box('#112634',0,590,540,665)
    for y in [593,607,649]:line('#bf905e',2,(0,y),(540,y))
    for x,y in [(47,244),(491,326)]:
        line('#c59759',2,(x,0),(x,y))
        oval('#704d40',x,y,21,40)
        oval('#ffcb71',x,y,17,36);oval('#ffecbc',x,y,11,35)
        box('#ac6944',x-8,y-45,x+8,y-32)
        aura(x,y,89,'#fbb953',.46)
    for i in range(650,960):
        d.line((0,i*S,W*S,i*S),fill=mix('#335461','#112535',(i-650)/310),width=S)
    for k in range(-6,7):
        for j in [-1,1]:
            line('#59716c',.85,(270+k*103,650),(270+k*231+j*365,960))
    for y in [658,662,698,884,889,927]:
        line('#b39466' if y in (662,889) else '#67817b',1.1,(0,y),(540,y))
    for x in range(1,550,56):
        poly('#a9895d',(x-4,886),(x,883),(x+4,886),(x,890))
    for j in range(1000):
        x=rng.randrange(540);y=rng.randrange(655,960)
        oval(rng.choice(['#304754','#556964','#7b7867']),x,y,rng.uniform(.16,.65))
    for x in [48,489]:
        for j in range(45):
            y=rng.uniform(655,773);a=x+rng.uniform(-15,15)
            line('#938059',.6,(a,y),(a+rng.uniform(1,11),y))
    return im
def setup(bg):
    global im,d
    rect=(X*S-W*S*.5/Z,Y*S-H*S*.5/Z,X*S+W*S*.5/Z,Y*S+H*S*.5/Z)
    im=bg.transform((W*S,H*S),Image.Transform.EXTENT,rect,Image.Resampling.BILINEAR,fillcolor='#142636')
    d=ImageDraw.Draw(im)
def spot(x,y,r,k,q=1):
    a=r*(.78+.18*sin(7*k));b=r*(.8+.28*cos(k*2))
    pts=[]
    for j in range(11):
        v=2*pi*j/11;f=1+.16*sin(v*3+k*1.6)
        pts.append((x+a*cos(v)*f,y+b*sin(v)*f))
    poly(mix('#fff3a6','#d89342',q),*pts)
    if k%4!=1:
        oval(mix('#ffcd57','#482934',q),x-.09*r,y+.07*r,a*.52,b*.53)
    oval(mix('#ffe699','#ffbf5a',q),x+a*.61,y-b*.52,r*.24)
    if k%2:oval('#efac5a',x-.95*a,y-b*.82,r*.18)
spots=[(-19,-17,4),(-11,-20,5),(11,-20,4),(19,-15,6),(-24,-6,4),(23,-4,4),(-15,-4,5),(14,-6,5),(-20,4,5),(21,5,5),(-7,4,5),(6,5,4),(-13,13,5),(0,13,6),(14,13,5),(-6,21,4),(7,21,4),(-21,-27,3),(21,-26,3)]
def shoe(x,y,sgn,q):
    oval('#251f2b',x,y-8,28,40)
    oval('#704539',x,y-10,28,39)
    oval('#101422',x,y-12,28,39)
    oval('#252031',x,y-10,26,35)
    oval('#151721',x,y-8,25,33)
    oval('#c47961',x,y-26,18,17);oval(skin,x,y-29,16,18)
    bez('#f5c580',1.4,(x-20,y-25),(x-18,y-4),(x+17,y-3),(x+20,y-25))
    for k,(u,v,r) in enumerate(spots):
        if q[k]<.99:spot(x+u,y+v,r*(1-q[k]),k)
    bez('#070e1e',3,(x,y-8),(x-19,y-26),(x-25,y-1),(x,y-8),(x+19,y-27),(x+25,y-2),(x,y-8))
    line(ink,3,(x-9,y+1),(x,y-9),(x+9,y+1))
    oval('#ffd786',x,y-8,2.4)
    bez('#cf9d6a',1,(x-24,y+6),(x-19,y+32),(x+16,y+29),(x+22,y+12))
def pad(x,y,q):
    if q<=0:return
    aura(x,y,78,'#ffc14b',.4*q)
    for u,v,r,b,k in [(0,-4,22,16,-.18),(-13,-10,12,12,-.13),(13,-10,12,12,-.08),(-27,13,8,10,.04),(-10,23,8.5,12,.16),(10,23,8.5,12,.22),(27,13,8,10,.31)]:
        p=sat(q*1.32-k)*min(1,q*4)
        oval('#f9923b',x+u,y+v,r*p,b*p)
        oval('#ffcf62',x+u,y+v,r*p*.92,b*p*.91)
        oval('#ffea9e',x+u,y+v,r*p*.77,b*p*.79)
    for i in range(6):
        a=i*1.047+.32
        glint(x+44*cos(a),y+45*sin(a),q*(2+3*(.5+.5*sin(t*6+i))))
def face(x,y):
    g=-.55+.95*E(4.15,4.93)+.47*E(5.2,5.97)-.48*E(10.84,11.48)+.43*E(11.6,12.22)
    tilt=E(10.36,11.53)
    y+=3*sin(2.1*t)+4*tilt
    x+=5*g+tilt*8
    surprise=gate(2.44,3.5,4.32,5.38)+gate(9.8,10.41,10.69,11.3)
    smile=E(4.63,5.52)*(.54+.46*E(10.63,11.38))*(1-.96*surprise)
    blink=sum(gate(c-.08,c,c+.025,c+.124) for c in (3.9,5.77,10.91,11.94))
    oval('#1d1725',x-10,y-55,28,24)
    oval('#432735',x-16,y-60,20,16)
    bez('#874135',1.8,(x-35,y-60),(x-26,y-82),(x-2,y-66),(x-1,y-53))
    oval('#231a2a',x,y-10,44,52)
    bez('#925342',2,(x-43,y-15),(x-38,y-66),(x+9,y-79),(x+33,y-38))
    for a in (-1,1):
        oval(tan,x+37*a,y+8,8,11)
        oval(amber,x+39*a,y+17,3.2)
        bez(gold,2,(x+39*a,y+18),(x+19*a,y+47),(x+57*a,y+49),(x+39*a,y+18))
        glint(x+41*a,y+37,2.8)
    bez(skin,0,(x-36,y-25),(x-42,y+18),(x-22,y+36),(x+g*9,y+47),(x+g*10+17,y+47),(x+40,y+11),(x+36,y-26),(x+18,y-44),(x-23,y-39),(x-36,y-25))
    bez(hair,0,(x-40,y+8),(x-21,y-9),(x-8,y-19),(x-6,y-40),(x+18,y-8),(x+37,y-26),(x+38,y+4),(x+53,y-57),(x-51,y-78),(x-40,y+8))
    bez('#62323b',2,(x-37,y-12),(x-12,y-27),(x-24,y-40),(x-2,y-48))
    bez(hair,1.6,(x-30,y-17),(x-27,y-5),(x-43,y-1),(x-28,y+17))
    for a in (-1,1):
        u=x+a*16+g*4;v=y+6+tilt*2
        oval('#ee9079',u+3*a,v+10,8,3.2)
        by=v-10-5*surprise-(1 if a>0 else 0)
        bez('#462331',2.6,(u-8,by),(u-4,by-4),(u+5,by-4),(u+9,by))
        eye=(1-blink)*(1-.41*smile)
        if eye>.23:
            oval('#fff1d7',u,v+1,8,eye*5.8)
            oval(hair,u+g*3.9,v+eye*3.1,4.1,eye*4.65)
            oval('#fff8ee',u+g*3.9+1,v+eye*.8,1)
        bez(ink,2.2,(u-8,v+1),(u-3,v+6-12*eye),(u+3,v+6-12*eye),(u+8,v+1))
        line(ink,1.5,(u+7*a,v+1),(u+11*a,v-2))
    u=x+g*8;v=y+25
    line('#b05c4d',1.15,(u,y+10),(u+2*g,y+17),(u-2,y+16))
    if surprise>.57:oval('#a12840',u,v,3,3.8)
    else:
        bez('#a42b3b',3,(u-7-3*smile,v-smile*2),(u-4,v+1+smile*6),(u+6,v+1+smile*6),(u+7+3*smile,v-smile*2))
        if smile>.64:bez('#fffbda',2,(u-7,v),(u-2,v+3),(u+3,v+3),(u+7,v))
def hand(x,y,side,up):
    if up<.5:
        oval(skin,x,y,9,14)
        for i in range(4):
            a=x+side*(i-1.5)*3.55
            seg(skin,3.8,(a,y+4),(a+side*1.9,y+20-abs(i-1.4)*2.5))
        seg(skin,5,(x-side*5,y-5),(x-side*10,y+6))
    else:
        oval(skin,x,y,11,12)
        for i in range(4):
            a=x+i*4
            seg(skin,4.4,(a-5,y+3),(a-10,y-12),(a-19,y-19+i*1.4))
            oval('#a23840',a-19,y-19+i*1.4,1.5)
        seg(skin,6,(x-7,y+3),(x-20,y-6))
        oval(gold,x+1,y-11,2.1)
def woman(q):
    L=gate(1.3,2.09,4.84,5.66)+.84*(1-E(.08,.61))
    sway=gate(.9,1.56,4.91,5.92)+.58*(1-E(0,.69))
    x=189-36*sway+6*E(6,9)
    lean=gate(4.0,5.61,13.67,14.9)
    cx=x+19*lean+5*sin(1.44*t)
    b=338+6*lean+sin(t*2.8)*1.4
    fy=781-99*L
    for s in (-1,1):
        a=189+54*s+(L*11 if s==1 else 0)
        lift=L if s==1 else 0
        v=fy if s==1 else 781
        h=x+32*s
        knee=(h+a)/2+lift*44
        yy=582-68*lift
        seg(tan,31,(a,v-78),(a,v-22))
        seg(skin,24,(a+3,v-78),(a+3,v-23))
        shoe(a,v,s,q if s==1 else [0]*len(spots))
        top=b+20
        ivory='#f3d5a4' if s>0 else '#e9c596'
        bez(ivory,0,(h-36,top),(h-52,b+120),(knee-47,yy-64),(knee-39,yy),(knee-36,yy+49),(a-40,v-92),(a-39,v-52),(a-17,v-47),(a+12,v-47),(a+39,v-51),(a+41,v-112),(knee+39,yy+28),(knee+39,yy),(knee+48,yy-67),(h+52,b+116),(h+37,top))
        poly('#c89876',(h-34,top+9),(knee-39,yy),(a-39,v-52),(a-27,v-51),(knee-27,yy-8),(h-12,top+27))
        poly('#ffedbf',(h+14,top+13),(knee+10,yy),(a+17,v-54),(a+25,v-54),(knee+23,yy-5))
        line('#b68267',1.6,(h+2,top+51),(knee+2,yy),(a+3,v-56))
        line('#fff2c7',2,(h+5,top+51),(knee+5,yy),(a+6,v-56))
        line('#ab765b',1,(a-38,v-60),(a+38,v-60))
        if lift>.14:poly('#c59571',(knee-37,yy+4),(knee+10,yy+12*lift),(knee-36,yy+15*lift))
    for s,cloth in [(-1,'#e9c596'),(1,'#f3d5a4')]:
        bez(cloth,0,(x,b),(x+17*s,b),(x+39*s,b),(x+49*s,b),(x+63*s,b+16),(x+74*s,b+41),(x+74*s,b+62),(x+45*s,b+59),(x+33*s,b+47),(x,b+90))
        poly(cloth,(x,b+6),(x+s*52,b+14),(x+s*31,b+47),(x,b+89))
    for s in (-1,1):
        bez('#bd8964',1.8,(x+50*s,b+20),(x+54*s,b+40),(x+61*s,b+45),(x+72*s,b+49))
        line('#c89874',2,(x+21*s,b+17),(x+28*s,b+79))
    line('#b88b6d',2,(x,b+14),(x,b+79))
    neck=cy=181+lean*11+sin(2*t)*2
    seg(tan,36,(cx,cy-36),(cx,cy+14))
    bez(ruby,0,(cx-21,cy-3),(cx-43,cy+5),(cx-80,cy+4),(cx-72,cy+43),(cx-77,cy+77),(x-42,b-46),(x-54,b+2),(x-42,b+16),(x+44,b+16),(x+53,b+1),(x+38,b-46),(cx+77,cy+76),(cx+69,cy+32),(cx+68,cy+5),(cx+47,cy+8),(cx+21,cy-4))
    oval(ruby,cx,cy+16,46,15)
    poly(red,(cx-56,cy+44),(x-50,b),(x-20,b),(cx-42,cy+74))
    for j in range(-7,8):
        u=cx+j*7
        bez('#d44254',1,(u,cy+28),(u*1.0,cy+70),(x+6*j,b-54),(x+6.4*j,b))
    bez(red,9,(cx-23,cy-4),(cx-18,cy+16),(cx+14,cy+16),(cx+24,cy-4))
    bez(gold,1.5,(cx-30,cy+2),(cx-18,cy+43),(cx+23,cy+43),(cx+30,cy+3))
    glint(cx,cy+33,6,gold)
    box('#502034',x-55,b-3,x+55,b+12)
    box(amber,x-14,b-4,x+14,b+13);box('#592737',x-10,b,x+10,b+9)
    line(gold,2,(x,b+4),(x+14,b+4))
    if Y-480/Z<246:face(cx+9*lean,cy-62)
    for s in (-1,1):
        u=gate(10.11,11.21,12.26,13.13) if s==1 else 0
        ex=cx+s*(87+31*sway+8*lean+7*sin(3*t+s))+22*u
        ey=cy+125-18*sway
        wx=lerp(ex+s*14*sway-s*12, cx+41+7*lean,u)+s*45*sin(pi*u)
        wy=lerp(ey+97-22*sway,cy-12,u)
        seg(skin,23,(cx+66*s,cy+37),(ex,ey),(wx,wy))
        seg('#9c1f39',48,(cx+60*s,cy+39),(cx+s*(75+20*sway),cy+80))
        seg(ruby,45,(cx+60*s,cy+34),(cx+s*(75+20*sway),cy+73))
        line('#dd5766',2,(cx+s*(75+20*sway)-21,cy+80),(cx+s*(75+20*sway)+20,cy+70))
        if u>.30:
            seg('#cb805e',24,(ex,ey),(wx,wy))
            seg(skin,21,(ex-1,ey),(wx-1,wy))
        hand(wx,wy,s,u)
        if s==1:line(gold,4,(wx-11,wy+(21 if u>.5 else -15)),(wx+11,wy+(17 if u>.5 else -13)))
flank=[(72,9,12),(105,10,10),(86,24,9),(56,30,10),(125,26,13),(101,45,13),(70,51,12),(138,52,10),(117,66,11),(82,74,10),(33,67,8),(44,92,8),(26,116,6),(131,86,10),(135,109,7),(148,-2,7),(164,-27,7),(159,-54,7),(147,-78,6)]
def transfer(k):return E(7.61+k*.061,8.36+k*.061)
def stride(phase):
    fraction=(phase/(2*pi)+.25)%1
    if fraction<=.5:
        return (fraction-.25)*330/2.625,0
    p=2*fraction-1
    return (0.25-.5*p*p*(3-2*p))*330/2.625,21*sin(p*pi)
def cat(q):
    walk=E(3.94,6.52)
    if walk==0:return
    x=647-330*walk
    w=sat(sin(walk*pi)*4)
    phase=walk*5.25*pi
    bob=w*sin(phase*2)*4+1.65*sin(5*t)
    reach=gate(6.57,7.65,9.73,10.44)
    y=654+bob+reach*18-12*E(12.51,13.16)
    cx=x+9-22*reach;cy=y+4+10*reach+8*gate(13.55,13.89,14.09,14.51)
    dark='#101523';mid='#202237';light='#35344a'
    oval('#12202d',x+83,798,90,9)
    a=sin(4.1*t)*12
    for c,r,off in [('#c28b59',18,0),(dark,17,2)]:
        bez(c,r,(x+116,y+53),(x+199,y+47),(x+188,y-47),(x+155+a,y-71),(x+135+a,y-88),(x+132+a,y-58),(x+144+a,y-54))
    for j in [0,1,2]:
        f=E(8.66+.1*j,9.05+.1*j)
        if f>0:spot(x+177-j*8+a*.42,y-42-j*11,6.5*f,j)
    for j in [1,3]:
        u=x+(123 if j==1 else 34)
        step,rise=stride(phase+(j==3)*pi)
        v=u+step*w
        h=787-w*rise
        seg('#16182a',22,(u,y+52),(v,h-3))
        oval('#151929',v-4,h,16,8)
    bez(mid,0,(x+21,y+9),(x+53,y-6),(x+143,y-33),(x+151,y+33),(x+161,y+115),(x+85,y+89),(x+43,y+88),(x+13,y+78),(x+5,y+20),(x+21,y+9))
    bez('#dd9e62',2,(x+25,y+6),(x+81,y-16),(x+147,y-23),(x+151,y+28))
    oval(dark,x+122,y+53,32,36)
    bez('#314058',2.4,(x+54,y+8),(x+75,y+3),(x+115,y-11),(x+134,y+9))
    for j in (0,2):
        u=x+(127 if j==0 else 33-19*reach);a1=phase+(j==0)*pi
        step,rise=stride(a1)
        h=793-w*rise
        v=u+step*w
        if j:
            v=lerp(v,254,reach)
            h=lerp(h,775,reach)-29*sin(reach*pi)
        ax=(u+v)/2+(9 if not j else -6);ay=(y+63+h)/2-5
        seg(mid if j else dark,24,(u,y+45),(ax,ay),(v,h-4))
        oval(mid if j else dark,v-3,h,16,9)
        line('#796063',1,(v-14,h+3),(v-12,h-1))
        line('#796063',1,(v-8,h+5),(v-7,h))
    v_foot,h_foot=v,h
    for k,(u,v,r) in enumerate(flank[:15]):
        a=E(8.08+.061*k,8.47+.061*k)
        if k==10:u=34-9*reach
        if k==11:u=ax-x;v=ay-y
        if k==12:u=lerp(ax,v_foot,.58)-x;v=lerp(ay,h_foot,.58)-y
        if k==14:v=111-9*reach
        if a:spot(x+u,y+v,r*a,k,.36+.64*a)
    # Ears, head, eyes and whiskers
    g=E(9.42,10.21)-.33*gate(12.2,12.78,13.19,13.65)
    for j in [-1,1]:
        a1=3*j*sin(4*t+j)*gate(6.41,6.72,14,14.8)
        poly('#ca915f',(cx+45*j,cy+1),(cx+45*j+a1,cy-65),(cx+5*j,cy-32))
        poly(mid,(cx+44*j,cy+1),(cx+43*j+a1,cy-61),(cx+5*j,cy-30))
        poly('#b36662',(cx+37*j,cy-24),(cx+39*j+a1,cy-51),(cx+19*j,cy-32))
    oval(mid,cx,cy,46,38)
    oval(dark,cx,cy+6,45,33)
    for k,(u,v,r) in enumerate([(-21,-23,7),(-8,-28,5),(3,-19,6),(16,-23,7),(36,13,6)]):
        f=E(8.69+k*.092,9.05+k*.092)
        if f:spot(cx+u,cy+v,r*f,k)
    for j in [-1,1]:
        bx=cx-7*(1-g)+19*j
        by=cy+3+reach*2-j*3*(1-g)
        eye=1-sum(gate(a-.1,a,a+.05,a+.16) for a in [6.32,9.57,12.74])
        if j==1:eye*=1-gate(13.52,13.68,13.98,14.16)
        if eye>.12:
            oval('#ecae59',bx,by,11,12*eye)
            oval('#ffdc86',bx,by+2*eye,10,9.7*eye)
            oval('#0d1422',bx-3.4*(1-g),by+reach*3*eye,5.9,9.4*eye)
            oval(white,bx-3,by-4,2.7*eye)
        else:bez('#f9c770',2,(bx-9,by),(bx-7,by-6),(bx+5,by-5),(bx+9,by))
    u=cx-10*(1-g);v=cy+17
    poly('#f49984',(u-5,v),(u+5,v),(u,v+4))
    for j in [-1,1]:
        bez('#e8ba9a',1.2,(u,v+4),(u+j,v+8),(u+6*j,v+11),(u+10*j,v+6))
        for i in range(3):line('#b3b6b4',.84,(u+j*18,v+3+i*3),(u+j*57,v+1+i*6-6))
    if reach>.05 and t>7.59:
        for k,(u,v,r) in enumerate(flank):
            f=q[k]
            if 0<f<1:
                sx,sy,_=spots[k];u0=243+sx;v0=781+sy
                u1=x+u;v1=y+v
                px=lerp(u0,u1,f);py=lerp(v0,v1,f)-sin(f*pi)*14
                spot(px,py,r*.79,k,.2)
                glint(px-6,py+6,6)
    a=gate(7.44,7.77,7.83,8.27)
    if a:aura(251,773,70,'#ffb44f',a*.63);glint(248,770,23*a)
    for j in range(7):
        a=gate(8.36+j*.14,8.63+j*.14,8.7+j*.14,9.1+j*.14)
        if a:glint(x+44+j*17,y-14+(j%2)*63,11*a)
    if t>13:glint(cx+41,cy-11,13*gate(13.51,13.7,13.82,14.22))
def render(f):
    global t,im,d
    t=f/24
    if t<10.27:
        pull=E(2.28,4.24);down=E(5.4,7.18);push=E(7.18,10.28)
        z=2.54-1.54*pull+.56*down+.25*push
        cam(202-2*E(0,2)+70*pull+51*down+18*push,756-276*pull+166*down+30*push,z)
    elif t<12.25:
        cam(220+12*E(10.27,11.5),202,2.46+.18*E(10.27,12.25))
    else:
        close=E(12.65,13.89)
        cam(270+37*close,480+123*close,1+.31*close)
    setup(BG)
    for x in (135,243):
        oval('#142431',x,798,45,12)
    pad(243,798,gate(.61,.87,5.46,5.91))
    q=[transfer(k) for k in range(len(spots))]
    woman(q)
    if t<10.27 or t>=12.25:cat(q)
    return im.resize((W,H),Image.Resampling.LANCZOS)
def part(args):
    global BG
    start,stop,folder=args
    BG=scene()
    for f in range(start,stop):
        render(f).save(folder/('%03d.png'%f),compress_level=1)
if __name__=='__main__':
    from multiprocessing import Pool
    folder=Path(sys.argv[1]);folder.mkdir(exist_ok=True,parents=True)
    if len(sys.argv)>2:
        BG=scene()
        frames=list(map(int,sys.argv[2:]))
        sheet=Image.new('RGB',(5*198,352*((len(frames)+4)//5)))
        for i,f in enumerate(frames):
            p=render(f)
            sheet.paste(p.resize((198,352),Image.Resampling.LANCZOS),(198*(i%5),352*(i//5)))
            p.save(folder/('look%d.png'%f))
        sheet.save(folder/'proof.jpg',quality=94)
    else:
        with Pool(min(5,os.cpu_count() or 1)) as pool:pool.map(part,[(i,i+30,folder) for i in range(0,N,30)])
        subprocess.run([os.getenv('FFMPEG','ffmpeg'),'-v','error','-n','-framerate','24','-i',str(folder/'%03d.png'),'-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','15','-movflags','+faststart',str(folder/'Mira_17A_Preview.mp4')],check=True)
