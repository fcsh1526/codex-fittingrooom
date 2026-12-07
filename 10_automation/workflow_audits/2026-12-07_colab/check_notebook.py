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
    torch=NS(__version__='2.8.0+cu128',float32=1,bfloat16=2,Generator=lambda dev:NS(manual_seed=lambda seed:seed),
             inference_mode=contextlib.nullcontext,cuda=NS(is_available=lambda:True,is_bf16_supported=lambda:True,
             get_device_properties=lambda n:NS(name='NVIDIA L4',total_memory=22*2**30),max_memory_allocated=lambda:0))
    fake={'google.colab':colab,'IPython.display':NS(display=lambda x:None,Video=lambda *a,**kw:None,Image=lambda **kw:None),
          'torch':torch,'psutil':NS(virtual_memory=lambda:NS(available=45*2**30)),
          'diffusers':NS(WanImageToVideoPipeline=MockPipe,AutoencoderKLWan=MockPipe)}
    fail_install=True
    imports_checked=[]
    def dispatch(cmd,**kw):
        if cmd[0]=='ffmpeg': return real_run(cmd,**kw)
        assert cmd[0]==sys.executable
        if cmd[1:4]==['-m','pip','install']:
            assert Path(cmd[cmd.index('-c')+1]).read_text().strip()=='torch=='+torch.__version__
            if fail_install:
                kw['stderr'].write(b'x'*2400+b' https://example.invalid/?key=hidden\nBearer hidden\n'
                                   b'token=hidden\nhf_hidden\npackage unavailable')
                raise subprocess.CalledProcessError(1,cmd)
            return
        if cmd[1]=='-c':
            compile(cmd[2],'<imports>','exec')
            imports_checked.append(True)
            return
        assert cmd[1]=='-u'
        assert imports_checked
        with patch.object(sys,'argv',cmd[2:]),patch('importlib.metadata.version',return_value='mock'):
            exec(Path(cmd[2]).read_text(encoding='utf8'),{})
        assert json.loads(Path(cmd[4]).read_text(encoding='utf8'))['stage']=='decoded'
    with patch.dict(sys.modules,fake),patch('shutil.disk_usage',return_value=NS(free=80*2**30)),patch('subprocess.run',dispatch):
        try: ns['run_once']()
        except RuntimeError as e: assert 'v2' in str(e)
        else: raise AssertionError('wrong source was accepted')
        assert not checked and len(released)==1
        ns['SOURCE_HASH']=ns['digest'](source)
        try: ns['run_once']()
        except RuntimeError as e: assert 'package unavailable' in str(e) and 'hidden' not in str(e)
        else: raise AssertionError('pip failure was ignored')
        failed=next((folder/'takes').iterdir())
        failure=json.loads((failed/'receipt.json').read_text(encoding='utf8'))
        assert failure['status']=='failed' and failure['stage']=='install' and failure['returncode']==1
        assert len(failure['error'])<=1800 and 'hidden' not in failure['error']
        assert not checked and not imports_checked and len(released)==2
        fail_install=False
        ns['run_once']()
        assert checked==['synthetic'] and len(released)==3
        dest=next(p for p in (folder/'takes').iterdir() if p!=failed)
        receipt=json.loads((dest/'receipt.json').read_text(encoding='utf8'))
        assert receipt['status']=='saved_for_review'
        assert ns['digest'](dest/'take.mp4')==receipt['video_sha256']
        assert Image.open(dest/'review.jpg').size==(540,648)
print('Offline checks passed. GPU inference and cloud permissions remain untested.')
