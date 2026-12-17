"""Mira 14B window reshoot. Requires two verified R1 Grok sources and FFmpeg."""
import os,sys,wave,hashlib,subprocess as sp
from pathlib import Path
import numpy as np
from PIL import Image
ff=os.environ.get('FFMPEG','ffmpeg')
folder=Path(sys.argv[1])
files=[folder/('R1_'+s+'.mp4') for s in ['reveal','nuzzle']]
for p,h in zip(files,['873922ea4de6b10ec6838c28c9717b9d1646be53d8c71f4479a24aa03466c071','8a50b4549167745024504a8eb5f156ebb404a906b855ae889a3fba0d13e4a80b']):
    if hashlib.sha256(p.read_bytes()).hexdigest()!=h:raise SystemExit('Use correct R1 take: '+p.name)
sr=48000
def score(flow=False,final=False):
    rng=np.random.default_rng(14127)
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
        place(t0,a*env*grain*v,pan)
    t=np.arange(N)/sr
    for p in [-.75,.75]:place(0,.00145*noise(t,184),p)
    for at,duration,pan in [(.27,.30,-.25),(.93,.19,-.18),(1.32,.27,-.20),(1.85,.54,.13),(2.4,.54,-.08),(3.42,.47,.05),(5.82,.4,.22),(8.23,.55,.08),(11.63,.50,.22),(12.58,.68,.13)]:
        if final:
            if at>5 and at<11:continue
            brush(at,duration*.82,.0016 if at>5 else .0045,pan)
        else:
            if flow:at=at*8/9 if at<6.2 else at-.44 if at<10 else at+.18
            brush(at,duration,.008 if at>5 else .014,pan)
    # Isolated notes follow the white paw. The first full voicing waits for the reveal.
    for at,key in [(.44,74),(1.36,77),(2.16,81),(2.64,76),(3.53,74)]:
        note(at*8/9 if flow and not final else at,key,.028 if final else .035,.18,.16,1)
    for at,root,keys in [(4.10,41,[57,64,67,72]),(5.94,45,[55,60,64,69]),(7.74,38,[53,60,65,69]),(9.53,43,[55,59,62,69]),(11.48,36,[55,62,64,67])]:
        note(at,root,.047,.68,-.08,1)
        for i,key in enumerate(keys):
            note(at+.036+i*.048,key,.019+(i==3)*.007,.61,-.25+i*.15)
    for tm,k in [(4.97,76),(5.41,74),(6.59,72),(6.89,76),(7.29,79),(8.63,77),(9.07,74),(10.34,71),(10.81,69),(11.47,72),(12.43,79),(12.61,84)]:
        note(tm,k,.033 if tm<11 else .023,.39 if tm<11 else .54,.13,2 if tm>12 else 0)
    # Soft trilling texture for the last cheek rub.
    t=np.arange(round(2.47*sr))/sr
    phase=2*np.pi*(24.9*t+.23*np.sin(2*np.pi*1.1*t))
    purr=sum(np.sin(k*phase+.75*k)/k for k in range(3,10))
    purr=(purr+.08*noise(t,53))*(.55+.35*np.sin(2*np.pi*.9*t))
    place(11.53,.026*purr*np.minimum(t/.61,1),.17)
    dry=stereo.copy()
    for i in range(30):
        delay=int((.024+.015*i+rng.random()*.006)*sr)
        stereo[delay:]+=.065*np.exp(-i/14)*dry[:-delay,::(-1 if i%2 else 1)]
    stereo[:2400]*=np.linspace(0,1,2400)[:,None]
    stereo[-20200:]*=np.linspace(1,0,20200)[:,None]**1.25
    stereo*=.77/np.max(np.abs(stereo))
    with wave.open(str(folder/('R1_master.wav' if final else 'R1_flow.wav' if flow else 'R1_score.wav')),'wb') as dest:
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
def sequence():
    lead=[]
    for j,pic in enumerate(decode(0)):
        if j<135:yield pic
        elif j<140:lead.append(pic)
    for j,pic in enumerate(decode(1)):
        if j<5:
            yield Image.blend(lead[j],pic,(j+1)/6)
        elif j<73:yield pic
        elif 112<=j<240:
            # Cut forward on the bend and keep the two faces together.
            amount=max(0,1-(j-112)/76)
            z=1+.195*amount**2
            w,h=720/z,1280/z
            left=(720-w)*.78
            top=(1280-h)*.46
            yield pic.resize((720,1280),Image.Resampling.LANCZOS,box=(left,top,left+w,top+h)) if z>1 else pic
def render():
    out=folder/'Mira_14B_R1_14s.mp4'
    if out.exists():raise FileExistsError(out)
    cmd=[ff,'-v','error','-nostdin','-n','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-framerate','24','-i','pipe:0','-i',str(folder/'R1_score.wav'),'-map','0:v:0','-map','1:a:0','-sn',
         '-vf','scale=1080:1920:flags=lanczos:out_color_matrix=bt709,format=yuv420p,setsar=1',
         '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
         '-c:v','libx264','-preset','fast','-crf','16','-af','volume=-1dB','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out)]
    with sp.Popen(cmd,stdin=sp.PIPE) as proc:
        for i,pic in enumerate(sequence()):proc.stdin.write(pic.tobytes())
        proc.stdin.close()
        if proc.wait() or i!=335:raise RuntimeError('unexpected output')
def continuous(final=False):
    # Keep the bend intact. 378 source frames in 14 seconds, then sample 24 fps.
    def all_frames():
        lead=[]
        for i,pic in enumerate(decode(0)):
            if i<137:yield pic
            elif i<140:lead.append(pic)
        for i,pic in enumerate(decode(1)):
            if i<3:yield Image.blend(lead[i],pic,(i+1)/4)
            else:yield pic
    out=folder/('Mira_14B_Window_14s.mp4' if final else 'Mira_14B_R1_Flow_14s.mp4')
    if out.exists():raise FileExistsError(out)
    cmd=[ff,'-v','error','-nostdin','-n','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-framerate','24','-i','pipe:0','-i',str(folder/('R1_master.wav' if final else 'R1_flow.wav')),'-map','0:v:0','-map','1:a:0','-sn',
         '-vf','scale=1080:1920:flags=lanczos:out_color_matrix=bt709,format=yuv420p,setsar=1',
         '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
         '-c:v','libx264','-preset','fast','-crf','16','-af','volume=-1dB','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out)]
    # Integrate a single-frame shutter at 24 fps with no skipped action.
    prev=None
    count=0
    with sp.Popen(cmd,stdin=sp.PIPE) as proc:
        for idx,pic in enumerate(all_frames()):
            if final:
                # Preserve every original paw and camera-pullback frame.
                u=max(0,(count-139)/196)
                pos=count+41*(u-.076*np.sin(2*np.pi*u))
                if count==335:pos=376
            else:pos=(count+.5)*9/8-.5
            if pos<=idx:
                proc.stdin.write(Image.blend(prev,pic,pos-idx+1).tobytes() if prev is not None else pic.tobytes())
                count+=1
            prev=pic
        proc.stdin.close()
        if proc.wait() or count!=336:raise RuntimeError('unexpected output')
if __name__=='__main__':
    final='--final' in sys.argv
    flow='--flow' in sys.argv or final
    score(flow,final)
    if '--sound' not in sys.argv:
        continuous(final) if flow else render()
