"""R4. Use original brass from the first view of the floor. Keep contact through the curtsy."""
from pivot16 import root,src,read,view,shot1,shot2,sm,plate,anchored,corrections,ff
import numpy as np
import sys,subprocess as sp,hashlib
from PIL import Image
r3=root/'Mira_16B_Pivot_16s.mp4'
if hashlib.sha256(r3.read_bytes()).hexdigest()!='792b28eb04fe98b308fd44a9d9ebd3443864bf2a26f654b6e1969df8981d0201':
    raise ValueError('use accepted R3 audio')
LOCK=144
def first(i,p):
    if 36<=i<86:
        q=sm((i-76)/34)
        w=262+86*sm((i-36)/40)
        return view(p,w+(702-w)*q,354-2*q,(875-w*8/9)*(1-q)+624*q)
    return shot1(i,p)
def second(i,p,deck,base):
    if i<LOCK:return shot2(i,p,deck)
    # Decouple the footplate and the lower calves from the moving dress.
    dx,dy=corrections(LOCK)
    overlay=p.transform(p.size,Image.Transform.AFFINE,(1,0,-dx,0,1,-dy),Image.Resampling.BICUBIC)
    a=np.array(overlay)
    orig=np.asarray(p)
    y,x=np.mgrid[716:898,0:704]
    fr=a[716:898].astype('f')
    under=base[716:898].astype('f')
    under[:29]=under[29:30]
    r,g,b=fr.transpose(2,0,1)
    zone=sm((x-235)/56)*sm((480-x)/47)
    # The live moving ivory hem occludes the registered contact plate.
    guide=np.interp(i,[144,150,155,162,168,174,180,183,187,190,192,195,210,214,218,222,225,231],
                         [723,719,732,744,756,764,775,791,815,830,838,848,850,839,817,792,779,766])
    near=sm((guide+12-y)/6)
    fabric=sm((b-74)/18)*sm((g-83)/26)*near
    # Do not mistake metal highlights behind the hem for silk.
    fabric*=1-sm((y-819)/6)*(1-sm((b-132)/16))*(1-sm((guide-813)/11))
    fabric=np.maximum.accumulate(fabric[::-1],axis=0)[::-1]
    fabric=np.maximum(fabric,sm((guide-6-y)/5))
    # Close narrow shadowed pleats without changing the rest of the skirt edge.
    width=8
    def span(a,op):
        return op.reduce([np.roll(a,n,axis=1) for n in range(-width,width+1)])
    fabric=span(span(fabric,np.maximum),np.minimum)
    # At the bottom of the curtsy the skirt covers both feet. Retain natural velvet shadows.
    contact=sm((i-191)/3)*(1-sm((i-211)/3))
    matte=zone*sm((y-715)/9)*(1-fabric)
    active=1-contact
    shade=sm((i-178)/12)*(1-sm((i-211)/12))
    under*=1-.55*shade*sm((y-760)/55)[:,:,None]
    # Small cast shadow on the velvet beside the pivot.
    under*=1-.44*np.exp(-((x-401)/30)**2-((y-834)/4)**2)[:,:,None]
    # Reject a narrow displaced specular highlight below the moving hem.
    spec=sm((x-381)/5)*sm((426-x)/7)*sm((y-833)/3)*sm((851-y)/3)
    spec*=sm((y-guide+2)/4)*sm((i-187)/2)*(1-sm((i-216)/2))
    matt=np.maximum(matte,spec)*active
    comp=fr+(under-fr)*matt[:,:,None]
    edge=sm((887-y-.00037*(x-340)**2)/17)
    comp=comp*edge[:,:,None]+orig[716:898]*(1-edge[:,:,None])
    a[716:898]=np.clip(comp,0,255)
    a[898:]=orig[898:]
    w=702/(1+.54+.04*sm((LOCK-135)/70))
    return view(Image.fromarray(a),w,352-(702-w)*.005,624-(702-w)*.44)
def frames(sample=None):
    for i,p in enumerate(read(src)):
        if i==141:last=p
        if sample is None or i in sample:yield i,first(i,last if i>141 else p)
    base=None
    for i,p in enumerate(read(root/'B2.mp4')):
        if i==0:deck=plate(p);continue
        if i==LOCK:base=np.asarray(anchored(p,i,deck))
        if i>=240:continue
        if sample is None or i+144 in sample:yield i+144,second(i,p,deck,base)
def check():
    seq=[138,141,143,144,145,151,156,160,166,170,172,174,176,179,181,184,186,187,188,190,192,199,205,213,215,217,219,223,230,239]
    out=Image.new('RGB',(1100,6*144))
    for j,(n,p) in enumerate(frames([i+144 for i in seq])):
        out.paste(p.crop((140,930,580,1218)).resize((220,144)),(j%5*220,j//5*144))
    out.save(root/'R4check.png')
def render():
    out=root/'Mira_16B_R4_16s.mp4'
    if out.exists():raise FileExistsError(out)
    cmd=[ff,'-nostdin','-v','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-framerate','24','-i','pipe:0','-i',str(r3),'-map','0:v:0','-map','1:a:0','-sn',
         '-vf','scale=1080:1920:flags=lanczos:out_color_matrix=bt709,format=yuv420p,setsar=1',
         '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-preset','fast','-crf','16','-c:a','copy','-movflags','+faststart',str(out)]
    with sp.Popen(cmd,stdin=sp.PIPE) as enc:
        for i,p in frames():
            enc.stdin.write(p.tobytes())
        enc.stdin.close()
        if enc.wait() or i!=383:raise ValueError('encode')
if __name__=='__main__':
    render() if '--movie' in sys.argv else check()
