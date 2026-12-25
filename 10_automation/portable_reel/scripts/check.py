"""Offline by default. Add --live --out NEW_DIR to check public reports too."""
import ast, csv, hashlib, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def require(ok,msg):
    if not ok:raise SystemExit(msg)
def main():
    if len(sys.argv)>1 and sys.argv[1]=='--assets':
        root=Path(sys.argv[2])
        rows=list(csv.DictReader((ROOT/'assets/index.csv').open(encoding='utf-8-sig')))
        found=bad=0
        for row in rows:
            if not row['sha256']:continue
            files=list(root.rglob(row['name']))
            correct=any(f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest()==row['sha256'] for f in files)
            print('OK' if correct else 'HASH MISMATCH' if files else 'NOT IN FOLDER',row['name'])
            found+=int(correct)
            bad+=int(bool(files) and not correct)
        require(found and not bad,'No matches or mismatched files')
        return
    args=sys.argv[1:]
    if args and (len(args)!=3 or args[:2]!=['--live','--out']):
        raise SystemExit('Usage: check.py [--live --out NEW_DIR | --assets DIR]')
    for l in (ROOT/'SHA256SUMS').read_text(encoding='utf8').splitlines():
        digest,f=l.split('  ',1)
        data=(ROOT/f).read_bytes().replace(b'\r\n',b'\n')
        require(hashlib.sha256(data).hexdigest()==digest,'Integrity error: '+f)
    for p in ROOT.rglob('*.py'):ast.parse(p.read_text(encoding='utf8'),str(p))
    for p in ROOT.rglob('*.json'):json.loads(p.read_text(encoding='utf8'))
    subprocess.run([sys.executable,'-B','-X','utf8',str(ROOT/'scripts/test_trial.py')],check=True)
    subprocess.run([sys.executable,'-B','-X','utf8',str(ROOT/'scripts/test_trends.py')],check=True)
    snap=subprocess.run([sys.executable,'-B','-X','utf8',str(ROOT/'scripts/trends.py')])
    require(snap.returncode in (0,3),'Trend snapshot failed')
    if snap.returncode==3:print('Bundled research is out of date. Check the live index before planning.')
    nb=json.loads((ROOT/'h3/Mira_H3_Colab.ipynb').read_text(encoding='utf8'))
    ctx={}
    with tempfile.TemporaryDirectory(dir=Path.cwd()) as wd:
        previous=Path.cwd()
        try:
            os.chdir(wd)
            for cell in nb['cells']:
                if cell['cell_type']!='code':continue
                require(cell['outputs']==[] and cell['execution_count'] is None,'Notebook contains outputs')
                src=''.join(cell['source'])
                if 'RUN_ON_GPU =' in src:require(src.startswith('RUN_ON_GPU = False'),'Disable live mode')
                exec(compile(src,'offline.ipynb','exec'),ctx)
                require(ctx['RUN_ON_GPU'] is False,'Unexpected live mode')
            require(ctx['manifest']==json.loads((ROOT/'h3/example.json').read_text(encoding='utf8')),'Preset mismatch')
            require('ALL OK' in ctx['result'].stdout and ctx['output'] is None,'Dry run failed')
        finally:os.chdir(previous)
    print('Bundle and H3 offline checks PASS. No cloud inference tested.')
    for name in ['ffmpeg','ffprobe']:
        print(name, 'available' if shutil.which(os.getenv(name.upper(),name)) else 'missing (media steps)')
    for name in ['PIL','numpy']:
        try:
            lib=__import__(name)
            print(name,lib.__version__)
        except ImportError: print(name,'missing (media steps)')
    if args:
        sys.stdout.flush()
        raise SystemExit(subprocess.call([sys.executable,'-B','-X','utf8',str(ROOT/'scripts/trends.py'),*args]))
if __name__=='__main__':main()
