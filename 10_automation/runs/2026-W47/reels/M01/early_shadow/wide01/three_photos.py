"""Mira booth, three exposures. Run with Python and NumPy. Inputs stay local."""
from pathlib import Path
import subprocess
import numpy as np

D = Path(__file__).resolve().parent
ff = next(p/'openmontage/.local/bin/ffmpeg.exe' for p in D.parents if (p/'openmontage/.local/bin/ffmpeg.exe').exists())
close = D.parent/'take02/collar.mp4'
wide = D/'wide.mp4'
grade = "curves=r='0/0 0.28/0.28 0.58/0.61 0.82/0.856 1/1':g='0/0 0.25/0.25 0.52/0.567 0.69/0.745 1/1':b='0/0 0.25/0.25 0.52/0.575 0.65/0.713 1/1'"
# Frame numbers are zero based. Preserve motion through the shutter.
a = "[0:v:0]trim=start_frame=40:end_frame=91,setpts=PTS-STARTPTS,scale=720:1280:in_color_matrix=bt709,format=gbrp,setsar=1,split[n0][n1];[n1]"+grade+"[ng];[n0][ng]blend=all_expr='A+(B-A)*min(1,0.45+N/40)',fade=t=out:s=49:n=2:color=white,format=gbrp[a]"
b = "[1:v:0]trim=start_frame=10:end_frame=67,setpts=PTS-STARTPTS,crop=564:1002:68:78,scale=720:1280:in_color_matrix=bt709,format=gbrp,setsar=1,"+grade+",fade=t=in:s=0:n=3:color=white,fade=t=out:s=55:n=2:color=white,format=gbrp[b]"
c = "[0:v:0]trim=start_frame=103:end_frame=145,setpts=PTS-STARTPTS,scale=720:1280:in_color_matrix=bt709,format=gbrp,setsar=1,"+grade+",fade=t=in:s=0:n=3:color=white,format=gbrp[c]"
# Third exposure uses the actual last smile. A brief flash resolves to its still.
end = "[a][b][c]concat=n=3:v=1:a=0,fps=24,tpad=stop_mode=clone:stop=20,trim=end_frame=165,format=gbrp,split[u][v];[v]lutrgb=r=255:g=255:b=255[white];[u][white]blend=all_expr='A+(B-A)*max(0,1-abs(N-152)/2)',scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[out]"
rate=48000
mix=np.zeros((165*2000,2))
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
for at,m in [(0,50),(.22,66),(.50,69),(2.28,47),(2.55,62),(2.85,66),(3.33,71),(3.59,69),(4.68,43),(4.95,64),(5.22,69),(5.45,71),(6.45,62),(6.50,69)]:
    bell(at,m,.085,.23 if m>55 else .37,.09 if m>55 else -.1)
for f in (51,108,151):
    at=f/24
    for dt in (.54,.27): bell(at-dt,88,.065,.033)
    for dt,h,v,d in [(0,730,.32,.011),(.027,205,.22,.022),(.078,470,.14,.011),(.103,140,.12,.016)]: click(at+dt,h,v,d)
mix[-3800:]*=np.linspace(1,0,3800)[:,None]
pcm=(mix*21000/np.max(np.abs(mix))).astype('<i2')
subprocess.run([str(ff),'-v','error','-y','-i',str(close),'-i',str(wide),'-f','s16le','-ar',str(rate),'-ac','2','-i','pipe:0','-filter_complex',';'.join([a,b,c,end]),'-map','[out]','-map','2:a','-r','24','-fps_mode','cfr','-c:v','libx264','-crf','16','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:a','aac','-b:a','192k','-movflags','+faststart',str(D/'three_photos.mp4')],input=pcm.tobytes(),check=True)
