"""Frame-based straight cuts at native 24 fps, preserving whole frame and using an optional separate sound mix."""
import argparse,json,os,subprocess as sp,sys
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('edit',type=Path)
p.add_argument('output',type=Path)
a=p.parse_args()
ed=json.loads(a.edit.read_text(encoding='utf-8-sig'))
if a.output.exists() or a.output.suffix.lower()!='.mp4':p.error('Choose a new .mp4 path')
if not ed.get('cuts'):p.error('Empty edit')
def local(name):
    file=(a.edit.parent/name).resolve()
    if not file.is_file():p.error('Missing '+str(file))
    return str(file)
ins=[]; filters=[]; tags=[]; total=0
for i,s in enumerate(ed['cuts']):
    start,end=s['in'],s['out']
    if type(start)!=int or type(end)!=int or not 0<=start<end:p.error('Use integer frame ranges [in,out)')
    ins+=['-i',local(s['file'])]
    filters.append(f'[{i}:v:0]trim=start_frame={start}:end_frame={end},setpts=PTS-STARTPTS,scale=720:1280:force_original_aspect_ratio=decrease:force_divisible_by=2:flags=lanczos,pad=720:1280:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p[v{i}]')
    tags.append(f'[v{i}]')
    total+=end-start
filters.append(''.join(tags)+f'concat=n={len(tags)}:v=1:a=0[v]')
audio=['-an']
if ed.get('mix'):
    ins+=['-i',local(ed['mix'])]
    audio=['-map',f'{len(tags)}:a:0','-af',f'aresample=48000,apad,atrim=duration={total/24:.9f},asetpts=PTS-STARTPTS','-c:a','aac','-b:a','192k']
a.output.parent.mkdir(parents=True,exist_ok=True)
sp.run([os.getenv('FFMPEG','ffmpeg'),'-v','error','-n','-xerror',*ins,'-filter_complex',';'.join(filters),'-map','[v]',*audio,'-sn','-fps_mode','passthrough','-c:v','libx264','-crf','16','-movflags','+faststart',str(a.output)],check=True)
sp.run([sys.executable,str(Path(__file__).with_name('qa.py')),str(a.output),'--frames',str(total),'--vertical']+(['--audio'] if ed.get('mix') else []),check=True)
