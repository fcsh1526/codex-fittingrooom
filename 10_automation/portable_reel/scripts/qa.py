"""Decode all frames and flag repeated thumbnails. A human still reviews the edit at 1x."""
import argparse, hashlib, json, os, re, subprocess as sp
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('video',type=Path)
p.add_argument('--frames',type=int)
p.add_argument('--fps',type=float,default=24)
p.add_argument('--audio',action='store_true')
p.add_argument('--continuous',nargs=2,type=int,metavar=('FIRST','END'),
               help='Find largest adjacent thumbnail change inside one intended continuous action [FIRST,END), frames from zero')
p.add_argument('--vertical',action='store_true',help='Require exact 9:16 framing for final export')
a=p.parse_args()
cmd=[os.getenv('FFMPEG','ffmpeg'),'-nostdin','-hide_banner','-v','info','-xerror','-i',str(a.video),
     '-map','0:v:0','-vf','showinfo,scale=90:160:flags=area,format=gray','-fps_mode','passthrough','-f','rawvideo','pipe:1',
     '-map','0:v:0','-map','0:a?','-f','null','-']
r=sp.run(cmd,capture_output=True)
log=r.stderr.decode('utf8','replace')
if r.returncode:raise SystemExit(log[-1200:])
raw=r.stdout
n=90*160
count=len(raw)//n
timing=[float(t) for t in re.findall(r'\bn:\s*\d+\s+pts:\s*-?\d+\s+pts_time:\s*([.eE+\d-]+)',log)]
sizes=sorted(set(re.findall(r'\bs:(\d+x\d+)\s',log)))
inputs=log.split('Stream mapping:')[0]
audio='Audio:' in inputs
subtitles=[s.strip() for s in inputs.splitlines() if re.search(r'Stream #\d+:\d+.*:\s*Subtitle:',s)]
duplicates=[i for i in range(1,count) if raw[(i-1)*n:i*n]==raw[i*n:(i+1)*n]]
bad=[i for i in range(1,len(timing)) if abs(timing[i]-timing[i-1]-1/a.fps)>0.001]
decode_fail=not count or len(raw)%n or len(timing)!=count or bool(bad) or (a.audio and not audio) or (a.frames is not None and count!=a.frames)
if a.vertical:
    decode_fail=decode_fail or len(sizes)!=1 or any(int(w)*16!=int(h)*9 for w,h in (s.split('x') for s in sizes))
fail=decode_fail or bool(subtitles)
peak=None
if a.continuous:
    start,end=a.continuous
    if not (0<=start<end-1 and end<=count):
        p.error('Select at least two decoded frames within [0,%d)' % count)
    def change(i):
        return sum(abs(x-y) for x,y in zip(raw[(i-1)*n:i*n],raw[i*n:(i+1)*n]))/n
    delta,i=max(((change(i),i) for i in range(start+1,end)),key=lambda t:t[0])
    peak=dict(span=a.continuous,frame=i,pts=timing[i] if i<len(timing) else None,
              mean_abs_gray_change=round(delta,3),review='Inspect at 1x. Motion and light also change pixels.')
from text_review import candidates
suspects=candidates(str(a.video),a.fps)
print(json.dumps(dict(file=a.video.name,frames=count,size=sizes,audio=audio,pts=len(timing),timing_warnings=bad,
                      repeated_thumbnail_review=duplicates,decode_timing_check='FAIL' if decode_fail else 'PASS',
                      subtitle_streams=subtitles,subtitle_track_check='FAIL' if subtitles else 'PASS',
                      fixed_text_candidates=suspects,burned_in_text_review='inspect flagged frames' if suspects else 'pending',
                      technical_check='FAIL' if fail else 'PASS',continuous_review=peak,
                      visual_review='pending',sha256=hashlib.sha256(a.video.read_bytes()).hexdigest()),ensure_ascii=False))
raise SystemExit(1 if fail else 0)
