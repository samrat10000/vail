"""Studio pictures of the bike, lit like photo 04: dark sweep, large soft lights, edge light along tank, seat and tyres.
blender -b --factory-startup --python look.py -- BIKE.blend OUTDIR SCALE SAMPLES VIEW...
views: right left front34 rear34 top engine fwheel tank dash exhaust"""
import bpy, sys, os
from math import radians, pi, sin, cos
from mathutils import Vector
A = sys.argv[sys.argv.index('--')+1:]; F, OUT, SC, SA = A[0], A[1], float(A[2]), int(A[3]); WANT = A[4:]
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(F)); S = bpy.context.scene; COL = S.collection; os.makedirs(OUT, exist_ok=True)
S.render.engine = 'CYCLES'; c = S.cycles; c.device = 'CPU'; c.samples = SA; c.use_denoising = True; c.sample_clamp_indirect = 4; c.max_bounces = 8
S.render.resolution_percentage = int(100*SC); S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = 0.
w = bpy.data.worlds.new('Studio'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.020, .020, .021, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 1
m = bpy.data.materials.new('Studio sweep'); m.use_nodes = True; nt = m.node_tree; B = nt.nodes['Principled BSDF'].inputs
B['Base Color'].default_value = (.034, .034, .036, 1); B['Roughness'].default_value = .90
gm = nt.nodes.new('ShaderNodeNewGeometry'); sz = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(gm.outputs['Normal'], sz.inputs[0])   # the floor darker than the wall, as in photo 04
mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .55; mr.inputs[2].default_value = .95; ab = nt.nodes.new('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; nt.links.new(sz.outputs['Z'], ab.inputs[0]); nt.links.new(ab.outputs[0], mr.inputs[0])
mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(mr.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = (.034, .034, .036, 1); mx.inputs[7].default_value = (.006, .006, .0065, 1); nt.links.new(mx.outputs[2], B['Base Color'])
sp = nt.nodes.new('ShaderNodeMapRange'); nt.links.new(mr.outputs[0], sp.inputs[0]); sp.inputs[3].default_value = .5; sp.inputs[4].default_value = .08; nt.links.new(sp.outputs[0], B['Specular IOR Level'])
nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 900; nz.inputs['Detail'].default_value = 2; bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .08; nt.links.new(nz.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs[0], B['Normal'])
v = []; prof = [(-9, 0), (3.2, 0)]+[(3.2+2.4*sin(a), 2.4-2.4*cos(a)) for a in [pi/2*i/16 for i in range(1, 17)]]+[(5.6, 8)]
for y, z in prof: v += [(-12, y, z), (12, y, z)]
me = bpy.data.meshes.new('Sweep'); me.from_pydata(v, [], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(prof)-1)]); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.materials.append(m)
fl = bpy.data.objects.new('Sweep', me); WALL = bpy.data.collections.new('Wall'); COL.children.link(WALL); WALL.objects.link(fl)   # the wall wash lights the wall only
LS = []
def light(loc, to, e, size, col=(1, 1, 1), shape='RECTANGLE', sy=None):
    d = bpy.data.lights.new('L', 'AREA'); d.energy = e; d.color = col; d.shape = shape; d.size = size; d.size_y = sy or size
    o = bpy.data.objects.new('L', d); COL.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; LS.append(o); return o
cd = bpy.data.cameras.new('C'); cam = bpy.data.objects.new('C', cd); COL.objects.link(cam); S.camera = cam
# views: (camera, target, lens mm, width, height, sweep turned so the camera faces it)
V = dict(
    right=((-9.0, -.15, .78), (0, -.02, .60), 85, 1800, 1225, 90),
    left=((9.0, -.15, .78), (0, -.02, .60), 85, 1800, 1225, -90),
    front34=((-3.6, -4.6, 1.35), (0, -.1, .62), 62, 1600, 1200, 38),
    rear34=((3.4, 4.6, 1.55), (0, .05, .62), 62, 1600, 1200, -142),
    top=((0, 0, 9), (0, 0, 0), 60, 1200, 1600, 0),
    engine=((-1.9, -.55, .62), (-.05, -.08, .50), 70, 1600, 1200, 85),
    fwheel=((-1.7, -1.25, .45), (0, -.755, .36), 60, 1600, 1600, 70),
    tank=((-1.25, .55, 1.55), (0, -.12, .90), 55, 1600, 1200, 110),
    dash=((-.05, .62, 1.62), (0, -.42, 1.10), 45, 1600, 1200, 180),
    exhaust=((-1.5, .95, .50), (-.12, .30, .48), 60, 1600, 1200, 125),
    # Sam, in character units (1 m = 3 units): the seventh number scales the lights and the sweep
    p04=((-9.0, -.0072, .6986), (0, -.0072, .6986), 85, 1199, 816, 90),        # orthographic, pixel for pixel on photo 04
    sam_front=((0, -15, 3.1), (0, 0, 2.70), 70, 1200, 1800, 0, 3),
    sam_back=((0, 15, 3.1), (0, 0, 2.70), 70, 1200, 1800, 180, 3),
    sam_34=((-8.2, -12.6, 3.7), (0, 0, 2.70), 70, 1200, 1800, 33, 3),
    sam_face=((-1.1, -4.6, 4.85), (0, 0, 4.55), 85, 1600, 1600, 13, 3),
    # Sam and the bike together (bike scaled by 3 in the scene file)
    pair_side=((-27, -1.0, 4.2), (0, -.4, 2.6), 70, 2000, 1300, 90, 3),
    pair_34=((-14, -17, 5.5), (0, -.3, 2.6), 62, 2000, 1400, 40, 3),
    ride_side=((-27, -.4, 4.2), (0, -.2, 2.9), 70, 2000, 1300, 90, 3),
    ride_34=((-13, -16, 6.0), (0, -.2, 2.9), 62, 2000, 1400, 40, 3),
    ride_front=((-3.5, -20, 4.5), (0, 0, 3.0), 70, 1600, 1600, 10, 3),
)
for k in WANT:
    for o in LS: bpy.data.objects.remove(o)
    LS.clear(); a, b, l, rx, ry, turn = V[k][:6]; K = V[k][6] if len(V[k]) > 6 else 1; E = K*K
    a, b = Vector(a), Vector(b); f = (b-a).normalized(); side = f.cross(Vector((0, 0, 1))).normalized()
    fl.rotation_euler = (0, 0, __import__('math').atan2(-f.x, f.y)); fl.hide_render = k == 'top'; fl.scale = (K, K, K); fl.location = (0, 0, 0)
    bz = Vector((b.x, b.y, 0))+Vector((0, 0, .6*K)) if K > 1 else b
    light(bz+Vector((0, 0, 3.0*K))-f*.4*K, bz, 70*E, 3.6*K, (1, .98, .96), 'RECTANGLE', 2.0*K)        # big soft top light, like the studio in photo 04
    light(a.lerp(b, .30)+side*1.8*K+Vector((0, 0, 1.0*K)), b, 55*E, 2.4*K, (.95, .97, 1))          # soft fill from the camera side
    light(a.lerp(b, .45)-side*1.2*K+Vector((0, 0, .2*K)), b, 45*E, 3.0*K, (1, 1, 1), 'RECTANGLE', 2.0*K)   # broad low front light: lets the black side faces read, as in photo 04
    wl = light(bz-f*.5*K+Vector((0, 0, 3.6*K)), bz+f*4.5*K+Vector((0, 0, 1.8*K)), 560*E, 4.0*K, (1, 1, 1), 'RECTANGLE', 2.0*K); wl.light_linking.receiver_collection = WALL   # washes the backdrop wall to the mid grey of photo 04, little on the floor
    light(bz+f*2.2*K+side*2.4*K+Vector((0, 0, 1.2*K)), bz+Vector((0, 0, .45*K)), 420*E, .8*K, (.90, .95, 1), 'RECTANGLE', 4.2*K)   # edge lights from behind
    light(bz+f*2.2*K-side*2.4*K+Vector((0, 0, 1.2*K)), bz+Vector((0, 0, .45*K)), 420*E, .8*K, (.90, .95, 1), 'RECTANGLE', 4.2*K)
    light(bz+Vector((0, 0, 1.8*K))+f*.8*K, bz+Vector((0, 0, .9*K)), 160*E, 3.0*K, (1, 1, 1), 'RECTANGLE', .35*K)               # a strip that draws a line along tank and seat
    cam.location = a; cd.lens = l; cam.rotation_euler = (b-a).to_track_quat('-Z', 'Y').to_euler(); cd.clip_end = 60*K
    if k == 'top': cam.rotation_euler = (0, 0, 0); cd.type = 'ORTHO'; cd.ortho_scale = 2.6
    elif k == 'p04': cd.type = 'ORTHO'; cd.ortho_scale = 1199/((963-229)/1.510)
    else: cd.type = 'PERSP'
    S.render.resolution_x, S.render.resolution_y = rx, ry; S.render.filepath = os.path.join(OUT, k+'.png'); bpy.ops.render.render(write_still=True); print('DONE', k, flush=True)
