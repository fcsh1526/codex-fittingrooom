"""Rebuild the two private 10B screening cuts from three checked takes."""
import hashlib
import os
from pathlib import Path
import runpy
import subprocess as sp
import wave
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DIR = ROOT / 'tmp/mira-home10/10B'
OUT = DIR / 'trio_v2'
FF = os.environ.get('FFMPEG', str(ROOT / 'openmontage/.local/bin/ffmpeg.exe'))
HASHES = [
    '970da9f0f100fc19082106142a2624fde86ffd6c372594e44944ed24a3bc85a9',
    '9a797dc2b7deac3c6cc1d5885d962151b958aeeccd324d65a0500e476cf7cdcc',
    '7cf5dc4dcd3d323cce2901ca94fa721664063102d3dd84e11820ca937ca38028'
]
WIDE = (702,1248,0,0)
MID = (450,800,122,32)
PLANS = {
    'reveal': [
        [(10,62,MID),(62,114,WIDE)],
        [(15,67,MID),(67,119,WIDE)],
        [(3,81,(504,896,72,34)),(81,100,(360,640,164,608)),(100,123,WIDE)]
    ],
    'wide': [[(10,114,WIDE)],[(15,119,WIDE)],[(3,123,WIDE)]]
}
N = 328


def score():
    synth = runpy.run_path(str(HERE.parent/'2026-12-14_fashion_films_02/edit.py'))['score']
    melody = [(0,71),(19,74),(26,76),(45,74),(52,72),(65,67),(84,64),
              (104,69),(123,72),(130,76),(149,72),(156,69),(169,65),(188,62),
              (208,71),(227,74),(234,77),(253,76),(266,74),(286,79),(292,83),(305,76),(312,79)]
    samples = synth(N,13,melody,[23,52,128,156,227,305,312],1)
    a = np.frombuffer(samples,dtype='<i2').reshape(-1,2).astype(float)
    # Leave a breath before the bunny insert, then two soft footfalls.
    f = np.arange(len(a))/2000
    a *= np.interp(f,[0,269,273,285.5,286,328],[1,1,.12,.12,1,1])[:,None]
    for k in [305,312]:
        t = np.arange(8500)/48000
        a[k*2000:k*2000+len(t)] += (3300*np.sin(2*np.pi*(128*t+.24*(1-np.exp(-t*70))))*np.exp(-t*28))[:,None]
    with wave.open(str(OUT/'trio.wav'),'wb') as out:
        out.setparams((2,2,48000,0,'NONE',''))
        out.writeframes(np.clip(a,-32000,32000).astype('<i2').tobytes())


def build(label, plan, inputs):
    filters, parts = [], []
    for day, shots in enumerate(plan):
        if len(shots)>1:
            filters.append(f'[{day}:v:0]split={len(shots)}'+''.join(f'[s{day}{j}]' for j in range(len(shots))))
        for j,(start,end,box) in enumerate(shots):
            src = f'[s{day}{j}]' if len(shots)>1 else f'[{day}:v:0]'
            target = f'[v{day}{j}]'
            crop = ':'.join(map(str,box))
            filters.append(src+f'trim=start_frame={start}:end_frame={end},settb=1/24,setpts=N,crop={crop},scale=702:1248:flags=lanczos,setsar=1'+target)
            parts.append(target)
    assert sum(e-s for day in plan for s,e,_ in day)==N
    filters.append(''.join(parts)+f'concat=n={len(parts)}:v=1:a=0[v]')
    target=OUT/f'10B_{label}_v2.mp4'
    sp.run([FF,'-v','error','-xerror','-nostdin','-n',*inputs,'-i',str(OUT/'trio.wav'),
            '-filter_complex',';'.join(filters),'-map','[v]','-map','3:a','-map_metadata','-1',
            '-r','24','-fps_mode','cfr','-c:v','libx264','-crf','15','-preset','fast',
            '-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
            '-c:a','aac','-b:a','192k','-movflags','+faststart',str(target)],check=True)
    print(label,hashlib.sha256(target.read_bytes()).hexdigest())


if __name__=='__main__':
    inputs=[]
    for i,h in enumerate(HASHES,1):
        source=DIR/f'motion{i:02}/grok01/source.mp4'
        if hashlib.sha256(source.read_bytes()).hexdigest()!=h:
            raise ValueError(source)
        inputs+=['-i',str(source)]
    OUT.mkdir(exist_ok=True,parents=True)
    score()
    for name,plan in PLANS.items():
        build(name,plan,inputs)
