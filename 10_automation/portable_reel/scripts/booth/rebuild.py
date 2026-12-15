"""Assemble a new fourth exposure. Frame arguments refer to 24 fps, zero based."""

import argparse
from pathlib import Path
import subprocess
import sys

from PIL import ImageOps

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import booth_finish as booth
import strip_live


COLOR = ['-colorspace', 'bt709', '-color_trc', 'bt709', '-color_primaries', 'bt709']
GRADE = (
    "curves=r='0/0 0.28/0.28 0.58/0.61 0.82/0.856 1/1':"
    "g='0/0 0.25/0.25 0.52/0.567 0.69/0.745 1/1':"
    "b='0/0 0.25/0.25 0.52/0.575 0.65/0.713 1/1'"
)
FIRST_EXPOSURES_END = 157
PAPER_FRAMES = 120


def ffmpeg(*args, **kwargs):
    subprocess.run([str(booth.F), '-v', 'error', '-y', *map(str, args)], check=True, **kwargs)


def render_paper(photos, output):
    strip_live._print(photos, 0).save(output / 'four_prints.png')
    command = [str(booth.F), '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
               '-s', '720x1280', '-r', '24', '-i', 'pipe:0',
               '-vf', 'scale=out_color_matrix=bt709,format=yuv420p', *COLOR,
               '-c:v', 'libx264', '-crf', '15', str(output / 'paper.mp4')]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        with encoder.stdin as pipe:
            for number in range(PAPER_FRAMES):
                pipe.write(strip_live.frame(number / 24, photos).tobytes())
        if encoder.wait():
            raise RuntimeError('Could not render the photo strip')


def build(source, output, first, catch, end, shutter_frame=None, speed_range=None, *, base):
    output.mkdir(parents=True,exist_ok=False)
    reaction = output / 'reaction.mp4'
    # The H3 source already contains the shutter flash. Tighten the held pose
    # after the photo without removing the first surprised movement.
    dropped = set()
    if speed_range:
        start, stop = speed_range
        dropped = {i for i in range(start, stop) if (i - start) % 3}
        keep = f'*(not(between(n,{start},{stop - 1}))+not(mod(n-{start},3))*between(n,{start},{stop - 1}))'
    else:
        keep = ''
    kept = [i for i in range(first, end) if i not in dropped]
    ffmpeg('-i', source, '-vf',
           f"setpts=PTS-STARTPTS,fps=24,select='between(n,{first},{end - 1}){keep}',"
           'setpts=N/(24*TB),scale=720:1280:force_original_aspect_ratio=increase:'
           'force_divisible_by=2:in_color_matrix=auto,crop=720:1280,setsar=1,'
           f'format=gbrp,{GRADE},scale=out_color_matrix=bt709,format=yuv420p',
           '-an', '-c:v', 'libx264', '-crf', '14', *COLOR, reaction)

    # Confirm that the requested last frame really exists before using its timing.
    booth.frame(reaction, len(kept) - 1)
    catch_in_reaction = kept.index(catch)
    closeup = booth.frame(reaction, catch_in_reaction).crop((0, 110, 720, 1120))
    photos = [
        booth.frame(base, 48).crop((0, 106, 720, 826)),
        booth.frame(base, 105).crop((151, 65, 567, 481)),
        booth.frame(base, 154).crop((0, 35, 720, 755)),
        ImageOps.pad(closeup, (720, 720), method=strip_live.RESAMPLING.LANCZOS, color=(39, 13, 19)),
    ]
    render_paper(photos, output)
    feed = FIRST_EXPOSURES_END + len(kept)
    shutter = FIRST_EXPOSURES_END + kept.index(shutter_frame if shutter_frame is not None else catch)
    if shutter_frame is None:
        reaction_filter = ('[1:v]split[x][y];[y]drawbox=color=white:t=fill[z];'
                           f"[x][z]blend=all_expr='A+(B-A)*max(0,1-abs(N-{catch_in_reaction + 1})/2)'[b];")
    else:
        reaction_filter = '[1:v]null[b];'
    filters = (
        f'[0:v]trim=end_frame={FIRST_EXPOSURES_END},setpts=PTS-STARTPTS,setsar=1[a];'
        f'{reaction_filter}'
        '[a][b][2:v]concat=n=3:v=1:a=0,format=yuv420p[v]'
    )
    ffmpeg('-i', base, '-i', reaction, '-i', output / 'paper.mp4',
           '-f', 's16le', '-ar', '48000', '-ac', '2', '-i', 'pipe:0',
           '-filter_complex', filters, '-map', '[v]', '-map', '3:a', '-r', '24',
           '-fps_mode', 'cfr', '-c:v', 'libx264', '-crf', '16', *COLOR,
           '-color_range', 'tv', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart',
           output / 'one_more_h3.mp4', input=booth.score(shutter, feed, feed + PAPER_FRAMES))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--in-frame', type=int, default=0, help='first included source frame')
    parser.add_argument('--catch-frame', type=int, required=True, help='source frame for shutter and photo')
    parser.add_argument('--out-frame', type=int, required=True, help='first excluded source frame')
    parser.add_argument('--native-flash-frame', type=int, help='sync sound to the flash already in the source')
    parser.add_argument('--speed-range', type=int, nargs=2, metavar=('START', 'STOP'),
                        help='play this source frame range at triple speed, excluding STOP')
    parser.add_argument('--base',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args = parser.parse_args()
    if not args.base.is_file() or args.output.exists():parser.error('Check base file or choose new output directory')
    import hashlib
    if hashlib.sha256(args.base.read_bytes()).hexdigest()!='b15a46b6c3fe197e35a1dcaa1dca2eb5a4f5f2903afeb12ef56ec4bde7ac0dcd' or hashlib.sha256(args.source.read_bytes()).hexdigest()!='2228b3986e9df91a492c61a413c1380c299d49b52790f433ae8091314b9acfb0':parser.error('Original exposure sources required for this timing recipe')
    if not 0 <= args.in_frame <= args.catch_frame < args.out_frame:
        parser.error('frames must satisfy 0 <= in-frame <= catch-frame < out-frame')
    shutter = args.native_flash_frame
    if shutter is not None and not args.in_frame <= shutter < args.out_frame:
        parser.error('native flash must be inside the source trim')
    if args.speed_range and not max(args.catch_frame, shutter or 0) < args.speed_range[0] < args.speed_range[1] <= args.out_frame:
        parser.error('speed range must follow the photo and flash and end within the trim')
    if not args.source.is_file():
        parser.error(f'source does not exist: {args.source}')
    if args.source.resolve().parent == HERE and args.source.name.lower() in {
        'reaction.mp4', 'paper.mp4', 'one_more_h3.mp4'
    }:
        parser.error('the source must be different from the generated files')
    build(args.source, args.output, args.in_frame, args.catch_frame, args.out_frame, shutter, args.speed_range,base=args.base)


if __name__ == '__main__':
    main()
