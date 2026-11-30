"""Edit the gallery reaction using locally composited floor shadow and footsteps."""
from pathlib import Path
import math
import subprocess
import tempfile
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter


folder = Path(__file__).resolve().parent
root = next(p for p in folder.parents if (p / "CURRENT_STATUS.md").exists())
ffmpeg = str(root / "openmontage/.local/bin/ffmpeg.exe")
source = folder / "M05_L01_gallery_motion_v1.mp4"
output = folder / "M05_L01_gallery_reaction_cut_v2.mp4"
fps = 24
frame_count = 104
sample_rate = 48000


def ease(value):
    u = min(1., max(0., value))
    return u*u*(3-2*u)


def apply_shadow(frame, seconds):
    # The approaching visitor is off camera to the right. Only the projection
    # on the pale floor enters frame. The near end continues below the lens.
    travel = 159*ease((seconds-.52)/1.65) + 18*ease((seconds-2.35)/.9)
    edge = 750 - travel
    y = 980 + 3*math.sin(7*seconds)*ease(seconds/.8)*(1-ease((seconds-2.3)/.7))
    mask = Image.new("L", frame.size)
    pen = ImageDraw.Draw(mask)
    pen.ellipse((edge-25,y-15,edge+30,y+19), fill=48)
    pen.polygon([(edge+5,y+11),(edge+23,y+6),(edge+41,y+15),
                 (edge+81,y+15),(edge+142,y+40),(edge+250,y+118),
                 (edge+250,y+190),(edge+117,y+114),(edge+47,y+61),
                 (edge+16,y+36)], fill=48)
    mask = mask.filter(ImageFilter.GaussianBlur(8))
    shade = frame.point([round(i*.38) for i in range(256)]*3)
    return Image.composite(shade,frame,mask)


def footsteps(path):
    seconds = frame_count/fps
    t = np.arange(round(seconds*sample_rate))/sample_rate
    rng = np.random.default_rng(47)
    stereo = np.zeros((len(t),2))
    for onset,amp,pan in [(.53,.13,.85),(1.00,.21,.82),(1.51,.25,.70),
                          (2.18,.14,-.15),(2.73,.11,-.18)]:
        age = np.maximum(0,t-onset)
        grain = np.convolve(rng.normal(size=len(t)),np.ones(14)/14,mode="same")
        strike = (1-np.exp(-age*170))*(np.sin(2*np.pi*91*age)*np.exp(-27*age)
                                        +grain*.95*np.exp(-17*age))
        echo = np.roll(strike,round(.065*sample_rate))*.14
        stereo[:,0] += amp*(strike+echo)*math.sqrt((1-pan)/2)
        stereo[:,1] += amp*(strike+echo)*math.sqrt((1+pan)/2)
    with wave.open(str(path),"wb") as wav:
        wav.setparams((2,2,sample_rate,0,"NONE",""))
        wav.writeframes((stereo*32767).astype("<i2").tobytes())


with tempfile.TemporaryDirectory(dir=root/"tmp") as temp:
    audio = Path(temp)/"footsteps.wav"
    footsteps(audio)
    reader = subprocess.Popen([ffmpeg,"-v","error","-i",str(source),"-an",
                               "-frames:v",str(frame_count),"-f","rawvideo",
                               "-pix_fmt","rgb24","pipe:1"],stdout=subprocess.PIPE)
    writer = subprocess.Popen([ffmpeg,"-v","error","-n","-f","rawvideo","-s","720x1280",
                               "-pix_fmt","rgb24","-r",str(fps),"-i","pipe:0","-i",str(audio),
                               "-c:v","libx264","-crf","17","-pix_fmt","yuv420p",
                               "-c:a","aac","-b:a","160k","-movflags","+faststart",str(output)],
                              stdin=subprocess.PIPE)
    for n in range(frame_count):
        frame = Image.frombytes("RGB",(720,1280),reader.stdout.read(720*1280*3))
        frame = apply_shadow(frame,n/fps)
        if n >= 46:
            # Keep the space the friend is entering at frame right.
            frame = frame.crop((242,566,638,1270)).resize(frame.size,Image.Resampling.LANCZOS)
        writer.stdin.write(frame.tobytes())
    writer.stdin.close()
    if writer.wait() or reader.wait():
        raise RuntimeError("Gallery reaction edit failed")
