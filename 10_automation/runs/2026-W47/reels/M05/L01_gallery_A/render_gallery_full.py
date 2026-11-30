"""Assemble the 12-second gallery cut and its original score."""
from pathlib import Path
import subprocess
import tempfile
import wave

import numpy as np


folder = Path(__file__).resolve().parent
root = next(p for p in folder.parents if (p / "CURRENT_STATUS.md").exists())
ffmpeg = root / "openmontage/.local/bin/ffmpeg.exe"
rate = 48000
t = np.arange(12 * rate) / rate
score = np.zeros((len(t), 2))

# Keep the footsteps audible in the opening. Let the second phrase answer
# the first as the friends' hands reach toward the same painting.
notes = [(1.18, 293.66, .09), (2.70, 440, .07), (4.36, 349.23, .11),
         (5.27, 523.25, .08), (6.51, 392, .09), (7.71, 466.16, .08),
         (8.80, 440, .09), (9.72, 261.63, .08), (9.87, 349.23, .075),
         (10.06, 440, .07)]
for onset, hz, gain in notes:
    age = np.maximum(t-onset, 0)
    strike = (1-np.exp(-70*age))*np.exp(-1.9*age)
    note = gain*strike*(np.sin(2*np.pi*hz*age)+.21*np.sin(4*np.pi*hz*age))
    score[:, 0] += note
    score[:, 1] += .87*note + .12*np.roll(note, int(.035*rate))
score *= np.minimum(1, (12-t)/.38)[:, None]

filters = (
    "[0:v]trim=end_frame=104,setpts=PTS-STARTPTS,setsar=1[a];"
    "[1:v]split=4[p][q][h][r];"
    "[p]trim=start_frame=10:end_frame=78,crop=486:864:228:66,"
    "scale=720:1280,setsar=1,setpts=PTS-STARTPTS[b];"
    "[q]trim=start_frame=78:end_frame=117,crop=594:1056:0:16,"
    "scale=720:1280,setsar=1,setpts=PTS-STARTPTS[c];"
    "[h]trim=start_frame=117:end_frame=159,crop=432:768:132:498,"
    "scale=720:1280,setsar=1,setpts=PTS-STARTPTS[hem];"
    "[r]trim=start_frame=159:end_frame=194,setpts=PTS-STARTPTS,setsar=1[d];"
    "[a][b][c][hem][d]concat=n=5:v=1:a=0[v];"
    "[0:a]atrim=end_sample=208000,apad,atrim=duration=12[steps];"
    "[steps][2:a]amix=inputs=2:duration=first:normalize=0[audio]"
)
with tempfile.TemporaryDirectory(dir=root/"tmp") as temp:
    music = Path(temp)/"gallery_score.wav"
    with wave.open(str(music),"wb") as w:
        w.setparams((2,2,rate,0,"NONE",""))
        w.writeframes((score*32767).astype("<i2").tobytes())
    subprocess.run([str(ffmpeg),"-hide_banner","-v","error","-xerror","-n",
                    "-i",str(folder/"M05_L01_gallery_reaction_cut_v2.mp4"),
                    "-i",str(folder/"M05_L01_gallery_friend_v1.mp4"),"-i",str(music),
                    "-filter_complex",filters,"-map","[v]","-map","[audio]",
                    "-r","24","-fps_mode","cfr","-video_track_timescale","24000",
                    "-c:v","libx264","-crf","17","-pix_fmt","yuv420p",
                    "-c:a","aac","-b:a","160k","-movflags","+faststart",
                    str(folder/"M05_L01_gallery_full_v3.mp4")],check=True)
