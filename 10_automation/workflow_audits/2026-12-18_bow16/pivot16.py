"""16B second shoot and tracking edit. Requires earlier R1 folder and signed Grok B3."""
import sys, os, subprocess as sp, hashlib
from pathlib import Path
import numpy as np
from PIL import Image
root=Path(sys.argv[1])
ff=os.environ.get('FFMPEG','ffmpeg')
if hashlib.sha256((root/'B2.mp4').read_bytes()).hexdigest()!='ffb610899126f31e57369d175452d647fe0973d784c5dcfb66dfe1bdf406edeb':
    raise ValueError('B2 does not match')
src=root/'B3.mp4'
if hashlib.sha256(src.read_bytes()).hexdigest()!='37b57b5336498f824d4c17d39a0197ee4a41979fc0bb4d8a8d96f27171f51d56':
    raise ValueError('B3 does not match')
def read(src):
    cmd=[ff,'-nostdin','-v','error','-xerror','-i',str(src),'-map','0:v:0','-vf','format=rgb24','-fps_mode','passthrough','-f','rawvideo','pipe:1']
    with sp.Popen(cmd,stdout=sp.PIPE) as p:
        while True:
            data=p.stdout.read(704*1248*3)
            if not data:break
            yield Image.frombytes('RGB',(704,1248),data)
        if p.wait():raise ValueError('decode')
def clip(x):return np.clip(x,0,1)
def sm(x):
    u=clip(x)
    return u*u*(3-2*u)
def view(p,w,x,y):
    h=w*16/9
    l=max(0,min(704-w,x-w/2))
    a=max(0,min(1248-h,y-h/2))
    return p.resize((720,1280),Image.Resampling.LANCZOS,box=(l,a,l+w,a+h))
def carpet(im,strength):
    # Composite the carpet detail from this same moving shot over the brass glint.
    pic=np.array(im)
    rgb=pic[816:853,287:397].astype('f')
    r,g,b=rgb.transpose(2,0,1)
    y,x=np.mgrid[816:853,287:397]
    edge=sm((1-((y-837)/13.5)**2-((x-341)/44.)**2)*4)
    alpha=sm((g-17)/23)*sm((r-b-10)/28)*edge
    weave=pic[816:853,182:292].astype('f')
    weave=weave*np.clip(.89-(x-305)/133,.35,.88)[:,:,None]
    a=alpha[:,:,None]*strength
    pic[816:853,287:397]=rgb*(1-a)+weave*a
    return Image.fromarray(pic)
def shot1(i,p):
    if i>=116:
        # Cut to the last half turn of the key as the mechanism comes to rest.
        q=sm((i-116)/29)
        return view(p,360-46*q,420+24*q,921+29*q)
    if i<36:
        u=i/36
        return view(p,296+69*u,305+32*u,363+55*u)
    # Cut on the beat to the spinning pumps; only after the insert is there a pullback.
    q=sm((i-76)/34)
    w=262+86*sm((i-36)/40)
    bottom=875
    if i<86:p=carpet(p,1-sm((i-76)/9))
    return view(p,w+(702-w)*q,354-2*q,(bottom-w*8/9)*(1-q)+624*q)
def corrections(i):
    track=[(0,0,0),(80,0,0),(97,6,-1),(104,4,-5),(110,5,-9),(117,6,-9),(121,8,-8),(125,14,-7),(128,24,-6),(131,36,-5),(134,44,-4),(138,45,-4),(145,47,-6),(152,52,-7),(162,52,-7),(170,53,-6),(173,48,-4),(176,32,-3),(182,29,-2),(190,29,-2),(198,24,0),(220,24,-2),(240,24,-2)]
    a,x,y=zip(*track)
    g=np.arange(-4,5);w=np.exp(-(g/2.8)**2);w/=w.sum()
    return [np.dot(w,np.interp(i+g,a,v)) for v in (x,y)]
def plate(p):
    # Keep the stage stationary and recover the brass pivot when the shoe obscures it.
    y,x=np.mgrid[800:863,0:704]
    r=((x-340)/39.5)**2+((y-838)/8.4)**2
    rim=((x-340)/39.5)**2+((y-841)/9.4)**2
    brass=np.array([198,144,64],dtype='f')*(.58+.29*np.sin(.115*x+.2)+.61*np.exp(-((x-313)/4)**2)+.53*np.exp(-((x-347)/3)**2))[:,:,None]
    face=np.array([208,157,108],dtype='f')*(.80+.14*np.cos(.082*x)+.06*np.sin(.21*x))[:,:,None]
    lip=sm((1.04-r)*10)[:,:,None]
    gold=brass*(1-lip)+(face+32*sm((r-.6)*3)[:,:,None])*lip
    return x,y,np.clip(gold,0,255),np.maximum(sm((1.04-rim)*9),lip[:,:,0])
def anchored(p,i,deck):
    dx,dy=corrections(i)
    if dx<.01:return p
    overlay=p.transform(p.size,Image.Transform.AFFINE,(1,0,-dx,0,1,-dy),Image.Resampling.BICUBIC)
    fg=np.asarray(overlay).copy()
    m=np.asarray(p)
    x,y,gold,alpha=deck
    a=fg[800:863].astype('f')
    r,g,b=a.transpose(2,0,1)
    source=((x-340-dx)/43)**2+((y-839.5-dy)/12.)**2
    prev=sm((1.24-source)*5)*sm((r-g-3)/16)*sm((g-b+6)/17)*sm((y-dy-829)/4)
    # Remove the off-axis brass reflection only inside the original pivot ellipse.
    grain=m[853:866,190:405].astype('f')
    texture=grain[(y-800)%13,x%215]*.65
    shade=sm((y-dy-828)/15)
    color=np.stack([156-106*shade,41-28*shade,45-25*shade],axis=-1)
    shadow=color*.90+.28*texture
    shadow*=np.clip(1+(834+dy-y)*.009,.79,1.23)[:,:,None]
    shoe=np.maximum(1-sm((r-g-8)/19),sm((g-51)/18)*(1-sm((y-dy-829)/4)))
    amount=sm((i-77)/23)*(1-sm((i-186)/6)+sm((i-211)/6))
    disc=alpha*(1-shoe)
    contact=np.clip(.86+.15*np.cos(x*.09),.7,1)
    deckrgb=a+(shadow-a)*prev[:,:,None]
    # Ground the sole with a narrow contact penumbra.
    contact*=.72+.28*sm((y-838)/7)
    deckrgb+=((gold*contact[:,:,None])-deckrgb)*disc[:,:,None]
    fg[800:863]=np.clip(a+(deckrgb-a)*amount,0,255)
    # The dancer and her partner move together relative to the brass axis.
    y,x=np.mgrid[834:906,0:704]
    weight=sm((887-y-.00037*(x-340)**2)/17)
    fg[834:906]=fg[834:906]*weight[:,:,None]+m[834:906]*(1-weight[:,:,None])
    fg[906:]=m[906:]
    return Image.fromarray(fg)
def shot2(i,p,deck):
    img=anchored(p,i,deck)
    zoom=1+.54*sm((i-19)/88)+.04*sm((i-135)/70)
    w=702/zoom
    return view(img,w,352-(702-w)*.005,624-(702-w)*.44)
def frames(sample=None):
    for i,p in enumerate(read(src)):
        if i==141:last=p
        if sample is None or i in sample:yield i,shot1(i,last if i>141 else p)
    for i,p in enumerate(read(root/'B2.mp4')):
        if not i:deck=plate(p);continue
        if i>=240:continue
        if sample is None or i+144 in sample:yield i+144,shot2(i,p,deck)
def test():
    for tag,seq,w,h in [('story',[0,14,27,35,36,43,56,64,74,78,82,86,96,115,135,144,145,180,229,246,262,276,300,351],135,240),
                        ('pivots',[144+i for i in range(85,181,4)],184,104)]:
        out=Image.new('RGB',(6*w,4*h))
        for j,(i,p) in enumerate(frames(seq)):
            if tag=='pivots':
                z=1+.54*sm((i-144-19)/88)+.04*sm((i-144-135)/70)
                yc=int(640+(838-624+(702-702/z)*.44)*z*720/702)
                p=p.crop((176,yc-132,544,yc+76))
            out.paste(p.resize((w,h)),(j%6*w,j//6*h))
        out.save(root/(tag+'.jpg'),quality=96)
sr=48000
def score():
    rng=np.random.default_rng(161218)
    N=16*sr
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
    # The sound of the key comes only after the carpet has left the frame.
    for tm,b,keys in [(.05,50,[57,65,69]),(1.51,46,[53,62,69]),(2.98,43,[58,62,69]),(4.38,45,[57,61,67]),(5.61,50,[57,65,69]),(9.93,50,[57,65,69]),(11.02,46,[53,62,69]),(12.11,43,[55,62,70]),(13.2,45,[55,61,64]),(14.21,38,[57,62,65]),(15.05,50,[57,65,69,76])]:
        chord(tm,b,keys,.55,.032)
    for tm,key in [(.05,74),(.54,77),(1.03,81),(1.51,86),(2.24,84),(2.49,81),(2.98,82),(3.47,81),(3.95,79),(4.38,76),(4.84,73),(5.61,74),(6.43,69),(8.28,76),(9.23,81),(9.93,86),(10.29,81),(10.65,77),(11.02,74),(11.38,77),(11.74,81),(12.11,82),(12.47,86),(12.83,89),(13.20,88),(13.56,85),(14.21,74),(15.05,86)]:
        note(tm,key,.024 if key>81 else .031,.49 if tm<9 else .41,.24 if tm>14.9 else -.1,2 if tm>=3.95 else 0)
    for tm in [3.98,4.15,4.34,4.55,4.79,5.06,5.41,5.83]:tick(tm)
    for tm in [.04,1.42,2.7,3.94,6.44,7.91,10.21,11.52,13.84]:
        brush(tm,.74,.0029,.1)
    dry=stereo.copy()
    for i in range(30):
        delay=int((.024+.015*i+rng.random()*.006)*sr)
        stereo[delay:]+=.065*np.exp(-i/14)*dry[:-delay,::(-1 if i%2 else 1)]
    stereo[:2400]*=np.linspace(0,1,2400)[:,None]
    stereo[-20200:]*=np.linspace(1,0,20200)[:,None]**1.25
    stereo*=.77/np.max(np.abs(stereo))
    with wave.open(str(root/'B3_master.wav'),'wb') as dest:
        dest.setparams((2,2,sr,N,'NONE','raw'))
        dest.writeframes((stereo*32767).astype('<i2').tobytes())
def render():
    score()
    output=root/'Mira_16B_Pivot_16s.mp4'
    cmd=[ff,'-v','error','-nostdin','-n','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-framerate','24','-i','pipe:0','-i',str(root/'B3_master.wav'),'-map','0:v:0','-map','1:a:0','-sn',
         '-vf','scale=1080:1920:flags=lanczos:out_color_matrix=bt709,format=yuv420p,setsar=1',
         '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
         '-c:v','libx264','-preset','fast','-crf','16','-af','loudnorm=I=-17:TP=-2:LRA=9','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',str(output)]
    with sp.Popen(cmd,stdin=sp.PIPE) as enc:
        for i,p in frames():enc.stdin.write(p.tobytes())
        enc.stdin.close()
        if enc.wait() or i!=383:raise ValueError('encode')
if __name__=='__main__':
    import wave
    render() if '--movie' in sys.argv else test()
