"""17A G7. Run with the private G4 A edit and the directory containing G5.mp4."""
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
out = dest / 'Mira_17A_G7.mp4'
for path, digest in [
    (prev,'6cd2b7b35f00c83fc54f462c1b6a41705b91f0d62a8e9579d46acfd2bb4f4dc7'),
    (insert,'7b03cc05be58e2eb2b81bb25652883f4b124629743365c30fda0fc47daf135dd')
]:
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(str(path))

ff = [os.getenv('FFMPEG','ffmpeg'),'-loglevel','error','-y']
# Keep the contact pose. Travel times below are in frames in the 720p source,
# with y measured from row 512. These paths apply only to this locked take.
from PIL import Image
def ease(t):
    t = np.clip(t,0,1)
    return t*t*(3-2*t)

y,x = np.mgrid[:1280,:720].astype('f')
y -= 512
# Along the reaching paw to the shoulder. Spread back over the left shoe
# from the same point, at a lower speed. Avoid crossing directly to the chin.
arm = 3 + np.hypot(x-147,y-476)/22
shoe = 3 + np.hypot(x-147,y-476)/12.5
arm += (shoe-arm)*ease((159-x)/39)
shoulder = 12.6 + np.hypot((x-332)*.92,(y-365)*1.06)/20.5
# Once past the shoulder the same wave fans out into the neck, back and legs.
# The far foreleg is behind the reaching one.
behind = ease((y-440+.3*(x-332))/33)*ease((x-266)/48)
joint = np.maximum.reduce([ease((x-297)/74), ease((402-y)/66), behind])
arrival = arm + (shoulder-arm)*joint
arrival += 1.9*behind*ease((456-x)/56)
arrival = np.minimum(arrival,34)
# Soften the edge over a few frames and break the contour across tufts of fur.
rng = np.random.default_rng(1707)
for step,power in [(43,.69),(17,.39),(6,.18),(2,.08)]:
    grain = rng.standard_normal((1280//step,720//step)).astype('f')
    arrival += power*np.asarray(Image.fromarray(grain).resize((720,1280),Image.Resampling.BICUBIC))
arrival = np.clip(arrival,2.8,34.5)
# The face and shoe develop slightly later in the source. Keep the moving
# edge coherent with the body while retaining each underlying in-between.
face = ease((344-x)/75)*ease((367-y)/61)*ease((y-85)/45)*ease((x-96)/55)
toe = ease((x-30)/26)*ease((170-x)/38)*ease((y-394)/55)*ease((560-y)/36)
arrival -= .8*(face+toe)

def planes(z):
    return np.concatenate([z.ravel(),np.tile(z.reshape(640,2,360,2).mean((1,3)).ravel(),2)])
clock = planes(arrival)
# Sample the actual video in time, including the moving ear and the bow.
# Use synchronized whole frames before and after the effect.
plate = dest/'G7_insert.mkv'
raw = sp.check_output(ff+['-i',str(insert),'-map','0:v:0','-frames:v','140','-pix_fmt','yuv420p','-f','rawvideo','-'])
frames = np.frombuffer(raw,np.uint8).reshape(140,-1)
writer = sp.Popen(ff+['-f','rawvideo','-pix_fmt','yuv420p','-s','720x1280','-r','24','-i','-','-c:v','ffv1',str(plate)],stdin=sp.PIPE)
lead = [1,3,6,10,14,17]
trail = [61,63,66,70,74,78,82,86,89,91,93] + list(range(94,140))
duration = 40
for i in lead:
    writer.stdin.write(frames[i].tobytes())
for t in range(duration):
    # Source 19..59 spans the natural colour change. The local clock advances
    # at most five source frames per output frame within the narrow band.
    times = np.clip(38.5+(t-clock)*4.7,19,59)
    base = times.astype(np.int32)
    pos = np.arange(len(clock))
    a = frames[base,pos].astype('f')
    b = frames[base+1,pos]
    f = a + (times-base)*(b-a)
    writer.stdin.write((f+.5).astype(np.uint8).tobytes())
for i in trail:
    writer.stdin.write(frames[i].tobytes())
writer.stdin.close()
if writer.wait():
    raise RuntimeError('insert')
count = len(lead)+duration+len(trail)
clips = [(0,0,272), (1,0,count), (0,404,516)]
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

sp.run(ff+['-ss','10','-i',str(out),'-frames:v',str(32+count),'-an','-c:v','libx264','-crf','14','-preset','veryfast','-movflags','+faststart',str(dest/'Mira_17A_G7_touch.mp4')],check=True)
