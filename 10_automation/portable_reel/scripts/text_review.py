"""Flag stationary light lettering with dark edges. No OCR or automatic visual pass."""
import os, subprocess as sp
import numpy as np

def scan(file):
    # Normalize portrait footage so edge widths are comparable. Read one frame at a time.
    cmd=[os.getenv('FFMPEG','ffmpeg'),'-nostdin','-v','error','-xerror','-i',file,
         '-map','0:v:0','-vf','scale=540:960:flags=area,format=gray',
         '-fps_mode','passthrough','-f','rawvideo','-']
    pending=[]
    counts=[]
    with sp.Popen(cmd,stdout=sp.PIPE) as proc:
        while True:
            buf=proc.stdout.read(540*960)
            if not buf:break
            im=np.frombuffer(buf,np.uint8).reshape(960,540)
            y,x=np.nonzero(im[:,4:-4]>188)
            x=x+4
            lum=im[y,x].astype(np.int16)
            keep=(lum-im[y,x-4]>65)&(lum-im[y,x+4]>65)
            mask=np.zeros_like(im,dtype=bool)
            mask[y[keep],x[keep]]=True
            pending.append(mask)
            if len(pending)<5:continue
            # Count only pixels fixed for five successive frames in a 48-pixel band.
            same=np.logical_and.reduce(pending)
            pending.pop(0)
            rows=same.reshape(60,16,540).sum(axis=(1,2))
            counts.append(rows[:-2]+rows[1:-1]+rows[2:])
        if proc.wait():raise RuntimeError("Decode failed")
    return np.array(counts)

def candidates(file,fps):
    if fps<=0:raise ValueError('Positive FPS required')
    scores=scan(file)
    bands=[]
    for i,row in enumerate(scores):
        if row.max()<200:continue
        if bands and i<=bands[-1][1]:
            bands[-1][1]=i+5
        else:bands.append([i,i+5])
    return [dict(start_frame=a,end_exclusive=b,start_s=round(a/fps,3),end_s=round(b/fps,3))
            for a,b in bands]
