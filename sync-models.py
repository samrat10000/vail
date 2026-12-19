"""Refresh versioned URLs after each GLB export."""
from pathlib import Path
import json,hashlib,sys
base=Path('dist')
catalog=json.loads((base/'season.json').read_text('utf8'))['catalog']
hashes={n:hashlib.sha256((base/'models'/(n+'.glb')).read_bytes()).hexdigest()[:16] for n,*_ in catalog}
out=base/'models.js'
src='// Generated with python sync-models.py\nconst version='+json.dumps(hashes,indent=2)+"""
export function modelURL(key){
 if(!Object.hasOwn(version,key))throw Error('Unregistered model '+key)
 return 'models/'+key+'.glb?v='+version[key]
}
"""
if '--check' in sys.argv:
 assert src==out.read_text('utf8'),'Run python sync-models.py after changing model files'
 for page in ['app.js','stage.js']:
  code=(base/page).read_text('utf8')
  assert '.loadAsync(modelURL(' in code and 'models/' not in code,page
 assert 'href="'+chr(39)+'+modelURL(key)' in (base/'app.js').read_text('utf8')
else:out.write_text(src,'utf8')
print(len(hashes),'registered GLBs')
