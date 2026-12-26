"""17A G6. Run with the private G4 A edit and the directory containing G5.mp4."""
import os
import subprocess as sp
import sys
from hashlib import sha256
from pathlib import Path
import numpy as np

prev, folder = map(Path, sys.argv[1:3])
insert = folder / 'G5.mp4'
dest = Path(sys.argv[3])
dest.mkdir(exist_ok=True, parents=True)
out = dest / 'Mira_17A_G6.mp4'
for path, digest in [
    (prev,'6cd2b7b35f00c83fc54f462c1b6a41705b91f0d62a8e9579d46acfd2bb4f4dc7'),
    (insert,'7b03cc05be58e2eb2b81bb25652883f4b124629743365c30fda0fc47daf135dd')
]:
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(str(path))

ff = [os.getenv('FFMPEG','ffmpeg'),'-loglevel','error','-y']
# Keep the continuous coat reveal. Trim only the extra time spent holding the bow.
idx = [1,2,4,7,11,15,18,20,22] + list(range(23,57)) + [58,60,63,67,71,75,79,83,86,89,91,93] + list(range(94,140))
plate = dest/'G6_insert.mkv'
reader = sp.Popen(ff+['-i',str(insert),'-map','0:v:0','-frames:v','140','-pix_fmt','yuv420p','-f','rawvideo','-'],stdout=sp.PIPE)
writer = sp.Popen(ff+['-f','rawvideo','-pix_fmt','yuv420p','-s','720x1280','-r','24','-i','-','-c:v','ffv1',str(plate)],stdin=sp.PIPE)
def ease(t):
    t = np.clip(t,0,1)
    return t*t*(3-2*t)
# Only time-shift the late facial and shoe detail during the fixed pose.
# Masks are in source coordinates. Feather into the neck and along the bow.
y,x = np.mgrid[:1280,:720].astype('f')
y -= 512
face = ease((344-x)/75)*ease((367-y)/61)*ease((y-85)/45)*ease((x-96)/55)
shoe = ease((x-30)/26)*ease((170-x)/38)*ease((y-394)/55)*ease((560-y)/36)
def planes(z):
    return np.concatenate([z.ravel(),np.tile(z[::2,::2].ravel(),2)])
face,shoe = map(planes,(face,shoe))
frames = {}
for n in range(140):
    frames[n] = np.frombuffer(reader.stdout.read(720*1280*3//2),np.uint8)
    i = n-4
    if i in idx:
        f = frames[i]
        if 17 < i < 57:
            amount = ease((i-17)/10)*ease((57-i)/10)
            delta = frames[n].astype('f')-f
            f = np.clip(f + amount*(face+shoe)*delta + .5,0,255).astype('uint8')
        writer.stdin.write(f.tobytes())
    frames.pop(i,None)
for i in idx:
    if i in frames:
        writer.stdin.write(frames[i].tobytes())
writer.stdin.close()
if reader.wait() or writer.wait():
    raise RuntimeError('insert')
clips = [(0,0,272), (1,0,len(idx)), (0,404,516)]
filters = []
for j, (src, start, end) in enumerate(clips):
    grade = ',scale=1080:1920:flags=lanczos,eq=saturation=0.92,unsharp=5:5:0.24' if src == 1 else ''
    filters.append(f'[{src}:v:0]trim=start_frame={start}:end_frame={end},settb=1/24,setpts=N{grade},setsar=1[v{j}]')
filters.append('[v0][v1][v2]concat=n=3:v=1:a=0,settb=1/24,setpts=N[out]')
sp.run([os.getenv('FFMPEG','ffmpeg'),'-loglevel','error','-y','-i',str(prev),'-i',str(plate),
        '-filter_complex',';'.join(filters),'-map','[out]','-an','-r','24','-c:v','libx264',
        '-preset','fast','-crf','15','-pix_fmt','yuv420p','-color_primaries','bt709',
        '-colorspace','bt709','-color_trc','bt709','-movflags','+faststart',str(out)],check=True)
print(out.name, sum(b-a for _,a,b in clips), sha256(out.read_bytes()).hexdigest())

sp.run(ff+['-ss','10','-i',str(out),'-frames:v',str(32+len(idx)),'-an','-c:v','libx264','-crf','14','-preset','veryfast','-movflags','+faststart',str(dest/'Mira_17A_G6_touch.mp4')],check=True)
