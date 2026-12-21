"""16B v9. Recut the actual v8 performance. No new generation."""
from m01_v8 import (root,ff,sp,audio,wide,decode,join,key,brass,crop,sm,
                     np,Image,frames as opening)
from PIL import ImageFilter,ImageDraw

# Rotoscope the two real right-edge hand poses from this take. Coordinates
# start at camera x=576. No eye or actor manipulation.
def hand(p,outline):
    m=Image.new('L',(512,740))
    ImageDraw.Draw(m).polygon(outline,255)
    return p.crop((576,0,1088,740)),m.filter(ImageFilter.GaussianBlur(1.4))

reach=[(512,247),(492,249),(438,267),(406,274),(308,286),(300,289),
 (254,310),(194,332),(173,344),(159,354),(140,357),(112,371),(108,378),
 (110,393),(114,401),(126,410),(143,414),(168,414),(187,410),(232,394),
 (252,392),(288,382),(318,371),(350,374),(307,431),(302,449),(302,523),
 (306,574),(312,594),(326,618),(339,663),(344,668),(358,667),(373,660),
 (381,650),(389,621),(418,657),(432,658),(443,651),(448,639),(446,615),
 (458,611),(464,603),(463,581),(458,566),(479,564),(512,552),(512,444),
 (490,457),(460,466),(443,464),(437,481),(430,493),(418,499),(429,521),
 (435,505),(450,489),(495,451),(512,442)]
invite=[(512,78),(412,79),(381,76),(363,80),(331,97),(300,115),(201,149),
 (190,155),(170,178),(106,235),(91,252),(85,265),(70,277),(48,311),
 (53,324),(60,330),(77,333),(101,329),(123,319),(140,306),(168,276),
 (196,263),(213,250),(231,230),(252,228),(224,304),(224,322),(228,335),
 (248,353),(250,369),(256,380),(275,389),(289,398),(338,423),(362,427),
 (379,423),(406,409),(452,398),(456,391),(455,365),(471,355),(470,342),
 (489,329),(512,316)]

def frames(want=None):
    if want is None or min(want)<145:
        yield from opening(set(range(145)) if want is None else {j for j in want if j<145})
    for a in decode(key,142,704,1248):pass
    k=brass(a)
    # Only keep inserts in memory. Full-length close-ups do not need the bottom.
    bank={}
    for i,p in enumerate(decode(wide,360)):
        if i<=99 or 188<=i<=359:
            bank[i]=p if i<99 or i>=216 else p.crop((0,0,1088,1120))
    def at(t):
        j=int(t)
        if t==j:return bank[j]
        a,b=bank[j],bank[j+1]
        if a.size!=b.size:b=b.crop((0,0,*a.size))
        return Image.blend(a,b,float(t-j))
    first,fmask=hand(bank[312],reach)
    second,smask=hand(bank[218],invite)
    for i in range(145,384):
        if want is not None and i not in want:continue
        if i<166:
            # The hand arrives from screen right and stays at her eye line.
            p=at(74+i-145).copy()
            p.paste(bank[74].crop((750,0,1088,605)),(750,0))
            u=sm((i-148)/22)
            p.paste(first,(round(1010-367*u),round(-105+68*u)),fmask)
            q=crop(join(p,k),1080,544,1920)
        elif i<208:
            # Reaction. Let her eyes follow the fingertip on screen right.
            s=(i-166)/42
            p=bank[318+i-166]
            w=588-60*sm(s)
            q=crop(p,w,593,67+w*16/9)
        elif i<232:
            # Play only the small hand motion back towards contact.
            p=bank[214-(i-208)]
            u=sm((i-208)/23)
            w=372+74*u
            q=crop(p,w,512-12*u,148-74*u+w*16/9)
        elif i<290:
            # Start on the flying sash, widen as she turns her back, then faces us.
            # The giant hand stays in the window; resume the same take for the bow.
            t=i-232
            p=bank[t].copy()
            lift=np.sin(np.pi*(t+3)/63)
            p.paste(second,(round(615+152*lift),round(15-81*lift)),smask)
            s=sm((t-3)/26)
            q=crop(join(p,k),468+460*s,529,1360+300*s)
        elif i<316:
            # Cut to her answering gesture before the hem comes to rest.
            u=(i-290)/26
            p=at(226+31*u)
            q=crop(p,525+54*u,517+68*sm(u),1050+386*sm(u))
        else:
            t=np.interp(i,[290,319,351,383],[226,262,306,350])
            p=at(t)
            s=sm((i-316)/67)
            q=crop(join(p,k),964-138*s,526,1714-219*s)
        yield i,q

def render():
    out=root/'Mira_16B_M01_v9_Encore_16s_v2.mp4'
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
