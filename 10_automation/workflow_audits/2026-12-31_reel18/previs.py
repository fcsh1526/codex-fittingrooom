"""Mira 18. Hand-drawn motion studies. Pillow, NumPy, FFmpeg. No font or media dependency."""
from PIL import Image,ImageDraw,ImageColor,ImageFilter
from math import pi,cos,sin,sqrt,atan2,exp
from pathlib import Path
from functools import lru_cache
import random,os,sys,subprocess as sp
import numpy as np
W,H,S=540,960,2
F=24
def mix(a,b,p):return a+(b-a)*p
def sat(a):return min(1,max(0,a))
def E(a,b):
    u=sat((t-a)/(b-a))
    return u*u*(3-2*u)
def window(a,b,c,d):return E(a,b)-E(c,d)
def tween(*keys):
    v=keys[0][1:]
    for a,b in zip(keys,keys[1:]):
        if t<a[0]:break
        v=tuple(mix(i,j,E(a[0],b[0])) for i,j in zip(a[1:],b[1:]))
    return v
def cam(x,y,z):
    global X,Y,Z
    X,Y,Z=x,y,z
@lru_cache(None)
def rgb(c):return ImageColor.getrgb('#'+c) if isinstance(c,str) else c
def tint(c,d,p):return tuple(round(mix(a,b,p)) for a,b in zip(rgb(c),rgb(d)))
def P(x,y):return (round((270+(x-X)*Z)*S),round((480+(y-Y)*Z)*S))
def ink(c):return rgb(shade or c)
def poly(c,*pts):
    dr.polygon([P(*a) for a in pts],fill=ink(c))
def line(c,w,*pts):
    dr.line([P(*a) for a in pts],fill=ink(c),width=max(1,round(w*S*Z)),joint='curve')
def oval(c,x,y,a,b=None):
    if b is None:b=a
    dr.ellipse([P(x-a,y-b),P(x+a,y+b)],fill=ink(c))
def rect(c,x,y,u,v,r=0):
    dr.rounded_rectangle([P(x,y),P(u,v)],max(0,round(S*Z*r)),fill=ink(c))
def path(*ps):
    pts=[ps[0]]
    for p in ps[1:]:
        if len(p)==2:pts.append(p);continue
        x,y=pts[-1]
        a,b,c,d,e,f=p
        for i in range(1,17):
            u=i/16;v=1-u
            pts.append((v**3*x+3*v*v*u*a+3*v*u*u*c+u**3*e,v**3*y+3*v*v*u*b+3*v*u*u*d+u**3*f))
    return pts
def shape(c,*ps):poly(c,*path(*ps))
def stroke(c,w,*ps):line(c,w,*path(*ps))
def shine(x,y,r):
    if r<.15:return
    for a in [0,pi/2]:
        poly('fffbe3',*[(x+r*h*cos(a+b),y+1.25*r*h*sin(a+b)) for b,h in [(0,1),(.8,.12),(pi,1),(3.94,.12)]])
    oval('ffffff',x,y,.16*r)
def bg(A):
    global im,dr,shade
    shade=None
    im=Image.new('RGB',(W*S,H*S));dr=ImageDraw.Draw(im)
    if A:
        for k in range(90):
            rect(tint('6db6c6','fff4cb',k/89),-700,k*7-20,1200,k*7-12)
        oval('fff9d8',425,162,72)
        rect('4c9fae',-600,531,1100,860)
        for i in range(62):
            x=(i*73)%740-60;y=534+i*4
            line('99d1ce',1+(i%3),(x,y),(x+12+i%41,y))
        for x,y,k in [(20,460,78),(440,474,76),(540,448,61)]:
            rect('e4b995',x,y,x+k,565)
            rect('fff1cd',x,y,x+k*.62,565)
            for a in range(2):
                rect('387083',x+8+a*21,y+11,x+18+a*21,y+32,4)
        rect('fcdfb5',-700,740,1200,1400)
        for x in range(-150,751,75):
            rect('ffecc9',x,650,x+10,740)
            rect('b78b73',x+10,650,x+14,740)
        rect('fff5d8',-700,634,1200,652)
        rect('d8a283',-700,650,1200,657)
        for x in [-150,451]:
            rect('eaa981',x,-350,x+230,748)
            rect('ffdfb1',x+7,-350,x+209,743)
            rect('fff5d6',x+12,-350,x+32,740)
        for i in range(-2,8):
            poly('bf8876',(i*147,0),(i*147+45,0),(i*147+460,89),(i*147+335,89))
        poly('dfac91',(0,830),(540,734),(595,774),(-100,905))
        poly('f8cfa8',(0,934),(540,806),(650,840),(-50,1030))
    else:
        for k in range(140):
            rect(tint('dd796a','ffdaaa',min(k/102,1)),-700,k*9-200,1200,k*9-190)
        oval('ffdfab',275,412,324)
        rect('ffdfab',-49,410,599,860)
        poly('e3a081',(0,640),(560,347),(600,455),(0,756))
        rect('a75555',-600,846,1100,855)
        rect('b45751',-600,855,1100,1220)
        poly('cc7161',(0,855),(540,855),(540,893),(0,992))
        for k in range(-1,7):line('e59879',1,(45+k*98,855),(49+156*k,992))
        for k in range(4):
            line('e6886f',6,(470+k*22,0),(590+k*22,230))
    return im
skin='efae86';light='ffcca0';edge='cb745d';hair='231c2b';coal='232334';gold='d28a41'
def face(cx,cy,ang,short,look,down,smile,surprise,back=False):
    co,si=cos(ang),sin(ang)
    def pt(x,y):return cx+x*co-y*si,cy+y*co+x*si
    def oval2(c,x,y,w,h):oval(c,*pt(x,y),w,h)
    def pts(ps):
        return [pt(*q) for q in path(*ps)]
    def paint(c,*ps):poly(c,*pts(ps))
    def pen(c,w,*ps):line(c,w,*pts(ps))
    bob=sin(3*t)*2
    bot=51 if short else 111
    if back:
        paint(hair,(-56,-6),(-60,-93,43,-88,52,-25),(57,2,52,bot-17,62+bob,bot-4),(43,bot+6,-28,bot+1,-61+bob,bot),(-55,bot-13,-57,19,-56,-6))
    if back and not short:
        paint('382437',(-50,-33),(-78,28,-32,91,-74+bob*2,120),(-45,124,-25,97,-20,73))
    if back:return
    for s in [-1,1]:
        oval2(edge,s*39,10,8,13)
    paint(skin,(-42,-12),(-44,-55,35,-59,43,-21),(48,25,25,51,5,57),(-12,56,-42,34,-42,-12))
    paint(light,(-28,-26),(-32,16,-16,43,4,55),(22,50,51,18,42,-22),(15,-56,-24,-39,-28,-26))
    paint('f7b088',(25,9),(29,16,30,18,36,16),(34,25,20,35,18,25))
    paint(hair,(-47,11),(-49,-27,-43,-55,-13,-56),(13,-74,55,-43,47,4),(30,-9,12,-17,1,-39),(-12,-17,-36,-19,-41,19))
    pen('6d403b',1.6,(-44,-17),(-42,-36,-16,-55,1,-49))
    pen('553342',1.8,(4,-51),(22,-52,40,-35,44,-18))
    if shade:return
    blink=max([exp(-((t-k)/.069)**2) for k in (2.46,5.15,8.65,11.8,13.72)])
    for s in [-1,1]:
        x=s*18+look*4;y=5+down*3
        a=3.5*(1-blink)*(1+surprise*.4)*(1-.38*smile)
        pen('582a30',2.2,(x-s*9,y-10-surprise*5),(x+s*3,y-15-surprise*5,x+s*7,y-13,x+s*10,y-11))
        if a>1:
            paint('fff5dc',(x-10,y),(x-4,y-a*1.58,x+5,y-a*1.58,x+10,y),(x+4,y+a*1.1,x-2,y+a*1.1,x-10,y))
            oval2('321e28',x+look*4,y+down*a*.38,3.35,a)
            oval2('fffaf0',x+look*4+1,y-a*.45,.93,.93)
        pen('271928',1.7,(x-s*9,y+1),(x-s*1,y-a*1.6,x+s*6,y-a*1.1,x+s*12,y-2))
        pen('251928',1,(x+s*6,y-1),(x+s*11,y-4))
        oval2(gold,s*43,22,3.5,6)
        oval2('fff1aa',s*43+1,19,1.4,2.5)
    nx=look*7+2
    pen('bc6e58',1.1,(nx,8),(nx+3,20),(nx-1,21))
    my=34+down
    w=9+smile*4-surprise*5
    paint('a72e3a',(nx-w,my-5*smile),(nx-2,my-3-surprise*3,nx+1,my-3-surprise*3,nx+w,my-6*smile),(nx+4,my+6+surprise*5,nx-5,my+6+surprise*5,nx-w,my-5*smile))
    if smile>.25:pen('fff5df',1.9,(nx-w*.69,my-smile*2),(nx,my+2,nx+5,my+1,nx+w*.69,my-3*smile))
def segment(c,x,y,u,v,r,q):
    a=atan2(v-y,u-x)
    i,j=sin(a),-cos(a)
    poly(c,(x+r*i,y+r*j),(u+q*i,v+q*j),(u-q*i,v-q*j),(x-r*i,y-r*j))
    oval(c,x,y,r);oval(c,u,v,q)
def sleeve(c,lo,hi,start,elbow,wrist):
    x,y=start;a,b=elbow;u,v=wrist
    segment(lo,x,y,a,b,24,23)
    segment(c,x+2,y,a+3,b,22,20)
    segment(lo,a,b,u,v,22,16)
    segment(c,a+2,b-2,u,v-2,20,14)
    line(hi,1.7,(a+1,b-9),(u,v-11))
    segment(hi,mix(a,u,.82),mix(b,v,.82),u,v,16,15)
def legs(x,w,A):
    for s in (-1,1):
        foot=x+s*(59+12*w)
        if s==-1:foot+=12*w
        inner=x+7*s
        c='252a38' if A else '3c3743'
        shape('171929',(foot-22*s,826),(foot+23*s,827),(foot+25*s,851),(foot+35*s,855),(foot+46*s,864,foot+49*s,873,foot+30*s,874),(foot-20*s,874),(foot-23*s,866))
        oval('171929',foot+14*s,866,36,9)
        line('85514a',1.6,(foot-17,872),(foot+33*s,872))
        poly(c,(x+70*s,425),(x+82*s,509),(foot+s*36,845),(foot-s*37,845),(inner,541),(x,507),(x,436))
        poly('1b1e2b',(x+71*s,480),(foot+s*31,845),(foot+s*18,845))
        line('59525d',1.3,(x+39*s,484),(foot,837))
        line('151526',2,(x+62*s,461),(x+43*s,496))
    rect(c,x-66,424,x+65,518,13)
    rect('232131',x-65,433,x+65,445,4)
    rect(gold,x-13,433,x+12,445,2)
    rect('292533',x-10,435,x+9,443,1)
def torso(x,A,sway,ang,look,down,smile,surp):
    b=x+sway
    legs(x,smile,A)
    face(b+7*look,173+down*9-3*surp,ang,not A,look,down,smile,surp,True)
    c,lo,hi=('fffbeb','d9cfc6','fcf2dd') if A else ('55234f','351738','73345d')
    shape(c,(b-75,275),(b-61,250,b-32,259,b-23,232),(b+21,231),(b+38,261,b+57,251,b+75,271),(b+66,365),(x+61,432),(x-61,432),(b-65,371))
    if A:
        poly(coal,(b-31,246),(b+32,246),(x+30,431),(x-24,431))
        for s in [-1,1]:
            shape(c,(b+s*76,268),(b+s*34,251),(x+s*8,405),(x+s*3,506),(x+s*29,520,x+s*63,516,x+s*84,507),(x+s*69,403))
            poly(lo,(b+s*30,241),(b+s*59,295),(b+s*40,305),(b+s*57,315),(x+s*9,413))
            poly(hi,(b+s*30,241),(b+s*55,291),(b+s*36,300),(b+s*51,313),(x+s*9,408))
            line(lo,2,(x+s*31,459),(x+s*72,453))
        for i in range(2):oval(gold,x-12,403+i*34,4.8)
    else:
        shape(lo,(b-67,301),(b-60,370,b-25,417,x+21,424),(x-60,432))
        line(hi,2,(b+55,309),(x+48,414))
        for i in range(20):
            line(lo,1,(x-57+6*i,406),(x-57+6*i,431))
    poly(skin,(b-19,191),(b+19,191),(b+22,248),(b,275),(b-24,249))
    if A:
        shape(hair,(b-41,193),(b-46,238,b-19,277,b-54+4*sin(t*3),296),(b-44,280,b-67,253,b-41,193))
    if not A:
        rect(c,b-28,229,b+28,277,7)
        line(hi,2,(b-23,243),(b+25,239))
    face(b+7*look,173+down*9-3*surp,ang,not A,look,down,smile,surp)
    return c,lo,hi
def wind(x,y,k,phase):
    stroke('fff9dc',.38*k,(x-4*k,y),(x-2*k,y-phase*k,x-k,y,x,y+.7*k),(x+k,y,x+2*k,y-phase*k,x+4*k,y))
def boat(x,y,a,g):
    u,v=cos(a),sin(a)
    def points(*ps):return [(x+m*u-n*v,y+m*v+n*u) for m,n in ps]
    def p(c,d,*ps):poly(tint(c,d,g),*points(*ps))
    line('633732',.75,*points((-2,-22),(-2,2)))
    p('e84229','ffe098',(-2,-22),(-9,-20),(-2,-18))
    p('ffffe8','ffdf79',(-3,-17),(-14,0),(-3,-1))
    p('ffeabd','b56e2a',(-4,-8),(-14,0),(-3,-1))
    p('fffff7','fff0ac',(-1,-19),(-1,-1),(13,-2))
    p('ecd3a9','edb14b',(-1,-19),(8,-3),(13,-2))
    p('143956','8f5127',(-17,.4),(17,-.6),(11,5),(-12,5))
    p('e1532c','ecac46',(-17,.4),(17,-.6),(14,1.8),(-15,2.5))
    if g>.74:
        line('a76d30',.48,*points((-3,-17),(-14,0),(-3,-1),(-3,-17)))
        line('a76d30',.48,*points((-1,-19),(13,-2),(-1,-1),(-1,-19)))
    for i in range(3):oval('fff3b2',*points((-5+i*5,3.25))[0],.63)
def sea(px,py,fade):
    c='137eac'
    rect('064467',254,440,419,575,17)
    rect('199abb',254,438,415,571,16)
    rect('00628a',259,442,411,567,14)
    rect(tint('78d7de',c,fade),262,446,408,564,12)
    if fade<.999:
        for i in range(18):
            rect(tint(tint('79ccde','ffda9a',i/17),c,fade),264,454+i*3.2,406,457.5+i*3.2)
        oval(tint('fff3b8',c,fade),341,494,9.7)
        for i in range(3):wind(302+14*i+(t*6)%55,483+6*cos(i*2.3)+i,1.07*(1-fade),.65+.69*sin(t*5+i))
        for k in range(5):
            j=503+k*11
            pts=[(i,j+(1.1+.2*k)*sin(.16*i-t*(2+k*.28)+k*3)+.66*cos(.31*i+t)) for i in range(263,408,2)]
            col=['188eaa','0d7698','07547c','086e99','075582'][k]
            poly(tint(col,c,fade),*pts,(407,554),(263,554))
            line(tint('b5ebdb',c,fade),.52,*pts)
        for i in range(76):
            xx=267+(i*17.6-t*3)%126;yy=505+(i*13.9)%46+sin(i+t*3)
            line(tint('ffedac' if abs(xx-341)<7 else '66cfd4',c,fade),.26+.3*(1+sin(t*4+i)),(xx,yy),(xx+2.4+1.5*cos(i+t),yy-.12))
        if t<6.25:
            for i in range(6):
                line('deffec',.49,(px-13-i*2,py+4+i),(px-10-i*1.2,py+3.5+i))
    for i in range(36):
        for y in [445,565]:line('86c9ce',.65,(268+i*3.8,y),(270+i*3.8,y))
    for x in [267,399]:
        oval('855525',x,447,5);oval('fbd278',x,446,3.3)
    if fade>.9:line('57a2b3',1,(267,478),(402,478))
def grip(x,y,q):
    # thumb and index close above the mast
    u=x-35;v=y+14
    segment(skin,u,v,x-17,y+2,11,10)
    segment(light,x-18,y-2,x-9,y-8-q,7,5)
    segment(light,x-9,y-8-q,x+2,y-2-q,5,3.2)
    segment(skin,x-12,y+7,x+1,y+2+q,5.5,3.6)
    for i in range(3):
        segment(skin,x-25-i*4,y+6+i*3,x-15-i*4,y+14+i*3,4,3.5)
        oval('bd6e60',x-15-i*4,y+14+i*3,1.05,1.75)
def panelA():
    pick=E(6.25,8.45)
    ox=303+min(t,6.25)*8
    oy=516+1.36*sin(min(t,6.25)*4)
    x=mix(ox,200,pick)+20*sin(pi*pick)
    y=mix(oy,335,pick)
    tilt=(1-pick)*.062*sin(t*4+.4)+.18*sin(pick*2*pi)
    g=E(8.53,9.23)
    if t<4.7:
        z=10.7*exp(-2.25*E(1.76,4.68))
        q=E(2.35,4.66)
        cam(mix(x,274,q),mix(511,387,q),z)
    elif t<8.92:
        cam(mix(301,x-6,E(5.92,6.95)),mix(487,y-18,E(6.08,7)),2.64-.47*E(6.11,7.5)+1.13*E(8.1,8.9))
    elif t<11.1:cam(236,244,2.66-.42*E(8.92,11.1))
    elif t<13.56:cam(252,471,1.033+.05*E(11.1,13.56))
    else:cam(202,333,4.2+2.33*E(13.56,15))
    bg(True)
    oval('b98b75',245,873,133,12)
    lean=7*window(2.7,4.6,6,8)
    c,l,h=torso(243,True,lean,.145+.14*sin(2*t)*.25-.24*E(9.8,11),.65-1.24*E(7.2,8.2)+.69*E(10,11),1-.71*E(9.65,11.2),E(8.93,10.5),.52*window(3,4,6,7))
    sleeve(c,l,h,(311+lean,282),(340,382),(357,516))
    segment(skin,357,510,361,560,11,7)
    for i in range(2):
        stroke('084366',8,(267+i*133,451),(289+i*93,377,301+i*31,279,306+i*8,263))
        stroke('1789a8',4,(267+i*133,451),(289+i*93,377,301+i*31,279,306+i*8,263))
    sea(x,y,E(6.25,7.38))
    if t>13.55:
        y+=1.65*sin(6.8*(t-13.55))
        tilt+=.125*sin(5.7*(t-13.55))
    boat(x,y,tilt,g)
    if 6.28<t<7.18:
        for i in range(3):
            u=sat((t-6.28-i*.08)/.62)
            oval('e4fdf3',352+i*3+7*u,510+36*u*u-23*u,1.6*sin(pi*u))
    hx,hy=tween((0,184,531),(4,185,534),(4.86,247,489),(5.6,331,484),(6.25,351,495))
    lift=E(5.6,6.25)
    hx=mix(hx,x-2,lift);hy=mix(hy,y-21,lift)
    drop=E(8.9,10.33);hx=mix(hx,176,drop);hy=mix(hy,557,drop)
    ax,ay=tween((0,148,414),(4,148,414),(5.6,186,426),(6.38,185,424),(8.48,103,387),(10.4,145,412))
    sleeve(c,l,h,(176+lean,280),(ax,ay),(hx-35,hy+14))
    if t>10.31 or t<4.04:
        hand(hx-35,hy+33,'loose',1)
    else:grip(hx,hy,5*(1-window(5.78,6.24,8.66,9.24)))
    shine(x+5,y-9,13*(window(9.11,9.36,9.36,9.82)+window(14,14.22,14.22,14.59)))
    if t>13.5:
        for i in range(2):
            k=E(13.6+i*.21,14.8+i*.16)
            stroke('c38642',1.38,(x-3-k*20,y+9+i*4),(x+5,y+12+i*4,x+6,y+6+i*4,x+18*k,y+8+i*4))
def bag(x,y,q):
    def p(a,b):return x+a*cos(q)-b*sin(q),y+a*sin(q)+b*cos(q)
    def ps(*pts):return [p(a,b) for a,b in path(*pts)]
    line('821632',7,*ps((-42,79),(-40,-22,38,-24,43,79)))
    line('ef2931',4,*ps((-42,79),(-40,-22,38,-24,43,79)))
    poly('891029',*ps((-46,67),(44,67),(57,128),(44,140),(-50,138),(-58,127)))
    poly('e52034',*ps((-44,64),(43,64),(43,67,52,111,49,129),(46,141,-45,140,-51,131)))
    poly('ff3433',*ps((-46,64),(42,64),(48,95),(0,114),(-51,94)))
    line('a71533',2,*ps((-51,94),(0,114),(48,95)))
    poly('f9bc5d',p(-10,102),p(9,102),p(9,113),p(-10,113))
    line('fff0ac',1.8,p(-9,102),p(8,102))
    for s in [-1,1]:
        oval('ffbf61',*p(s*41,71),4)
def hand(x,y,mode,s):
    if mode=='hold':
        segment(skin,x-9*s,y-5,x+6*s,y-4,10,9)
        for i in range(4):segment(light,x+(6*i-10)*s,y-6,x+(6*i-10)*s,y+6,3.5,3)
        segment(skin,x+8*s,y-11,x+13*s,y-1,5,4)
        return
    if mode=='up':
        segment(skin,x-14*s,y+1,x+9*s,y,7,7)
        for i in range(4):segment(light,x+6*s,y+3-i,x+(21+i)*s,y-1-i*3,3.2,2.5)
        segment(skin,x-9*s,y-1,x+1*s,y-13,4,3)
        return
    segment(skin,x,y-10,x+s*2,y+9,9,7)
    for i in range(4):segment(skin,x+(5*i-7)*s,y+3,x+(6*i-7)*s,y+25-i*2,3.5,2.3)
def Bpose(sh):
    global shade
    shade='613449' if sh else None
    x=412 if sh else 120
    give=window(6.0,7.37,8.45,9.56)
    h=window(9.99,10.91,11.65,12.45)
    sway=sin(2.65*t)*7*(1-E(2.5,3.9))
    if sh:
        sway+=-13*give+9*E(5,6)-14*h
    else:sway+=13*give+9*E(4.23,5.25)-12*E(11.7,12.56)
    look=E(2.18,3.17)
    ang=-.08+.16*sin(3*t)*(1-E(1.9,2.58))+.23*window(4.46,5.1,6.9,8.8)-.21*E(11.8,12.7)+.19*sin((t-12.8)*5)*window(12.2,12.7,14.4,15)*(-1 if sh else 1)
    c,l,d=torso(x,False,sway,ang,look,.35+.65*window(4.1,4.78,5.12,6.27),.43*(1-E(3.52,4.29))+.98*E(11.84,13.2),window(4.32,4.97,5.92,6.49)+.43*window(11.47,11.91,12,12.31))
    # The first accent is mirrored, down to the wrist. The wall diverges first.
    u,v=tween((0,-84,391),(.56,-82,180),(1.21,-72,179),(2,-89,365),(2.5,-76,449))
    a,b=tween((0,-109,363),(.6,-132,301),(1.2,-122,302),(2.24,-103,392))
    if sh:
        # Her shadow reaches back with its left hand.
        u,v=tween((0,-84,391),(.56,-82,180),(1.21,-72,179),(2,-89,365),(2.5,-76,449),(2.92,-88,334),(3.86,-146,360),(4.17,-146,360),(4.82,-97,264),(5.46,-64,301),(6.3,-104,283),(7.22,-77,312),(8.4,-66,292),(9.19,-102,321),(10.08,-77,325),(11.27,-133,388),(11.58,-133,388),(12.06,-90,242),(12.76,-95,268),(13.5,-67,290),(14.22,-92,254),(15,-74,283))
        a,b=tween((0,-109,363),(.6,-132,301),(1.2,-122,302),(2.24,-103,392),(3.8,-74,436),(4.85,-83,385),(6,-90,407),(10.4,-83,405),(11.4,-62,430),(12.2,-90,369),(15,-91,368))
    else:
        u+=43*E(5.28,6.19);v-=34*E(5.28,6.19);a-=17*E(5.21,6.23)
    mode='hold' if sh and t>=3.91 else ('up' if sh and 2.68<t<3.91 else 'loose')
    hx=x+u
    sleeve(c,l,d,(x-66+sway,280),(x+a,b),(hx+(15 if sh and t>2.64 else 0),v-(2 if sh and t>2.64 else 18)))
    hand(hx,v,mode,-1)
    # Real right hand carries the bag. Later she opens her palm.
    rx,ry=tween((0,82,409),(.74,92,387),(1.48,81,415),(2.39,132,363),(4.19,132,363),(4.8,121,392),(5.56,99,446),(6.6,136,387),(7.3,136,378),(8.8,128,413),(9.33,134,390),(10.18,134,422),(11.62,137,411),(12.22,139,366),(12.9,97,426),(13.6,69,435),(15,71,434))
    if sh and t>2.6:
        rx,ry=tween((2.6,132,363),(3.7,85,427),(5,56,433),(9.4,56,430),(11.94,67,405),(12.62,73,190),(13.4,67,171),(15,74,184))
    e=E(12,12.64) if sh else 0
    elbow=(x+90+26*e+18*E(12.22,13.6),mix(381,307,e))
    m=('loose' if sh and t>=2.6 else 'hold' if t<4.22 else 'loose' if t<6.05 or t>12.69 else 'up')
    sleeve(c,l,d,(x+66+sway,282),elbow,(x+rx-(19 if m=='up' else 14 if m=='hold' else 4),ry-(3 if m=='up' else 8 if m=='hold' else 15)))
    hand(x+rx,ry,m,1)
    shade=None
    return (hx,v) if sh else (x+rx,ry)
def panelB():
    global shade
    if t<2.8:cam(241,434,.98+.11*E(1.2,2.8))
    elif t<4.54:cam(267,369,2.26+.23*E(2.81,4.5))
    elif t<6.22:cam(263,284,1.31)
    elif t<9.6:cam(267,421,.986+.085*E(7.48,9.6))
    elif t<12.13:cam(284,378,1.84+.12*E(10.45,11.6))
    else:cam(262,399,1.04+.055*E(12.98,14.9))
    bg(False)
    oval('733447',170,872,105,11)
    poly('733447',(87,862),(294,845),(468,845),(222,876))
    sx,sy=Bpose(True)
    if t<2.8:
        shade='613449'
        rx,ry=tween((0,82,409),(.74,92,387),(1.48,81,415),(2.39,132,363))
        bag(412+rx,ry,.2*sin(t*5)*(1-E(1.32,2.37)))
        shade=None
    hx,hy=Bpose(False)
    if t<4.18:
        bag(hx,hy,.2*sin(t*5)*(1-E(1.32,2.37)))
        hand(hx,hy,'hold',1)
    else:
        a=.48*sin(6*(t-4.18))*exp(-1.62*(t-4.18))-.3*window(8.48,9.1,9.3,10)+.47*window(11.63,11.99,12,12.48)-.17*window(12.39,12.67,12.69,13.36)
        bag(sx,sy,a)
        shade='452338'
        hand(sx,sy,'hold',-1)
        shade=None
        shine(sx+9,sy+107,13*window(13.05,13.32,13.33,13.71))
def render(k,n):
    global t
    t=n/F
    if k=='A':panelA()
    else:panelB()
    p=im.resize((W,H),Image.Resampling.LANCZOS)
    return Image.fromarray(np.clip(np.asarray(p)+grain,0,255).astype('uint8'))
grain=np.random.default_rng(184).normal(0,2.7,(H,W,1)).astype(np.int16)
if __name__=='__main__':
    d=Path(sys.argv[1]);d.mkdir(exist_ok=True,parents=True)
    for k in 'AB':
        tests=([.25,1.7,2.94,4.51,5.55,6.31,7.55,8.58,9.51,10.77,12,14.41] if k=='A' else [.15,.91,2.5,3.4,4.05,4.96,6.79,8.55,10.1,11.53,12.59,14.12])
        sheet=Image.new('RGB',(4*198,3*352))
        for i,u in enumerate(tests):
            p=render(k,int(u*24))
            sheet.paste(p.resize((198,352)),(i%4*198,i//4*352))
        sheet.save(d/(k+'.jpg'),quality=92)
        if 'test' in sys.argv:continue
        writer=sp.Popen([os.environ.get('FFMPEG','ffmpeg'),'-v','error','-y','-f','rawvideo','-s','540x960','-pix_fmt','rgb24','-r','24','-i','-','-an','-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',str(d/('Mira_18'+k+'_R1.mp4'))],stdin=sp.PIPE)
        for n in range(360):writer.stdin.write(render(k,n).tobytes())
        writer.stdin.close()
        if writer.wait():raise RuntimeError(k)
