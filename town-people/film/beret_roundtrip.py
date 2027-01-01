exec(open('film/studio.py').read())
b.ops.wm.open_mainfile(filepath=D+'/models/Beret-Girl.blend',load_ui=False)
S=b.context.scene;rig=S.objects['Beret Girl']
b.ops.object.select_all(action='DESELECT')
for o in rig.children:
 if o.visible_get() and not o.hide_render:o.select_set(True)
rig.select_set(True);b.context.view_layer.objects.active=rig
# Avoid the large sheen boost on glTF round trip.
sheen=b.data.materials['Velvet'].node_tree.nodes.get('Principled BSDF').inputs['Sheen Weight']
saved=sheen.default_value;sheen.default_value=0
b.ops.export_scene.gltf(filepath=D+'/models/Beret-Girl.glb',use_selection=True,export_format='GLB',export_animations=False)
sheen.default_value=saved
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
