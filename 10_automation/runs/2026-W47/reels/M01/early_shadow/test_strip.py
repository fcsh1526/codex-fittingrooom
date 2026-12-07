"""Check the physical strip timing with storyboard exposures and the existing score."""
import subprocess
import revision
import strip_live
from render import HERE, FFMPEG

photos = [revision.thumbnail(t).convert('RGB') for t in revision.EXPOSURES]
args = [str(FFMPEG), '-v', 'error', '-y', '-i', str(HERE/'04.mp4'),
        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '720x1280', '-r', '24',
        '-i', 'pipe:0', '-filter_complex',
        '[0:v]trim=end_frame=291,setpts=PTS-STARTPTS,scale=720:1280,setsar=1,format=yuv420p[a];'
        '[1:v]setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[v]',
        '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-crf', '17', '-c:a', 'copy',
        '-movflags', '+faststart', str(HERE/'05.mp4')]
with subprocess.Popen(args, stdin=subprocess.PIPE) as enc:
    for i in range(117):
        enc.stdin.write(strip_live.frame(i / 24, photos).tobytes())
    enc.stdin.close()
    if enc.wait():
        raise RuntimeError('Strip test failed')
