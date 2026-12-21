"""16B M01 v10. Continuous 10-second encore after the key."""
from m01_v8 import (root,ff,sp,audio,wide,decode,join,key,brass,crop,sm,source,
                    np,Image,frames as opening)
from PIL import ImageDraw,ImageFilter
take=source('Mira_16B_M01_v10_Grok_10s','ae6a1d0a230b48cbebb7fe1550733cad3d56f1669475e47caebb9dbf4717b025')

def return_tip(p):
    # Outline in the actual frame 210, starting at 740,600.
    hand=p.crop((740,600,1088,992))
    mask=Image.new('L',hand.size)
    ImageDraw.Draw(mask).polygon([(348,194),(305,197),(247,201),(233,203),
        (223,201),(169,205),(162,208),(132,205),(106,205),(85,209),
        (86,214),(82,225),(83,238),(88,252),(99,263),(114,272),(137,281),
        (165,288),(192,291),(238,290),(265,295),(314,300),(348,300)],255)
    return hand,mask.filter(ImageFilter.GaussianBlur(1.35))

def frames(want=None):
    if want is None or min(want)<116:
        yield from opening(set(range(116)) if want is None else {j for j in want if j<116})
    old={i:p for i,p in enumerate(decode(wide,240)) if 68<=i<=74 or i>=210}
    for i,a in enumerate(decode(key,142,704,1248)):
        if i>=116:
            k=brass(a)
            if want is None or i in want:
                yield i,insert(i,old,k)
    for i in (142,143):
        if want is None or i in want:yield i,insert(i,old,k)
    # Replace only the transient second hole in the fabric, clear of the shoe.
    vel=(677,1307,863,1370)
    y,x=np.mgrid[1307:1370,677:863]
    velvet=Image.fromarray(np.uint8(255*sm((1-((x-768)/91)**2-((y-1338)/31)**2)*4)))
    y,x=np.mgrid[500:1140,730:1088]
    win=sm((x-752)/43)*sm((y-505)/99)*sm((975-y)/39)
    for j,p in enumerate(decode(take,240)):
        if j==39:clean=p.crop(vel)
        if j==210:hand,mask=return_tip(p)
        if want is not None and j+144 not in want:continue
        if 46<=j<=151:p.paste(clean,vel[:2],velvet)
        if j>=210:
            # Keep her gaze motivated after the bow. The hand rises with her.
            box=(730,500,1088,1140)
            # Keep the hem and the horizontal window trim in the new pass.
            alpha=np.maximum(sm((j-210)/5),sm((y-736)/48)*sm((947-y)/36))
            p.paste(old[j].crop(box),box[:2],Image.fromarray(np.uint8(255*win*alpha)))
            u=sm((j-211)/19)
            dy=round(6*(1-u)-692*u+20*sm((j-230)/7))
            p.paste(hand,(740+round(24*np.sin(np.pi*u)),600+dy),mask)
        s=sm((j-7)/96)
        spin=sm((j-132)/42)
        end=sm((j-193)/49)
        w=1080-279*s+147*spin-173*end
        bottom=1920-479*s+242*spin-281*end
        yield j+144,crop(join(p,k),w,544+17*s-33*spin+29*end,bottom)

def insert(i,old,k):
    u=sm((i-115)/28)
    t=(i-115)/5
    j=int(t)
    a=Image.blend(old[68+j],old[69+j],t-j)
    return crop(join(a,k),543-187*u,684+79*u,1916)

def render():
    out=root/'Mira_16B_M01_v10_OneTake_16s_v2.mp4'
    if out.exists():raise FileExistsError(out)
    cmd=[ff,'-v','error','-nostdin','-n','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-framerate','24','-i','pipe:0','-i',audio,'-map','0:v:0','-map','1:a:0','-sn',
         '-vf','scale=1080:1920:out_color_matrix=bt709,format=yuv420p,setsar=1',
         '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
         '-c:v','libx264','-preset','fast','-crf','16','-c:a','copy','-movflags','+faststart',str(out)]
    with sp.Popen(cmd,stdin=sp.PIPE) as enc:
        for i,p in frames():enc.stdin.write(p.tobytes())
        enc.stdin.close()
        if enc.wait() or i!=383:raise ValueError('encode')

if __name__=='__main__':render()
