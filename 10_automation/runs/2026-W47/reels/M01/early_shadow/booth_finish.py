"""Render the four actual exposures and the original booth score."""
from pathlib import Path
import subprocess as sp
import numpy as np
from PIL import Image
import strip_live
D=Path(__file__).resolve().parent
F=next(p/'openmontage/.local/bin/ffmpeg.exe' for p in D.parents if (p/'openmontage/.local/bin/ffmpeg.exe').exists())
W=D/'fourth'
W.mkdir(exist_ok=True)

rate=48000
rng=np.random.default_rng(47)
def put(at,s,pan=0):
    i=round(at*rate)
    n=min(len(s),len(mix)-i)
    if n>0: mix[i:i+n]+=s[:n,None]*np.sqrt([1-pan,1+pan])
def bell(at,m,amp,decay,pan=0):
    t=np.arange(rate)/rate
    x=2*np.pi*440*2**((m-69)/12)*t
    s=amp*(np.sin(x)+.29*np.sin(2.002*x)*np.exp(-9*t)+.12*np.sin(3*x)*np.exp(-12*t))*(1-np.exp(-600*t))*np.exp(-t/decay)*np.minimum(1,(1-t)*20)
    put(at,s,pan)
    put(at+.047,s*.075,-pan)
def click(at,f,amp,decay):
    t=np.arange(9600)/rate
    noise=np.convolve(rng.normal(size=len(t)),np.ones(4)/2,'same')
    put(at,amp*(noise*.7+np.sin(2*np.pi*f*t)*.5)*np.exp(-t/decay)*np.minimum(1,3000*t))

def score(catch,feed,total):
    global mix
    mix=np.zeros((total*2000,2))
    for at,m in [(0,50),(.22,66),(.50,69),(2.28,47),(2.55,62),(2.85,66),(3.33,71),(3.59,69),(4.68,43),(4.95,64),(5.22,69),(5.45,71),(6.45,62),(6.50,69)]:
        bell(at,m,.085,.23 if m>55 else .37,.09 if m>55 else -.1)
    for f in (51,108,151,catch):
        at=f/24
        if f!=catch:
            for dt in (.54,.27): bell(at-dt,88,.065,.033)
        else:
            click(at-.16,810,.05,.012)
        for dt,h,v,d in [(0,730,.32,.011),(.027,205,.22,.022),(.078,470,.14,.011),(.103,140,.12,.016)]: click(at+dt,h,v,d)
    s=feed/24
    bell(catch/24+.34,78,.08,.25)
    t=np.arange(round(2.93*rate))/rate
    x=t/2.93
    v=4*x*(1-x)
    phase=2*np.pi*np.cumsum(81+59*v+2*np.sin(2*np.pi*11*t))/rate
    noise=np.convolve(rng.normal(size=len(t)),np.ones(11)/5,'same')
    put(s+.21,.035*np.sqrt(v)*(.72*np.sin(phase)+.23*np.sin(3*phase)+noise*.55))
    click(s+.21,155,.13,.025)
    click(s+3.14,210,.16,.018)
    for dt,m in [(.23,50),(.5,66),(.78,69),(1.12,71),(1.62,55),(2.1,69),(2.45,71),(3.14,50),(3.2,69),(3.29,74)]:
        bell(s+dt,m,.095,.35,-.08 if m<65 else .08)
    mix[-6000:]*=np.linspace(1,0,6000)[:,None]
    return (mix*21000/np.max(np.abs(mix))).astype('<i2').tobytes()

def frame(video,k):
    raw=sp.check_output([str(F),'-v','error','-i',str(video),'-vf',f'select=eq(n\\,{k})','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'])
    return Image.frombytes('RGB',(720,1280),raw)

def print_sequence(photos,count):
    strip_live._print(photos,0).save(W/'four_prints.png')
    with sp.Popen([str(F),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','24','-i','pipe:0','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-crf','15',str(W/'paper.mp4')],stdin=sp.PIPE) as enc:
        for k in range(count): enc.stdin.write(strip_live.frame(k/24,photos).tobytes())
        enc.stdin.close()
        if enc.wait(): raise RuntimeError('Paper render failed')

def build():
    # Use the approved cut up to the third exposure, then resume its real motion.
    base=D/'wide01/three_photos.mp4'
    ext=W/'extended.mp4'
    start=157
    catch=start+209-145
    feed=start+258-145
    count=120
    grade="curves=r='0/0 0.28/0.28 0.58/0.61 0.82/0.856 1/1':g='0/0 0.25/0.25 0.52/0.567 0.69/0.745 1/1':b='0/0 0.25/0.25 0.52/0.575 0.65/0.713 1/1'"
    sp.run([str(F),'-v','error','-y','-i',str(ext),'-vf',
        'trim=start_frame=145:end_frame=258,setpts=PTS-STARTPTS,scale=720:1280:in_color_matrix=bt709,format=gbrp,'+grade+',scale=out_color_matrix=bt709,format=yuv420p,setsar=1',
        '-an','-c:v','libx264','-crf','14','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',str(W/'reaction.mp4')],check=True)
    photos=[frame(base,48).crop((0,106,720,826)),frame(base,105).crop((151,65,567,481)),
            frame(base,154).crop((0,35,720,755)),frame(W/'reaction.mp4',64).crop((106,154,614,662))]
    print_sequence(photos,count)
    filters=("[0:v:0]trim=end_frame=157,setpts=PTS-STARTPTS,setsar=1[a];"
             "[1:v:0]split[x][y];[y]drawbox=color=white:t=fill[z];"
             "[x][z]blend=all_expr='A+(B-A)*max(0,1-abs(N-65)/2)'[b];"
             "[a][b][2:v:0]concat=n=3:v=1:a=0,format=yuv420p[v]")
    sp.run([str(F),'-v','error','-y','-i',str(base),'-i',str(W/'reaction.mp4'),'-i',str(W/'paper.mp4'),
            '-f','s16le','-ar','48000','-ac','2','-i','pipe:0','-filter_complex',filters,'-map','[v]','-map','3:a',
            '-r','24','-fps_mode','cfr','-c:v','libx264','-crf','16','-color_primaries','bt709','-color_trc','bt709',
            '-colorspace','bt709','-color_range','tv','-c:a','aac','-b:a','192k','-movflags','+faststart',
            str(W/'one_more_v1.mp4')],input=score(catch,feed,feed+count),check=True)

if __name__=='__main__':
    build()
