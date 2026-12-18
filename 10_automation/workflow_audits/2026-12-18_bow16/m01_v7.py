"""M01 16B trial, one Grok take. Pass the folder with the original MP4."""
import hashlib, os, subprocess as sp, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image

ff=os.environ.get('FFMPEG','ffmpeg')
root=Path(sys.argv[1])
src=root/'Mira_16B_M01_v7_Grok_15s.mp4'
if hashlib.sha256(src.read_bytes()).hexdigest()!='6ef25084cbca27f35325c73e868fb62cb2cf5a3f2c4b7c9c24e8ba875ce2c966':
    raise ValueError('Unexpected take')
sr=48000
def frames():
    cmd=[ff,'-nostdin','-v','error','-xerror','-i',str(src),'-map','0:v:0','-pix_fmt','rgb24','-f','rawvideo','pipe:1']
    with sp.Popen(cmd,stdout=sp.PIPE) as dec:
        for j in range(361):
            raw=dec.stdout.read(1088*1920*3)
            if 52<=j<77: continue
            p=Image.frombytes('RGB',(1088,1920),raw)
            # Keep facial shots at source scale, shave only four columns on each side.
            if j<77 or j>=141:
                yield p.crop((4,0,1084,1920))
                continue
            # Let the velvet read as carpet, then ease out with the original camera.
            t=max(0.,min(1.,(j-110)/31))
            t=t*t*(3-2*t)
            w=830+250*t
            bottom=1520+400*t
            cx=544+26*max(0.,(108-j)/31)**2
            yield p.resize((1080,1920),Image.Resampling.LANCZOS,box=(cx-w/2,bottom-w*16/9,cx+w/2,bottom))
        if dec.stdout.read(1) or dec.wait():raise ValueError('Decode failed or frame count changed')

# Same instrument design as pivot16.py. New cues follow the M01 performance.
def score():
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
    for tm,b,keys in [(.03,50,[57,65,69]),(1.32,46,[53,62,69]),(2.59,43,[58,62,69]),(3.88,45,[57,61,67]),(5.2,50,[57,65,69]),(6.81,46,[53,62,69]),(8.48,45,[57,61,64]),(9.35,50,[57,65,69]),(10.34,46,[53,62,69]),(11.33,43,[55,62,70]),(12.13,45,[55,61,64]),(12.94,50,[57,65,69,76])]:
        chord(tm,b,keys,.49,.031)
    for tm,key in [(.03,74),(.46,77),(.89,81),(1.32,86),(1.96,84),(2.167,81),(2.59,82),(3.02,81),(3.45,79),(3.88,76),(4.31,73),(4.74,69),(5.2,74),(5.8,69),(6.81,76),(7.64,81),(8.48,85),(9.35,86),(9.68,81),(10.01,77),(10.34,74),(10.67,77),(11,81),(11.33,82),(11.62,79),(12.13,73),(12.94,86),(13.17,81)]:
        note(tm,key,.024 if key>81 else .031,.47 if tm<9 else .38,.24 if tm>12 else -.1,2 if tm>=4.31 else 0)
    for tm in [4.44,4.63,4.84,5.07,5.34,5.67,6.07,6.56]:tick(tm)
    for tm in [.03,1.75,2.71,3.9,5.26,6.58,8.12,9.63,10.58,11.24]:
        brush(tm,.7,.0029,.1)
    dry=stereo.copy()
    for i in range(30):
        delay=int((.024+.015*i+rng.random()*.006)*sr)
        stereo[delay:]+=.065*np.exp(-i/14)*dry[:-delay,::(-1 if i%2 else 1)]
    stereo[:2400]*=np.linspace(0,1,2400)[:,None]
    stereo[-20200:]*=np.linspace(1,0,20200)[:,None]**1.25
    stereo*=.77/np.max(np.abs(stereo))
    with wave.open(str(root/'M01_16B_v7.wav'),'wb') as dest:
        dest.setparams((2,2,sr,N,'NONE','raw'))
        dest.writeframes((stereo*32767).astype('<i2').tobytes())
def render():
    score()
    output=root/'Mira_16B_M01_v7_14s.mp4'
    cmd=[ff,'-v','error','-nostdin','-n','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-framerate','24','-i','pipe:0','-i',str(root/'M01_16B_v7.wav'),'-map','0:v:0','-map','1:a:0','-sn',
         '-vf','scale=1080:1920:flags=lanczos:out_color_matrix=bt709,format=yuv420p,setsar=1',
         '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
         '-c:v','libx264','-preset','fast','-crf','16','-af','loudnorm=I=-17:TP=-2:LRA=9','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',str(output)]
    with sp.Popen(cmd,stdin=sp.PIPE) as enc:
        for i,p in enumerate(frames()):enc.stdin.write(p.tobytes())
        enc.stdin.close()
        if enc.wait() or i!=335:raise ValueError('encode')
if __name__=='__main__':
    render()
