# Casting sheet: blender -b --factory-startup --python casting.py -- NAME OUTDIR [views] [size] [samples] [cpu|gpu]
# views: front side back q (three quarter) face hand pose
import bpy, sys, os, time
from math import radians, sin, cos
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import people
a = sys.argv[sys.argv.index('--')+1:]; name, out = a[0], a[1]; views = (a[2] if len(a) > 2 else 'front,q,back,face').split(','); size = int(a[3]) if len(a) > 3 else 480; spp = int(a[4]) if len(a) > 4 else 32; dev = a[5] if len(a) > 5 else 'cpu'
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
t0 = time.time()
if name in ('rosa', 'soren', 'dash'): os.environ['OPEN'] = '1'; import cast5, types; cast5.ON = True; cast5.before(types.SimpleNamespace(KIT={'Teen': 0}), people)
p = getattr(people, name)()
if os.environ.get('OPEN') == '1': import faces5; faces5.apply(p, people, name.capitalize())
if 1: bpy.context.view_layer.update(); print('BUILD %.1fs tris %d' % (time.time()-t0, sum(len(o.data.loop_triangles) or len(o.data.polygons)*2 for o in p.col.objects if o.type == 'MESH')), flush=True)
S = bpy.context.scene; S.render.engine = 'CYCLES'; C = S.cycles; C.samples = spp; C.use_denoising = True; C.denoiser = 'OPENIMAGEDENOISE'; C.max_bounces = 6
if dev == 'gpu':
    P = bpy.context.preferences.addons['cycles'].preferences; P.compute_device_type = 'OPTIX'; P.get_devices(); [setattr(d, 'use', d.type == 'OPTIX') for d in P.devices]; C.device = 'GPU'
S.render.resolution_x = int(size*.8); S.render.resolution_y = size; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True; W.node_tree.nodes['Background'].inputs[0].default_value = (.5, .55, .62, 1); W.node_tree.nodes['Background'].inputs[1].default_value = .25
def lamp(loc, e, s, c):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.size = s; l.color = c; o = bpy.data.objects.new('l', l); S.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector((0, 0, .8))-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
lamp((-2.2, -2.8, 2.9), 95, 1.2, (1, .93, .84)); lamp((3, -1.6, 1.4), 35, 2.2, (.75, .86, 1)); lamp((1.6, 2.6, 2.6), 75, .8, (.8, .9, 1)); lamp((-2.4, 2.2, 1.8), 45, .8, (1, .8, .6))
m = people.surface('floor', (.16, .16, .165), .6, 0, 0, 0, None, 0, 0); bpy.ops.mesh.primitive_plane_add(size=30); bpy.context.object.data.materials.append(m)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); S.collection.objects.link(cam); S.camera = cam
REST = {'al': (2, 6, 6), 'ar': (2, 6, 6), 'll': (0, 2, 0), 'lr': (0, 2, 0), 't': (0, 0, 0), 'h': (2, 0, 0), 'up': None}
BENT = {'al': (55, 8, 80), 'ar': (20, 14, 105), 'll': (58, 4, 75), 'lr': (-22, 4, 35), 't': (8, 0, -8), 'h': (4, 0, 12), 'up': None}
if len(a) > 6: REST['face'] = BENT['face'] = a[6]
k = p.k; os.makedirs(out, exist_ok=True)
V = {'front': (0, 0, .88, 4.0, 60), 'side': (90, 0, .88, 4.0, 60), 'back': (180, 0, .88, 4.0, 60), 'q': (-35, 0, .88, 4.0, 60), 'face': (-24, 0, 1.38, 2.3, 60), 'hand': (38, 0, .82, 1.7, 60), 'pose': (-50, 0, .9, 4.8, 50)}
for v in views:
    az, _, h, d, f = V[v]; q = radians(az); p.pose(BENT if v == 'pose' else REST, .4); tgt = Vector((.45*k if v == 'hand' else 0, 0, h*k)); cam.data.lens = f; cam.location = tgt+Vector((sin(q)*d*k, -cos(q)*d*k, .28*k)); cam.rotation_euler = (tgt-cam.location).to_track_quat('-Z', 'Y').to_euler(); S.render.filepath = os.path.join(out, v+'.png'); t = time.time(); bpy.ops.render.render(write_still=True); print('VIEW %s %.1fs' % (v, time.time()-t), flush=True)
