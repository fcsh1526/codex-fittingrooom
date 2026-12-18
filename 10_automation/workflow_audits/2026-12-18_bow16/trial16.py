"""16A/B trial assembly. Reuse the original Mira 14B instrument synthesis, new cues and timing."""
import os,sys,wave,hashlib,subprocess as sp
from pathlib import Path
import numpy as np
from PIL import Image
ff=os.environ.get('FFMPEG','ffmpeg')
folder=Path(sys.argv[1])
files=[folder/(s+'.mp4') for s in ('A1','B1','B2')]
hashes=['8017814CE1102B8A274F2BA44291E30E78699CF6CB1DD77AA37AB0D03F9A4B4E','4C034498961BBA8B9F1904490C16F740B7C8D732C534DF1B4415B0B7B0908750','FFB610899126F31E57369D175452D647FE0973D784C5DCFB66DFE1BDF406EDEB']
for file,digest in zip(files,hashes):
    if hashlib.sha256(file.read_bytes()).hexdigest().upper()!=digest:raise ValueError(file)
sr=48000
def score(k):
    rng=np.random.default_rng(161218)
    N=14*sr
    stereo=np.zeros((N,2))
    def place(t,s,pan=0):
        a=max(0,round(sr*t))
        if a>=N:return
        u=s[:N-a]
        stereo[a:a+len(u)]+=u[:,None]*np.sqrt([1-pan,1+pan])
    def noise(t,n):
        return np.convolve(rng.normal(size=len(t)),np.ones(n)/np.sqrt(n),mode='same')
    def note(tm,key,vol,length=.5,pan=0,kind=0):
        t=np.arange(int(sr*length*6))/sr
        f=440*2**((key-69)/12)
        x=t*2*np.pi*f
        snd=np.zeros_like(t)
        coefs=[[1,.43,.16,.06,.028,.02],[1,.7,.33,.2,.09,.045],[1,.08,.004,.14,.025]][kind]
        for k,g in enumerate(coefs,1):
            freq=k*(1+.00016*(k*k-1))
            y=(np.sin(freq*x)+.54*np.sin(freq*x*1.0014+.01))
            snd+=g*y*np.exp(-t*(1+.46*(k-1))/length)
        snd*=1-np.exp(-t*260)
        snd+=.055*noise(t,10)*np.exp(-t/.018)
        place(tm,snd*vol,pan)
    def brush(t0,dur,v,pan):
        t=np.arange(int(sr*dur))/sr
        a=noise(t,28)
        a-=np.convolve(a,np.ones(185)/185,'same')
        env=np.sin(np.pi*t/dur)**2
        grain=(.78+.17*np.cos(2*np.pi*35*t)+.05*np.cos(2*np.pi*64*t))
        place(t0,a*env*grain*v*.24,pan)
    t=np.arange(N)/sr
    for p in [-.75,.75]:place(0,.00046*noise(t,184),p)
    def chord(tm,bass,voicing,d=.45,loud=.032):
        note(tm,bass,loud,d*1.2,-.14,1)
        for i,n in enumerate(voicing):
            note(tm+.03+i*.044,n,loud*.54,d,-.3+.18*i)
    def tick(at,p=.25):
        tt=np.arange(2600)/sr
        place(at,(noise(tt,7)+.43*np.sin(18300*tt))*np.exp(-tt/.007)*.013,p)
    if k=='A':
        # Three plucks, the pull, the same motif returning on the little box.
        for at,d,pan in [(.34,.44,.29),(1.15,.45,.2),(1.75,.64,.19),(3.05,1,-.05),(6.22,.52,-.1),(9.11,.85,.06),(11.3,.4,.07),(12.48,.31,.36),(13.18,.47,.4)]:
            brush(at,d,.005 if at<3 else .0028,pan)
        for tm,key in [(0.27,74),(.83,77),(1.39,81),(2.21,76),(2.49,74),(3.05,72),(3.61,69),(4.17,72),(4.73,74),(5.01,77),(6.41,79),(6.97,76),(7.25,74),(7.81,72),(8.65,69),(9.21,67),(9.49,69),(9.77,72),(10.33,74),(10.89,77),(11.45,81),(12.29,83),(12.57,81),(13.13,79)]:
            note(tm,key,.029,.24 if tm<12.9 else .62,.15,1 if tm<5 else 0)
        for tm,b,keys in [(1.39,50,[57,60,65]),(2.49,43,[59,65,69]),(3.61,48,[55,64,71]),(4.73,41,[57,64,67]),(5.85,47,[57,62,65]),(6.97,40,[55,62,67]),(8.09,45,[55,60,64]),(9.21,43,[53,59,64]),(10.33,38,[57,60,65]),(11.45,43,[55,59,65]),(12.57,48,[55,64,71,74])]:
            chord(tm,b,keys,.48 if tm<12 else .7,.032 if tm<3 else .041)
        tick(12.56)
    else:
        # A fragment of a waltz gradually stops. The touch restarts it, not the key.
        for tm,b,keys in [(.05,50,[57,65,69]),(1.25,46,[53,62,69]),(2.45,43,[58,62,69]),(3.72,45,[57,61,67]),(8.39,50,[57,65,69]),(9.41,46,[53,62,69]),(10.43,43,[55,62,70]),(11.45,45,[55,61,64]),(12.34,38,[57,62,65]),(13.05,50,[57,65,69,76])]:
            chord(tm,b,keys,.55,.032)
        for tm,key in [(.05,74),(.45,77),(.85,81),(1.25,86),(1.85,84),(2.05,81),(2.45,82),(2.85,81),(3.25,79),(3.72,76),(4.32,73),(5.15,69),(7.12,76),(7.79,81),(8.39,86),(8.73,81),(9.07,77),(9.41,74),(9.75,77),(10.09,81),(10.43,82),(10.77,86),(11.11,89),(11.45,88),(11.79,85),(12.34,74),(13.05,86)]:
            note(tm,key,.024 if key>81 else .031,.49 if tm<8 else .41,.24 if tm>12.9 else -.1,2)
        for tm in [2.58,2.78,2.99,3.22,3.49,3.8,4.15,4.59,5.16]:tick(tm)
        for tm in [.02,1.42,2.4,4.36,6.67,8.62,9.94,11.87]:
            brush(tm,.74,.0029,.1)
    dry=stereo.copy()
    for i in range(30):
        delay=int((.024+.015*i+rng.random()*.006)*sr)
        stereo[delay:]+=.065*np.exp(-i/14)*dry[:-delay,::(-1 if i%2 else 1)]
    stereo[:2400]*=np.linspace(0,1,2400)[:,None]
    stereo[-20200:]*=np.linspace(1,0,20200)[:,None]**1.25
    stereo*=.77/np.max(np.abs(stereo))
    with wave.open(str(folder/(k+'.wav')),'wb') as dest:
        dest.setparams((2,2,sr,N,'NONE','raw'))
        dest.writeframes((stereo*32767).astype('<i2').tobytes())
def decode(index):
    cmd=[ff,'-v','error','-nostdin','-xerror','-i',str(files[index]),'-map','0:v:0','-vf','scale=720:1280:flags=lanczos,format=rgb24','-fps_mode','passthrough','-f','rawvideo','pipe:1']
    with sp.Popen(cmd,stdout=sp.PIPE) as proc:
        while True:
            data=proc.stdout.read(720*1280*3)
            if not data: break
            yield Image.frombytes('RGB',(720,1280),data)
        if proc.wait():raise RuntimeError('source decode failed')
def smooth(v):
    v=min(1,max(0,v))
    return v*v*(3-2*v)
def framepic(p,z,cx,cy):
    if z<=1:return p
    w,h=720/z,1280/z
    l=(720-w)*cx
    top=(1280-h)*cy
    return p.resize((720,1280),Image.Resampling.BICUBIC,box=(l,top,l+w,top+h))
def retime(idx,times):
    seq=iter(decode(idx))
    pic=prev=next(seq)
    n=0
    for x in times:
        while n<x:
            prev,pic=pic,next(seq)
            n+=1
        f=n-x
        yield Image.blend(pic,prev,smooth(f)) if f>0 else pic
    for pic in seq:pass
def frames(k):
    if k=='A':
        yield from retime(0,[i+24*smooth((i-20)/241) for i in range(336)])
    else:
        # Hold the box below the frame until the second turn.
        tail=[]
        for i,p in enumerate(retime(1,[i+21*smooth((i-16)/98) for i in range(124)])):
            z=1+.35*smooth((i-1)/32)*(1-smooth((i-47)/19))
            p=framepic(p,z,.5,.055)
            # Grok's wide take is vertically compressed relative to the next take.
            h=14.8*smooth((i-66)/39)
            if h:p=p.resize((720,1280),Image.Resampling.BICUBIC,box=(0,h*.452,720,1280-h*.548))
            if i<120:yield p
            else:tail.append(p)
        for i,p in enumerate(retime(2,[i+25*smooth(i/110) for i in range(216)])):
            if i<len(tail):p=Image.blend(tail[i],p,(i+1)/5)
            z=1+.12*smooth((i-32)/51)+.075*smooth((i-149)/55)
            yield framepic(p,z,.53,.15)
def render(k):
    target=folder/('Mira_16'+k+('_14s.mp4' if k=='A' else '_14s_v2.mp4'))
    if target.exists():raise FileExistsError(target)
    score(k)
    cmd=[ff,'-v','error','-nostdin','-n','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-framerate','24','-i','pipe:0','-i',str(folder/(k+'.wav')),'-map','0:v:0','-map','1:a:0','-sn',
         '-vf','scale=1080:1920:flags=lanczos:out_color_matrix=bt709,format=yuv420p,setsar=1',
         '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
         '-c:v','libx264','-preset','fast','-crf','16','-af','loudnorm=I=-17:TP=-2:LRA=9','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',str(target)]
    with sp.Popen(cmd,stdin=sp.PIPE) as proc:
        for i,p in enumerate(frames(k)):proc.stdin.write(p.tobytes())
        proc.stdin.close()
        if proc.wait() or i!=335:raise RuntimeError('encode failed')
if __name__=='__main__':
    for k in (sys.argv[2] if len(sys.argv)>2 else 'AB'):render(k)
