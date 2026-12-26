"""17A G5. Run with the private G4 A edit and the directory containing G5.mp4."""
import os
import subprocess as sp
import sys
from hashlib import sha256
from pathlib import Path

prev, folder = map(Path, sys.argv[1:3])
insert = folder / 'G5.mp4'
out = folder / 'Mira_17A_G5.mp4'
for path, digest in [
    (prev,'6cd2b7b35f00c83fc54f462c1b6a41705b91f0d62a8e9579d46acfd2bb4f4dc7'),
    (insert,'7b03cc05be58e2eb2b81bb25652883f4b124629743365c30fda0fc47daf135dd')
]:
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(str(path))

# Keep the black paw in contact until the switch. No mixed-coat frames or optical blend.
clips = [(0,0,272), (1,76,140), (0,404,516)]
filters = []
for j, (src, start, end) in enumerate(clips):
    grade = ',scale=1080:1920:flags=lanczos,eq=saturation=0.92,unsharp=5:5:0.24' if src == 1 else ''
    filters.append(f'[{src}:v:0]trim=start_frame={start}:end_frame={end},settb=1/24,setpts=N{grade},setsar=1[v{j}]')
filters.append('[v0][v1][v2]concat=n=3:v=1:a=0,settb=1/24,setpts=N[out]')
sp.run([os.getenv('FFMPEG','ffmpeg'),'-loglevel','error','-y','-i',str(prev),'-i',str(insert),
        '-filter_complex',';'.join(filters),'-map','[out]','-an','-r','24','-c:v','libx264',
        '-preset','fast','-crf','15','-pix_fmt','yuv420p','-color_primaries','bt709',
        '-colorspace','bt709','-color_trc','bt709','-movflags','+faststart',str(out)],check=True)
print(out.name, sum(b-a for _,a,b in clips), sha256(out.read_bytes()).hexdigest())
