"""13B acting test; the unapproved prop is shown only in a static layout proof."""
from pathlib import Path
import os, sys, hashlib, subprocess as sp, base64, tempfile
import numpy as np
D=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[3]/'tmp/mira-dot13'
F=os.getenv("FFMPEG","ffmpeg")
def source(name,check):
    path=D/name
    if hashlib.sha256(path.read_bytes()).hexdigest()!=check:raise ValueError(name)
    return path
movie=source('13B_motion01.mp4','cb8eb3e2c85424e89a5990ad06244a89dbb796d3c444adfd180821d69b0bafda')
def soundtrack():
    hz=48000
    rng=np.random.default_rng(1613)
    stereo=np.zeros((6*hz,2))
    def put(t,w,pan=0):
        i=round(t*hz)
        if i>=len(stereo):return
        part=stereo[i:i+len(w)]
        part+=w[:len(part),None]*np.sqrt([(1-pan)*.5,(1+pan)*.5])
    def note(t,n,v=.1,d=.65,pan=0,style='p'):
        u=np.arange(round(hz*d))/hz
        f=440*2**((n-69)/12)
        p=2*np.pi*f*(u+.00020*(1-np.exp(-70*u)))
        harmonics={'p':[(1,1),(2.001,.42),(3.01,.16),(4.01,.04)],'bass':[(1,1),(2,.5),(3,.25)],'ice':[(1,1),(2.67,.34),(4.19,.12)]}[style]
        w=sum(a*np.sin(p*k)*np.exp(-(3.4+k*.65)*u/d) for k,a in harmonics)
        w+=rng.normal(size=len(u))*.055*np.exp(-140*u)
        w*=np.minimum(1,u*400)*np.clip((d-u)*55,0,1)*v
        put(t,w,pan);put(t+.063,w*.09,-pan)
    # Ice and two replies, at 120 bpm in three short bars.
    for t,n,g in [(.05,93,.10),(.14,99,.055),(.33,92,.05),(1.58,97,.045)]:
        note(t,n,g,.29,-.53,'ice')
    for bar,(root,chord) in enumerate([(41,[57,62,64,67]),(43,[58,62,65,69]),(36,[55,59,62,64])]):
        s=bar*2
        for dt in [0,1.28]:
            note(s+dt,root+(7 if dt and bar!=2 else 0),.23,.8,0,'bass')
        for dt in ([.26,1.0] if bar!=2 else [.26,1.32]):
            for j,k in enumerate(chord):note(s+dt+j*.014,k,.064,.73,.13*j-.28)
        for b in range(8 if bar!=2 else 6):
            u=np.arange(7000)/hz
            t=s+b*.25+(.025 if b%2 else 0)
            noise=rng.normal(size=len(u))
            put(t,np.diff(noise,prepend=0)*.017*np.exp(-61*u),.38)
            if b in [2,6]:put(t,(np.sin(2*np.pi*440*u)+noise*.3)*.098*np.exp(-63*u),-.34)
    for t,n in [(.54,81),(.81,79),(1.06,76),(2.05,74),(2.32,77),(2.55,81),(3.02,82),(3.30,81),(3.54,77),(4.0,74),(4.32,72),(5.25,76),(5.54,79)]:
        note(t,n,.122,.55,.17)
    u=np.arange(24000)/hz
    sw=np.convolve(rng.normal(size=len(u)),np.ones(11)/11,mode='same')*np.sin(np.pi*2*u)**3
    put(3.75,.065*sw,.55)
    stereo*=np.minimum(1,np.arange(len(stereo))[::-1,None]/5900)
    return (.82*stereo/np.max(abs(stereo))).astype('<f4').tobytes()
def cut():
    # Keep frame chronology. Cut on the glance, pinch and release.
    shots=[(0,38,396,704,154,14),(38,84,702,1248,0,0),(84,109,414,736,290,404),(109,144,702,1248,0,0)]
    graph=['[0:v:0]split=4[a][b][c][d]']
    for k,(start,end,w,h,x,y) in zip('abcd',shots):
        graph.append(f'[{k}]trim=start_frame={start}:end_frame={end},setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y},scale=720:1280:flags=lanczos,setsar=1[{k}o]')
    graph.append('[ao][bo][co][do]concat=n=4:v=1:a=0[out]')
    sp.run([F,'-v','error','-n','-i',str(movie),'-f','f32le','-ar','48000','-ac','2','-i','pipe:0','-filter_complex',';'.join(graph),'-map','[out]','-map','1:a:0','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',str(D/'13B_reaction_v1.mp4')],input=soundtrack(),check=True)
def proof():
    portrait=source('13B_M01_hero_v1.png','5263bedd7e29591b32e555d0c5b51d36ebf99e869204f0b91de1387c5bc34d8d')
    prop=source('13B_glass_v1.png','a4acf33152b6b9f28ec00a960c529deb74a3eb8b6a972f51b29a901323b19b32')
    def url(p):return 'data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode()
    html="""<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Mira · 13B 前景比例</title>
<style>
*{box-sizing:border-box}body{background:#f9f4ec;color:#312827;font:16px system-ui;margin:0;padding:3vh 5vw}main{max-width:94vh;margin:auto}header{display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #b29d91;padding:0 0 .7em;color:#702039;letter-spacing:.08em}header b{font:italic 2.4rem Georgia}section{display:grid;grid-template-columns:1fr 1fr;gap:1rem}figure{margin:1.1rem 0 0}div{position:relative;aspect-ratio:9/16;overflow:hidden;background:#27473f url(HERO) center/cover}div:after{content:'';position:absolute;aspect-ratio:2/3;background:url(PROP) center/100% no-repeat;width:var(--w);left:var(--x);top:var(--y)}.first{--w:535%;--x:-149%;--y:-76%;background-size:260% auto;background-position:48% 83%}.last{--w:37%;--x:-2%;--y:55%}figcaption{padding-top:.6rem;font-weight:600}p{font-size:.91rem;color:#765952}button{border:1px solid #7b3e43;padding:.5rem .9rem;color:#702039;background:none;border-radius:4px;cursor:pointer}button[aria-pressed=true]{background:#702039;color:white}@media(max-width:600px){section{grid-template-columns:1fr}main{max-width:370px}}
</style><main><header><b>Mira</b><span>13B　前景試排</span></header><section>
<figure><div class="first"></div><figcaption>01　近看</figcaption></figure>
<figure><div class="last"></div><figcaption>02　拉開</figcaption></figure></section>
<p>選擇右側紙傘的大小，看看哪個比例既看得清楚，又不會搶走裙襬的動作。</p>
<button onclick="size(this,31)">小</button> <button aria-pressed="true" onclick="size(this,37)">中</button> <button onclick="size(this,44)">大</button>
<script>function size(b,w){document.querySelector('.last').style.setProperty('--w',w+'%');document.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'))}</script></main></html>"""
    (D/'13B_layout.html').write_text(html.replace('HERO',url(portrait)).replace('PROP',url(prop)),encoding='utf8')
if __name__=='__main__':
    proof()
    if '--layout-only' not in sys.argv:cut()
