from pathlib import Path
import json,zipfile,struct
from PIL import Image
import subprocess,sys
subprocess.run([sys.executable,'sync-models.py','--check'],check=True)
p=Path('dist')
s=json.loads((p/'season.json').read_text('utf8'))
ids={a[0] for a in s['catalog']}
assert len(s['chapters'])==10 and len(ids)==len(s['catalog'])
for i,c in enumerate(s['chapters'],1):
 assert len(c)==8 and set(c[2].split())<=ids
 with Image.open(p/'boards'/('%02d.png'%i)) as im:
  assert im.format=='PNG' and 2<im.width/im.height<2.5
  im.verify()
for id in ids:
 b=(p/'models'/(id+'.glb')).read_bytes()
 assert struct.unpack('<4sII',b[:12])==(b'glTF',2,len(b))
files=[f for f in [*Path('render').glob('*'),*p.rglob('*'),*Path('docs').rglob('*'),*Path('.').glob('*.md'),*Path('.').glob('*.py'),*Path('.').glob('*.mjs')] if f.is_file() and f.suffix!='.zip']
with zipfile.ZipFile(p/'Veil-Kit.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(files):z.write(f)
with zipfile.ZipFile(p/'Veil-Kit.zip') as z:assert z.testzip()==None
print(len(files),'kit files verified')

