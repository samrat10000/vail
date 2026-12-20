"""Royal Enfield Himalayan 450, Mana Black. Built in metres, faces -Y, ground at z 0, rider's left is +X.
blender -b --factory-startup --python tasks/mana-black/build/bike.py -- tasks/mana-black/models/Mana-Black.blend [--glb OUT.glb]
The parts live in build/parts/ and run in order in this namespace. Outlines are traced from photo 04 in pixels (kit.ph)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kit import *
A_ = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
OUT = A_[0] if A_ else 'Mana-Black.blend'; GLB = A_[A_.index('--glb')+1] if '--glb' in A_ else None
reset()
exec(compile(open(os.path.join(HERE, 'materials.py')).read(), 'materials.py', 'exec'))
# ---------------------------------------------------------------- nodes and the main points
RAKE = radians(26); OFF = .035
AF, AR = Vector((0, -.755, .3435)), Vector((0, .755, .324))           # axles; tyres sit 4 mm into the ground under their weight
AX = Vector((0, sin(RAKE), cos(RAKE))); BX = Vector((0, cos(RAKE), -sin(RAKE)))
def S(t, x=0., o=OFF): return AF+AX*t+BX*o+Vector((x, 0, 0))              # steering axis
def L(t, x=0.): return S(t, x, 0.)                                         # fork leg axis
PIV = Vector((0, .245, .495))
def P3(px, py, x=0.): y, z = ph(px, py); return Vector((x, y, z))
it = lambda T, x: float(np.interp(x, [a for a, b in T], [b for a, b in T]))
node('Bike')
st = node('Steer', S(.69), 'Bike', (-RAKE, 0, 0), 'ZXY')
fl = node('Fork_Lower', (0, 0, 0), 'Steer'); fl.matrix_world = Matrix.Translation(AF) @ st.matrix_world.to_3x3().to_4x4(); bpy.context.view_layer.update()
wf = node('Wheel_F', (0, 0, 0), 'Fork_Lower'); wf.matrix_world = Matrix.Translation(AF); bpy.context.view_layer.update()
node('Swingarm', PIV, 'Bike'); wr = node('Wheel_R', (0, 0, 0), 'Swingarm'); wr.matrix_world = Matrix.Translation(AR)
node('Stand', (.125, .075, .30), 'Bike')
node('Seat_Point', (0, .218, .860), 'Bike')
GRIP = Vector((.355, -.248, 1.158))
node('Grip_L', (0, 0, 0), 'Steer'); NODES['Grip_L'].matrix_world = Matrix.Translation(GRIP)
node('Grip_R', (0, 0, 0), 'Steer'); NODES['Grip_R'].matrix_world = Matrix.Translation(GRIP*Vector((-1, 1, 1)))
PEG = Vector((.175, .272, .440))
node('Peg_L', PEG, 'Bike'); node('Peg_R', PEG*Vector((-1, 1, 1)), 'Bike'); bpy.context.view_layer.update()
for part in ('wheels', 'front', 'frame', 'engine', 'exhaust', 'body', 'controls', 'cables', 'surfaces'):
    exec(compile(open(os.path.join(HERE, 'parts', part+'.py')).read(), part+'.py', 'exec'))
bpy.context.view_layer.update()
for o in bpy.data.objects:
    if o.type == 'MESH' and not o.data.uv_layers:                          # every part gets UVs for the stage 3 materials
        o.data.uv_layers.new(name='UVMap')
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT), compress=True)
print('saved', OUT, len([o for o in bpy.data.objects if o.type == 'MESH']), 'meshes')
if GLB:
    bpy.ops.export_scene.gltf(filepath=os.path.abspath(GLB), export_format='GLB', export_apply=True, export_yup=True)
    print('exported', GLB)
