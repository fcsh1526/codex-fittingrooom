"""Offline contract tests. No real Drive, GPU, installation or model inference."""
import contextlib, hashlib, json, os, shutil, subprocess, sys, tempfile, types
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace as NS
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
os.environ['PATH'] = str(ROOT/'openmontage/.local/bin') + os.pathsep + os.environ['PATH']
assert shutil.which('ffmpeg')
nb = json.loads((HERE/'Mira_Wan_Colab.ipynb').read_text(encoding='utf8'))
assert nb['nbformat']==4 and len(nb['cells'])==2
cell = nb['cells'][1]
assert cell['outputs']==[] and cell['execution_count'] is None
src = ''.join(cell['source'])
real_run = subprocess.run
checked = []
class MockPipe:
    config = NS(expand_timesteps=True)
    vae_scale_factor_spatial = 16
    @classmethod
    def from_pretrained(cls,*a,**kw):
        assert kw['use_safetensors'] and len(kw['revision'])==40
        return cls()
    def enable_tiling(self): pass
    def enable_model_cpu_offload(self): pass
    def __call__(self,**kw):
        assert kw['image'].size==(480,864) and kw['num_frames']==121
        checked.append('synthetic')
        return NS(frames=[[Image.new('RGB',(480,864),(i,50,90)) for i in range(121)]])

(ROOT/'tmp').mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir=ROOT/'tmp') as tmp:
    root=Path(tmp)
    ns={}
    exec(src.replace('/content/',root.as_posix()+'/'),ns)
    assert not ns['start_one_take'] and ns['disconnect_after']
    ns['quality']='full'
    assert ns['settings']()['height']==1280
    ns['quality']='draft'
    for args in [('Tesla T4',15,48,75,False),('NVIDIA A100',80,80,100,False),
                 ('NVIDIA L4',22,12,100,False),('NVIDIA L4',22,43,20,False)]:
        try: ns['check_device'](*args)
        except RuntimeError: pass
        else: raise AssertionError(args)
    folder=root/'drive/MyDrive/Mira Colab Studio'
    folder.mkdir(parents=True)
    source=folder/'M01_booth_v2.png'
    Image.new('RGB',(9,16)).save(source)
    released=[]
    colab=NS(drive=NS(mount=lambda p:None,flush_and_unmount=lambda:None),
             runtime=NS(unassign=lambda:released.append(1)))
    torch=NS(float32=1,bfloat16=2,Generator=lambda dev:NS(manual_seed=lambda seed:seed),
             inference_mode=contextlib.nullcontext,cuda=NS(is_available=lambda:True,is_bf16_supported=lambda:True,
             get_device_properties=lambda n:NS(name='NVIDIA L4',total_memory=22*2**30),max_memory_allocated=lambda:0))
    fake={'google.colab':colab,'IPython.display':NS(display=lambda x:None,Video=lambda *a,**kw:None,Image=lambda **kw:None),
          'torch':torch,'psutil':NS(virtual_memory=lambda:NS(available=45*2**30)),
          'diffusers':NS(WanImageToVideoPipeline=MockPipe,AutoencoderKLWan=MockPipe)}
    def dispatch(cmd,**kw):
        if cmd[0]=='ffmpeg': return real_run(cmd,**kw)
        if cmd[1:3] in (['-m','venv'],['-m','pip']): return
        assert cmd[1]=='-u'
        with patch.object(sys,'argv',cmd[2:]),patch('importlib.metadata.version',return_value='mock'):
            exec(Path(cmd[2]).read_text(encoding='utf8'),{})
    with patch.dict(sys.modules,fake),patch('shutil.disk_usage',return_value=NS(free=80*2**30)),patch('subprocess.run',dispatch):
        try: ns['run_once']()
        except RuntimeError as e: assert 'v2' in str(e)
        else: raise AssertionError('wrong source was accepted')
        assert not checked and len(released)==1
        ns['SOURCE_HASH']=ns['digest'](source)
        ns['run_once']()
        assert checked==['synthetic'] and len(released)==2
        dest=next((folder/'takes').iterdir())
        receipt=json.loads((dest/'receipt.json').read_text(encoding='utf8'))
        assert receipt['status']=='saved_for_review'
        assert ns['digest'](dest/'take.mp4')==receipt['video_sha256']
        assert Image.open(dest/'review.jpg').size==(540,648)
print('Offline checks passed. GPU inference and cloud permissions remain untested.')
