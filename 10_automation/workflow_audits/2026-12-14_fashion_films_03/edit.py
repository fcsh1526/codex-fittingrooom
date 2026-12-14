"""Mira 03. Reuse the previous screening's decoder, score and uncompressed timeline."""
from pathlib import Path
import sys, runpy
from PIL import Image, ImageDraw

P=Path(__file__).resolve().parent
cut=runpy.run_path(str(P.parent/'2026-12-14_fashion_films_02'/'edit.py'))
load,view,ease,score,output=[cut[k] for k in ('load','view','ease','score','output')]
W,H=540,960
paper='#fff6e9'
src='10_automation/runs/2026-W44/five_methods_2026-10-30/generated_video ({}).mp4'
for i,h in enumerate([
    '7c80fc9f59c5f34057aab92d3712a92db1b09cc2da09ffbfcc991e30414743c6',
    '9fc84f754747ada89b17135352b95c835317a66d5743bd0c57cd62e0ddb56855',
    '34083259b87837c795b05d425ddd7ba23144f833999f73e4b6b479fb95bfc36f'],79):
    cut['SOURCES'].append((src.format(i),h))

def contact():
    # Reuse the original 05B moving spread without transcoding an exported preview.
    base=[]
    scope=cut['train'].__globals__
    a=load(5)
    def capture(label,seq,*rest):
        if label=='05b':
            for j,frame in enumerate(seq):
                if j>=255:break
                if j>=25:base.append(frame)
    old=scope['output'],scope['load']
    try:
        scope['output'],scope['load']=capture,lambda i:a
        cut['train']()
    finally:
        scope['output'],scope['load']=old
    n=292
    music=score(n,12,[(0,69),(11,72),(36,76),(60,74),(84,76),(106,72),
                     (132,79),(167,76),(192,74),(202,72),(227,67),(237,72),
                     (247,76),(267,81),(280,76)],[10,84,131,167,198,227,268],0)
    def movie(b):
        for t in range(n):
            if t<197:
                yield base[t]
                continue
            # Slide in a contact sheet, release three photos on successive offbeats.
            x=round(W*ease((t-197)/30))
            grid=Image.new('RGB',(2*W,2*H),paper)
            for j,(start,cue) in enumerate([(0,267),(100,227),(211,237),(300,247)]):
                k=start+(max(0,t-cue) if b or j==0 else 0)
                grid.paste(view(a,k),((j%2)*W,(j//2)*H))
            d=ImageDraw.Draw(grid)
            d.rectangle((W,0,W+7,2*H),fill=paper)
            d.rectangle((0,H,2*W,H+7),fill=paper)
            scale=2-ease((t-268)/23)
            tile=grid.resize((W,H),Image.Resampling.BICUBIC,box=(0,0,W*scale,H*scale))
            if x<W:
                f=Image.new('RGB',(W,H),paper)
                f.paste(tile,(x-W,0))
                f.paste(base[t],(x,0))
                if x>1: ImageDraw.Draw(f).rectangle((x-2,0,x+1,H),fill=paper)
                yield f
            else:yield tile
    for b in (1,0):output('08'+'ab'[b],movie(b),n,music)

def invitation(single=False):
    white,invite,wave=map(load,(9,10,11))
    assert all(len(a)==145 for a in (white,invite,wave))
    n=384
    music=score(n,12,[(0,74),(24,72),(48,69),(84,67),(115,69),(126,72),
                     (144,76),(156,79),(180,76),(204,72),(239,67),(263,69),
                     (288,74),(302,76),(316,79),(329,81),(348,76),(363,72)],
                [92,120,145,168,295,317,360],1)
    def movie(b):
        # 95 frames + 9 wall frames + 136 + 144. Take 80 begins on the last pose of 81.
        for i in range(29,124):yield view(white,i)
        # Start the new take under the occluding pillar, without blending either face.
        for i in range(9):
            yield Image.blend(view(white,124+i),view(wave,i),ease((i+1)/10))
        for i in range(9,145):yield view(wave,i)
        for i in range(1,145):
            q=ease((i-53)/24)
            if not q:
                yield view(invite,i)
                continue
            # Her invitation opens the gutter. Both retain their original orientation.
            x=round(W*(1-.50*q))
            mat=Image.new('RGB',(W,H),paper)
            w=round(W-174*q)
            h=round(w*16/9)
            left=view(invite,i,sz=(w,h))
            mat.paste(left.crop((0,0,x+round((w-x)*.36),h)),(round((x-w)*.36),(H-h)//2))
            if x<W:
                k=61+(max(0,i-88) if b else 0)
                right=view(white,k,sz=(366,651))
                mat.paste(right.crop((48,0,318,651)),(x,154))
                ImageDraw.Draw(mat).rectangle((x-2,0,x+1,H),fill=paper)
            yield mat
    if single:
        # Resolve on the dress and smile before the gesture introduces a second story.
        from itertools import islice
        sound=score(288,12,[(0,74),(24,72),(48,69),(84,67),(115,69),(126,72),
                            (144,76),(156,79),(180,76),(204,72),(239,67),(263,72)],
                    [92,120,145,168],1)
        output('09c',islice(movie(False),288),288,sound)
        return
    for b in (1,0):output('09'+'ab'[b],movie(b),n,music)

if __name__=='__main__':
    folder=Path(sys.argv[1])
    folder.mkdir(exist_ok=True,parents=True)
    output.__globals__['folder']=folder
    {'contact':contact,'invitation':invitation,'pillar':lambda:invitation(True)}[sys.argv[2]]()
