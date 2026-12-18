from pathlib import Path
import numpy as np,json,hashlib,struct,io
from PIL import Image
base=Path('dist')
manifest=json.loads((base/'season.json').read_text('utf8'))
assert len(set(x[0] for x in manifest['catalog']))==len(manifest['catalog'])
for i,(name,*rest) in enumerate(manifest['catalog']):
 b=(base/'models'/(name+'.glb')).read_bytes()
 if name=='Veil':
  assert hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()=='bbd0810e28ac6e2d69d45ff981c790fef5305a1d'
 n=struct.unpack_from('<I',b,12)[0]
 j=json.loads(b[20:20+n]);buf=memoryview(b)[28+n:]
 names={o['name'] for o in j['nodes']}
 if i<8:assert set('Root Head Torso Leg_R Leg_L Arm_R Arm_L'.split())<=names
 if name=='Hound':assert set('Skull Jaw Spine Tail Fore_L Fore_R Rear_L Rear_R'.split())<=names
 def view(k):
  v=j['bufferViews'][k];a=v.get('byteOffset',0);return buf[a:a+v['byteLength']]
 def data(k):
  v=j['accessors'][k]
  a=np.frombuffer(view(v['bufferView']),{5126:'<f4',5123:'<u2'}[v['componentType']]).reshape(v['count'],-1)
  assert np.isfinite(a).all()
  return a
 for img in j.get('images',[]):Image.open(io.BytesIO(view(img['bufferView']))).verify()
 faces=0
 for m in j['meshes']:
  for p in m['primitives']:
   a=p['attributes'];size=len(data(a['POSITION']))
   assert all(len(data(k))==size for k in a.values())
   if name!='Veil' and 'baseColorTexture' in j['materials'][p['material']]['pbrMetallicRoughness']:assert 'TEXCOORD_0' in a,(name,m['name'])
   if 'indices' in p:
    indices=data(p['indices']);assert indices.max()<size
    faces+=len(indices)//3
   else:faces+=size//3
 print(name,len(j['meshes']),faces)

