"""Sam, as a block character with film-quality cloth, hair and metal. Character units: hips at 2, shoulders at 4, about 5.2 tall
(1 metre = 3 units), faces -Y. Nodes: Root, Torso, Head, Arm_L, Arm_R, Leg_L, Leg_R; Arm_L and Leg_L are on -X as our engine wants.
blender -b --factory-startup --python tasks/mana-black/build/sam.py -- tasks/mana-black/models/Sam.blend [--glb OUT.glb]"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kit import *
import random
A_ = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
OUT = A_[0] if A_ else 'Sam.blend'; GLB = A_[A_.index('--glb')+1] if '--glb' in A_ else None
reset(); q = random.Random(5)
exec(compile(open(os.path.join(HERE, 'sam_materials.py')).read(), 'sam_materials.py', 'exec'))
node('Root'); node('Torso', (0, 0, 3), 'Root'); node('Head', (0, 0, 1), 'Torso')   # node() takes the location in the parent's frame
node('Arm_L', (-1.52, 0, .92), 'Torso'); node('Arm_R', (1.52, 0, .92), 'Torso'); node('Leg_L', (-.5, 0, 2), 'Root'); node('Leg_R', (.5, 0, 2), 'Root')
for part in ('body', 'hair', 'chains', 'rings', 'shirtprint'):                                 # the ROCKSTAR print is a texture traced from photo 08, laid on by sam_fit.py
    exec(compile(open(os.path.join(HERE, 'sam_parts', part+'.py')).read(), part+'.py', 'exec'))
bpy.context.view_layer.update()
for o in bpy.data.objects:
    if o.type == 'MESH' and not o.data.uv_layers: o.data.uv_layers.new(name='UVMap')
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT), compress=True)
print('saved', OUT, len([o for o in bpy.data.objects if o.type == 'MESH']), 'meshes', sum(len(o.data.polygons) for o in bpy.data.objects if o.type == 'MESH'), 'faces')
if GLB: bpy.ops.export_scene.gltf(filepath=os.path.abspath(GLB), export_format='GLB', export_apply=True, export_yup=True); print('exported', GLB)
