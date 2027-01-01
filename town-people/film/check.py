"""Open native scenes and independently import the corresponding glTF binaries."""
import bpy, json, struct, math
from pathlib import Path
base=Path(__file__).resolve().parents[1]
for name in ('Ren','Rika','Jun','Noa','Kei','Racer07','Helmet07','Deck'):
 for ext in ['blend','glb']:
  f=base/'models'/(name+'.'+ext)
  assert f.stat().st_size<95000000
  if ext=='blend':
   bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=False)
  else:
   with f.open('rb') as fh:
    assert fh.read(4)==b'glTF'
    fh.seek(12);n=struct.unpack('<I',fh.read(4))[0];fh.seek(20)
    d=json.loads(fh.read(n))
   assert all('bufferView' in im for im in d.get('images',[]))
   bpy.ops.wm.read_factory_settings(use_empty=True)
   bpy.ops.import_scene.gltf(filepath=str(f))
  objs=list(bpy.context.scene.objects)
  ims=[im for im in bpy.data.images if im.type=='IMAGE']
  assert all(im.size[0] and im.packed_file for im in ims),[(im.name,im.filepath) for im in ims if not im.packed_file]
  if name not in ('Racer07','Helmet07','Deck'):
   arm=next(ob for ob in objs if ob.type=='ARMATURE')
   assert len(arm.data.bones)==46 and len(ims)>=7
   keys=next(ob.data.shape_keys for ob in objs if ob.type=='MESH' and ob.data.shape_keys)
   assert len(keys.key_blocks)>=8
   sc=bpy.context.scene
   def tip(t):
    sc.frame_set(t)
    return arm.pose.bones['Index3.L'].tail.copy()
   assert (tip(1)-tip(25)).length>.01
   for k in list(keys.key_blocks)[1:]:
    k.value=1
    bpy.context.view_layer.update()
    k.value=0
  print('PASS',f.name,len(ims),'packed images',len(objs),'objects')

