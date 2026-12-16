"""13B v4. A single physical foreground layer projected across a close side shot.
Uses cut13.py for the approved inputs, output format, original score and ending.
"""
import cut13 as c
from math import cos,sin,log2
from PIL import Image
import sys
D=c.D
prior=c.render
# Coordinates in the 720 by 1280 scene. Ink and dots always move together.
def alignment(f):
    cx,cy,w,blur=c.path(f,[
        (40,249,617,139,.7),(50,253,610,145,.6),(67,261,597,157,.6),(82,264,592,164,.8),
        (92,268,597,168,1.1),(103,294,615,213,2.5),(115,337,638,338,4.2),
        (132,373,702,428,4),(144,369,697,443,3),(156,357,682,452,2)])
    # The canopy passes through the waist landmark, then swings down in the same shot.
    u,v=292,260
    x,y,k,ang=c.path(f,[(42,264.8,511,.881,-.658),(63,264.5,510,.878,-.658),
        (78,264.5,511,.873,-.659),(87,264.5,510,.865,-.657)])
    px=360+(x-cx+k*((550-u)*cos(ang)-(365-v)*sin(ang)))*720/w
    py=640+(y-cy+k*((550-u)*sin(ang)+(365-v)*cos(ang)))*720/w
    if f<87:return (cx,cy,w,blur),(px,py,k*720/w,ang,0)
    # Start reveal from exactly the final aligned pose.
    _,p=alignment(86.999)
    pose=c.path(f,[(87,*p),(94,1210,-19,3.34,-.56,.15),
        (100,943,25,2.55,-.38,.35),(108,563,210,1.43,-.17,.4),
        (115,371,310,.931,-.06,.18),(124,282,348,.706,-.013,0),
        (133,277,340,.643,.004,0),(145,293,332,.624,.033,.1),
        (151,263,391,.594,.01,.4),(155,200,462,.573,-.004,.6)])
    return (cx,cy,w,blur),pose
def foreground(f):
    _,(x,y,s,r,blur)=alignment(f)
    i=max(0,min(3,int(log2(1/(s*c.S)))))
    a=cos(r)/(s*c.S); b=sin(r)/(s*c.S)
    tr=tuple(v/(2**i) for v in (a,b,550-(a*x+b*y)*c.S,-b,a,365-(-b*x+a*y)*c.S))
    return c.mips[i].transform(c.size,Image.Transform.AFFINE,tr,Image.Resampling.BICUBIC)
def close(f):
    cam,pose=alignment(f)
    bg=c.camera(c.still,*cam)
    layer=foreground(f)
    if not c.arg.test and 87<=f<155:
        n=9 if 89<=f<=115 else 3
        for i in range(1,n//2+1):
            t=.125*i/(n//2)
            z=Image.blend(foreground(f-t),foreground(f+t),.5)
            layer=Image.blend(layer,z,2/(1+2*i))
    im=layer.convert('RGBA')
    bg.paste(im,mask=im.getchannel('A'))
    return bg
def preview():
    seq=[48,57,68,78,86,89,91,93,95,97,100,103,106,109,112,115,119,125,134,154]
    sheet=Image.new('RGB',(5*207,4*368))
    for j,f in enumerate(seq):
        sheet.paste(close(f).resize((207,368),Image.Resampling.LANCZOS),(j%5*207,j//5*368))
        if j%2==0: print(f,[round(q,2) for q in alignment(f)[1]])
    sheet.save(D/'v4_align.jpg',quality=95)
def edit(f):
    if 24<=f<48:
        # The eyeline directs attention to her hand. No waistband visible yet.
        return c.camera(c.vid(f-24),356,245,252+22*(f-24)/24)
    if 48<=f<156:return close(f)
    return prior(f)
if __name__=='__main__':
    if c.arg.test:preview()
    else:
        if '--out' not in sys.argv:c.arg.out='13B_14s_v4.mp4'
        c.render=edit
        c.encode()
