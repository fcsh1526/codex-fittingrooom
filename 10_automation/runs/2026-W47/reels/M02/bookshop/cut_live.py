"""Bookshop 03 live edit. All source frame intervals are half-open, 24 fps."""
import subprocess
from pathlib import Path
from render import FFMPEG

HERE = Path(__file__).resolve().parent


def cut(short=False, silent=False, alternate=False, sweep=True):
    args = [str(FFMPEG), '-hide_banner', '-v', 'error', '-y', '-filter_complex_threads', '3']
    for src in ('cocoa_v1.mp4', 'reaction_v1.mp4', 'navy_v1.mp4'):
        args.extend(['-i', str(HERE / src)])
    for src in ('board02.png', 'board02b.png'):
        args.extend(['-framerate','24','-i',str(HERE/src)])
    if not silent:
        args.extend(['-i',str(HERE/('score_short.wav' if short else 'score_live.wav'))])
    filters = []
    def clip(src, start, count, framing, tag, width=720):
        filters.append(f'[{src}:v:0]trim=start_frame={start}:end_frame={start+count},'
                       f'setpts=PTS-STARTPTS,{framing},scale={width}:1280:flags=lanczos,'
                       f'setsar=1,format=yuv420p[{tag}]')
    def insert(src, crop, count, z, tag):
        filters.append(f'[{src}:v:0]{crop},scale=2160:3840:flags=lanczos,'
                       f"zoompan=z='{z}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':"
                       f'd={count}:s=720x1280:fps=24,setsar=1,format=yuv420p[{tag}]')
    # Two textile inserts from the accepted timed board. The acting shots all
    # run forwards at source speed. Match on the horizontal colour boundary.
    insert(3,'crop=376:668:4:7',30,'1+1.15*(1-on/29)*(1-on/29)','cloth')
    clip(0,39,34,'crop=342:608:191:72:exact=1','peek')
    clip(0,73,50,'crop=702:1248:1:0:exact=1','brown')
    insert(4,'crop=342:608:21:38:exact=1',18,'1.38-0.31*on/17','blue')
    clip(1,0,138 if alternate else 133,'crop=504:896:108:44','reaction')
    pieces = ['cloth','peek','brown','blue','reaction']
    if alternate:
        insert(4,'crop=342:608:21:38:exact=1',7,'1.18+0.18*sin(PI*on/6)','wipe')
        clip(2,37,18,'crop=342:608:187:58:exact=1','lower')
        pieces.append('wipe')
        start = 102
    else:
        # Match the rising book across the two separate performances.
        clip(2,22,33,'crop=504:896:108:44','lower')
        start = 99
    clip(2,55,start-55,'crop=702:1248:1:0:exact=1','match')
    pieces.extend(['lower','match'])
    if not short:
        clip(0,start,145-start,'crop=351:1248:199:0:exact=1','left',360)
        clip(2,start,145-start,'crop=351:1248:175:0:exact=1','right',360)
        filters.append('[left][right]hstack,drawbox=x=359:y=0:w=2:h=ih:color=0xf8efdd@0.9:t=fill,'
                       f'tpad=stop={start-97}:stop_mode=clone[pair]')
        pieces.append('pair')
    sweep = sweep and not alternate
    end_label = 'film' if sweep else 'v'
    filters.append(''.join('['+p+']' for p in pieces)+
                   f'concat=n={len(pieces)}:v=1:a=0,settb=1/24,setpts=N[{end_label}]')
    if sweep:
        # Pass the blue cover across the foreground in the direction of the lift.
        # At frame 265 the cover spans the entire frame and hides the hand change.
        filters.append('[4:v:0]crop=214:580:85:53,scale=720:1960:flags=lanczos,'
                       'gblur=sigma=1.4:sigmaV=14,setsar=1,format=yuva420p,'
                       "geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':"
                       "a='255*clip(min(Y,H-1-Y)/42,0,1)',"
                       'tpad=stop=14:stop_mode=clone,setpts=PTS+258/TB/24[cover]')
        filters.append("[film][cover]overlay=x=0:y='1280-(t*24-258)*240':"
                       "enable='between(t,258/24,272/24)':eof_action=pass:repeatlast=0[v]")
    args.extend(['-filter_complex',';'.join(filters),'-map','[v]'])
    if not silent:
        args.extend(['-map','5:a:0','-c:a','aac','-b:a','192k'])
    name = ('single' if short else 'duet') + ('_insert' if alternate else '_sweep' if sweep else '_match') + ('_scratch' if silent else '_v1')
    subprocess.run(args+['-r','24','-c:v','libx264','-crf','16','-preset','fast',
                         '-pix_fmt','yuv420p','-movflags','+faststart',str(HERE/(name+'.mp4'))],check=True)


if __name__ == '__main__':
    import sys
    for short in (False,True):
        cut(short,'--silent' in sys.argv,'--insert' in sys.argv,'--match' not in sys.argv)
