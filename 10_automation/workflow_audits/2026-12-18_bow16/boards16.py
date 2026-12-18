"""Original Mira 16 blocking study. Python+Pillow, FFmpeg on PATH or FFMPEG."""
import os,sys,random,subprocess as sp
REVEAL='--reveal' in sys.argv
from pathlib import Path
from math import cos,sin,pi
from PIL import Image,ImageDraw

I='#181523'; V='#393148'; P='#fff5df'; F='#f2d9b8'; J='#103c3e'; G='#dfa560'
skin='#efab82'; blush='#c56d56'; hair='#30202a'; shine='#5d3940'
def e(t,a,b):
    u=min(1,max(0,(t-a)/(b-a)))
    return u*u*(3-2*u)
def mix(x,y,f):return x+(y-x)*f
def xy(x,y):return (round(X+x*S),round(Y+y*S))
def poly(c,*pts):D.polygon([xy(*p) for p in pts],fill=c)
def oval(c,x,y,a,b):D.ellipse([xy(x-a,y-b),xy(x+a,y+b)],fill=c)
def box(c,x,y,w,h):D.rectangle([xy(x,y),xy(x+w,y+h)],fill=c)
def line(c,w,*pts):
    D.line([xy(*p) for p in pts],fill=c,width=max(1,round(S*w)),joint='curve')
def stem(c,w,*pts):
    line(c,w,*pts)
    for x,y in pts:oval(c,x,y,w/2,w/2)
def star(x,y,r,c=P):
    poly(c,(x,y-r),(x+r*.19,y-r*.18),(x+r*.7,y),(x+r*.19,y+r*.16),(x,y+r),(x-r*.19,y+r*.16),(x-r*.7,y),(x-r*.19,y-r*.16))
def room(t):
    rng=random.Random(772)
    box('#6e2330',-400,-330,1200,1130)
    for x in [-77,180,437]:
        for w,c in [(125,'#401b2b'),(120,G),(118,'#944e38'),(110,'#fabd71'),(106,'#113739'),(101,'#285156')]:
            oval(c,x,169,w,w*1.5);box(c,x-w,169,2*w,330)
        for j in range(70):
            a=x+rng.uniform(-92,92)
            b=120+((rng.random()*372+t*(10+j%13))%372)
            oval('#a3bfaf',a+4*sin(t+j),b,1+(j%2)*.45,1+(j%2)*.45)
        for z in [-55,55]:box(J,x+z,82,5,417)
        box(J,x-104,185,208,6)
        for z in [-126,126]:
            box('#471926',x+z-8,-120,16,650)
            box(G,x+z-4,-120,2,650)
        for j in range(19):
            a=pi*j/18
            oval('#ffdd90',x+115*cos(a),171-172*sin(a),2,2.3)
    box('#401b2b',-420,493,1200,240)
    box(G,-420,493,1200,3)
    box('#80323a',-420,517,1200,240)
    for j in range(7):line('#a55444',1,(-400,520+j*j*6),(740,520+j*j*6))
    for x,y,h in [(331,491,384),(-30,497,288)]:
        star(x,y-h,25,'#f5c87a')
        for j in range(6):
            b=y-h+14+j*h*.13;w=33+j*16
            poly(J,(x,b),(x-w,b+99),(x+w,b+99))
            for n in range(14):
                a=x+rng.uniform(-w*.86,w*.86)
                v=b+93-14*((a-x)/w)**2
                oval(rng.choice([G,'#be5143','#ffd88e','#8f392f']),a,v,4.5,4.5)
                if n%3==0:star(a,v,4+2*sin(3*t+j+n))
    for x,w,h,c in [(17,65,59,'#a43a38'),(72,53,43,'#f2c386'),(317,77,70,'#13373c'),(358,45,47,'#c74c43')]:
        box(c,x-w/2,521-h,w,h);box(G,x-5,521-h,10,h);box(G,x-w/2,530-h,w,4)
        bow(x,518-h,.34,0,False)

def bow(x,y,k,wave,tails=True):
    global X,Y,S
    save=X,Y,S
    X,Y=xy(x,y);S*=k
    for d in (-1,1):
        def p(c,*pts):poly(c,*[(a*d,b) for a,b in pts])
        if tails:
            a=29+wave*d;b=83+8*d-abs(wave)*.26
            p('#100f1c',(2,1),(19,2),(a+6,45),(a+18,b-6),(a+4,b-10),(a-6,b),(a-10,55),(1,14))
            p(V,(10,7),(13,7),(a,48),(a+10,b-12),(a+4,b-16),(a-6,48))
        p('#100f1c',(0,-6),(31,-20),(47,-22),(51,-18),(53,3),(49,18),(40,21),(12,11),(0,7))
        p('#302939',(8,-6),(33,-18),(46,-20),(48,-16),(40,-13),(26,-11))
        p('#514357',(8,-3),(25,-7),(44,-5),(28,-4),(13,0))
        p(V,(11,4),(40,13),(48,11),(44,16),(38,17))
    box('#0d0d19',-9,-10,18,22);oval(V,-1,0,8,11);oval('#53475d',-4,-4,2,5)
    X,Y,S=save

def face(x,y,a,smile,blink,look):
    c=cos(a);s=sin(a)
    oval(hair,x,y-3,34,38)
    box(hair,x-34,y-5,68,32)
    oval(hair,x,y+24,34,10)
    for i in [-1,1]:
        line(shine,1.4,(x+16*i,y-33),(x+27*i,y-20),(x+31*i,y+9),(x+28*i,y+26))
    if c<-.32:
        line(shine,3,(x-19,y-20),(x-7,y-25),(x+8,y-25))
        return
    u=x+s*10
    oval(skin,u,y+1,25-6*abs(s),31)
    poly(skin,(u+8*s,y-12),(u+s*23,y+5),(u+10*s,y+9))
    for d in (-1,1):
        if d*s>.82:continue
        v=u+d*(10-2*abs(s))+s*10
        oval('#e79675',v,y+10,5,2)
        line(hair,1.6,(v-5,y-7-look*2),(v+1,y-9-look*3),(v+5,y-8-look*2))
        if blink>.45:line(I,1.5,(v-4,y+2),(v,y+3),(v+4,y+1))
        else:
            oval(P,v,y+1,4.1,2.6);oval(I,v+look*1.5,y+1,2.4,3)
            line(I,1.4,(v-4,y),(v,y-1.7),(v+5,y-.6))
    v=u+s*12
    line(blush,1.1,(v-2,y+10),(v+1,y+11),(v+2,y+10))
    poly('#aa3440',(v-5-smile*3,y+17-smile*3),(v,y+17),(v+5+smile*3,y+17-smile*3),(v+2,y+20+smile),(v-3,y+20))
    if smile>.65:line(P,1.4,(v-4,y+17),(v,y+18),(v+4,y+17))
    q=-1 if s>=0 else 1
    poly(hair,(x-29*q,y-13),(x+q*6,y-33),(x+q*33,y-20),(x+q*34,y+21),(x+q*25,y+28),(x+q*21,y-4),(x-q*9,y-21))
    line(shine,2,(x-q*8,y-28),(x+q*12,y-25),(x+q*25,y-13))
    oval(G,x+q*23,y+10,3.7,4);oval(P,x+q*23,y+16,3,4)
def gift(x,y,k):
    global X,Y,S
    save=X,Y,S;X,Y=xy(x,y);S*=k
    box('#9f5b43',-40,-28,81,60);box(F,-39,-28,78,58);box(I,-7,-27,14,57)
    box('#ce976c',-39,-22,78,10);box(P,-42,-30,84,14);box(I,-7,-30,14,14)
    bow(0,-31,.53,0,False)
    X,Y,S=save

def woman(t,a,head,turn,offer,lift,flare,dip,smile,look,wind,ball):
    take=e(t,12.08,13.58) if not ball else 0
    c=cos(a);s=sin(a)
    waist=29*dip
    for d in (-1,1):
        f=d*19*c+7*s
        if ball and d==-1:f-=flare*48
        h=258-(flare*32 if ball and d<0 else 0)
        stem(blush if d==-1 else skin,12,(d*13*c,165),(f,h))
        poly(I,(f-7,h-4),(f+5,h-1),(f+15*d*c+6*s,h+5),(f+17*d*c+6*s,h+9),(f-7,h+9))
        line(I,2,(f-6,h-1),(f-6,h+10))
    global X,Y,S
    save=X,Y,S
    X,Y=xy(0,waist)
    W=102+flare*53+dip*16
    def hem(q):return 189-dip*15-30*flare+7*cos(11*q+2*a)+6*cos(q*pi)-q*q*13
    def point(q):return (q*W+wind*5,hem(q))
    for j in range(24):
        r=j/12-1
        z=r+1/12
        tint=cos(r*15+a*2)
        col=('#d3a68a' if tint<-.7 else '#eac7a4' if tint<-.1 else F if tint<.53 else P)
        poly(col,(r*31,-3),(r*W*.59,76),point(r),point(z),(z*W*.59,76),(z*31,-3))
    line('#c89164',1,*[point(j/24) for j in range(-24,25)])
    line(P,3,*[(x,y-4) for x,y in [point(j/24) for j in range(-24,25)]])
    w=31-9*abs(s)
    dx=9*dip
    stem(skin,21,(dx,-115),(dx,-88))
    poly(F,(-w,4),(-w-12+dx,-73),(dx-31,-93),(dx+30,-93),(dx+w+12,-73),(w,4))
    poly(P,(-w+5,3),(-w-7+dx,-76),(dx-27,-93),(dx+20,-93),(dx+w+4,-72),(w-6,3))
    poly(skin,(dx-20,-93),(dx+20,-93),(dx,-72 if c>0 else -86))
    line(G,1,(dx-20,-92),(dx,-70 if c>0 else -85),(dx+20,-92))
    box(I,-w-2,-8,w*2+4,17);line(V,2,(-w,-6),(w,-6))
    gx=66*s+offer*50;gy=-20-22*offer;gk=.81+offer*.43
    def arm(d):
        start=(dx+d*(w+2)*c,-80)
        ex=d*(w+20)*c+19*s
        ey=-29
        hx=35*d*c+50*s;hy=22
        if ball:
            side=1 if d>0 else -1
            ex=(68+18*flare)*side*c+side*18*s
            ey=-40-15*flare
            hx=(105+12*flare)*side*c+side*29*s;hy=-18-44*flare
            if d>0:
                ex=mix(ex,42*c+27*s,-0+lift);ey=mix(ey,-144,lift)
                hx=mix(hx,6,lift);hy=mix(hy,-197,lift)
            hx=mix(hx,side*81,dip);hy=mix(hy,64,dip)
        elif turn:
            ex+=offer*28;ey-=13*offer
            hx=mix(hx,gx+d*29*gk-take*22,turn);hy=mix(hy,gy+29*gk+38*take,turn)
        stem('#cea083',20,start,(ex,ey))
        stem(P,18,start,(ex,ey))
        if not ball and c<-.55:
            stem(F,14,(ex,ey),(ex*.9,ey+9))
            return
        stem(F,14,(ex,ey),(hx,hy))
        oval(skin,hx,hy,8,8);stem(skin,6,(hx,hy),(hx+5*d*c,hy+(4 if not lift else -5)))
    if not ball and t<4:
        line(F,1,(0,-80),(0,-8))
    if s<0 or c<0:arm(1);arm(-1)
    else:arm(-1);arm(1)
    if c<.25:
        bow(-s*35,0,max(.13,min(1,.25-c)),wind*12)
    if c>0:oval(G,0,0,6,6);oval(I,0,0,3,3)
    face(dx+dip*11,-131+dip*17,head,smile,max(0,cos(7*t))**80,look)
    if ball and lift>.65 and c>0:arm(1)
    if not ball and turn>0:
        gift(gx+take*62,gy-take*16,gk*turn)
        for d in (-1,1):
            stem(skin,8,(gx+d*34*gk-take*22,gy+28*gk+38*take),(gx+d*17*gk-take*22,gy+29*gk+38*take))
    X,Y,S=save

def reach(x,y,grab):
    # The hand opens as the present approaches.
    stem('#0d292f',43,(x+154,y+22),(x+79,y+3))
    stem('#225554',33,(x+145,y+16),(x+79,y+1))
    stem('#f6d699',5,(x+65,y-15),(x+60,y+18))
    stem(skin,29,(x+56,y+2),(x+32,y))
    for j in range(3):
        stem(skin,7,(x+37,y+8-j*6),(x+20+j*2,y+11-j*8),(x+13-j*3,y+10-j*7))
    stem(skin,8,(x+34,y-9),(x+14,y-15-grab*3),(x,y-6-grab*10))
    stem('#d28b67',9,(x+39,y+12),(x+18,y+19+grab*4),(x+2,y+7+grab*12))
    stem(skin,7,(x+39,y+10),(x+18,y+17+grab*4),(x+2,y+6+grab*12))
    oval('#922b38',x+3,y-8-grab*10,3,2)
def present(t):
    pull=e(t,1.46,2.06)-e(t,2.06,2.62)
    shift=e(t,2.08,2.91)
    turn=e(t,6.0,8.32)
    offer=e(t,9.06,10.85)
    z=5.68-.33*e(t,0,1.49)-4.36*e(t,1.95,4.95)+.47*e(t,4.95,6.16)-.5*e(t,6.22,8.47)+.56*e(t,8.67,11.2)
    x=183-44*shift+13*turn+7*pull
    camera(183+27*e(t,0,1.49)+6*pull-58*e(t,2.1,5)+39*offer+16*e(t,12.08,13.58),301-42*e(t,2.5,5.95)+61*e(t,6,8.3)-90*e(t,8.5,11.5),z)
    room(t)
    oval('#582232',x,570,93,10)
    a=pi*(1-turn)
    global X,Y,S
    save=X,Y,S;X,Y=xy(x,301)
    wind=pull*1.15-shift*1.25*(1-e(t,2.7,3.7))+sin(turn*pi)
    head=pi-1.86*e(t,3.44,4.53)-.94*turn+.25*e(t,11.54,12.22)
    woman(t,a,head,e(turn,.18,.58),offer,0,sin(pi*turn)*.8,.24*sin(pi*e(t,11.81,12.72)),e(t,4.88,5.79),1,wind,False)
    X,Y,S=save
    if t<6:
        reach(283-63*e(t,.06,1.5)+9*pull+156*e(t,2.27,3.8),298-6*pull+3*shift,e(t,2.1,2.49)+1-e(t,.8,1.57))
    if t>8:
        take=e(t,12.08,13.58)
        reach(411-167*e(t,9.85,11.97)+62*take,269-9*e(t,10,12)-16*take,1-e(t,11.67,12.27)*.49)

def pedestal(t):
    oval('#461628',170,594,156,28)
    for y,h,r,c in [(575,7,146,'#9d5938'),(565,9,152,G),(475,86,144,J),(470,11,153,'#ae6442'),(464,7,155,'#f8c071')]:
        oval(c,170,y+h,r,29);box(c,170-r,y,r*2,h);oval(c,170,y,r,29)
    oval('#822338',170,463,147,25);oval('#b44848',170,461,131,21)
    for j in range(17):
        u=pi*j/16
        x=170+138*cos(u)
        star(x,519+29*sin(u),5 if j%2 else 10,G)
        oval('#fce0a0',x,544+29*sin(u),2,2)
    oval('#502232',170,546,28,27);oval(G,170,543,23,23);oval('#582a2c',170,543,20,20)
    key=pi*4*e(t,-1,3.32)
    for d in [-1,1]:
        a=170+d*17*cos(key);b=543+d*17*sin(key)
        oval('#a76038',a,b+2,15,15);oval('#ffd88c',a,b,15,15);oval('#602b2e',a,b,8,8)
    oval(G,170,543,9,9);oval('#ffe3a4',168,541,5,5)
def finger(x,y,curl):
    # fingertip tucks under, then straightens
    stem('#702038',79,(x+242,y-157),(x+142,y-127))
    stem('#ae3645',67,(x+232,y-163),(x+142,y-127))
    stem(G,7,(x+124,y-164),(x+147,y-91))
    stem(skin,65,(x+111,y-120),(x+67,y-106))
    for j in [3,2,1]:
        a=x+26+14*j;b=y-90+6*j
        stem(blush,23,(a,b-15),(a-7,b+5),(a+9,b+26),(a+31,b+9))
        stem(skin,21,(a,b-16),(a-7,b+4),(a+10,b+23),(a+31,b+9))
    stem(skin,29,(x+67,y-123),(x+23,y-95),(x+2,y-51))
    u=x+2-22*curl;v=y-31-2*curl
    p=x+2+6*curl;q=y-11-7*curl
    stem(skin,22,(x+2,y-51),(u,v),(p,q))
    stem('#932335',10,(mix(u,p,.67)-3,mix(v,q,.67)),(p-3,q+1))
    oval(P,p-4,q-4,1.3,1.3)
    line(blush,1.6,(x-5,y-52),(x+5,y-50))
def dance(t):
    # Key settles, the finger offers a pivot. Pause after the curtsy.
    z=1.37-.43*e(t,.1,2.72)+.38*e(t,3.05,5.64)-.26*e(t,7.45,9.59)+.36*e(t,9.66,11.69)
    cy=396-69*e(t,0,2.66)-85*e(t,3,5.63)+51*e(t,7.48,9.65)-32*e(t,9.68,11.6)
    if REVEAL:
        # Keep platform below frame until the turn is established.
        move=e(t,1.43,3.18)
        z=mix(2.92-.16*e(t,0,1.55),z,move)
        cy=mix(250,cy,move)
    camera(170+15*e(t,3,5),cy,z)
    room(t);pedestal(t)
    global X,Y,S
    save=X,Y,S
    oval('#732238',168,465,68,8)
    X,Y=xy(168,278);S*=.7
    lift=e(t,4.19,5.59)-e(t,9.01,9.92)
    dip=e(t,9.85,10.61)-e(t,10.92,11.72)
    spin=e(t,5.76,9.07)
    a=pi+pi*3*e(t,-.45,3.23)+pi*4*spin
    if REVEAL:a-=1.24*(1-e(t,0,3.23))
    smile=e(t,4.2,5.87)
    look=e(t,3,4.3)
    speed=.68*sin(pi*e(t,-1.6,3.23))+sin(pi*spin)
    woman(t,a,a+(.31*look+.15*e(t,12,13))*max(0,cos(a)),0,0,lift,speed,dip,smile,look,-speed,True)
    X,Y,S=save
    come=1-e(t,3.05,5.46)
    retreat=e(t,9.03,10.01)
    curl=e(t,11.36,12.16)-e(t,12.48,13.47)
    if t>3:
        finger(173+come*231+retreat*85-6*curl,136-come*156+retreat*59+47*curl,curl)
    for start,x,y in [(5.5,172,138),(12.26,223,239)]:
        j=e(t,start,start+.68)
        if 0<j<1:
            for a in [-1,1]:star(x+(11+j*18)*a,y+11*a-j*18,11*sin(pi*j))
def camera(x,y,z):
    global X,Y,S
    S=z*2;X=360-S*x;Y=640-S*y
def frame(k,i):
    global D
    im=Image.new('RGB',(720,1280),'#421e2c')
    D=ImageDraw.Draw(im)
    (present if k=='A' else dance)(i/24)
    return im.resize((540,960),Image.Resampling.LANCZOS)
if __name__=='__main__':
    path=Path(sys.argv[1]);path.mkdir(exist_ok=True,parents=True)
    for k in ('B' if REVEAL else 'AB'):
        sheet=Image.new('RGB',(6*162,576))
        times=[0,.8,1.5,2,2.2,2.4,2.6,2.8,3.2,5.65,10.6,12.23] if REVEAL else [0,1.53,2.35,3.7,4.55,5.65,6.95,7.8,9.2,10.6,12.23,13.84]
        for j,t in enumerate(times):
            sheet.paste(frame(k,round(t*24)).resize((162,288)),(j%6*162,j//6*288))
        name=k+('_R2' if REVEAL else '')
        sheet.save(path/('check'+name+'.jpg'),quality=94)
        if '--movies' not in sys.argv:continue
        out=path/('16'+name+'.mp4')
        if out.exists():raise FileExistsError(out)
        enc=sp.Popen([os.getenv('FFMPEG','ffmpeg'),'-v','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s','540x960','-r','24','-i','pipe:0','-an','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','faststart',str(out)],stdin=sp.PIPE)
        for i in range(336):enc.stdin.write(frame(k,i).tobytes())
        enc.stdin.close()
        if enc.wait():raise SystemExit('Encode failed')
