pose(0)
b.ops.object.select_all(action='DESELECT');rig.select_set(True);b.context.view_layer.objects.active=rig
code=b.data.texts.new('BeretControls.py');code.write(open('film/BeretControls.py',encoding='utf-8-sig').read())
for im in b.data.images:
 if im.source=='FILE':
  if not im.packed_file:im.pack()
  im.filepath_raw='//../film/'+os.path.relpath(im.filepath,D+'/film').replace(chr(92),'/')
  for f in im.packed_files:f.filepath=im.filepath_raw
aim(cam,(-1.5,-7.1,2.02),(0,0,1.44));cam.data.lens=79
S.render.resolution_x=640;S.render.resolution_y=960;S.cycles.samples=16
for o in S.objects:
 if o.type in ('CAMERA','LIGHT'):o.hide_set(True)
for screen in b.data.screens:
 for area in screen.areas:
  sp=area.spaces.active
  if area.type=='TEXT_EDITOR':sp.text=code
  if area.type=='PROPERTIES':sp.context='OBJECT'
  if area.type=='VIEW_3D':
   sp.region_3d.view_location=(0,0,1.46);sp.region_3d.view_distance=5.4;sp.region_3d.view_rotation=cam.rotation_euler.to_quaternion()
   sp.shading.color_type='TEXTURE';sp.overlay.show_floor=False;sp.overlay.show_extras=False;sp.overlay.show_bones=False;sp.overlay.show_relationship_lines=False;sp.overlay.show_outline_selected=False
path=D+'/models/Beret-Girl.blend'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=path,compress=True)
b.ops.wm.open_mainfile(filepath=path,load_ui=False)
S=b.context.scene;cam=S.camera;rig=S.objects['Beret Girl']
exec(b.data.texts['BeretControls.py'].as_string(),{'__name__':'beret_panel'})
assert all(im.packed_file for im in b.data.images if im.source=='FILE')
for key,(v,lo,hi,desc) in controls.items():
 for i in range(lo,hi+1):
  b.ops.beret.select_piece(key=key,value=i)
  for n,(attr,k) in mapping.items():
   o=S.objects[n];assert o.visible_get()==(rig[attr]==k)==(not o.hide_render),n
  for n in ['Beret','Glasses','Pendant','Pleats','Waist chain','Embroidery','Pins']:
   enabled=rig[n] and (rig['Pleats'] if n=='Waist chain' else rig['Beret'] if n=='Pins' else 1)
   assert bool(enabled)==S.objects[n].visible_get()==(not S.objects[n].hide_render),n
 change(**{key:v})
print('PASS restored, all controls')
for o in rig.children:
 if o.visible_get() and not o.hide_render:o.select_set(True)
rig.select_set(True);b.context.view_layer.objects.active=rig
# Avoid the large sheen boost on glTF round trip.
sheen=b.data.materials['Velvet'].node_tree.nodes.get('Principled BSDF').inputs['Sheen Weight']
saved=sheen.default_value;sheen.default_value=0
b.ops.export_scene.gltf(filepath=D+'/models/Beret-Girl.glb',use_selection=True,export_format='GLB',export_animations=False)
sheen.default_value=saved
portrait();view('hero',-6,5,18,6.55,640,880,(0,0,2.88),12)
pose(0)
for i,a in enumerate([0,-42,-90,180,90]):view('turn'+str(i),a,5,20,6.52,320,500,(0,0,2.88),6)
for i,opts in enumerate([{}, {'Top':2,'Hair length':2,'Beret':0,'Glasses':0,'Face':1},{'Top':2,'Trousers':2,'Embroidery':0,'Face':2},{'Hair length':2,'Glasses':0,'Pleats':0,'Face':6}]):
 change(**{key:val[0] for key,val in controls.items()});change(**opts)
 view('wear'+str(i),-19,5,17,6.53,360,520,(0,0,2.88),6)
change(**{key:val[0] for key,val in controls.items()})
for i in range(7):
 change(Face=i,Glasses=0);view('exp'+str(i),-10,4,13,2.32,233,248,(0,0,4.83),6)
change(Face=0,Glasses=1)
for i in range(1,5):
 pose(i);view('action'+str(i),-32,6,18,6.78,360,540,(0,0,2.93),6)
pose(0);view('source',-24,6,17,6.53,320,470,(0,0,2.88),6)
b.ops.wm.read_factory_settings(use_empty=True)
b.ops.import_scene.gltf(filepath=D+'/models/Beret-Girl.glb')
a=next(o for o in b.context.scene.objects if o.type=='ARMATURE')
assert len(a.data.bones)==17
print('PASS GLB import',len(a.data.bones))

S=b.context.scene;S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.max_bounces=3
S.render.resolution_percentage=100;S.render.film_transparent=True
S.world=b.data.worlds.new('Pearl');S.world.color=(.48,)*3
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=-.29
light((-3,-4,5),370,(1,.86,.76),4);light((4,-3,3),190,(.81,.9,1),3);light((2,2,5),470,(1,.86,.75),2)
b.ops.object.camera_add();cam=S.camera=b.context.object
view('import',-24,6,17,6.53,320,470,(0,0,2.88),6)
