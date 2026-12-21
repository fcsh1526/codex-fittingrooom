"""16B M01 v8. Render from the three source movies and the accepted R4 soundtrack."""
import hashlib,os,subprocess as sp,sys
from pathlib import Path
import numpy as np
from PIL import Image

root=Path(sys.argv[1])
ff=os.environ.get('FFMPEG','ffmpeg')
def source(name,sha):
    path=root/(name+'.mp4')
    if hashlib.sha256(path.read_bytes()).hexdigest()!=sha:raise ValueError(name)
    return str(path)
intro=source('Mira_16B_M01_v7_Grok_15s','6ef25084cbca27f35325c73e868fb62cb2cf5a3f2c4b7c9c24e8ba875ce2c966')
wide=source('Mira_16B_M01_v8_Grok_15s','ab4b6ba1d7facf1d85f6ea06ac6c132a9af646b96327be454f4344ff90c7d716')
key=source('B3','37b57b5336498f824d4c17d39a0197ee4a41979fc0bb4d8a8d96f27171f51d56')
audio=source('Mira_16B_R4_16s','838002431672c1514ba5b7283cad00f13dc8dc0e9ccf3e0803fcc8fe63c2c24d')
def decode(src,n,w=1088,h=1920):
    cmd=[ff,'-v','error','-nostdin','-xerror','-i',src,'-map','0:v:0','-frames:v',str(n),'-pix_fmt','rgb24','-f','rawvideo','pipe:1']
    with sp.Popen(cmd,stdout=sp.PIPE) as dec:
        for i in range(n):
            yield Image.frombytes('RGB',(w,h),dec.stdout.read(w*h*3))
        if dec.wait():raise ValueError(src)
def sm(x):
    t=np.clip(x,0,1)
    return t*t*(3-2*t)

# Replace only the rotating box wall and its runaway key under the velvet.
# The dancer, spindle, shoe and floor shadows are always from the new take.
Y,X=np.mgrid[1280:1490,0:1088]
u=(X-524)/453
limit=1327+92*np.sqrt(np.clip(1-u*u,0,1))
edge=limit-23+9*sm((abs(u)-.55)/.36)
edge=np.maximum(edge,1339)
mask=Image.fromarray(np.uint8(255*sm((Y-edge+7)/14)))
def brass(frame):
    return frame.resize((1088,640),Image.Resampling.LANCZOS,box=(16,810,692,1248))
def join(p,k):
    a=p.copy()
    a.paste(k.crop((0,0,1088,210)),(0,1280),mask)
    a.paste(k.crop((0,210,1088,640)),(0,1490))
    return a
def crop(p,w,cx,bottom):
    l=np.clip(cx-w/2,0,1088-w)
    h=w*16/9
    y=np.clip(bottom-h,0,1920-h)
    return p.resize((1080,1920),Image.Resampling.LANCZOS,box=(l,y,l+w,y+h))
def view(i,p):
    if i<36:return p.crop((4,0,1084,1920))
    if i<116:
        s=sm((i-76)/34)
        w=445+94*sm((i-36)/40)
        return crop(p,w+(1080-w)*s,523+21*s,1381+539*s)
    if i<=144:
        s=sm((i-116)/29)
        return crop(p,654-76*s,649+26*s,1916+4*s)
    s=sm((i-162)/89)
    pause=sm((i-282)/37)
    return crop(p,1080-244*s,544-19*s,1920-411*s+49*pause)
def frames(want=None):
    for i,p in enumerate(decode(intro,36)):
        if want is None or i in want:yield i,view(i,p)
    parts=decode(key,142,704,1248)
    for _ in range(36):next(parts)
    raw=decode(wide,345)
    store={}
    j=-1
    for i in range(36,384):
        if i<=141:k=brass(next(parts))
        if i==142:next(parts,None)
        # Slow as the spring unwinds. Keep the hand entirely out until after the key insert.
        if i<=115:
            t=i-36-11*(max(i-81,0)/34)**2
        elif i<145:
            t=68+(i-115)/5
        else:
            t=np.interp(i,[145,218,246,285,325,359,383],[74,147,175,218,267,309,343])
        m=int(t)
        while j<m+1:
            j+=1
            store[j]=next(raw)
            store.pop(j-40,None)
        if want is not None and i not in want:continue
        a=store[m]
        if t-m>.001:
            a=Image.blend(a,store[m+1],float(t-m if i<145 else sm(t-m)))
        yield i,view(i,join(a,k))
    next(raw,None)
def render():
    out=root/'Mira_16B_M01_v8_R4_16s_v2.mp4'
    if out.exists():raise FileExistsError(out)
    cmd=[ff,'-v','error','-nostdin','-n','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-framerate','24','-i','pipe:0','-i',audio,'-map','0:v:0','-map','1:a:0','-sn',
         '-vf','scale=1080:1920:out_color_matrix=bt709,format=yuv420p,setsar=1',
         '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
         '-c:v','libx264','-preset','fast','-crf','16','-c:a','copy','-movflags','+faststart',str(out)]
    with sp.Popen(cmd,stdin=sp.PIPE) as enc:
        for i,p in frames():enc.stdin.write(p.tobytes())
        enc.stdin.close()
        if enc.wait() or i!=383:raise ValueError('encode')
def proof():
    checks=[0,35,36,46,55,64,75,85,92,99,111,115,116,130,144,145,162,178,206,235,246,259,283,300,322,350,363,383]
    a=Image.new('RGB',(7*144,4*256))
    for n,(i,p) in enumerate(frames(checks)):
        a.paste(p.resize((144,256)),(n%7*144,n//7*256))
    a.save(root/'v8proof.jpg',quality=95)
if __name__=='__main__':
    render() if '--movie' in sys.argv else proof()
