"""Sam after the build: lay the ROCKSTAR print traced from photo 08 on the jacket front, then give him the proportions of photo 01
(slimmer, a longer jacket and longer legs; the head keeps its size). Joint lengths go on the limb nodes as 'len' for joints.py.
blender -b --factory-startup --python sam_fit.py -- Sam.blend print.png"""
import bpy, sys, os, numpy as np
from mathutils import Vector
A = sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.open_mainfile(filepath=os.path.abspath(A[0]))
SX, SY, KL, KT = .74, .86, 1.28, 1.38                   # width, depth, leg length, torso length
O = bpy.data.objects
# ---- the print: a UV map 'Print' from the front (x across sleeve, chest, sleeve; z up the jacket), front faces only
img = bpy.data.images.load(os.path.abspath(A[1])); img.pack()
base = O['Jacket'].active_material; pm = base.copy(); pm.name = 'Jacket print'; nt = pm.node_tree; N, Lk = nt.nodes, nt.links
B = [n for n in N if n.type == 'BSDF_PRINCIPLED'][0]
uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'Print'; tx = N.new('ShaderNodeTexImage'); tx.image = img; tx.extension = 'CLIP'; tx.interpolation = 'Cubic'; Lk.new(uv.outputs[0], tx.inputs[0])
tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); Lk.new(tc.outputs['Normal'], sp.inputs[0])
fr = N.new('ShaderNodeMapRange'); fr.inputs[1].default_value = -.35; fr.inputs[2].default_value = -.75; Lk.new(sp.outputs[1], fr.inputs[0])     # 1 on faces turned to -Y
gr = N.new('ShaderNodeTexNoise'); gr.inputs['Scale'].default_value = 90                                                               # the print wears a little
mk = N.new('ShaderNodeMath'); mk.operation = 'MULTIPLY'; Lk.new(tx.outputs['Alpha'], mk.inputs[0]); Lk.new(fr.outputs[0], mk.inputs[1])
wr = N.new('ShaderNodeMapRange'); wr.inputs[1].default_value = .30; wr.inputs[2].default_value = .42; wr.inputs[3].default_value = .78; Lk.new(gr.outputs['Fac'], wr.inputs[0])
mk2 = N.new('ShaderNodeMath'); mk2.operation = 'MULTIPLY'; Lk.new(mk.outputs[0], mk2.inputs[0]); Lk.new(wr.outputs[0], mk2.inputs[1])
def wrap(sock_name, val_out):
    s = B.inputs[sock_name]; prev = s.links[0].from_socket if s.links else None
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA' if sock_name == 'Base Color' else 'FLOAT'
    i0, i1 = (6, 7) if mx.data_type == 'RGBA' else (2, 3)
    if prev: Lk.new(prev, mx.inputs[i0])
    else: mx.inputs[i0].default_value = s.default_value
    if isinstance(val_out, float): mx.inputs[i1].default_value = val_out
    else: Lk.new(val_out, mx.inputs[i1])
    Lk.new(mk2.outputs[0], mx.inputs[0]); Lk.new(mx.outputs[2 if mx.data_type == 'RGBA' else 0], s)
wrap('Base Color', tx.outputs['Color']); wrap('Roughness', .52)
s = B.inputs['Normal']; prev = s.links[0].from_socket if s.links else None
bm = N.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .5; bm.inputs['Distance'].default_value = .002; Lk.new(mk.outputs[0], bm.inputs['Height'])
if prev: Lk.new(prev, bm.inputs['Normal'])
Lk.new(bm.outputs[0], s)
for o in O:
    if o.type == 'MESH' and (o.name.startswith('Jacket') and o.name in ('Jacket',) or o.name.startswith('Sleeve')) and 'seam' not in o.name.lower():
        me = o.data; lay = me.uv_layers.new(name='Print'); M = o.matrix_world
        for l in me.loops:
            p = M @ me.vertices[l.vertex_index].co; lay.data[l.index].uv = ((p.x+2.025)/4.05, (p.z-2.22)/1.755)
        for i, sl in enumerate(o.material_slots):
            if sl.material == base: sl.material = pm
        print('print on', o.name)
# ---- proportions
TOP = 2*KL+2*KT
def owner(o):
    while o and o.name not in ('Root', 'Torso', 'Head', 'Arm_L', 'Arm_R', 'Leg_L', 'Leg_R'): o = o.parent
    return o.name if o else 'Root'
def zmap(z, who):
    if who.startswith('Leg') or (who == 'Root' and z < 2): return z*KL
    return 2*KL+(z-2)*KT
mats = {}
for o in O:
    if o.type != 'MESH': continue
    who = owner(o); M = o.matrix_world.copy(); Mi = M.inverted(); me = o.data
    if me.users > 1: o.data = me = me.copy()
    for v in me.vertices:
        p = M @ v.co
        q = Vector((p.x, p.y, p.z-4+TOP)) if who == 'Head' else Vector((p.x*SX, p.y*SY, zmap(p.z, who)))
        v.co = Mi @ q
    mats[o.name] = o.matrix_world.copy()
pos = dict(Torso=(0, 0, 2*KL+KT), Head=(0, 0, TOP), Arm_L=(-1.52*SX, 0, zmap(3.92, 'Arm')), Arm_R=(1.52*SX, 0, zmap(3.92, 'Arm')), Leg_L=(-.5*SX, 0, 2*KL), Leg_R=(.5*SX, 0, 2*KL))
for n in ('Torso', 'Head', 'Arm_L', 'Arm_R', 'Leg_L', 'Leg_R'):
    bpy.context.view_layer.update(); o = O[n]; M = o.matrix_world.copy(); M.translation = Vector(pos[n]); o.matrix_world = M
bpy.context.view_layer.update()
for n, M in mats.items(): O[n].matrix_world = M
for n in ('Arm_L', 'Arm_R'): O[n]['len'] = KT
for n in ('Leg_L', 'Leg_R'): O[n]['len'] = KL
# ---- dragon rings, built at the final size so the stretch does not thin them
for o in [o for o in O if o.name.startswith('Dragon')]: bpy.data.objects.remove(o)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import kit
kit.COL = bpy.context.scene.collection; kit.NODES.update({n: O[n] for n in ('Root', 'Torso', 'Head', 'Arm_L', 'Arm_R', 'Leg_L', 'Leg_R')})
G = {k: getattr(kit, k) for k in dir(kit) if not k.startswith('_')}
G.update(S_=dict(dragon=bpy.data.materials['Dragon blackened gold'], dragonedge=bpy.data.materials['Dragon gold'], dragonglow=bpy.data.materials['Dragon glow']),
         RW=.42*SX, RD=.44*SY, RX=1.52*SX, RZ0=zmap(1.93, 'Arm'), RZ1=zmap(2.18, 'Arm'))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sam_parts', 'rings.py')).read(), G)
bpy.context.view_layer.update(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(A[0]), compress=True); print('fitted', TOP)
# mesh names must not start with a node name, the engine finds nodes by the name before the first dot
NODES_ = ('Root', 'Torso', 'Head', 'Arm_L', 'Arm_R', 'Leg_L', 'Leg_R')
for o in bpy.data.objects:
    if o.type == 'MESH' and o.name.split('.')[0] in NODES_: o.name = 'Skin '+o.name.split('.')[0]
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(A[0]), compress=True)
