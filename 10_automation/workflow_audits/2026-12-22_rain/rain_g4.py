"""G4 reaction study. Run with a folder containing G1c and G3b, FFMPEG on PATH or set in env."""
import os,sys,hashlib,subprocess as sp
from pathlib import Path
root=Path(sys.argv[1])
ff=os.getenv("FFMPEG","ffmpeg")
src=[root/'Mira_Rain_M01_G1c.mp4',root/'Mira_Rain_M01_G3b_6s.mp4']
for file,h in zip(src,['ff412d05acde76a7cd1d2f013388d87a3f0f97903c5f805c3f0f79676b1736ec','c73f6ff702a6831904c0ad0a7981b3d9273332393a8c200391cbac9fa2acc0da']):
    if hashlib.sha256(file.read_bytes()).hexdigest()!=h:raise ValueError(file)
# input, start (inclusive), end (exclusive), optional crop width, x, y.
edits={
    'A':[(0,0,115),(1,3,145),(0,263,296,666,414,666),(0,296,342)],
    'B':[(0,0,115),(1,30,145),(0,188,238,738,'260-136*exp(-((n-34)/10)^2)',608),(0,238,249),(0,249,296,684,364,652),(0,296,342)]
}
for name,edl in edits.items():
    if len(sys.argv)>2 and name!=sys.argv[2]:continue
    num=sum(e-s for _,s,e,*_ in edl)
    assert num=={'A':336,'B':384}[name]
    out=root/f'Mira_Rain_M01_G4{name}_{num//24}s.mp4'
    cmd=[ff,'-loglevel','error','-y','-filter_complex_threads','2']
    graph=[]
    for i,(which,s,e,*crop) in enumerate(edl):
        cmd+=['-threads','2','-ss',f'{s/24:.8f}','-i',str(src[which])]
        chain=f'[{i}:v:0]trim=end_frame={e-s},setpts=N/(24*TB)'
        if crop:
            w,x,y=crop
            chain+=f',crop={w}:{w*16//9}:{x}:{y},scale=1080:1920:flags=lanczos'
        graph.append(chain+f',setsar=1[v{i}]')
    graph.append(''.join(f'[v{i}]' for i in range(len(edl)))+f'concat=n={len(edl)}:v=1:a=0,setpts=N/(24*TB)[out]')
    sp.run(cmd+['-filter_complex',';'.join(graph),'-map','[out]','-an','-pix_fmt','yuv420p','-r','24','-color_trc','bt709','-color_primaries','bt709','-colorspace','bt709','-c:v','libx264','-threads','5','-preset','veryfast','-crf','16','-movflags','+faststart',str(out)],check=True)
    print(out.name,hashlib.sha256(out.read_bytes()).hexdigest(),flush=True)
