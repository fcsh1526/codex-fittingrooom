"""G5b. Keep a single camera window over the first shake, decelerate over eight frames."""
from pathlib import Path
import hashlib, os, subprocess as sp, sys
base=Path(sys.argv[1]); ff=os.getenv('FFMPEG','ffmpeg')
pre=[ff,'-loglevel','error','-y','-threads','3']
g1=base/'Mira_Rain_M01_Grok_G1.mp4'
g3=base/'Mira_Rain_M01_G3b_6s.mp4'
g4=base/'Mira_Rain_M01_G4B_16s.mp4'
splash=base/'g5impact.mkv'
if not splash.is_file():
    sp.run([sys.executable,str(Path(__file__).with_name('rain_g5.py')),str(base),'rebuild'],check=True)
for f,h in zip([g1,g3,g4],['5ebb8c2be531cf0cf28e67bdea0571775a8d9b30d482f7a88c6937948904dbf9','c73f6ff702a6831904c0ad0a7981b3d9273332393a8c200391cbac9fa2acc0da','69cf71c0fd6bef14328728547fdc134e8747315d2ef0ba01aea3f69fa8fd10da']):
    if hashlib.sha256(f.read_bytes()).hexdigest()!=h:raise ValueError(f)
# Source positions (24 fps) 97,98,98.875,99.75,100.5,101.25,101.875,102.5 -> 103,103.5...
ramp=base/'g5b_ease.mkv'
keep='+'.join(f'eq(n,{i})' for i in (8,16,23,30,36,42,47,52))
vf="crop=864:1536:218:150,minterpolate=fps=192:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:me=epzs:mb_size=16:vsbmc=1:scd=none,select='"+keep+"',settb=1/24,setpts=N"
sp.run(pre+['-ss','4','-t','0.50','-i',str(g1),'-an','-vf',vf,'-frames:v','8','-r','24','-c:v','ffv1','-threads','3',str(ramp)],check=True)
parts=[
    (g1,0,17,1080,4,0),
    (g1,17,61,792,216,512),
    (g1,61,87,522,556,946),
    (g1,87,97,756,222,194),
    (ramp,0,8,756,4,44),
    (splash,0,25,756,4,44),
    (g3,21,52,522,56,256),
    (g3,52,145,1080,0,0),
    (g4,230,384,1080,0,0)]
args=pre[:];graph=[]
for i,(path,s,e,w,x,y) in enumerate(parts):
    args+=['-threads','2','-ss',f'{s/24:.8f}','-i',str(path)]
    graph.append(f'[{i}:v:0]trim=end_frame={e-s},setpts=N/(24*TB),crop={w}:{w*16//9}:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p[k{i}]')
graph.append(''.join(f'[k{i}]' for i in range(len(parts)))+f'concat=n={len(parts)}:v=1:a=0,setpts=N/(24*TB)[v]')
out=base/'Mira_Rain_M01_G5b_17s.mp4'
sp.run(args+['-filter_complex_threads','2','-filter_complex',';'.join(graph),'-map','[v]','-an','-c:v','libx264','-r','24','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-threads','5','-crf','15','-preset','veryfast','-movflags','+faststart',str(out)],check=True)
print(out.name,hashlib.sha256(out.read_bytes()).hexdigest())
