"""16B V11. Grade only the opening video GOP. Verify every later decoded frame."""
import os,hashlib,sys,subprocess as sp,tempfile
from pathlib import Path
import numpy as np

root=Path(sys.argv[1]).resolve()
ff=os.environ.get('FFMPEG','ffmpeg')
src=root/'Mira_16B_M01_v10_OneTake_16s_v2.mp4'
dst=root/'Mira_16B_M01_v11_WindowLight_16s.mp4'
if hashlib.sha256(src.read_bytes()).hexdigest()!='dc26af5fab0935d9bee65db4ffc7bcde5c09667aede5c5095d91dee59d82ad28':
    raise ValueError(src)

def ease(x):
    t=np.clip(x,0.,1.)
    return t*t*(3.-2.*t)

def cube(file,rim):
    # Keep blue glass separate from ivory. Protect the sash and speculars.
    n=65
    b,g,r=np.indices((n,n,n),dtype=float).reshape(3,-1)*255/(n-1)
    y=.2126*r+.7152*g+.0722*b
    cool=ease((b-r+2)/15)*ease((b-g+4)/15)
    dim=ease((y-12)/60)*(1-ease((y-145)/95))
    mid=ease((y-14)/99)*(1-ease((y-196)/68))
    skin=ease((r-g-9)/25)
    gold=ease((r-b-16)/41)*ease((y-105)/98)
    luma= y - (6+20*cool)*dim + 8*ease((y-150)/59)*(1-ease((y-210)/45))
    sat=1+.12*mid
    warm=mid*(1-cool)
    light=rim*(.35+.65*ease((y-125)/80))*(1-cool)*mid
    rr=luma+(r-y)*sat+(12+3*skin)*warm+14*light+8*gold
    gg=luma+(g-y)*sat-(5-3*skin)*warm+6*light-2*cool*dim
    bb=luma+(b-y)*sat-(18-7*skin)*warm-4*light-11*gold-6*cool*dim
    with open(file,'w') as lut:
        lut.write('LUT_3D_SIZE 65\n')
        np.savetxt(lut,np.clip(np.column_stack([rr,gg,bb])/255.,0,1),fmt='%.6f')

def run(*args):
    return sp.check_output([ff,'-v','error','-nostdin','-xerror','-n',*map(str,args)],cwd=wd)
def check(path):
    lines=run('-i',path,'-an','-f','framemd5','-').decode().splitlines()
    return [ln.split(',')[-1].strip() for ln in lines if not ln.startswith('#')]
def sound(path):
    return run('-i',path,'-map','0:a:0','-c:a','copy','-f','hash','-hash','sha256','-')

with tempfile.TemporaryDirectory(dir=root) as wd:
    folder=Path(wd)
    cube(folder/'base.cube',0)
    cube(folder/'rim.cube',1)
    vf=("trim=end_frame=36,scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=gbrp,split=2[a][b];"
        "[a]lut3d=base.cube:interp=tetrahedral[base];[b]lut3d=rim.cube:interp=tetrahedral[rim];"
        "[base][rim]blend=all_expr='A+(B-A)*clip((0.65-X/W)*1.95,0,1)',"
        "scale=out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p[out]")
    run('-i',src,'-filter_complex',vf,'-map','[out]','-an','-c:v','libx264','-crf',15,
        '-preset','fast','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
        '-video_track_timescale',12288,'head.mp4')
    run('-ss',1.5,'-i',src,'-map','0:v:0','-c:v','copy','tail.mp4')
    (folder/'sequence.txt').write_text('file head.mp4\nduration 1.500\nfile tail.mp4\n',encoding='ascii')
    run('-f','concat','-i','sequence.txt','-i',src,'-map','0:v:0','-map','1:a:0','-c','copy',
        '-movflags','+faststart',dst)
    before,after=check(src),check(dst)
    if len(after)!=384 or before[36:]!=after[36:] or sound(src)!=sound(dst):
        raise ValueError('Picture or sound mismatch')
    print('Frames 36-383 and soundtrack match V10.',hashlib.sha256(dst.read_bytes()).hexdigest())
