"""Second Mira screening. Use only the checked local Mira takes, no network."""
from pathlib import Path
import hashlib, os, subprocess as sp, argparse, io, wave, math
import numpy as np
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parents[3]
BIN=ROOT/'openmontage/.local/bin/ffmpeg.exe'
FF=os.getenv("FFMPEG",str(BIN) if BIN.exists() else "ffmpeg")
SOURCES=[
    ("10_automation/runs/2026-W47/reels/M02/bookshop/cocoa_v1.mp4", "95e59be083c459b5c23fa018ffd63f0a4cab1e64aa514048f77746b925a00b35"),
    ("10_automation/runs/2026-W47/reels/M02/bookshop/reaction_v1.mp4", "5ca37a6083f70acb84889d10089a7e03b9aee32239e546455b7a782875fe7c3d"),
    ("10_automation/runs/2026-W47/reels/M02/bookshop/navy_v1.mp4", "8b86a1699dbea4dfccdd55b887a4b714e805822e80ac1df4b0b194e1a89c20d0"),
    ("10_automation/runs/2026-W45/reels/M03/natural_parallel_2026-11-05/L01_trial_01/source.mp4", "9fdca42aa8a3141601c8ab9c262f0d13c5c5432b0de12b4bcd1d8f5d146c511b"),
    ("10_automation/runs/2026-W45/reels/M03/natural_parallel_2026-11-05/L02_trial_01/source.mp4", "6ce2f27eaf5db550e27da1da1a7a8284ce4b347670e1cc2d6ef37b13a520d1e0"),
    ("10_automation/runs/2026-W43/reels/series_delivery_2026-10-22/01_同一路線五套通勤_Reel.mp4", "e5e8a90878b00bab29ecf4da32a6fe5472e1376f1b835b999beaa9a812e225c2"),
    None,
    ("10_automation/runs/2026-W45/reels/M03/expressive_parallel_2026-11-05/trial_02/source.mp4", "533f789b3aab103573af3270f545aa3834a2e483805306659ff6a4fef009c3e2"),
    ("10_automation/runs/2026-W45/reels/M03/L02_trial_01/source.mp4", "ebc028878aeac24b2538c34eab32b191ddbf8b348e3abc0bbea9331be879f2be"),
]
W,H=540,960
R=48000
BIC=Image.Resampling.BICUBIC
def load(i):
    p,h=SOURCES[i]
    p=ROOT/p
    if hashlib.sha256(p.read_bytes()).hexdigest()!=h: raise ValueError(p)
    w,ht=(704,1248) if i<3 else (720,1280)
    # Keep original pixels until the final reframing.
    a=sp.check_output([FF,'-v','error','-xerror','-i',str(p),'-an','-pix_fmt','rgb24','-f','rawvideo','-'])
    return np.frombuffer(a,dtype=np.uint8).reshape(-1,ht,w,3)

def view(a,i,cx=.5,cy=.5,z=1,sz=(W,H)):
    h,w=a.shape[1:3]
    cw=min(w,h*sz[0]/sz[1])/z
    ch=cw*sz[1]/sz[0]
    x=max(0,min(w-cw,w*cx-cw/2))
    y=max(0,min(h-ch,h*cy-ch/2))
    return Image.fromarray(a[i]).resize(sz,BIC,box=(x,y,min(w,x+cw),min(h,y+ch)))
def ease(v):
    t=min(max(0,v),1)
    return t*t*(3-2*t)

def score(n,tempo,events,foley,style):
    # Original stereo motif. Timing units for accents are source frames.
    mix=np.zeros((n*2000,2))
    rng=np.random.default_rng(471214)
    def put(at,a,pan=0):
        k=round(at*2000)
        if k>=len(mix):return
        a=a[:len(mix)-k]
        mix[k:k+len(a)]+=a[:,None]*np.array([1-pan,1+pan])
    def note(at,key,gain,decay=.31,pan=0):
        t=np.arange(2*R)/R
        p=t*2*np.pi*440*2**((key-69)/12)
        y=(np.sin(p)+.27*np.sin(2.002*p)*np.exp(-t*5)+.13*np.sin(3*p)*np.exp(-t*11))
        put(at,gain*y*(1-np.exp(-t*230))*np.exp(-t/decay),pan)
    chords=[(38,57,60,64,65),(43,59,62,65,69),(36,55,59,62,64),(41,57,60,64,67)]
    for j,at in enumerate(range(0,n-16,tempo)):
        bass,*ch=chords[(j//4+style)%4]
        if j%4 in (0,3):note(at,bass+(7 if j%4==3 else 0),.095,.27)
        if j%4 in (1,3):
            for l,key in enumerate(ch):note(at+l*.36,key,.038,.15,.10*(-1)**l)
        t=np.arange(4800)/R
        if style!=2:
            put(at,.074*np.sin(2*np.pi*(73*t+1.9*(1-np.exp(-t*62))))*np.exp(-t*37))
            put(at+.5*tempo,.009*np.diff(rng.normal(size=len(t)+1))*np.exp(-t*62),.14)
    for at,key in events:
        note(at,key,.090,.43,.07)
        note(at+.35,key+12,.019,.22,-.16)
    for k in foley:
        t=np.arange(12000)/R
        x=np.convolve(rng.normal(size=t.size),np.ones(8)/6,'same')
        if style==0:
            put(k,.029*x*np.sin(np.pi*t*4)**2,-.1)
        elif style==1:
            put(k,(.036*x+.076*np.sin(2*np.pi*155*t))*np.exp(-t*41))
        else:
            put(k,.028*x*np.sin(np.pi*t*4)**1.7+.043*x*np.exp(-t*90))
    mix[6900:,0]+=.13*mix[:-6900,1]
    mix[8300:,1]+=.11*mix[:-8300,0]
    mix[-33000:]*=np.linspace(1,0,33000)[:,None]
    return (mix*20700/np.max(abs(mix))).astype('<i2').tobytes()

def output(label,seq,n,sound):
    # Stream frames and mux with the same sample-exact score in each pair.
    target=folder/(label+'.mp4')
    if target.exists(): raise FileExistsError(target)
    wav=folder/(label+'.wav')
    with wav.open('xb') as buf:
        with wave.open(buf,'wb') as aud:
            aud.setparams((2,2,R,0,'NONE',''))
            aud.writeframes(sound)
    args=[FF,'-nostdin','-v','error','-xerror','-n','-f','rawvideo','-s','540x960',
          '-framerate','24','-pix_fmt','rgb24','-i','pipe:0','-i',str(wav),
          '-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709',
          '-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset',
          'fast','-crf','15','-c:a','aac','-b:a','160k','-movflags','+faststart',str(target)]
    with sp.Popen(args,stdin=sp.PIPE) as proc:
        with proc.stdin as pipe:
            count=0
            for f in seq:
                assert f.size==(W,H)
                pipe.write(f.tobytes())
                count+=1
        if proc.wait() or count!=n:raise ValueError((label,count,n))
    print(label,count,flush=True)

def train():
    a=load(5)
    # Clip windows overlap in edit time. The old rider exits right.
    pieces=[(0,61),(86,180),(206,273),(295,359),(381,511)]
    starts=[0,35,109,156,192]
    n=322
    crosses=[(35,26),(109,20),(156,20),(192,28)]
    music=score(n,12,[(0,76),(12,74),(35,69),(61,72),(87,74),(109,76),(156,79),
                       (172,81),(192,76),(215,74),(240,72),(264,69),(289,67),(300,72)],
                [35,109,156,192],0)
    def movie(variant):
        for t in range(n):
            j=max(i for i,s in enumerate(starts) if t>=s)
            prev=j-1
            local=t-starts[j]
            idx=pieces[j][0]+local
            if not j or local>=crosses[prev][1]:
                yield view(a,idx)
                continue
            before=pieces[prev][0]+t-starts[prev]
            u=local/(crosses[prev][1]-1)
            if not variant:
                yield view(a,before if u<.5 else idx)
                continue
            # Each view is still moving. Dwell at a two-person spread in mid pass.
            q=.5*ease(u/.37)+.5*ease((u-.63)/.37)
            x=int(round(W*q))
            result=Image.new("RGB",(W,H),"#f7efe2")
            # Make room for the stride at the midpoint without changing leg proportions.
            for start,width,frame in [(0,x,idx),(x,W-x,before)]:
                if not width:continue
                size=round(W*(1-.28*ease((W-width)/270)))
                h=round(size*16/9)
                offset=round((size-width)*.52)
                part=view(a,frame,sz=(size,h)).crop((offset,0,offset+width,h))
                result.paste(part,(start,(H-h)//2))
            if 2<x<W-2:ImageDraw.Draw(result).rectangle((x-2,0,x+1,H),fill="#fbf3e5")
            yield result
    for v in [0,1]:output("05"+"ab"[v],movie(v),n,music)

def mirror():
    trousers,skirt,lapel,walk=[load(i) for i in (3,4,7,8)]
    n=28+145+99
    music=score(n,14,[(0,72),(12,69),(28,67),(43,74),(65,72),(89,79),(100,76),
                   (126,74),(149,69),(162,72),(173,76),(210,79),(231,72),(251,76)],
                   [66,88,116,142,187,206,225],1)
    def pair(a,b):
        canvas=Image.new('RGB',(W,H),'#f5f0e6')
        canvas.paste(a,(0,0));canvas.paste(b.transpose(Image.Transpose.FLIP_LEFT_RIGHT),(272,0))
        return canvas
    def panels(d,i):
        return view(d,i,sz=(268,960))
    def movie(v):
        # Only the initial lapel adjustment from the old performance take.
        for i in range(28):
            yield view(lapel,i,.5,.36,1.57)
        for i in range(60):
            left=panels(trousers,i)
            right=panels(trousers,i) if v else panels(skirt,i)
            yield pair(left,right)
        for i in range(60,98):
            # A matching two-shoe close-up connects formal and casual.
            def feet(d):
                return view(d,i,.5,.795,1.90,sz=(268,960))
            yield pair(feet(trousers),feet(skirt))
        for i in range(98,145):
            yield pair(panels(trousers,i),panels(skirt,i))
        for i in range(35,134):
            yield view(walk,i)
    for v in [0,1]:output("06"+"ab"[v],movie(v),n,music)

def book():
    cocoa,navy=load(0),load(2)
    n=60+60+70+40+45+31
    music=score(n,14,[(0,66),(14,69),(34,73),(48,76),(60,78),(67,76),(74,73),
          (91,69),(104,76),(120,73),(134,71),(143,66),(156,62),
          (168,66),(184,69),(190,71),(211,73),(224,74),(231,76),(245,78),
          (260,69),(270,73),(284,74),(289,81)], [30,59,112,139,191,221,285],2)
    # Punch into the existing paper prop. Hold the outer still deliberately,
    # while a second live take is printed inside the embossed frame.
    raw=Image.fromarray(cocoa[60])
    def cameo(i,motion):
        u=ease((i-9)/50)
        width=201-126*u
        x=367
        y=324-27*u
        s=W/width
        box=(x-width/2,y-H/2/s,x+width/2,y+H/2/s)
        canvas=raw.resize((W,H),BIC,box)
        def xy(px,py):return (round(W/2+(px-x)*s),round(H/2+(py-y)*s))
        def rect(x1,y1,x2,y2):return xy(x1,y1)+xy(x2,y2)
        d=ImageDraw.Draw(canvas)
        pos=rect(333,257,401,331)
        d.rounded_rectangle(rect(330,254,404,334),radius=round(9*s),outline='#dfbf85',width=max(1,round(s*.6)))
        d.rounded_rectangle(rect(332,256,402,332),radius=round(8*s),fill='#f6e6c6')
        w,h=pos[2]-pos[0],pos[3]-pos[1]
        mask=Image.new('L',(w,h),0)
        ImageDraw.Draw(mask).rounded_rectangle((0,0,w-1,h-1),radius=round(s*7),fill=255)
        k=max(0,i-30) if motion else 0
        art=view(navy,k,.504,.298,1.29,(w,h))
        canvas.paste(art,pos[:2],mask)
        # Let the cover acquire the picture only after the book stops moving.
        if i<10:
            return Image.blend(raw.resize((W,H),BIC,box),canvas,ease(i/10))
        return canvas
    def spread(k):
        # Both actors look inwards. Keep the gutter clear and preserve both pairs of shoes.
        p=Image.new('RGB',(W,H),'#231a16')
        d=ImageDraw.Draw(p)
        d.rectangle((8,59,532,907),fill='#583829')
        d.rectangle((12,55,528,901),fill='#d3be9f')
        d.rectangle((13,50,527,896),fill='#f9efda')
        for x in range(-27,28):
            g=math.exp(-abs(x)/7)
            d.line(((270+x,50),(270+x,896)),fill=(249-round(g*80),239-round(g*80),218-round(g*74)))
        for j,src in enumerate([cocoa,navy]):
            left=25+253*j
            p.paste(view(src,k,.518 if j==0 else .493,.5,1,(237,802)),(left,72))
        return p
    def movie(v):
        for i in range(60):yield view(cocoa,i,.508,.347,1.49)
        for i in range(60):yield cameo(i,v)
        for i in range(30,100):
            if i<55:yield view(navy,i,.51,.312,1.73)
            else:yield view(navy,i)
        for i in range(60,100):yield view(cocoa,i,.526,.33,1.50)
        for i in range(100,145):yield spread(i)
        end=spread(144)
        for i in range(31):
            w=round(W*(1-.093*ease(i/30)))
            h=round(H*w/W)
            mat=Image.new('RGB',(W,H),'#231a16')
            mat.paste(end.resize((w,h),BIC),((W-w)//2,(H-h)//2))
            yield mat
    for v in [0,1]:output("07"+"ab"[v],movie(v),n,music)

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('output',type=Path)
    cli.add_argument('task',choices=('train','mirror','book'))
    args=cli.parse_args()
    folder=args.output
    folder.mkdir(exist_ok=True,parents=True)
    globals()[args.task]()
