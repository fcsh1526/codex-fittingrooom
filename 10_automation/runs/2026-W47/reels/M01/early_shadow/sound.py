"""Original cue and booth sounds for the 17-second timing test."""
from pathlib import Path
import subprocess
import numpy as np

D = Path(__file__).resolve().parent
FF = D.parents[5] / 'openmontage/.local/bin/ffmpeg.exe'
R = 48000
rng = np.random.default_rng(47)
mix = np.zeros((17*R, 2))
tau = 2*np.pi

def clock(seconds):
    return np.arange(round(seconds*R))/R

def add(at, a, pan=0):
    i = round(R*at)
    n = min(len(a), len(mix)-i)
    if n > 0:
        mix[i:i+n] += a[:n,None]*np.sqrt([1-pan,1+pan])

def pluck(at, note, vol=.12, decay=.26, pan=0):
    t = clock(1.7)
    f = 440*2**((note-69)/12)
    a = (np.sin(tau*f*t)+.39*np.sin(tau*f*2.001*t)*np.exp(-6*t)
         +.21*np.sin(tau*f*3.009*t)*np.exp(-13*t))
    env = (1-np.exp(-430*t))*np.exp(-t/decay)*np.clip((1.7-t)*12,0,1)
    add(at,vol*env*a,pan)
    add(at+.053,.09*vol*env*a,-pan)

def knock(at, f, vol, decay):
    t = clock(.21)
    n = rng.normal(size=len(t))
    n = np.convolve(n, np.ones(5)/3, 'same')
    a = .48*n + np.sin(tau*f*t)*.64 + .24*np.sin(tau*2.62*f*t)
    add(at,vol*a*np.exp(-t/decay)*np.minimum(1,t*2500))

for start, bass, notes in [(0,50,[66,69]),(2.15,47,[62,66]),(5.05,43,[64,69])]:
    pluck(start+.04,bass,.14,.4,-.08)
    pluck(start+.21,notes[0],.11,.19,.13)
    pluck(start+.49,notes[1],.105,.29,-.1)
for at,n in [(3.14,71),(3.48,69),(5.96,71),(6.28,73),(6.58,74),(7.58,62),(7.63,69)]:
    pluck(at,n,.095,.21)
# Only the first three exposures have an audible countdown.
for s in (30/24,108/24,176/24,272/24):
    if s < 10:
        for j in (.54,.27):
            pluck(s-j,88,.051,.028)
    else:
        knock(11.16,820,.09,.013)
    knock(s,730,.34,.012)
    knock(s+.027,205,.26,.024)
    knock(s+.078,470,.14,.012)
    knock(s+.103,140,.13,.019)
# A mechanical feed follows the same acceleration and stop as the picture.
t = clock(2.95)
x = t/2.95
v = 4*x*(1-x)
phase = tau*np.cumsum(81+59*v+2*np.sin(tau*11*t))/R
paper = np.convolve(rng.normal(size=len(t)),np.ones(11)/5,'same')
add(12.32,.035*np.sqrt(v)*(.72*np.sin(phase)+.23*np.sin(3*phase)+paper*(.45+.25*np.cos(phase/9))))
knock(12.31,155,.14,.025)
knock(15.25,210,.16,.018)
for at,n in [(11.64,78),(11.76,71),(12.4,50),(12.69,66),(13.03,69),(13.39,71),
             (13.74,55),(14.04,69),(14.31,66),(15.23,50),(15.29,69),(15.40,78),(15.59,74)]:
    pluck(at,n,.12,.33,.12 if n>65 else -.1)
mix[-4800:] *= np.linspace(1,0,4800)[:,None]
audio = (mix*(24000/np.abs(mix).max())).astype('<i2')
subprocess.run([str(FF),'-v','error','-y','-i',str(D/'03.mp4'),'-f','s16le','-ar',str(R),
                '-ac','2','-i','pipe:0','-c:v','copy','-c:a','aac','-b:a','192k',
                '-movflags','+faststart',str(D/'04.mp4')],input=audio.tobytes(),check=True)
