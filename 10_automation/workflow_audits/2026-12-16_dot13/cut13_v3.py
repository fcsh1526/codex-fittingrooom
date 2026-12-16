"""13B v3. Composite the approved canopy on the moving wardrobe before the reveal.
Run cut13_v3.py path/to/media [--test]. Import the original, unchanged v2 timeline.
"""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageFilter
import cut13 as v
D=v.D
original=v.render
canopy=np.asarray(v.glass.convert('RGBA'))[:585].copy()
edge=584-np.argmax(canopy[::-1,:,3]>168,axis=0)
# Ignore the post in measuring the scalloped hem.
edge[538:573]=np.interp(np.arange(538,573),[537,573],[edge[537],edge[573]])
def smooth(x,k=4):
    return np.convolve(np.pad(x,(k,k),mode='edge'),np.ones(k*2+1)/(k*2+1),'valid')
def sat(z):return np.clip(z,0,1)
def seg(a,n):
    r,g,b=a.astype(np.float32).transpose(2,0,1)
    # Track waistband at sub-pixel resolution, allowing the knit to tilt and bend.
    off=np.argmax((g[490:550,277:421]>103),axis=0)+490
    xx=np.arange(277,421)
    good=(off>500)&(off<536)
    pp=np.polyfit(xx[good]-350,off[good],2)
    waist=np.polyval(pp,np.arange(720)-350)
    # Find fabric under both hands using a row profile rather than a global colour key.
    score=(g>95)&(r-g<34)&(r-g>1)&(b<g)
    rows=np.arange(500,850)
    def trace(start,sign):
        pos=np.arange(start,345,sign)
        part=score[rows[:,None],pos]
        hits=np.cumsum(part,axis=1)
        robust=hits[:,8:]-hits[:,:-8]>=6
        longer=hits[:,19:]-hits[:,:-19]>=13
        hand=(rows>=619)&(rows<=725)
        edge=pos[np.argmax(robust,axis=1)]+sign*2
        edge[hand]=pos[np.argmax(longer[hand],axis=1)]+sign*5
        # Reject a skin highlight when it creates a discontinuity on the lit cuff.
        if sign==1:
            ref=np.median(edge[(rows>=590)&(rows<618)])
            bad=(rows>=618)&(rows<696)&(edge<ref-8)
            edge[bad]=np.interp(rows[bad],rows[~bad],edge[~bad])
        edge[rows>=713]=pos[np.argmax(robust[rows>=713],axis=1)]+sign*2
        keep=(edge>178)&(edge<508)&(rows>waist[np.clip(edge,0,719)]-1)
        edge=np.interp(rows,rows[keep],edge[keep])
        ed=np.median(np.stack([np.roll(edge,j) for j in [-3,-2,-1,0,1,2,3]]),axis=0)
        return smooth(ed,1)
    left=trace(174,1)
    right=trace(512,-1)
    return waist,left,right
def dress(n,show=0):
    a=v.arr[n]
    waist,l,r=seg(a,n)
    yy=np.arange(480,1100)
    left=np.interp(yy-500,np.arange(len(l)),l)
    right=np.interp(yy-500,np.arange(len(r)),r)
    ctr=(l[58:101].mean()+r[58:101].mean())*.5
    tx=(l[244:261].mean()+r[244:261].mean())*.5
    tx=np.clip(tx,ctr-10,ctr+10)
    # Below the hands the skirt can flare over the full moving silhouette.
    lower=(yy-735)/315
    sway=v.path(n,[(0,-6),(5,0),(14,13),(21,14),(29,1),(38,-8),(49,-20)])[0]
    mid=tx+sway*lower
    k=sat((yy-710)/76)
    left=left*(1-k)+k*(mid-122-60*lower)
    right=right*(1-k)+k*(mid+122+60*lower)
    y=yy[:,None].astype(np.float32)
    x=np.arange(90,630)[None,:].astype(np.float32)
    row=waist[None,90:630]
    # Project the pleated centre panels of the prop in garment coordinates.
    start=waist[int(ctr)]
    h=(y-start)/539
    centre=ctr+(tx-ctr)*h+sway*h**2
    u=550+(x-centre)/(1.42+.065*h)
    scallop=np.interp(u,np.arange(1024),edge)
    end=1055+(scallop-550)*.87+6*np.sin(.16*n+(u-550)*.013)
    q=198+(y-start)/539*352
    u+=np.sin(h*5.4+n*.21+(x-centre)*.034)*h*2
    q-=sat((y-900)/150)*15
    q=np.minimum(q,scallop-3.1)
    X=u.astype(int);Y=q.astype(int)
    fx=(u-X)[...,None];fy=(q-Y)[...,None]
    tile=canopy[:,:,:3]
    paper=(tile[Y,X]*(1-fx)+tile[Y,X+1]*fx)*(1-fy)+(tile[Y+1,X]*(1-fx)+tile[Y+1,X+1]*fx)*fy
    x0=left[:,None]; x1=right[:,None]
    d=np.minimum(x-x0,x1-x)
    # Trim the upper seam to the actual moving burgundy edge.
    patch=a[480:1100,90:630].astype(np.float32)
    rr,gg,bb=patch.transpose(2,0,1)
    seam=np.where(y<=row+6,(y-row+2.5),10.)
    seam=np.where((y>row-5)&(gg>69)&(rr>119),10,seam)
    side=np.where((y>=698)&(y<750)&(gg>115)&(rr-gg<31)&(d>-21),np.maximum(d+2,3),d+1.9)
    side=np.where((y<=row+12)&(gg>70)&(rr>115)&(d>-9),4,side)
    mask=sat(np.minimum(np.minimum(side,seam),end-y+.5)/1.3)
    shade=(.98-.32*np.exp(-np.maximum(d,0)/9)-.27*np.exp(-np.maximum(y-row,0)/7))
    shade=shade*(1.03-(x-centre)*.00043)
    paper=np.clip(paper*shade[...,None]+np.array([2,2,3]),0,255)
    out=a.copy()
    blend=np.asarray(Image.fromarray(np.uint8(mask*255)).filter(ImageFilter.GaussianBlur(.72)),np.float32)[...,None]/255
    out[480:1100,90:630]=blend*paper+(1-blend)*out[480:1100,90:630]
    return Image.fromarray(out)
def sample():
    sheet=Image.new('RGB',(4*288,3*512))
    for j,n in enumerate([0,3,8,11,15,19,25,30,35,40,44,49]):
        sheet.paste(dress(n).resize((288,512),Image.Resampling.LANCZOS),(288*(j%4),512*(j//4)))
    sheet.save(D/'fit.jpg',quality=95)
    hands=Image.new('RGB',(5*320,10*114))
    for n in range(50):
        hands.paste(dress(n).crop((185,616,505,730)),(320*(n%5),114*(n//5)))
    hands.save(D/'handsall.jpg',quality=94)
    close=Image.new('RGB',(3*360,2*580))
    for j,n in enumerate((0,10,20,30,40,48)):
        close.paste(dress(n).crop((170,480,530,1060)),(j%3*360,j//3*580))
    close.save(D/'fithands.jpg',quality=96)
if v.arg.test:sample()
base=dress(0)
def edit(f):
    if f<24 or f>=90:return original(f)
    # One unbroken move from the matched waist into a full portrait.
    if f<55:
        x,y,w=v.path(f,[(20,350,815,262),(24,350,770,342),(34,353,682,552),(43,356,645,668),(55,360,640,720)])
        return v.camera(base,x,y,w)
    return dress(f-54)
if __name__=='__main__' and not v.arg.test:
    if '--out' not in sys.argv:v.arg.out='13B_14s_v3.mp4'
    v.render=edit
    v.encode()
