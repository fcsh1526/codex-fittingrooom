"""Original 13A / 13B illustrated timing tests, no external images. Needs Pillow and FFmpeg."""
from PIL import Image, ImageDraw
from pathlib import Path
import sys,os,subprocess as sp,math as m,random,hashlib
R=Path(__file__).resolve().parents[3]
F=os.environ.get("FFMPEG",str(R/"openmontage/.local/bin/ffmpeg.exe") if (R/"openmontage/.local/bin/ffmpeg.exe").exists() else "ffmpeg")
O=Path(sys.argv[1]) if len(sys.argv)>1 else R/'tmp/mira-dot13'
O.mkdir(exist_ok=True,parents=True)
K=3
sin,cos,pi=m.sin,m.cos,m.pi
def e(a,b,t):
    u=max(0,min(1,(t-a)/(b-a)))
    return (3-2*u)*u*u
def mix(a,b,k):return a+(b-a)*k
def lerp(a,b,k):return tuple(mix(i,j,k) for i,j in zip(a,b))
def point(x,y):return (round((180+(x-X)*Z)*K),round((320+(y-Y)*Z)*K))
def line(col,w,*a):
    d.line([point(*p) for p in a],fill=col,width=max(1,round(w*K*Z)),joint='curve')
def poly(col,*a):d.polygon([point(*p) for p in a],fill=col)
def box(c,x,y,w,h):d.rectangle([point(x,y),point(x+w,y+h)],fill=c)
def oval(c,x,y,w,h=None):
    if h is None:h=w
    d.ellipse([point(x-w,y-h),point(x+w,y+h)],fill=c)
def bez(a,b,c,dd,N=14):
    return [tuple((1-u)**3*A+3*u*(1-u)**2*B+3*u*u*(1-u)*C+u**3*D for A,B,C,D in zip(a,b,c,dd))for u in [i/N for i in range(N+1)]]
def curve(c,w,*a):line(c,w,*bez(*a))
def shape(c,p,*a):
    pts=[p]
    for i in range(0,len(a),3):pts.extend(bez(pts[-1],*a[i:i+3]))
    poly(c,*pts)
def glint(x,y,u):
    if u>0:
        for dx,dy in [(0,1),(1,0)]:
            line('#fffce8',1.55*u,(x-11*u*dx,y-11*u*dy),(x+11*u*dx,y+11*u*dy))
        oval('#fffffa',x,y,3*u)
ink='#211e29';hair='#30212a';gold='#d7a150';iv='#fff2d8'
skin='#f2bc95';shade='#cd7d66';cr='#91223a';berry='#6e142e'
def cafe(t):
    box('#aed4c9',-200,-90,760,800)
    box('#34716a',-40,32,440,485)
    box('#1b5553',-2,46,364,300)
    for i in range(3):
        x=-87+184*i
        box('#90beb0',x,48,169,270)
        box('#75a69a',x,177,169,141)
        poly('#a6cabe',(x,220),(x,170),(x+78,48),(x+112,48))
        poly('#8db4a6',(x+45,292),(x+130,149),(x+130,189),(x+45,332))
        box('#27645e',x,306,169,17)
        box('#e5ba71',x-1,323,171,3)
        box('#2c605b',x,360,169,115)
        box('#427d73',x+5,367,159,106)
        box('#265f5c',x+15,376,139,4)
    for x,y in [(38,161),(309,133)]:
        line('#514d45',1.5,(x,21),(x,y))
        oval('#eac985',x,y,16,16);oval('#fff1bd',x-2,y-2,14,14)
        box('#9b6b38',x-5,y-17,10,6)
    for yy in (337,492):box('#143f40',-25,yy,410,7)
    for i in range(-2,12):
        c='#fff2d6' if i%2 else '#d48765'
        x=i*40
        box(c,x,-88,40,123)
        oval(c,x+20,34,20,15)
        line('#f2d4a6',1,(x,31),(x+40,31))
    for i in range(6):
        y=505+32*i
        for j in range(-5,6):
            a=180+(j-.5)*(75+13*i);b=180+(j-.5)*(88+13*i)
            poly('#eed5b2' if (i+j)%2 else '#d5ab8d',(a,y),(a+75+13*i,y),(b+88+13*i,y+32),(b,y+32))
    for x,sg in [(12,1),(350,-1)]:
        for i in range(7):
            a=(i-3)*.25
            tx=x+sin(a)*58;ty=421-105*cos(a)-i*3
            line('#163c37',2,(x,449),(tx,ty))
            for j in range(3):
                p=lerp((x,449),(tx,ty),.52+.22*j)
                oval(['#194942','#346c4c','#507f4b','#89a95f'][(i+j)%4],p[0]+(-1)**j*6,p[1],9,19)
        poly('#ad5236',(x-30,420),(x+30,420),(x+21,511),(x-21,511))
        box('#d47f54',x-33,418,66,11)
        box('#e89d69',x-23,433,5,72)
    oval('#bb937b',176,551,109,11)
    oval('#886f62',177,550,62,6)
def face(t,lean,angle,gaze,grin,wear):
    cx=180+lean;cy=112+1.4*sin(t*2.4)
    def p(x,y):return (cx+x*cos(angle)-y*sin(angle),cy+x*sin(angle)+y*cos(angle))
    def draw(c,*pts):poly(c,*[p(*a) for a in pts])
    def arc(c,w,*pts):curve(c,w,*[p(*a) for a in pts])
    def o(c,x,y,rx,ry=None):oval(c,*p(x,y),rx,ry)
    wind=1.7*sin(3.5*t)
    shape(hair,p(-36+wind,35),p(-46,-23),p(-28,-50),p(-3,-49),p(36,-51),p(47,-18),p(39+wind,35),p(11,27),p(-8,28),p(-36+wind,35))
    poly(skin,p(-12,23),p(13,23),(192+lean,155),(168+lean,155))
    o(skin,0,0,29,36)
    shape(skin,p(-27,4),p(-27,30),p(-6,38),p(3,37),p(22,34),p(29,17),p(28,3))
    o(skin,29,9,5.5,8);o(shade,30,9,2,4)
    o(skin,-28,10,5,8)
    shape('#39232a',p(-32,15),p(-46,-56),p(25,-55),p(31,-13),p(18,-19),p(13,-25),p(8,-32),p(0,-16),p(-26,-13),p(-32,15))
    arc('#764038',1.7,(-32,-2),(-32,-27),(-6,-28),(4,-41))
    arc('#875247',1,(-36,21),(-38,-16),(-27,-27),(-15,-33))
    arc('#693632',1,(19,-37),(37,-24),(39,3),(35,26))
    blink=min(1,sum(max(0,1-abs(t-k)*13)for k in [1.25,4.2,7.55,11.2,13.2]))
    for s in [-1,1]:
        x=s*12
        o('#ec977d',s*18,14,6.2,2.5)
        arc('#512d2b',1.25,(x-6,-5),(x-3,-8),(x+3,-8),(x+6,-6))
        if blink<.8:
            o('#fff1dc',x,2,5.7,2.9*(1-blink))
            o('#332430',x+gaze[0],2+gaze[1],2.55,2.8*(1-blink))
            o('white',x+gaze[0]-.5,1+gaze[1],.69)
        arc(hair,1.15,(x-6,2),(x-3,-1+blink*5),(x+4,-1+blink*5),(x+6.6,1.2))
    arc(shade,.9,(0,5),(-.3,10),(-3,11),(1,12))
    arc('#a74644',1.95,(-6-grin*2,21-grin*2),(-1,21+grin*4),(3,21+grin*3),(7+grin*2,20-grin*2))
    if grin>.4:arc('#fff5dd',1.3,(-5,21),(-1,23),(3,23),(5,20.5))
    o(gold,30,17,2.2)
    if wear:pearl(*p(30,21),5)
    return p(30,21)
def pearl(x,y,r):
    oval('#ad8977',x,y+.3,r)
    oval('#f6e6cb',x-.25,y-.5,r*.92)
    oval('#fffdf6',x-r*.21,y-r*.28,r*.63)
    oval('#ffffff',x-r*.25,y-r*.42,r*.28)
def shoe(t,k):
    for side,x in [(-1,154),(1,199)]:
        toe=10*k if side==1 else 0
        x+=3*side
        poly(skin,(x-14,410),(x+15,408),(x+8,518),(x+9,532),(x-6,531),(x-7,508))
        poly('#d58c72',(x-14,424),(x-7,508),(x-6,531),(x-3,530),(x-9,430))
        box(ink,x-8,535,6,15)
        shape(ink,(x-9,524),(x-3,533),(x+9,538),(x+14,533-toe),(x+24,529-toe),(x+36,538-toe),(x+31,545-toe),(x+25,552-toe),(x-12,548),(x-9,524))
        line(ink,3,(x-5,532),(x+10,525-toe*.3))
        oval(gold,x+5,527-toe*.3,1.7)
        curve('#665158',1.4,(x+18,535-toe),(x+22,533-toe),(x+26,534-toe),(x+29,537-toe))
def skirt(t,B,lift):
    dark,light=('#edcfaa','#fff0d5')if B else('#202034','#373344')
    col=ink if B else iv
    def at(v,u):
        return (180+u*(36+44*v)+v*3*sin(t*2.7)+v*lift*25,
            260+v*(201-9*u*u)-lift*v*52*max(0,u)**1.9+v*2*sin(5*u+t*2))
    for j in range(10):
        u=-1+j*.2
        poly([dark,light,light][j%3],*[at(v,u) for v in [0,.25,.5,.75,1]],*[at(v,u+.205) for v in [1,.75,.5,.25,0]])
    for j in range(1,10):
        line('#e4c8a1' if B else '#292535',.75,*[at(v,-1+j*.2) for v in [.08,.25,.5,.75,1]])
    for row in range(10 if B else 7):
        v=(row+.48)/(10 if B else 7)
        for i in range(-5 if B else -3,6 if B else 4):
            u=(i+.5*(row%2))*(.18 if B else .28)
            if abs(u)>.92:continue
            x,y=at(v,u)
            if not B and (row,i)==(4,2):
                origin=x,y
                continue
            extra=0 if B or (row,i)!=(5,-2) else e(12.75,13.91,t)*61
            r=3 if B else 6.3
            if extra>5:loose=(x,y+extra,r)
            else:oval(col,x,y+extra,r*(.97-.19*u*u),r)
    line(dark,1.7,*[at(1,j/20)for j in range(-20,21)])
    if 'loose' in locals():pearl(*loose)
    return None if B else origin
def person(t,B):
    admire=e(3.95,5.25,t)-e(10.8,11.6,t) if B else e(2.55,3.5,t)-e(7.6,8.95,t)
    g=e(5.6,6.3,t) if B else e(9.2,10.15,t)
    lift=(e(7.6,8.6,t)-e(10,11.3,t)) if B else 0
    lean=sin(t*2)*1.4+(7*lift if B else 5*admire)
    angle=(-.08*admire+.145*lift) if B else (.16*admire-.15*g)
    shoe(t,(e(6.21,6.6,t)-e(6.65,7.14,t)) if not B else 0)
    origin=skirt(t,B,lift)
    poly(skin,(166+lean,131),(194+lean,131),(196+lean,163),(165+lean,163))
    poly(shade,(166+lean,130),(194+lean,130),(188+lean,154),(167+lean,150))
    shape(cr,(142,263),(154,214),(122+lean,178),(140+lean,165),(147+lean,158),(158+lean,158),(163+lean,153),(169+lean,170),(192+lean,172),(198+lean,153),(209+lean,158),(230+lean,161),(229+lean,174),(225+lean,209),(208,224),(218,263))
    curve(berry,4,(163+lean,154),(171+lean,171),(192+lean,171),(198+lean,154))
    for x in range(-30,33,4):
        curve('#a93749',.55,(180+lean+x,174),(180+lean+x*1.15,202),(180+x*.87,216),(180+x,251))
    box(berry,144,252,72,11)
    line('#b4404f',1.3,(147,254),(215,254))
    for s in (-1,1):
        gesture=(e(9.95,10.85,t)-e(11.9,12.86,t)) if not B and s==1 else 0
        sh=(180+s*39+lean,177)
        el=(180+s*(50+8*lift+24*gesture),238-22*gesture)
        hand=lerp((180+s*(51+(2 if s==1 else -6)*lift),304-7*lift),(219,141),gesture)
        wr=lerp(el,hand,.82)
        line(berry,24,sh,el,wr)
        oval(berry,*el,12);oval(berry,*sh,12)
        line(cr,20,(sh[0],sh[1]-2),(el[0]-1,el[1]-1),wr)
        oval(cr,sh[0],sh[1]-2,10);oval(cr,el[0]-1,el[1]-1,10)
        line('#b7404b',1.4,(sh[0]+s*6,sh[1]),(el[0]+s*6,el[1]))
        line(berry,21,lerp(el,wr,.86),wr)
        line(skin,10,wr,hand);oval(skin,*hand,5.6)
        line(skin,3.5,hand,(hand[0]-s*4,hand[1]+6-13*gesture))
    target=face(t,lean,angle,((-2 if B else 1.6)*admire,1.35*admire),g, B or t>9.35)
    if B:return
    x,y=origin
    if t<1.65:
        n=e(.32,1.15,t);x+=sin(t*17)*n*3.3;y+=5*n;glint(x+3,y-4,max(0,1-abs(t-.95)*3.2))
    elif t<3.1:
        n=e(1.65,3.1,t);x-=sin(n*pi)*1.6;y+=n*65+5*(1-n)
    elif t<4.3:
        n=(t-3.1)/1.2;x=mix(x,262,n);y=mix(y+65,543,n*n)
    elif t<5.64:
        n=(t-4.3)/1.34;x=mix(262,240,n);y=543-52*4*n*(1-n)
    elif t<6.5:
        n=(t-5.64)/.86;x=mix(240,222,n);y=543-18*4*n*(1-n)-16*n
    elif t<9.35:
        n=(t-6.5)/2.85
        x,y=bez((222,527),(334,240),(281,64),target,300)[round(300*n)]
    if t<9.35:
        if t<1.65:oval(iv,x,y,6.05,6.3)
        else:pearl(x,y,6.2)
    else:glint(*target,max(0,1-abs(t-9.65)*2.85))
def motion(t):
    z=e(3.6,5.85,t)-e(11.8,13.7,t)
    return z,180-135*z+16*sin(pi*z),240+110*z,1-.568*z
def table(t):
    global X,Y,Z
    z,x,y,scale=motion(t)
    oval('#132e35',55,634,146,43)
    oval('#477b74',55,628,146,43)
    oval('#214545',53,610,48*z,8*z)
    if z<.01:return
    old=(X,Y,Z)
    mag=scale/.432
    X=56+(X-(x+11*z))/mag;Y=481+(Y-y-131*mag)/mag;Z*=mag
    poly('#cde5da',(13,481),(100,481),(89,609),(24,609))
    poly('#e79a36',(18,504),(95,504),(86,601),(28,601))
    for x,y in [(40,528),(66,545),(51,570)]:
        poly('#ffd687',(x-14,y-6),(x+6,y-17),(x+14,y+5),(x-4,y+14))
    oval('#c7e7da',56,481,43,8);oval('#64968d',56,482,41,6)
    line('#fff5d5',2.8,(19,489),(29,598))
    line('#fff6cb',2.2,(93,513),(84,599))
    oval('#ffcf49',90,491,25);oval('#fff6d3',90,491,22);oval('#ffbc31',90,491,19)
    for a in range(6):
        line('#fff1c7',1.6,(90,491),(90+18*cos(a*pi/3),491+18*sin(a*pi/3)))
    for j in range(8):oval('#fff3b2',36+5*j,590-(t*16+j*27)%69,1.8)
    X,Y,Z=old
def umbrella(t):
    z=e(3.6,5.85,t)-e(11.8,13.7,t)
    spin=e(1.7,3.4,t)+e(8.35,9.94,t)+e(12.5,14,t)
    z,x,y,scale=motion(t)
    theta= -.083*z+sin(t*5.3)*.056*(e(2,2.6,t)-e(4.2,4.9,t))
    def p(u,v):return x+scale*(u*cos(theta)-v*sin(theta)),y+scale*(v*cos(theta)+u*sin(theta))
    if z>.015:
        line('#8e593a',5*scale,p(0,125),p(0,310))
        line('#fed591',2*scale,p(-1,125),p(-1,310))
    def uv(u,v):
        return p(u*(26+114*v**.84),v*(212-12*u*u)+1.6)
    vals=[-1]+sorted(-1+2*(i/10+spin*.4)%2 for i in range(10))+[1]
    for j,(l,h) in enumerate(zip(vals,vals[1:])):
        mid=(l+h)/2
        poly(['#242335','#29283a','#201f2e','#343040'][round((mid+1)*5-.5-spin*4)%2],*[uv(l,i/14) for i in range(15)],uv(mid,1.036),*[uv(h,i/14) for i in range(14,-1,-1)])
        line('#48404c',.7*scale,*[uv(l,i/14) for i in range(15)])
        line(iv,2.4*scale,uv(l,1),uv(mid,1.036),uv(h,1))
    for i in range(7):
        v=.095+i*.137
        cols=5+i
        for j in range(cols):
            u=-1+2*((j+.5*(i%2))/cols+spin*.4)%2
            rr=min(1,(1-abs(u))*cols*.95)
            if rr>.06:oval(iv,*uv(u,v),scale*(4+4*v)*rr,scale*(4+4*v))
    if z>.02:
        poly('#242335',p(-27,2),p(0,-13),p(27,2))
        oval('#c29357',*p(0,-12),4*scale,4*scale)
def view(t,B):
    if not B:
        if t<2.65:return lerp((214,390,4.5),(204,418,2.75),e(.18,2.65,t))
        if t<4.21:return (183,322,1.10)
        if t<6.75:return (211,489,2.83)
        if t<8.78:return (186,318,1.12)
        if t<11.5:return lerp((202,132,2.39),(187,136,2.87),e(9.4,11.5,t))
        if t<12.75:return (180,310,1.10)
        return lerp((159,418,3),(154,416,4),e(12.75,14,t))
    if t<1.7:return lerp((180,317,2.12),(180,302,2.0),e(0,1.7,t))
    if t<6.7:return lerp((180,262,1.49),(180,320,1),e(3.65,5.9,t))
    if t<7.96:return (84,469,1.82)
    if t<10.95:return (180,320,1.03)
    if t<12.1:return (174,164,2.35)
    return lerp((180,320,1),(180,317,2.12),e(12.13,14,t))
def render(t,B,ratio=K):
    global d,X,Y,Z,K
    K=ratio
    X,Y,Z=view(t,B)
    im=Image.new('RGB',(360*K,640*K),'#d9b493')
    d=ImageDraw.Draw(im)
    cafe(t)
    person(t,B)
    if B:
        table(t);umbrella(t)
    return im
def sheet():
    for B in (False,True):
        shots=([0,1.28,2.4,3.4,4.15,4.97,6.48,7.42,8.2,8.88,9.6,10.95,12,13.22,13.96] if not B else [0,1.8,2.81,3.8,4.26,4.6,5.8,6.89,7.6,8.1,9.45,10.89,11.5,13,13.82])
        sheet=Image.new('RGB',(5*180,320*3))
        for j,t in enumerate(shots):sheet.paste(render(t,B,2).resize((180,320),Image.Resampling.LANCZOS),((j%5)*180,(j//5)*320))
        sheet.save(O/('B.jpg' if B else 'A.jpg'),quality=93)
def encode():
    for B,tag in [(False,'A'),(True,'B')]:
        dst=O/f'13{tag}.mp4'
        cmd=[F,'-nostdin','-v','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s','540x960','-framerate','24','-i','pipe:0','-an','-vf','scale=out_color_matrix=bt709,format=yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','15','-threads','3','-movflags','+faststart',str(dst)]
        with sp.Popen(cmd,stdin=sp.PIPE) as proc:
            with proc.stdin as pipe:
                for i in range(336):
                    im=render(i/24,B,3).resize((540,960),Image.Resampling.LANCZOS)
                    pipe.write(im.tobytes())
            if proc.wait():raise ValueError(dst)
        print(tag,hashlib.sha256(dst.read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':
    sheet()
    if '--movies' in sys.argv:encode()
