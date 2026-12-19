import json,struct,io
from pathlib import Path
from PIL import Image
folder=Path('../frames')
with (folder/'tex').open('wb') as out:
 for n,index in json.loads((folder/'images.json').read_text()):
  b=Path('dist/models/'+n+'.glb').read_bytes()
  k=struct.unpack_from('<I',b,12)[0];g=json.loads(b[20:20+k])
  v=g['bufferViews'][g['images'][index]['bufferView']]
  a=28+k+v['byteOffset']
  im=Image.open(io.BytesIO(b[a:a+v['byteLength']])).convert('RGB')
  out.write(im.resize((512,512)).tobytes())
