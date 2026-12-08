"""Offline Colab contract tests with mocked models/Drive and real FFmpeg."""
import contextlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import weakref
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
os.environ['PATH'] = str(ROOT / 'openmontage/.local/bin') + os.pathsep + os.environ['PATH']
assert shutil.which('ffmpeg')
nb = json.loads((HERE / 'Mira_Wan_Colab.ipynb').read_text(encoding='utf-8'))
assert nb['nbformat'] == 4 and len(nb['cells']) == 2
assert nb['metadata']['accelerator'] == 'GPU'
assert nb['metadata']['colab']['gpuType'] == 'T4'
assert nb['metadata']['colab']['machine_shape'] == 'hm'
assert nb['metadata']['colab']['private_outputs']
cell = nb['cells'][1]
assert cell['outputs'] == [] and cell['execution_count'] is None
src = ''.join(cell['source'])
real_run = subprocess.run
GIB = 2**30


def expect_error(func, word):
    try:
        func()
    except RuntimeError as error:
        assert word in str(error), str(error)
        return str(error)
    raise AssertionError(f'Expected failure with {word!r}')


def check_profiles(ns):
    select = ns['select_profile']
    t4 = select('auto', 7, 14.7, 43, 80, False)
    assert (t4['quality'], t4['width'], t4['height'], t4['steps']) == ('preview', 288, 512, 12)
    assert (t4['transformer_dtype'], t4['text_encoder_dtype'], t4['offload']) == (
        'float16', 'float32', 'transformer_group')
    l4 = select('auto', 8, 22, 43, 80, False)
    assert (l4['quality'], l4['width'], l4['height'], l4['steps']) == ('draft', 480, 864, 30)
    assert (l4['transformer_dtype'], l4['text_encoder_dtype'], l4['offload']) == (
        'bfloat16', 'bfloat16', 'model_cpu')
    full = select('full', 9, 72, 80, 5, True)
    assert (full['quality'], full['width'], full['height'], full['steps']) == ('full', 704, 1280, 50)
    busy_l4 = select('auto', 8, 13, 43, 80, False)
    assert (busy_l4['quality'], busy_l4['offload'], busy_l4['transformer_dtype']) == (
        'preview', 'transformer_group', 'bfloat16')
    assert select('preview', 8, 22, 43, 80, False)['quality'] == 'preview'
    assert select('auto', 7, 30, 43, 80, False)['quality'] == 'draft'
    standard = select('auto', 7, 14.7, 10.4, 215, False)
    assert (standard['quality'], standard['offload'], standard['transformer_dtype']) == (
        'preview', 'staged_cuda', 'float16')
    assert select('auto', 8, 22, 20, 80, False)['offload'] == 'staged_cuda'
    expect_error(lambda: select('auto', 7, 14.7, 8, 80, False), '8.5 GiB')
    expect_error(lambda: select('auto', 7, 13, 10.4, 80, False), '13.5 GiB')
    expect_error(lambda: select('auto', 7, 14.7, 10.4, 50, False), '55 GiB')
    expect_error(lambda: select('auto', 7, 14.7, 10.4, 17, True), '18 GiB')
    expect_error(lambda: select('auto', 7, 9, 43, 80, False), '10 GiB')
    expect_error(lambda: select('auto', 6, 18, 43, 80, False), 'CUDA')
    expect_error(lambda: select('auto', 7, 14.7, 43, 39, False), '40 GiB')
    expect_error(lambda: select('auto', 8, 22, 43, 4, True), '5 GiB')
    expect_error(lambda: select('full', 7, 14.7, 43, 80, False), 'preview')


class MockTensor:
    def __init__(self, dtype='float32', device='cpu', finite=True):
        self.dtype, self.device, self.finite = dtype, device, finite

    def to(self, device=None, dtype=None):
        return MockTensor(dtype or self.dtype, device or self.device, self.finite)

    def new_tensor(self, values):
        return MockTensor()

    def view(self, *shape):
        return self

    def __rtruediv__(self, value):
        return self

    __truediv__ = __rtruediv__
    __add__ = __rtruediv__


def isfinite(tensor):
    return NS(all=lambda: NS(item=lambda: tensor.finite))


class MockVAE:
    dtype = 'float32'
    config = NS(z_dim=48, latents_mean=[0] * 48, latents_std=[1] * 48)

    @classmethod
    def from_pretrained(cls, path, **kwargs):
        assert path.name == 'vae' and kwargs == {
            'torch_dtype': 'float32', 'use_safetensors': True,
            'local_files_only': True, 'low_cpu_mem_usage': True}
        return cls()

    def enable_tiling(self):
        self.tiled = True

    def to(self, device):
        self.device = device


class MockTransformer:
    def __init__(self, dtype):
        self.dtype = dtype
        self.config = NS(image_dim=None)

    @classmethod
    def from_pretrained(cls, path, **kwargs):
        assert path.name == 'transformer' and kwargs['use_safetensors']
        assert kwargs['local_files_only'] and kwargs['low_cpu_mem_usage']
        transformer = cls(kwargs['torch_dtype'])
        if 'device_map' in kwargs:
            assert kwargs['device_map'] == {'': 'cuda:0'}
            transformer.device = 'cuda:0'
        return transformer

    def enable_group_offload(self, **kwargs):
        assert kwargs == dict(onload_device='cuda:0', offload_device='cpu',
                              offload_type='block_level', num_blocks_per_group=4)
        self.execution_device = kwargs['onload_device']

    def set_attention_backend(self, name):
        self.attention_backend = name


def check_runs(ns, root):
    folder = root / 'drive/MyDrive/Mira Colab Studio'
    folder.mkdir(parents=True)
    source = folder / 'M01_booth_v2.png'
    Image.new('RGB', (9, 16)).save(source)
    released, imports_checked, attempts = [], [], []
    state = NS(major=7, minor=5, name='Tesla T4', free=14.7, total=15,
               cuda=True, available_ram=45, fail='install', receipt_path=None,
               pipeline_transformer=None, t5=None, preencode_count=0)
    layout = {'_class_name': 'WanPipeline', 'expand_timesteps': True,
              'transformer_2': [None, None], 'scheduler': ['diffusers', 'UniPCMultistepScheduler']}

    def read_receipt():
        return json.loads(state.receipt_path.read_text(encoding='utf-8'))

    def synthetic_frames(w, h):
        frame = np.broadcast_to(np.linspace(0, 1, w, dtype=np.float32)[None, :, None], (h, w, 3))
        return np.broadcast_to(frame, (1, 121, h, w, 3))

    class StagedVAE(MockVAE):
        @classmethod
        def from_pretrained(cls, path, **kwargs):
            if state.t5 is not None:
                assert state.t5() is None
            return super().from_pretrained(path, **kwargs)

        def decode(self, latents, *, return_dict):
            assert read_receipt()['stage'] == 'vae_decode' and self.device == 'cuda:0'
            assert state.pipeline_transformer() is None and not return_dict
            return (synthetic_frames(288, 512),)

    class MockPipe:
        vae_scale_factor_spatial = 16
        vae_scale_factor_temporal = 4

        def __init__(self, tokenizer, text_encoder, vae, scheduler, transformer=None, expand_timesteps=False):
            self.text_encoder, self.vae = text_encoder, vae
            self.transformer = transformer
            self.config = NS(expand_timesteps=expand_timesteps)
            self.video_processor = NS(preprocess=lambda image, **kwargs: MockTensor(),
                                      postprocess_video=lambda video, **kwargs: video)
            if transformer is not None and hasattr(transformer, 'execution_device'):
                self._execution_device = transformer.execution_device

        @classmethod
        def from_pretrained(cls, snapshot, **kwargs):
            assert snapshot.name == ns['REVISION'] and kwargs['vae'].tiled
            assert kwargs['use_safetensors'] and kwargs['local_files_only'] and kwargs['low_cpu_mem_usage']
            assert kwargs['torch_dtype'] == 'bfloat16'
            transformer = MockTransformer(kwargs['torch_dtype'])
            return cls(None, object(), kwargs['vae'], None, transformer, kwargs['expand_timesteps'])

        def encode_prompt(self, **kwargs):
            assert self.text_encoder.dtype == 'float32' and self.vae is None
            expected_device = 'cuda:0' if hasattr(self.text_encoder, 'hf_device_map') else 'cpu'
            assert kwargs == dict(prompt=ns['PROMPT'], negative_prompt=ns['NEGATIVE'], max_sequence_length=512,
                                  device=expected_device, dtype='float32')
            return MockTensor(), MockTensor()

        def enable_model_cpu_offload(self, *, device):
            assert device == 'cuda' and self.text_encoder is not None
            assert not hasattr(self.transformer, 'execution_device')
            self._execution_device = 'cuda:0'

        def register_modules(self, **kwargs):
            self.transformer = kwargs['transformer']
            state.pipeline_transformer = weakref.ref(self.transformer)

        def prepare_latents(self, image, batch, channels, h, w, frames, dtype, device, generator):
            assert read_receipt()['stage'] == 'encoding_source_image'
            assert self.vae.device == device == image.device == 'cuda:0' and self.transformer is None
            assert (batch, channels, h, w, frames, dtype) == (1, 48, 512, 288, 121, 'float32')
            state.preencode_count += 1
            return ('noise', 'source', 'first_frame_mask')

        def __call__(self, **kwargs):
            prior = read_receipt()
            assert prior['stage'] == 'generating' and prior['model_loaded']
            assert prior['load_seconds'] >= 0 and prior['denoise_steps_done'] == 0
            assert prior['transformer_attention_backend'] == self.transformer.attention_backend
            assert kwargs['num_frames'] == 121 and kwargs['guidance_scale'] == 5
            assert self.vae.tiled and self._execution_device == 'cuda:0'
            staged = prior['offload'] == 'staged_cuda'
            assert kwargs['output_type'] == ('latent' if staged else 'np')
            profile = prior['quality']
            if profile == 'preview':
                assert kwargs['image'].size == (288, 512) and kwargs['num_inference_steps'] == 12
                assert 'prompt' not in kwargs and 'negative_prompt' not in kwargs
                assert self.text_encoder is None
                assert self.vae.device == ('cpu' if staged else 'cuda:0')
                if staged:
                    assert self.prepare_latents() == ('noise', 'source', 'first_frame_mask')
                    assert self.prepared_latents is None
                assert self.transformer.attention_backend == '_native_efficient'
                for key in ('prompt_embeds', 'negative_prompt_embeds'):
                    tensor = kwargs[key]
                    assert tensor.dtype == 'float16' and tensor.device == 'cuda:0'
            else:
                assert profile == 'draft' and kwargs['image'].size == (480, 864)
                assert kwargs['num_inference_steps'] == 30
                assert kwargs['prompt'] == ns['PROMPT'] and kwargs['negative_prompt'] == ns['NEGATIVE']
                assert self.text_encoder is not None and 'prompt_embeds' not in kwargs
                assert self.transformer.attention_backend == '_native_flash'
            attempts.append(profile)
            for step in range(kwargs['num_inference_steps']):
                latent = MockTensor(finite=(state.fail != 'nonfinite' or step == 0))
                kwargs['callback_on_step_end'](self, step, None, {'latents': latent})
            assert read_receipt()['stage'] == ('generating' if staged else 'vae_decode')
            assert read_receipt()['denoise_steps_done'] == kwargs['num_inference_steps']
            if state.fail == 'decode':
                raise RuntimeError('synthetic VAE failure')
            w, h = kwargs['image'].size
            return NS(frames=MockTensor() if staged else synthetic_frames(w, h))

    def download(**kwargs):
        assert read_receipt()['stage'] == 'downloading_weights'
        assert kwargs['repo_id'] == ns['MODEL'] and kwargs['revision'] == ns['REVISION']
        assert kwargs['token'] is False and kwargs['max_workers'] == 2
        assert kwargs['allow_patterns'] == ns['MODEL_FILES']
        assert not any('*' in item or '.bin' in item for item in kwargs['allow_patterns'])
        cache = Path(kwargs['cache_dir'])
        assert kwargs['local_files_only'] == ns['model_cached'](cache)
        snapshot = cache / ('models--' + ns['MODEL'].replace('/', '--')) / 'snapshots' / ns['REVISION']
        for name in ns['MODEL_FILES']:
            path = snapshot / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(layout) if name == 'model_index.json' else 'sentinel', encoding='utf-8')
        return str(snapshot)

    class MockText:
        dtype = 'float32'

    def text_load(path, **kwargs):
        assert path.name == 'text_encoder' and read_receipt()['stage'] == 'loading_text_encoder'
        text = MockText()
        if read_receipt()['offload'] == 'staged_cuda':
            assert kwargs.pop('device_map') == 'auto'
            assert kwargs.pop('max_memory') == {0: '10GiB', 'cpu': '3GiB'}
            assert kwargs.pop('offload_buffers') is True
            assert Path(kwargs.pop('offload_folder')).is_dir()
            text.hf_device_map = {'shared': 0, 'block.1': 'cpu', 'block.2': 'disk'}
        assert kwargs == dict(dtype='float32', use_safetensors=True, local_files_only=True, low_cpu_mem_usage=True)
        state.t5 = weakref.ref(text)
        return text

    colab = NS(drive=NS(mount=lambda path: None, flush_and_unmount=lambda: None),
               runtime=NS(unassign=lambda: released.append('released')))
    torch = NS(__version__='2.8.0+cu128', float32='float32', float16='float16', bfloat16='bfloat16',
               device=str, Generator=lambda device: NS(manual_seed=lambda seed: seed),
               inference_mode=contextlib.nullcontext, isfinite=isfinite,
               zeros=lambda shape, dtype, device: MockTensor(dtype, device),
               nn=NS(functional=NS(scaled_dot_product_attention=lambda q, k, v: None)),
               cuda=NS(is_available=lambda: state.cuda,
                       mem_get_info=lambda index: (state.free * GIB, state.total * GIB),
                       get_device_properties=lambda index: NS(name=state.name, major=state.major, minor=state.minor),
                       max_memory_allocated=lambda: 0, empty_cache=lambda: None))
    attention = NS(SDPBackend=NS(EFFICIENT_ATTENTION='efficient', FLASH_ATTENTION='flash'),
                   sdpa_kernel=contextlib.nullcontext)
    fake = {'google.colab': colab, 'torch': torch, 'torch.nn.attention': attention,
            'IPython.display': NS(display=lambda x: None, Video=lambda *a, **kw: None, Image=lambda **kw: None),
            'psutil': NS(virtual_memory=lambda: NS(available=state.available_ram * GIB),
                         Process=lambda: NS(memory_info=lambda: NS(rss=GIB))),
            'huggingface_hub': NS(snapshot_download=download),
            'transformers': NS(AutoTokenizer=NS(from_pretrained=lambda *a, **kw: object()),
                               UMT5EncoderModel=NS(from_pretrained=text_load)),
            'diffusers': NS(WanImageToVideoPipeline=MockPipe, AutoencoderKLWan=StagedVAE,
                            WanTransformer3DModel=MockTransformer,
                            UniPCMultistepScheduler=NS(from_pretrained=lambda *a, **kw: object()))}

    def dispatch(cmd, **kwargs):
        if cmd[0] == 'ffmpeg':
            return real_run(cmd, **kwargs)
        assert cmd[0] == sys.executable
        if cmd[1:4] == ['-m', 'pip', 'install']:
            assert Path(cmd[cmd.index('-c') + 1]).read_text().strip() == 'torch==' + torch.__version__
            if state.fail == 'install':
                kwargs['stderr'].write(b'x' * 2400 + b' https://example.invalid/?key=hidden\nBearer hidden\n'
                                       b'token=hidden\nhf_hidden\npackage unavailable')
                raise subprocess.CalledProcessError(1, cmd)
            return
        if cmd[1] == '-c':
            compile(cmd[2], '<imports>', 'exec')
            imports_checked.append(True)
            return
        assert cmd[1] == '-u' and imports_checked
        state.receipt_path = Path(cmd[4])
        with patch.object(sys, 'argv', cmd[2:]), patch('importlib.metadata.version', return_value='mock'):
            exec(Path(cmd[2]).read_text(encoding='utf-8'), {})
        assert read_receipt()['stage'] == 'decoded'

    with patch.dict(sys.modules, fake), patch('shutil.disk_usage', return_value=NS(free=80 * GIB)), \
            patch('subprocess.run', dispatch):
        state.cuda = False
        expect_error(ns['run_once'], 'CUDA GPU')
        state.cuda, state.available_ram = True, 8
        expect_error(ns['run_once'], '8.5 GiB')
        state.available_ram = 45
        expect_error(ns['run_once'], '定裝 v2')
        assert not attempts and len(released) == 3
        ns['SOURCE_HASH'] = ns['digest'](source)
        assert 'hidden' not in expect_error(ns['run_once'], 'package unavailable')
        failure = json.loads(next((folder / 'takes').glob('*/receipt.json')).read_text(encoding='utf-8'))
        assert failure['status'] == 'failed' and failure['stage'] == 'install' and failure['returncode'] == 1
        assert len(failure['error']) <= 1800 and 'hidden' not in failure['error']
        assert not attempts and not imports_checked and len(released) == 4

        state.fail = 'nonfinite'
        expect_error(ns['run_once'], 'Non-finite denoising latents at step 2')
        failure = read_receipt()
        assert failure['stage'] == 'generating' and failure['status'] == 'failed'
        assert failure['denoise_steps_done'] == 1 and failure['model_loaded']
        assert not state.receipt_path.with_name('take.mp4').exists() and len(released) == 5

        state.fail = 'decode'
        expect_error(ns['run_once'], 'synthetic VAE failure')
        assert read_receipt()['stage'] == 'vae_decode' and read_receipt()['status'] == 'failed'
        assert len(released) == 6

        state.fail = None
        ns['run_once']()
        receipt = read_receipt()
        assert receipt['quality'] == 'preview' and receipt['weights_cached'] and receipt['gpu'] == 'Tesla T4'
        assert receipt['status'] == 'saved_for_review' and receipt['stage'] == 'saved'
        assert ns['digest'](state.receipt_path.with_name('take.mp4')) == receipt['video_sha256']
        with Image.open(state.receipt_path.with_name('review.jpg')) as sheet:
            assert sheet.size == (540, 648)
        assert len(released) == 7

        state.major, state.minor, state.name, state.free, state.total = 8, 9, 'NVIDIA L4', 22, 22.5
        ns['run_once']()
        receipt = read_receipt()
        assert receipt['quality'] == 'draft' and receipt['status'] == 'saved_for_review'
        assert receipt['transformer_dtype'] == 'bfloat16' and receipt['offload'] == 'model_cpu'
        assert attempts == ['preview', 'preview', 'preview', 'draft'] and len(released) == 8

        state.major, state.minor, state.name = 7, 5, 'Tesla T4'
        state.free, state.total, state.available_ram = 14.7, 15, 10.4
        ns['run_once']()
        receipt = read_receipt()
        assert receipt['offload'] == 'staged_cuda' and receipt['quality'] == 'preview'
        assert receipt['text_placement'] == ['0', 'cpu', 'disk']
        assert receipt['worker_rss_gib'] == 1 and receipt['worker_peak_gpu_gib'] == 0
        assert receipt['model_loaded'] and receipt['status'] == 'saved_for_review'
        assert state.preencode_count == 1 and len(released) == 9


with tempfile.TemporaryDirectory(dir=ROOT) as temp:
    root = Path(temp)
    ns = {}
    exec(compile(src.replace('/content/', root.as_posix() + '/'), '<colab>', 'exec'), ns)
    compile(ns['WORKER'], '<worker>', 'exec')
    assert not ns['start_one_take'] and ns['disconnect_after']
    assert ns['quality'] == 'auto' and ns['settings']()['notebook_version'] == 4
    check_profiles(ns)
    check_runs(ns, root)

print('Offline checks passed. Real CUDA, cloud setup and model inference remain untested.')
