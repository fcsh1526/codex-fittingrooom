"""Mira 14A/B. Silent, original timing boards. Python 3.10+, Pillow and FFmpeg."""
from pathlib import Path
import math, os, subprocess as sp, sys
from PIL import Image, ImageDraw
sin,cos,pi=math.sin,math.cos,math.pi
def e(a,b):
    s=max(0,min(1,(t-a)/(b-a)))
    return s*s*(3-2*s)
def pulse(a,b,c,d):return e(a,b)-e(c,d)
def frame(k,i):
    global t
    t=i/24
    A=k=='A'
    if A:
        gap=.34*pulse(.4,1.17,1.89,2.35)+pulse(2.46,3.62,10.53,11.64)+.32*e(11.96,12.7)
        bow=pulse(6.35,7.42,7.94,8.87)
        x=180
        z=6.25-4.07*e(2.5,4.5)-1.04*e(4.65,6.15)+3.91*e(10.48,12.58)
        cx=180+3*sin(t*1.5)
        cy=148+158*e(2.55,6.1)-158*e(10.5,12.57)
    else:
        x=111
        bow=pulse(6.5,8.3,11.45,13.46)
        gap=0
        z=4.5-1.9*e(1.75,3.26)-1.46*e(3.3,5.1)+1.12*e(6.5,8.83)-1.09*e(11.3,13.85)
        cx=172+64*pulse(1.9,3.4,3.8,5.2)+39*pulse(6.2,8.5,11,13)
        cy=344-43*e(2.34,4.67)-47*pulse(6.5,8.54,11.24,13.75)+2*sin(t*2)
    f=2*z
    im=Image.new('RGB',(720,1280),'#e9d6b4')
    d=ImageDraw.Draw(im)
    def p(x,y):return round(360+(x-cx)*f),round(640+(y-cy)*f)
    def poly(c,*xy):d.polygon([p(*q) for q in xy],c)
    def box(c,x,y,w,h,r=0):d.rounded_rectangle([p(x,y),p(x+w,y+h)],round(r*f),c)
    def oval(c,x,y,w,h):d.ellipse([p(x-w,y-h),p(x+w,y+h)],c)
    def line(c,w,*xy):d.line([p(*q) for q in xy],fill=c,width=max(1,round(f*w)),joint='curve')
    def stroke(c,w,*xy):
        line(c,w,*xy)
        for u,v in xy:oval(c,u,v,w/2,w/2)
    ink='#24202a'; teal='#20464a'; gold='#eeb96a';skin='#f4bb93';red='#b31630';hi='#de3540';lo='#78112b';cream='#fff1d3'
    # Tall arched shop windows and a single pool of honey-coloured light.
    box(teal,-90,-120,540,880)
    for j in (-178,12,202,392):
        oval('#97ada0',j+75,104,74,89)
        box('#97ada0',j+1,104,148,333)
        for u in range(4):
            v=350-56*((j+u*47)%7)
            box('#638981',j+1+u*37,v,37,439-v)
            for r in range(3):box('#edc485',j+10+u*37,v+12+r*23,6,10)
        line(teal,5,(j+75,16),(j+75,430))
        line(teal,5,(j,181),(j+150,181))
        for u in range(12):
            oval(cream,j+6+u*12,61+26*sin(u*pi/11),2.5,2.5)
    box('#102f35',-100,419,550,95)
    box(gold,-100,421,550,3)
    box('#b48263',-100,505,600,260)
    poly('#d6a878',(-100,640),(151,505),(370,505),(171,680))
    for j in range(-4,6):line('#95684f',1,(180+60*j,505),(180+j*118,700))
    for y in (530,586,675):line('#95684f',1,(-100,y),(460,y))
    oval('#714845',x,558,83,12)
    if not A:
        for h in (230,308):line('#362934',11,(h,377),(h+(h-270)*.36,550))
        box('#764130',198,366,142,24,8)
        box('#d88d56',195,362,148,15,6)
    sway=sin(t*2.8)*2
    X=x+(.5 if A else 1)*sway+(0 if A else 69)*bow
    Y=142+(37 if A else 82)*bow+1.6*sin(t*3)
    if A:X+=14*(pulse(.53,1.3,1.7,2.4)+e(11.85,12.7))
    for s in (-1,1):
        u=x+s*22
        stroke(ink,23,(u,407),(u+s*3,540))
        oval('#171824',u+s*9,545,22,10)
        line(gold,2,(u-13,540),(u+12,540))
    # Double-breasted coat, with a mild flare on the bow.
    for s in (-1,1):
        poly('#291f28',(X,Y+38),(X+s*43,Y+56),(x+s*45,321),(x+s*(74+10*bow),476),(x,479))
    oval('#35262a',X,Y-1,42,54)
    box('#38262a',X-41,Y,82,72,22)
    stroke(skin,29,(X,Y+24),(X,Y+73))
    poly(cream,(X-24,Y+51),(X+25,Y+51),(x,322))
    for s in (-1,1):
        poly('#51414a',(X+s*19,Y+42),(X+s*45,Y+64),(X+s*29,Y+74),(X+s*44,Y+84),(x,326))
        for h in (0,36,72):oval(gold,x+s*16,337+h,3,3)
    def head():
        oval(skin,X,Y,33,42)
        oval('#39272c',X-6,Y-34,36,16)
        poly('#39272c',(X-35,Y-36),(X+19,Y-36),(X-39,Y-1))
        smile=pulse(3.15,4.27,10.46,11.26)+e(12.39,13)
        for s in (-1,1):
            oval(gold,X+s*34,Y+14,3,5)
            oval('#ed967c',X+20*s,Y+12,7,3.2)
            u=X+s*14;v=Y+1+bow*7
            line('#512c29',1.6,(u-6,v-10),(u+1,v-12),(u+6,v-11))
            closed=(A and (bow>.65 or (s<0 and 12.92<t<13.32))) or (not A and .94<bow) or (4.85<t<5.02)
            if closed:line(ink,1.7,(u-5,v),(u,v+2),(u+5,v))
            else:
                oval(cream,u,v,6,3.8)
                q=u+(0 if A else 2.6)
                oval(ink,q,v+(0 if A else 1),3.7,3.7)
                oval(cream,q-1,v-1,1,1)
                line(ink,1.4,(u-6,v),(u-1,v-3.6),(u+6,v-1))
        line('#bc735a',1.1,(X,Y+5),(X-2,Y+12),(X+1,Y+12))
        line('#98213c',2.3,(X-5-smile*4,Y+22-3*smile),(X,Y+23+smile),(X+5+4*smile,Y+22-3*smile))
    def arm(s,u,v):
        elbow=((X+39*s+u)*.5+s*15,(Y+60+v)*.5+27)
        stroke('#372b37',26,(X+s*37,Y+66),elbow,(u,v))
        oval(skin,u,v,11,14)
    def wool(ax,ay,bx,by,width,spin):
        # Symmetric woven edges and individually swinging fringe.
        def at(j,r):
            return (ax+(bx-ax)*r+j*width+sin(r*2*pi+t*3)*2*r,ay+(by-ay)*r)
        for j in range(16):
            w=j/16-.5
            pts=[at(w,h/10) for h in range(11)]+[at(w+.066,h/10) for h in range(10,-1,-1)]
            poly([red,red,'#c91b35',hi,'#ca2138',red,red,'#a31331'][j%8],*pts)
            u,v=at(w,1)
            line(red if j%3 else hi,1.9,(u,v),(u+spin,v+15+2*sin(t*4+j)))
        for r in (.916,.945):line('#f8a570',1.7,at(-.5,r),at(.5,r))
    if A:
        for s in (-1,1):
            w=x+s*(31+62*gap)
            h=Y-48+118*gap
            stroke(lo,36,(x,Y+54),(x+s*47,Y+63),(w,h+15))
            stroke(red,22,(x,Y+47),(x+s*45,Y+56),(w,h+9))
        head()
        stroke(red,23,(X-27,Y+49),(X,Y+56),(X+27,Y+49))
        for s in (-1,1):
            u=X+s*(31+62*gap)-(X-x)*(1-gap)
            v=Y-48+118*gap
            arm(s,u+s*11,v+21)
            wool(u,v,u+s*(15*gap+sin(t*3)*3),v+216,72,s*4*sin(t*3))
            oval(skin,u+s*32,v+23,6,12)
    else:
        arm(-1,x-52,320)
        arm(1, X+34,Y+96)
        head()
        stroke(lo,31,(X-27,Y+49),(X,Y+59),(X+30,Y+48))
        stroke(red,25,(X-27,Y+46),(X,Y+55),(X+30,Y+44))
        reach=pulse(.51,1.06,1.3,1.85)+pulse(2.16,2.67,5.7,6.43)+e(12,12.6)
        tip=167+5*sin(t*3)+24*pulse(2.7,3.25,5.7,6.27)
        wool(X+16,Y+55,tip-21*bow,338+76*bow+6*sin(t*2),39,6*sin(t*4))
        # A white paw, then a look between two faces.
        a=271-22*bow+2*sin(3*t);b=265-8*bow+sin(3*t)
        stroke(ink,14,(291,350),(323,331),(335+6*sin(t*4),300),(329+8*sin(t*4),287))
        oval(ink,271,328,41,37)
        oval(cream,258,322,19,27)
        oval(cream,281,356,15,7)
        paw=241+(tip-241)*reach
        stroke(ink,16,(254,314),(paw,346-4*reach))
        oval(cream,paw,345-4*reach,14,9)
        for s in (-1,1):
            poly(ink,(a+s*35,b-5),(a+s*32,b-43),(a+s*6,b-21))
            poly('#d87770',(a+s*28,b-8),(a+s*29,b-34),(a+s*13,b-19))
        oval(ink,a,b,36,29)
        for s in (-1,1):
            if bow>.92:line(cream,1.6,(a+s*14-6,b),(a+s*14,b+2),(a+s*14+6,b))
            else:
                oval('#b6c986',a+s*14,b,6,6)
                oval(ink,a+s*14-2,b,2.5,5)
            oval(cream,a-3+s*5,b+12,8,6)
            for j in (-1,1):line(cream,.85,(a+11*s,b+12),(a+44*s,b+12+5*j))
        oval('#df7365',a-3,b+8,3,2)
    return im.resize((540,960),Image.Resampling.LANCZOS)
if __name__=='__main__':
    path=Path(sys.argv[1]);path.mkdir(exist_ok=True,parents=True)
    for k in 'AB':
        sheet=Image.new('RGB',(9*144,256))
        for j,i in enumerate([0,31,62,95,132,183,228,275,315]):
            sheet.paste(frame(k,i).resize((144,256)),(j*144,0))
        sheet.save(path/('check'+k+'.jpg'),quality=94)
        if '--movies' not in sys.argv:continue
        out=path/('14'+k+'.mp4')
        if out.exists():raise FileExistsError(out)
        enc=sp.Popen([os.getenv('FFMPEG','ffmpeg'),'-v','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s','540x960','-r','24','-i','pipe:0','-an','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','faststart',str(out)],stdin=sp.PIPE)
        for i in range(336):enc.stdin.write(frame(k,i).tobytes())
        enc.stdin.close()
        if enc.wait():raise SystemExit('Encode failed')
