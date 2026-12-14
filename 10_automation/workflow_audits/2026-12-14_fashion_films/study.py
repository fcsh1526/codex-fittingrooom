"""Offline comparative edits. Run from the repository root. Only W47 media is used."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess as sp
import io
import wave

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
F = ROOT / "openmontage/.local/bin/ffmpeg.exe"
FF = os.environ.get('FFMPEG', str(F) if F.is_file() else 'ffmpeg')
M = ROOT / "10_automation/runs/2026-W47/reels"
sources = [
    M / 'M05/L01_gallery_A/M05_L01_gallery_friend_v2.mp4',
    M / 'M03/velvet_light/M03_velvet_standing_extension.mp4',
    M / 'M03/velvet_light/M03_right_exit_take2.mp4',
    M / 'M01/early_shadow/fourth_h3/one_more_h3.mp4',
    M / 'M05/L01_berry_fitting/M05_L01_window_half_step_v2.mp4',
    M / 'M05/L01_berry_fitting/M05_L01_full_smile_v1.mp4',
    M / 'M05/L01_gallery_A/M05_L01_gallery_full_v5.mp4',
]
hashes = ('96f86ebec6213b4b56a19acfe7b5ce35d0a96457ebd5dd07a0fa8dc1e2e18055',
          '6a54640e812d98af79442f07127d9cc3356772e586f83875abe7916538aa539f',
          'de41259130b50bc7e786f1000edea798e0f63626cb886c27d0e16eb9d54cbdc4',
          '3d9663c0c46e9adddc7e65d90d5a43a79afe8b1bfe994d0f4c9a35f4a869bcec',
          'fa3f18fe38ee0a8fe431142ad87766d2acbe97f629cdd2d360ce8bdf4af6a895',
          '159763871cb4237a56d1652dccac58523e955204188d2ea3f2942d05143f4f88',
          '33e85f8cabd49b81f735ad150d1e37aa37bc9e76af34585dc777913c6e761307')
R = 48000

def original_audio(i):
    raw = sp.check_output([FF, '-v','error','-i',str(sources[i]),'-vn','-ac','2',
                           '-ar',str(R),'-f','f32le','-'])
    return np.frombuffer(raw, '<f4').reshape(-1,2).copy()

def piece(a, start, stop, fade=240):
    v = a[start*2000:stop*2000].copy()
    v[:fade] *= np.linspace(0,1,fade)[:,None]
    v[-fade:] *= np.linspace(1,0,fade)[:,None]
    return v

def music(length, notes, texture=()):
    mix = np.zeros((length*2000,2))
    gen = np.random.default_rng(1214)
    for beat, pitches in notes:
        for j,key in enumerate(pitches):
            k = int(beat*2000 + j*R*.032)
            a = mix[k:k+R*3]
            t = np.arange(len(a))/R
            p = 2*np.pi*440*2**((key-69)/12)*t
            tone = (.68*np.sin(p)+.32*np.sin(1.001*p)+.28*np.sin(2.004*p)*np.exp(-6*t)
                    +.11*np.sin(3.01*p)*np.exp(-10*t))
            v = .13*tone*(1-np.exp(-t*180))*np.exp(-t/(.8 if key<56 else .47))
            a += v[:,None]*([.83,1] if j%2 else [1,.84])
    for beat in texture:
        k = beat*2000
        a = mix[k:k+R//5]
        t = np.arange(len(a))/R
        x = np.convolve(gen.normal(size=len(t)),np.ones(13)/5,'same')
        a += ((.055*x+.08*np.sin(2*np.pi*143*t))*np.exp(-40*t))[:,None]
    mix[5900:,1] += .13*mix[:-5900,0]
    mix[-24000:] *= np.linspace(1,0,24000)[:,None]
    return mix*.62/max(abs(mix).max(),.001)

def cut(name, shots, sound, width=720):
    total = sum(b-a+still for _,a,b,_,still in shots)
    assert sound.shape == (total*2000,2), (name, total, sound.shape)
    args = [FF,'-nostdin','-v','error','-xerror','-n']
    filters = []
    with io.BytesIO() as wav:
        with wave.open(wav,'wb') as stream:
            stream.setparams((2,2,R,0,'NONE',''))
            stream.writeframes((np.clip(sound,-1,1)*32766).astype('<i2').tobytes())
        for j,(i,a,b,fx,still) in enumerate(shots):
            args += ['-i',str(sources[i])]
            chain = [f'trim=start_frame={a}:end_frame={b}','setpts=PTS-STARTPTS']
            if fx:
                chain.append(fx)
            if still:
                chain.append(f'tpad=stop_mode=clone:stop={still}')
            chain.extend([f'scale={width}:{width*16//9}:flags=lanczos','setsar=1',
                          'format=yuv420p','settb=1/24','setpts=N'])
            filters.append(f'[{j}:v]'+','.join(chain)+f'[s{j}]')
        filters.append(''.join(f'[s{i}]' for i in range(len(shots)))+
                       f'concat=n={len(shots)}:v=1:a=0[v]')
        sp.run(args+['-i','pipe:0','-filter_complex',';'.join(filters),
               '-map','[v]','-map',f'{len(shots)}:a','-c:v','libx264','-preset','fast',
               '-crf','16','-r','24','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',
               '-movflags','+faststart',str(out/(name+'.mp4'))],input=wav.getvalue(),check=True)
        print(name, total, 'frames',flush=True)

def gallery():
    # The control uses the exact same take and soundtrack, not the five-shot release.
    sound = 4 * piece(original_audio(6),48,288,3000)
    cut('01a',[(0,0,240,'',0)],sound)
    # A continuous optical approximation. Oversampling avoids low-resolution crop jumps.
    u='min(1,on/90)'
    v='min(1,max(0,(on-136)/103))'
    z=f'1+0.60*(({u})^2*(3-2*({u}))-({v})^2*(3-2*({v})))'
    move=(f"scale=2880:5120,format=yuv444p,zoompan=z='{z}':"
          "x='(iw-iw/zoom)*0.61':y='(ih-ih/zoom)*0.19':d=1:s=720x1280:fps=24")
    cut('01b',[(0,0,240,move,0)],sound)

def cafe():
    # Keep timing, takes, lighting, direction of movement and original shoe colours.
    full = 'crop=702:1248:0:0'
    shots = [(1,86,122,'crop=234:416:294:832',0),
             (1,10,48,'crop=450:800:86:26',0),
             (1,48,169,'crop=360:640:184:608',0),
             (1,169,228,full,0),
             (1,286,320,'crop=360:640:184:608',0),
             (2,12,94,full,0),
             (2,94,213,'crop=486:864:162:384',0)]
    n=sum(b-a for _,a,b,_,_ in shots)
    sound=music(n,[(0,[50,69]),(10,[77]),(36,[57,65]),(48,[72]),(74,[50,65]),
        (98,[69]),(106,[76]),(140,[48,64,67]),(156,[72]),(180,[55,64]),(195,[52,67]),
        (205,[72]),(220,[76]),(254,[45,64]),(272,[69]),(288,[50,65,72]),(302,[77]),
        (323,[69]),(336,[48,64,67]),(360,[69]),(370,[57,65]),(396,[50,69]),
        (411,[77]),(428,[48,64]),(448,[50,65,69,76])],[406,421,436])
    cut('02a',[(i,a,b,full,0) for i,a,b,_,_ in shots],sound,540)
    cut('02b',shots,sound,540)

def booth():
    # Give the printer time to stop after three frames. Preserve all four shutter syncs.
    a=original_audio(3)
    shots=[(3,0,168,'',0),(3,265,322,'',14),(3,168,265,'',0),
           (3,321,322,'',5),(3,322,385,'',0)]
    sound=np.vstack([piece(a,0,168,1200),piece(a,265,322,3200),
                     np.zeros((14*2000,2)),piece(a,168,265,600),
                     np.zeros((6*2000,2)),piece(a,322,385,1200)])
    cut('03b',shots,sound)

def portrait(wide=False):
    # Graphic reverse shot, not an attempt to alter the actual painting on the wall.
    frame=('crop=702:1248:8:8,scale=540:960:flags=lanczos,setsar=1,'
           'pad=544:964:2:2:color=0xAB9782,pad=604:1036:30:30:color=0xF8F4ED,'
           'pad=608:1040:2:2:color=0x604634,pad=620:1052:6:6:color=0x966C46,'
           'pad=624:1056:2:2:color=0x4B3226,pad=632:1064:0:0:color=0xC6B4A5,'
           'pad=720:1280:48:108:color=0xE6DACF')
    scenes=[
        (0,0,34,'crop=540:960:114:68',0),
        (5,0,1,frame,30),
        (5,0,26,'crop=360:640:166:624',0),
        (5,26,76,frame,0),
        (0,34,102,'crop=378:672:230:72',0),
        (0,102,203,'' if wide else 'crop=540:960:114:68',0),
        (5,76,77,frame,40)]
    duration=sum(b-a+t for _,a,b,_,t in scenes)
    track=music(duration,[(0,[50,57,65]),(16,[69]),(34,[53,60,69]),(46,[77]),
        (65,[45,64]),(76,[69]),(85,[72]),(91,[50,65,69]),(105,[76]),(118,[77]),
        (141,[48,55,64]),(157,[72]),(172,[69]),(185,[67]),(209,[46,53,62]),
        (222,[65]),(238,[69]),(255,[48,55,64]),(271,[67]),(283,[69]),
        (310,[53,60,69]),(322,[77])],[75,85,229,253])
    cut('04a' if wide else '04b',scenes,track)

if __name__ == '__main__':
    tasks={'gallery':gallery,'cafe':cafe,'booth':booth,'portrait':portrait,
           'wide':lambda: portrait(True)}
    p=argparse.ArgumentParser()
    p.add_argument('output',type=Path)
    p.add_argument('task',choices=list(tasks))
    args=p.parse_args()
    out=args.output
    out.mkdir(parents=True,exist_ok=True)
    for i in {'gallery':[0,6],'cafe':[1,2],'booth':[3],'portrait':[0,5],'wide':[0,5]}[args.task]:
        if hashlib.sha256(sources[i].read_bytes()).hexdigest()!=hashes[i]:
            raise ValueError(sources[i])
    tasks[args.task]()
