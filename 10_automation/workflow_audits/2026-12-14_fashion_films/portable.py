"""Package the local screening room with all eight MP4s. Keep the output private."""
from pathlib import Path
import argparse
import base64
import hashlib
import re

def build(folder, target):
    page = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
    files = re.findall(r'<video [^>]*src="(0[1-4][ab]\.mp4)"',page)
    if len(files) != 8 or len(set(files)) != 8:
        raise ValueError("Expected exactly eight screening versions")
    if target.suffix.lower() != '.html':
        raise ValueError("Expected a new HTML output path")
    for name in files:
        raw = (folder / name).read_bytes()
        if raw[4:8] != b'ftyp':
            raise ValueError(name)
        print(name, len(raw), hashlib.sha256(raw).hexdigest()[:12])
        page = page.replace('src="'+name+'"','src="data:video/mp4;base64,'+
                            base64.b64encode(raw).decode('ascii')+'"')
    with target.open('x',encoding='utf-8',newline='\n') as out:
        out.write(page)

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    p.add_argument("target",type=Path)
    args=p.parse_args()
    build(args.folder,args.target)
