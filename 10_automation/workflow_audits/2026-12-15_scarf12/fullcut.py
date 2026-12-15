"""12A. Recut only the approved frame, one take and chosen two-shot. Python 3 + Pillow + NumPy + FFmpeg."""
from pathlib import Path
from PIL import Image, ImageFilter, ImageDraw
import subprocess as sp, os, numpy as np, hashlib, math, argparse
root=Path(__file__).resolve().parents[3]
parser=argparse.ArgumentParser()
parser.add_argument('--media',type=Path,default=root/'tmp/mira-scarf12/12A')
parser.add_argument('--output',type=Path,default=root/'tmp/mira-scarf12/12A/fullcut')
args=parser.parse_args()
out=args.output
out.mkdir(exist_ok=True,parents=True)
FF=os.environ.get('FFMPEG','ffmpeg')
if FF=='ffmpeg' and (root/'openmontage/.local/bin/ffmpeg.exe').exists(): FF=str(root/'openmontage/.local/bin/ffmpeg.exe')
def media(name,hashval,folder='motion/grok01'):
    p=args.media/folder/name
    if not p.exists():p=args.media/name
    if hashlib.sha256(p.read_bytes()).hexdigest()!=hashval:raise ValueError(p)
    return p
hero=Image.open(media('12A_M02_reel_candidate_A.png','1e4759545d46cac1d1f4478fdb62a164dd85498e55a886f80193efa7a1d344be','reel')).convert('RGB')
def readvid(path,w):
    raw=sp.check_output([FF,'-v','error','-xerror','-i',str(path),'-vf','scale=in_color_matrix=bt709','-f','rawvideo','-pix_fmt','rgb24','pipe:1'])
    return np.frombuffer(raw,np.uint8).reshape(145,1248,w,3)
take=readvid(media('source.mp4','f9751467b9337d66fabd00cddff49c77650ab60993df3aae07df902189f90fa0'),704)
two=readvid(media('12A_dog_first_v2.mp4','0bc6d60cbd494f5c71c646a7924061346e54cf8728ecb29587b88313b8ce4780'),702)
size=(720,1280)
def crop(im,x,y,w,dims=size,detail=False):
    if type(im)==np.ndarray:im=Image.fromarray(im)
    h=w*dims[1]/dims[0]
    left=max(0,min(im.width-w,x-w/2))
    top=max(0,min(im.height-h,y-h/2))
    result=im.resize(dims,Image.Resampling.LANCZOS,box=(left,top,left+w,top+h))
    if detail:result=result.filter(ImageFilter.UnsharpMask(1.5,36,3))
    return result
def eased(f,n):
    u=f/(n-1)
    return u*u*(3-2*u)
def still(f,n,a,b):
    q=eased(f,n)*.54+.46*f/(n-1)
    return crop(hero,*(np.array(a)*(1-q)+np.array(b)*q),detail=True)
def frame(f,alt=False):
    if f<24: return still(f,24,(373,483,169),(372,463,230))
    if f<48: return still(f-24,24,(326,1390,313),(326,1345,358))
    if f<90: return crop(take[f-45],258,348,365)
    if f<108: return still(f-90,18,(373,512,207),(374,504,176))
    if f<126: return still(f-108,18,(725,958,164),(724,975,190))
    if f<144: return still(f-126,18,(709,1043,200),(713,1053,219))
    if f<186: return crop(take[f-141],547,652,265,detail=True)
    if f<204: return crop(take[f-141],286,242,280,detail=True)
    if f<240: return crop(take[f-158],543,634,276,detail=True)
    if f<303:return crop(two[f-158],351,624,702)
    k=f-303
    if alt:
        return crop(take[112+k],346,403,684)
    # Closing diptych shows both red V edges and matching head angles.
    z=1-.038*eased(k,33)
    im=Image.new('RGB',size,(247,240,221))
    im.paste(crop(take[112+k],261,245,418*z,(720,637),True),(0,0))
    im.paste(crop(take[112+k],540,653,307*z,(720,637),True),(0,643))
    return im
def compare():
    samples=[0,22,26,45,54,80,89,92,107,108,124,131,143,146,164,186,196,207,223,236,240,257,278,302,303,318,335,334]
    sheet=Image.new("RGB",(7*168,4*300))
    for i,t in enumerate(samples):
        r=frame(t,i==27).resize((167,297))
        dr=ImageDraw.Draw(r)
        dr.rectangle((0,0,26,16),fill='#222222')
        dr.text((1,1),str(t),fill='white')
        sheet.paste(r,(i%7*168,i//7*300))
    sheet.save(out/'compare.jpg',quality=90)
compare()
# 120 BPM, 48 kHz stereo. Plucked strings and brushed backbeat, with the answer left half a beat late.
def music():
    rate=48000
    rng=np.random.default_rng(1215)
    track=np.zeros((rate*14,2))
    def add(t,x,pan=0):
        start=int(t*rate); n=min(len(x),len(track)-start)
        track[start:start+n]+=x[:n,None]*np.sqrt([(1-pan)*.5,(1+pan)*.5])
    def pluck(t,n,gain=.14,length=.6,pan=0,kind=0):
        u=np.arange(int(rate*length))/rate
        pitch=440*2**((n-69)/12)
        ph=2*np.pi*pitch*(u+.00045*(1-np.exp(-45*u)))
        x=np.zeros_like(u)
        for i,v in enumerate(([1,.58,.20,.06,.08,.04] if not kind else [1,.35,.17,.04]),1):
            x+=v*np.sin(i*ph*(1+.00012*i*i)+.16*i)*np.exp(-(3.6+.6*i)*u/length)
        x+=rng.normal(size=len(u))*.08*np.exp(-190*u)
        x*=gain*np.minimum(1,550*u)*np.clip((length-u)*120,0,1)
        add(t,x,pan);add(t+.069,x*.095,-pan)
    def tick(t,gain,mode=0,pan=0):
        u=np.arange(int(.25*rate))/rate
        z=rng.normal(size=len(u))
        if mode==0:x=np.sin(2*np.pi*(57*u+.81*(1-np.exp(-60*u))))*np.exp(-21*u)
        elif mode==1:x=np.diff(z,prepend=0)*.24*np.exp(-68*u)
        else:x=(np.sin(2*np.pi*(630*u+.181*(1-np.exp(-300*u))))+.2*z)*np.exp(-85*u)
        add(t,gain*x*np.minimum(u*1400,1),pan)
    for bar,(bass,chord) in enumerate([(38,[57,61,66,69]),(43,[59,62,66,69]),(38,[57,61,66,69]),(47,[57,62,66,71]),(40,[55,59,62,66]),(45,[55,59,62,64]),(38,[57,61,66,71])]):
        start=bar*2
        for dt in ([0,1.25] if bar not in (5,6) else ([0] if bar==5 else [0,1])):
            tick(start+dt,.138)
            pluck(start+dt,bass if not dt or bar==6 else bass+7,.23,.84,kind=1)
        for bt in ([.25,1.06] if bar not in (5,6) else ([.09] if bar==5 else [.63])):
            for j,n in enumerate(chord):pluck(start+bt+j*.013,n,.056,.73 if bar!=6 else 1.32,(j-1.5)*.22)
        if bar!=5:
            for h in range(8):
                if bar==6 and h>3:break
                t=start+h*.25+(h%2)*.022
                tick(t,.067 if h%2 else .035,1,.38)
                if h in (2,6):tick(t,.092,2,-.3)
    for base,pan in [(0,-.26),(4.5,.26)]:
        for dt,n in [(0,78),(.27,81),(.5,76)]:pluck(base+dt,n,.157,.55,pan)
    for t,n in [(1,69),(1.29,73),(1.76,74),(2.5,71),(2.78,74),(3.29,76),(3.75,69),(4.02,73),
                (5.25,83),(5.54,81),(6.0,74),(6.29,78),(6.75,76),(7.75,71),(8.05,74),
                (8.5,78),(8.79,76),(9.25,71),(10.55,81),(11.25,81),(11.49,85),(11.76,83),
                (12.1,81),(12.625,78),(12.68,86),(13.0,74)]:
        pluck(t,n,.168 if t in (10.55,11.25,12.68) else .12,.57 if t<12 else 1.06,.27 if t==10.55 else -.22)
    for t in [3.75,4.5,7.75,8.5,12.625]:
        tick(t,.16,2);tick(t+.041,.07,1)
    # Mild stereo room return, short end fade for replay.
    for delay,g in [(965,.089),(2244,.065),(4370,.051),(6542,.037),(8117,.022)]:
        track[delay:]+=track[:-delay,::-1]*g
    track[-14400:]*=np.linspace(1,0,14400)[:,None]
    track=np.tanh(track*2.1)
    track*=.82/np.max(np.abs(track))
    return (track*32767).astype('<i2').tobytes()
def render():
    dst=out/'12A_14s_v1.mp4'
    mix=out/'score.pcm'
    mix.write_bytes(music())
    cmd=[FF,'-nostdin','-n','-loglevel','error','-f','rawvideo','-s','720x1280','-r','24','-pix_fmt','rgb24','-i','pipe:0',
         '-f','s16le','-ar','48000','-ac','2','-i',str(mix),
         '-vf','scale=out_color_matrix=bt709,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
         '-c:v','libx264','-preset','fast','-crf','15','-c:a','aac','-b:a','192k','-movflags','+faststart',str(dst)]
    with sp.Popen(cmd,stdin=sp.PIPE) as p:
        with p.stdin as fp:
            for f in range(336):fp.write(frame(f).tobytes())
        if p.wait():raise RuntimeError(dst)
    print(hashlib.sha256(dst.read_bytes()).hexdigest())
render()
