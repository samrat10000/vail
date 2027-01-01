def deliver():
 global rig,S,cam
 dress(0);pose(0)
 b.ops.object.select_all(action='DESELECT');rig.select_set(True);b.context.view_layer.objects.active=rig
 code=b.data.texts.new('GirlControls.py');code.write(open('film/GirlControls.py',encoding='utf-8-sig').read())
 for im in b.data.images:
  if im.source=='FILE':
   if not im.packed_file:im.pack()
   im.filepath_raw='//../film/'+os.path.relpath(im.filepath,D+'/film').replace(chr(92),'/')
   for f in im.packed_files:f.filepath=im.filepath_raw
 aim(cam,(-2.25,-7,2.1),(0,0,1.47));cam.data.lens=79
 S.render.resolution_x=600;S.render.resolution_y=900;S.cycles.samples=16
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
 path=D+('/models/Headphones-Girl-Layered.blend')
 b.context.preferences.filepaths.save_version=0
 b.ops.wm.save_as_mainfile(filepath=path,compress=True)
 b.ops.wm.open_mainfile(filepath=path,load_ui=False)
 S=b.context.scene;cam=S.camera;rig=S.objects['Headphones Girl']
 exec(b.data.texts['GirlControls.py'].as_string(),{'__name__':'girl_panel'})
 assert all(im.packed_file for im in b.data.images if im.source=='FILE')
 print('Reopened',len(rig.data.bones),'bones')
 for key,(v,lo,hi,desc) in controls.items():
  for i in range(lo,hi+1):
   b.ops.girl.select_piece(key=key,value=i)
   for n,(attr,k) in mapping.items():
    o=S.objects[n];assert o.visible_get()==(rig[attr]==k)==(not o.hide_render),n
   for n in ['Bag','Chest star','Glasses','Headphones','Chain','Cargo pockets','Indigo pockets']:
    enabled=rig['Cargo pockets'] and rig['Jeans']==(1 if n=='Cargo pockets' else 2) if 'pockets' in n else rig[n]
    assert bool(enabled)==S.objects[n].visible_get()==(not S.objects[n].hide_render),n
   print('OK',key,i)
  change(**{key:v})

 exec(open('film/render_turn_g.py').read(),globals())
