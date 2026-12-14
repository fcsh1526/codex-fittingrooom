"""Mira 10. Original silent blocking study in three five-second beats."""
import math as m, subprocess as sp, os, sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
root=Path(__file__).resolve().parents[3]
exe=root/'openmontage/.local/bin/ffmpeg.exe'
ff=os.environ.get('FFMPEG',str(exe) if exe.exists() else 'ffmpeg')
S=3
wine='#842838'; ink='#271e26'; cream='#fff1d9'; skin='#f1b18a'; blush='#cc775c'; coal='#1c1e29'; gold='#e9b569'
def e(x):
    t=min(1,max(0,x))
    return t*t*(3-2*t)
def tween(x,a,b):return e((x-a)/(b-a))
def lerp(a,b,t):return a+(b-a)*t
def P(*a):return tuple(round(i*S) for i in a)
def poly(c,*a):d.polygon(P(*a),c)
def box(c,x,y,w,h,r=0):d.rounded_rectangle(P(x,y,x+w,y+h),round(r*S),c)
def oval(c,x,y,w,h):d.ellipse(P(x-w,y-h,x+w,y+h),c)
def line(c,r,*a):d.line(P(*a),c,max(1,round(r*S)),joint='curve')
def arc(c,r,x,y,w,h,a,b):d.arc(P(x-w,y-h,x+w,y+h),a,b,c,max(1,round(r*S)))
def label(x,y,txt,size,c):
    try:f=ImageFont.truetype('georgia.ttf',size*S)
    except OSError:f=ImageFont.truetype('DejaVuSerif.ttf',size*S)
    d.text(P(x,y),txt,fill=c,font=f,anchor='mm')
def stage(q):
    box('#dfbda0',0,0,360,640)
    poly('#efd4b5',0,0,360,0,360,207,0,370)
    box('#805c49',0,492,360,25)
    box('#ae8160',0,496,360,5)
    box('#f4dcb8',0,517,360,124)
    for j,(y,h) in enumerate([(517,26),(543,36),(579,49),(628,65)]):
        for i in range(-4,4):
            a=53+(y-517)*.35;b=a+h*.35
            if (i+j)%2:poly('#bc8269',180+i*a,y,180+(i+1)*a,y,180+(i+1)*b,y+h,180+i*b,y+h)
    poly('#a47259',0,517,360,517,360,524,0,529)
    for w,y,c in [(141,36,'#ac8467'),(137,32,'#fbe6c6'),(131,39,'#b09070'),(127,43,'#ffeaca'),(119,52,'#344442')]:
        box(c,180-w,y,2*w,517-y,5)
    box('#92583f',66,463,228,54)
    box('#c49466',66,465,228,3)
    poly('#ddac79',225,463,289,463,225,517,141,517)
    # Hinged door swings away. Recessed panels narrow in perspective.
    w=235-198*q
    x=63+w
    poly('#4b675f',63,54,x,54+28*q,x,517-46*q,63,517)
    for a,b in [(78,264),(288,488)]:
        y=a+(267-a)*.2*q
        h=(b-a)*(1-.2*q)
        box('#294942',63+w*.09,y,w*.82,h,2)
        box('#789181',63+w*.10,y+4,w*.80,h-4)
        box('#426059',63+w*.125,y+8,w*.75,h-12)
    if q<.55:
        oval('#253733',63+w*.5,102,21*(1-q),13)
        if q<.09:label(63+w*.5,101,'10',14,gold)
    oval('#203835',x-15,282,10,12)
    oval(gold,x-16,279,7,7);oval(cream,x-18,277,2,2)
    box('#9b654e',24,517,14,6)
    box('#9d6148',320,517,14,6)
    poly('#742a32',45,532,313,532,349,593,10,593)
    poly('#c26c52',49,536,309,536,340,587,20,587)
    poly('#9d403b',52,539,306,539,333,583,26,583)
    label(180,613,'M I R A     /     1 0',10,'#542c27')
def bag(x,y,c):
    arc(ink,4,x,y+24,15,24,180,360)
    box(ink,x-26,y+19,52,38,5)
    box(c,x-25,y+19,50,35,5)
    poly('#482331',x-25,y+23,x,y+38,x+25,y+23,x+25,y+33,x,y+42,x-25,y+33)
    box(gold,x-4,y+33,8,7,1)
def shoe(x,y,k):
    poly(ink,x-11,y-19,x+9,y-19,x+10+k*5,y-8,x+13+k*6,y,x-13+k*6,y,x-12,y-7)
    oval(ink,x+6*k,y-5,14,6)
    line('#604048',1.6,x+6*k-12,y-3,x+6*k+12,y-3)
    box(gold,x-5,y-15,11,3,1)
def bunny(x,y,k):
    c='#f69a91'
    x+=3*k
    for s in (-1,1):
        oval('#ffc4af',x+8*s,y-25,5,13)
        oval('#c46a76',x+8*s,y-26,2,8)
    oval('#602e34',x,y-4,20,6)
    oval(c,x,y-11,20,12)
    oval('#ffc4af',x,y-15,15,11)
    for s in (-1,1):oval(ink,x+s*6,y-16,1.6,1.8)
    oval(wine,x,y-12,2.5,1.7)
def pumps(x,y):
    for u,v in [(-11,6),(8,0)]:
        line(ink,3,x,y,x+u,y+17+v)
        a=x+u;b=y+14+v
        oval(ink,a,b+7,8,11)
        poly(ink,a-8,b+6,a+8,b+4,a+13,b+41,a+7,b+54,a-5,b+38)
        oval('#bd8464',a,b+17,5,14)
        line(gold,2,a,b+37,a+9,b+36)
def acc(x,y,j):
    if j==0:
        for s in [-1,1]:
            oval('#151520',x+12*s,y,11,7.6)
            line('#947975',1.5,x+12*s-6,y-1,x+12*s-2,y-4)
        line(ink,3,x-24,y-5,x+24,y-5)
    if j==1:
        oval('#731e32',x,y-4,32,12)
        oval('#ae2e40',x-4,y-10,31,13)
        line(wine,4,x-5,y-20,x-3,y-26)
def face(x,y,blink,smile):
    box(skin,x-10,y+11,20,35)
    oval('#c77b5c',x,y+23,10,11)
    oval(ink,x,y-2,31,38)
    for s in (-1,1):
        oval(skin,x+s*25,y+6,4,7)
        oval(gold,x+s*27,y+14,3,4)
    oval(skin,x,y-1,25,31)
    poly(ink,x-27,y+2,x-26,y-26,x+3,y-35,x+22,y-22,x+27,y,x+4,y-20,x-9,y-11)
    line('#533437',1.6,x-24,y-18,x-13,y-29,x-4,y-31)
    for s in (-1,1):
        a=x+s*11
        line(ink,1.5,a-5*s,y-4,a+1*s,y-6,a+6*s,y-5)
        arc(ink,1.7,a,y+1,5,3,8,173)
        if not blink:oval(ink,a,y+3,1.8,2.6)
        oval('#eb9276',x+s*15,y+10,4,1.6)
    line(blush,1,x,y+5,x-2,y+11,x+1,y+11)
    if smile:arc(wine,2.4,x,y+14,6,5,12,168)
    else:oval(wine,x,y+17,4,1.3)
def frame(j,f,B):
    global d
    img=Image.new('RGB',(360*S,640*S))
    d=ImageDraw.Draw(img)
    alt=B and j==2
    t=f/24
    q=tween(t,-.08,.55)*(1-tween(t,1.04,1.78))
    stage(q)
    walk=tween(t,.32,1.58)
    x=180+40*(1-walk)
    down=tween(t,3.58,4.42)
    bounce=m.sin(m.pi*down)*4
    z=down*173+18*(1-walk)-3*m.sin(walk*2*m.pi)**2+bounce
    y=154+z
    bottom=510+48*walk
    jacket=['#f7dfb8','#b6c4ad','#232638'][j]
    dark=['#ad7654','#667f72','#41435c'][j]
    skirt=['#3d2630','#64313a','#434154'][j]
    oval('#966040' if walk<.42 else '#763133',x,bottom+3,54+21*walk,7+3*walk)
    # Feet remain on the rug as the knees bend. The flats land independently.
    for k in (-1,1):
        u=tween(t,2.32+(.50 if k>0 else 0),2.8+(.50 if k>0 else 0)) if j==2 and not B else 0
        step=m.sin(m.pi*walk*2)*k
        rise=max(0,step)*17+32*m.sin(m.pi*u)
        ax=x+k*(19+11*m.sin(m.pi*u))+12*down
        ay=bottom-rise
        knee=x+k*18-19*down
        ky=414+46*down-13*(1-walk)-rise*.53
        poly('#d99878',x+k*17-20,y+159,x+k*17+20,y+159,knee+14,ky+5,knee-14,ky+5)
        poly(skin,knee-14,ky,knee+14,ky,ax+8,ay-8,ax-8,ay-8)
        oval(skin,knee,ky,14,12)
        sock=['#442d37','#ead4ab','#dc594c'][j]
        poly(sock,ax-10,ay-49,ax+10,ay-49,ax+9,ay-5,ax-8,ay-5)
        for l in (43,38):line(cream,1.6,ax-10,ay-l,ax+10,ay-l)
        oval(sock,ax+3*k,ay-8,11,7)
        if alt:bunny(ax,ay,k)
        elif u>0:
            shoe(x+k*(19+(73 if k<0 else 45)*u),558-51*4*u*(1-u)+15*u,k)
        else:shoe(ax,ay,k)
    # Soft hair behind shoulders.
    oval(ink,x,y+13,34,52)
    poly(ink,x-33,y,x+33,y,x+40,y+92,x-40,y+92)
    hy=y+7*down
    face(x,hy,t>3.62 or 1.7<t<1.83 or 2.24<t<2.35,alt and t>3.28)
    hem=355+125*down+16*(1-walk)
    fold=x-19*down
    poly(skirt,x-34,y+120,x+34,y+120,x+41,hem+24*down,fold+49,hem,fold-49,hem,fold-42,y+135)
    for i in (-3,-2,-1,0,1,2,3):line('#62434a' if j!=2 else '#55556a',1,x+i*10,y+131,fold+i*13,hem-1)
    poly(jacket,x-40,y+50,x-12,y+38,x+12,y+38,x+40,y+50,x+32,y+117,x+37,y+143,x-37,y+143,x-32,y+117)
    if j==1:
        for i in range(6):line('#455754',3,x-34,y+72+10*i,x+34,y+72+10*i)
        oval('#fff3dd',x,y+40,21,7)
        line('#f3efda',4,x-36,y+138,x+36,y+138)
    else:
        poly(cream,x-15,y+38,x+15,y+38,x,y+96)
        for s in (-1,1):
            poly(dark,x+s*14,y+37,x+s*31,y+55,x+s*22,y+61,x+s*28,y+67,x,y+103)
        line(dark,1,x,y+102,x,y+143)
        for i in (105,126):oval(gold if j==2 else ink,x+5,y+i,2,2)
        if j==0:
            box('#ae7751',x-35,y+111,70,8,2)
            box(gold,x-8,y+110,16,10,2)
            box('#885335',x-6,y+112,12,6)
        else:
            poly('#b23942',x-5,y+43,x+5,y+43,x+2,y+52,x+6,y+79,x,y+87,x-6,y+79,x-2,y+52)
    for k in (-1,1):
        lift=tween(t,2.08,2.70) if k<0 and j<2 else 0
        off=tween(t,2.74,3.45) if k<0 and j<2 else 0
        hold=lift-off
        xx=x+k*(53+8*down)+k*18*m.sin(m.pi*off)
        yy=y+171+6*down
        if k<0:
            xx=lerp(xx,x-25,hold)
            yy=lerp(yy,hy+(1 if j==0 else -23),hold)-66*m.sin(m.pi*off)
            if alt:yy-=42*tween(t,1.54,2.36)*(1-tween(t,2.95,3.62))
        else:
            yy-=8*m.sin(walk*m.pi)
        sx=x+k*36;sy=y+59
        ex=lerp(x+k*48,x-72,hold);ey=lerp(y+115,y+39,hold)-44*m.sin(m.pi*off)
        for c,w in [(dark,26),(jacket,23)]:
            line(c,w,sx,sy,ex,ey,xx,yy-5)
            for X,Y in [(sx,sy),(ex,ey)]:oval(c,X,Y,w/2,w/2)
        oval(skin,xx,yy+3,6,10)
        if k>0:
            drop=tween(t,1.84,2.26)
            bag(lerp(xx,289,drop),lerp(yy+4,511,drop*drop),[wine,'#47302e','#a53a30'][j])
        elif j<2:
            if t<2.73:acc(x,hy+(1 if j==0 else -23),j)
            else:acc(xx+24*(1-off),yy+off*11,j)
        elif alt:pumps(xx,yy+6)
    # Reveal the fixed-camera hallway through the opening, then close behind her.
    if t<.66:
        empty=img.copy();d=ImageDraw.Draw(empty);stage(q)
        edge=round((298-198*q)*S)
        img.paste(empty.crop((0,0,edge,640*S)),(0,0))
        img.paste(empty.crop((299*S,0,360*S,640*S)),(299*S,0))
    return img.resize((540,960),Image.Resampling.LANCZOS)

def preview(folder):
    grid=Image.new('RGB',(6*137,4*243))
    for row in range(4):
        for col,i in enumerate((11,40,64,73,92,112)):
            grid.paste(frame(min(row,2),i,row==3).resize((136,242)),(col*137,row*243))
    grid.save(folder/'plan.jpg',quality=94)
def render(folder):
    jobs=[]
    for letter in 'ab':
        jobs.append(sp.Popen([str(ff),'-nostdin','-n','-v','error','-f','rawvideo','-pix_fmt','rgb24',
            '-s','540x960','-framerate','24','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p',
            '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264',
            '-preset','fast','-crf','15','-movflags','+faststart',str(folder/f'10{letter}.mp4')],stdin=sp.PIPE))
    for j in range(3):
        for i in range(120):
            a=frame(j,i,False).tobytes()
            jobs[0].stdin.write(a)
            jobs[1].stdin.write(a if j<2 else frame(j,i,True).tobytes())
    for job in jobs:
        job.stdin.close()
        if job.wait()!=0:raise RuntimeError('encode failed')

if __name__=='__main__':
    folder=Path(sys.argv[1])
    folder.mkdir(parents=True,exist_ok=True)
    (preview if 'preview' in sys.argv else render)(folder)
