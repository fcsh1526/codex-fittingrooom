"""Mira 17A. Arguments: accepted G12 A, Grok G3 source, destination folder."""
import os, sys, subprocess as sp
from pathlib import Path
from hashlib import sha256
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
opening,source,d=map(Path,sys.argv[1:])
d.mkdir(parents=True,exist_ok=True)
for path,digest in [(opening,'d24cb0071b006a8bbff201ed56b67a173dab77dd2ace87d4f0020b11872373c8'),
                   (source,'94653fb629360070e58067f7fa94db134c91e1340575a1fe8b8b134c19fa1dd8')]:
    if sha256(path.read_bytes()).hexdigest()!=digest:raise ValueError('Wrong input for G3')
ff=[os.getenv('FFMPEG','ffmpeg'),'-loglevel','error','-y']
def sm(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)
def matte(points,softness):
    buf=Image.new('L',(460,300))
    ImageDraw.Draw(buf).polygon([(int(x+196),int(y+90)) for x,y in points],255)
    return np.asarray(buf.filter(ImageFilter.GaussianBlur(softness)),dtype='f')/255
# Coordinates relative to (260,1290). Keep the moving foreleg in front of the shoe.
edges={
 70:[(0,120),(48,106),(108,93),(175,78),(215,55)],
 73:[(0,120),(49,106),(108,90),(175,76),(215,55)],
 76:[(0,118),(48,103),(108,88),(176,69),(215,54)],
 79:[(0,112),(50,101),(110,83),(182,67),(216,51)],
 80:[(0,110),(42,99),(116,82),(180,69),(214,50)],
 81:[(0,106),(46,95),(120,81),(172,70),(213,52)],
 82:[(0,103),(42,91),(115,78),(175,69),(215,54)],
 83:[(0,103),(48,88),(104,75),(180,67),(212,52)],
 84:[(0,104),(37,94),(74,79),(114,76),(165,69),(209,60)],
 85:[(0,105),(23,102),(59,87),(112,75),(183,66),(213,57)],
 86:[(0,72),(7,99),(19,108),(40,108),(68,91),(114,75),(179,66),(211,56)],
 87:[(0,50),(14,62),(17,109),(35,118),(60,109),(83,93),(123,79),(186,66),(209,54)],
 88:[(0,53),(39,65),(35,107),(46,126),(64,128),(84,118),(111,95),(142,79),(207,61)],
 89:[(0,50),(73,58),(54,113),(60,134),(75,141),(100,131),(131,103),(195,69),(224,56)],
 90:[(0,55),(101,68),(78,111),(70,131),(78,149),(101,154),(124,141),(150,110),(192,76),(222,55)],
 91:[(0,41),(121,65),(96,111),(90,148),(102,166),(126,164),(150,144),(180,95),(222,59)],
 92:[(0,35),(139,60),(113,119),(109,161),(131,177),(152,168),(175,133),(196,91),(223,60)],
 93:[(0,25),(148,62),(131,118),(126,169),(144,186),(173,177),(200,104),(228,68)],
 94:[(0,21),(162,57),(147,119),(140,184),(215,199),(240,42)],
 95:[(0,20),(173,61),(155,124),(152,200),(237,200),(246,40)],
 96:[(0,26),(181,66),(165,131),(162,200),(240,200),(246,40)],
 97:[(0,21),(187,65),(171,134),(168,200),(240,200),(246,40)],
 98:[(0,27),(190,60),(176,132),(170,200),(240,200),(246,40)]}
def arm(f):
    if f>=99:return 0
    a=max(k for k in edges if k<=f)
    b=min(k for k in edges if k>=f)
    coords=np.array(edges[a])
    if b>a:coords=coords+(np.array(edges[b])-coords)*((f-a)/(b-a))
    return matte([(-10,-91),*map(tuple,coords),(266,-91)],2.4 if f<85 else 3.3)
# The woman's feet stay still, unlike the cat. Use actual shoe textures from the shot.
Y,X=np.mgrid[-90:210,-196:264].astype('f')
left=matte([(-143,-14),(-128,-7),(-126,38),(-116,65),(-90,78),(-46,78),(-10,71),(11,68),(22,93),(29,135),(14,156),(-94,158),(-141,130)],1.6)
right=matte([(12,-43),(19,-38),(23,20),(35,64),(54,81),(90,82),(131,85),(170,79),(187,82),(194,97),(184,155),(84,156),(43,146),(20,65),(7,22)],1.4)
def plate(i):
    return np.frombuffer(sp.check_output(ff+['-i',str(source),'-vf',f"select='eq(n,{i})',crop=460:300:64:1200,scale=in_color_matrix=bt709",'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-']),dtype=np.uint8).reshape(300,460,3).astype('f')
printed=plate(22)
black=plate(110)
distance=np.hypot(X+30,(Y-89)*1.23)
def finish(frame,f):
    roi=frame[1200:1500,64:524]
    p=roi.astype('f')
    if 53<=f<86:
        # Draw away the tan as the paw rests on the bow, preserving the paw's black fur.
        wave=sm((7.5*(f-53)-distance+12)/26)
        safe=np.maximum(sm((p[:,:,0]-34)/48)*sm((p[:,:,0]-p[:,:,2]-9)/30),
                        sm((Y-116)/15)*sm((p[:,:,0]-17)/17))
        sleeve=sm((X+73)/13)*sm((123-Y)/18)
        safe*=1-sleeve
        alpha=(left*wave*safe)[:,:,None]
        p+=(black-p)*alpha
    if f>=70:
        occlusion=arm(f)
        fade=sm((f-70)/5)
        contact=sm((X-152)/29)*sm((Y-62)/62)
        # Keep some cast shadow as the paw returns across the reference shoe.
        lit=1-.22*sm((Y-40)/28)*sm((154-Y)/51)*(1-sm((f-85)/9))
        if isinstance(occlusion,np.ndarray):
            shadow=np.asarray(Image.fromarray((occlusion*255).astype('uint8')).filter(ImageFilter.GaussianBlur(10)),dtype='f')/255
            lit*=1-.46*shadow
        alpha=(right*fade*(1-occlusion)*(1-contact))[:,:,None]
        p+=(printed*lit[:,:,None]-p)*alpha
    roi[:]=np.clip(p,0,255)
    if f>=55:
        # Tame the oversaturated gold in the generated fur, leaving ivory, skin & stone neutral.
        block=frame[879:1620,260:1110]
        z=block.astype('f')
        r,g,b=z.transpose(2,0,1)
        mix=(sm((r-b-84)/64)*sm((g-b-40)/52)*sm((r-g-7)/42))[:,:,None]
        block[:]=np.clip(z+mix*(z*[-.09,-.10,-.01]+[0,2,24]),0,255)
out=d/'Mira_17A_G3.mp4'
final=d/'Mira_17A_G123_A.mp4'
decoder=sp.Popen(ff+['-i',str(source),'-map','0:v:0','-vf','scale=in_color_matrix=bt709','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
options=['-an','-c:v','libx264','-crf','15','-preset','fast','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-pix_fmt','yuv420p','-movflags','+faststart']
encoder=sp.Popen(ff+['-f','rawvideo','-pix_fmt','rgb24','-s','1152x1728','-r','24','-i','-','-vf','crop=846:1504:48:224,scale=1080:1920:flags=lanczos:out_color_matrix=bt709,setsar=1',*options,str(out)],stdin=sp.PIPE)
for f in range(145):
    raw=decoder.stdout.read(1152*1728*3)
    if len(raw)!=1152*1728*3:raise ValueError(f)
    if 5<=f<141:
        frame=np.frombuffer(bytearray(raw),dtype=np.uint8).reshape(1728,1152,3)
        finish(frame,f)
        encoder.stdin.write(frame.tobytes())
encoder.stdin.close()
assert not decoder.wait() and not encoder.wait()
sp.run(ff+['-i',str(opening),'-i',str(out),'-filter_complex','[0:v:0][1:v:0]concat=n=2:v=1:a=0,settb=1/24,setpts=N[v]','-map','[v]','-r','24',*options,str(final)],check=True)
for path in [out,final]:print(path.name,sha256(path.read_bytes()).hexdigest())
