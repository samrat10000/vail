"""CPU review pictures. python3 look.py -- HERO.blend OUTDIR SCALE SAMPLES VIEW...  views: front q34 side back face pose dark"""
import bpy, sys, os
from math import radians, pi, sin, cos
from mathutils import Vector
A = sys.argv[sys.argv.index('--')+1:]; HERO, OUT, SC, SA = A[0], A[1], float(A[2]), int(A[3]); WANT = A[4:]
INK = os.environ.get('INK')
bpy.ops.wm.open_mainfile(filepath=HERO); S = bpy.context.scene; COL = S.collection
for o in list(bpy.data.objects):
    if o.type in ('CAMERA', 'LIGHT') or o.name.startswith('Prop skull'): bpy.data.objects.remove(o)
S.render.engine = 'CYCLES'; c = S.cycles; c.device = 'CPU'; c.samples = SA; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.sample_clamp_indirect = 3; c.max_bounces = 6; S.render.threads_mode = 'AUTO'
S.render.resolution_percentage = int(100*SC); S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
w = bpy.data.worlds.new('W'); S.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background'].inputs
m = bpy.data.materials.new('Floor'); m.use_nodes = True; FB = m.node_tree.nodes['Principled BSDF'].inputs; v = []
prof = [(-60, 0), (9, 0)]+[(9+9*sin(a), 9-9*cos(a)) for a in [pi/2*i/16 for i in range(1, 17)]]+[(18, 60)]
for y, z in prof: v += [(-70, y, z), (70, y, z)]
me = bpy.data.meshes.new('Floor'); me.from_pydata(v, [], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(prof)-1)]); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.materials.append(m); fl = bpy.data.objects.new('Floor', me); COL.objects.link(fl)
J = {o.name: o for o in bpy.data.objects if o.type == 'EMPTY'}; LS = []
TOP = max((o.matrix_world @ Vector(b)).z for o in bpy.data.objects if o.type == 'MESH' and o.name != 'Floor' for b in o.bound_box)
def passes(path):
    """normal and depth pictures for marker-ink lines (drawn after, in ink.py)"""
    m = bpy.data.materials.new('NP'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o_ = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission'); g = nt.nodes.new('ShaderNodeNewGeometry'); cd_ = nt.nodes.new('ShaderNodeCameraData')
    vm = nt.nodes.new('ShaderNodeVectorMath'); vm.operation = 'MULTIPLY_ADD'; vm.inputs[1].default_value = (.5, .5, .5); vm.inputs[2].default_value = (.5, .5, .5); nt.links.new(g.outputs['Normal'], vm.inputs[0])
    dz = nt.nodes.new('ShaderNodeMath'); dz.operation = 'DIVIDE'; dz.inputs[1].default_value = 40.; nt.links.new(cd_.outputs['View Z Depth'], dz.inputs[0]); cmb = nt.nodes.new('ShaderNodeCombineXYZ'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(vm.outputs[0], sep.inputs[0])
    nt.links.new(sep.outputs[0], cmb.inputs[0]); nt.links.new(sep.outputs[1], cmb.inputs[1]); nt.links.new(dz.outputs[0], cmb.inputs[2]); nt.links.new(cmb.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], o_.inputs[0])
    vl = S.view_layers[0]; old = (c.samples, c.use_denoising, S.view_settings.view_transform, S.view_settings.look, S.view_settings.exposure); vl.material_override = m; c.samples = 4; c.use_denoising = False; S.view_settings.view_transform = 'Standard'; S.view_settings.look = 'None'; S.view_settings.exposure = 0
    S.render.image_settings.file_format = 'OPEN_EXR'; S.render.image_settings.color_depth = '32'; S.render.filepath = path; fl.hide_render = True; S.render.film_transparent = True; bpy.ops.render.render(write_still=True)
    fl.hide_render = False; S.render.film_transparent = False; vl.material_override = None; c.samples, c.use_denoising, S.view_settings.view_transform, S.view_settings.look, S.view_settings.exposure = old; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_depth = '8'
def light(loc, to, col, e, size): d = bpy.data.lights.new('L', 'AREA'); d.energy = e; d.color = col; d.size = size; o = bpy.data.objects.new('L', d); COL.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; LS.append(o)
cd = bpy.data.cameras.new('C'); cam = bpy.data.objects.new('C', cd); COL.objects.link(cam); S.camera = cam
h = TOP*.52; SCL = max(1., TOP/6.6); HZ = J['Head'].matrix_world.translation.z if 'Head' in J else TOP-1.2; h = min(h, (HZ+1.3)*.5) if SCL == 1. else TOP*.5
V = dict(front=((0, -19.5, h+.4), (-.2, 0, h), 82, 900, 1300), q34=((-12.6, -14.9, h+1.2), (-.2, 0, h), 82, 900, 1300), side=((19.5, -1.7, h+.4), (0, 0, h), 82, 900, 1300), back=((5.7, 18.3, h+1.2), (0, 0, h), 82, 900, 1300),
         face=((-1.6, -7.6, HZ+.9), (0, 0, HZ+.7), 70, 900, 1100), pose=((-12, -12, 3.0), (-.3, .5, h), 55, 1080, 1350), dark=((-5.6, -11.5, 1.6), (-.3, .3, h+.2), 45, 1080, 1350), hand=((-4.5, -6.5, 3.2), (-1.55, 0, 3.0), 70, 900, 1100), sword=((-6.5, -8.0, 2.0), (-2.4, .6, 1.5), 55, 1100, 900), flail=((7.5, -7.5, 8.0), (1.6, .9, 7.2), 55, 900, 1100), shoulder=((-5.5, -6.0, 6.8), (-1.3, 0, 6.1), 62, 1000, 900))
for spec in filter(None, os.environ.get('POSE', '').split(';')):
    n_, r_ = spec.split('='); J[n_].rotation_mode = 'XYZ'; J[n_].rotation_euler = [radians(float(x)) for x in r_.split(',')]
for k in WANT:
    for o in LS: bpy.data.objects.remove(o)
    LS.clear(); pale = k in ('pose',) or os.environ.get('PALE'); dk = k == 'dark'; fl.location.y = 0 if pale else 18
    BG[0].default_value = (.62, .62, .63, 1) if pale else (.010, .011, .014, 1); BG[1].default_value = .62 if pale else 1; S.view_settings.exposure = .35 if pale else .15 if dk else .25
    FB['Base Color'].default_value = (.80, .80, .80, 1) if pale else (.020, .020, .023, 1); FB['Roughness'].default_value = .9 if pale else .30
    if pale: light((-9, -8, 11), (0, 0, 3), (1, .97, .94), 2600, 5); light((8, 8, 9), (0, 0, 3.4), (.9, .95, 1), 1500, 5); light((0, 2, 16), (0, 12, 6), (1, 1, 1), 2200, 16)
    elif dk: light((-5, 7, 8), (0, 0, 3.8), (.45, .62, 1), 2600, 2); light((7, 5, 5), (0, 0, 3.4), (1, .30, .12), 1500, 2); light((-7, -7, 7), (0, 0, 3.6), (.86, .90, 1), 1700, 2.5); light((0, 9, 2), (0, 16, 5), (.30, .10, .05), 500, 8)
    else: light((-5, -8, 9), (0, 0, 3.6), (1, .94, .88), 1500, 2.5); light((6, -6, 4), (0, 0, 3.2), (.66, .78, 1), 420, 4); light((6, 7, 7), (0, 0, 4), (.60, .76, 1), 1900, 2); light((-7, 6, 6), (0, 0, 4), (1, .42, .25), 900, 2); light((0, 9, 3), (0, 16, 4), (.10, .11, .14), 500, 8); light((3, 9, 4), (0, 0, 3), (.8, .85, 1), 350 if k == 'back' else 1, 4)
    a, b, l, rx, ry = V[k]; a = Vector(b)+(Vector(a)-Vector(b))*(SCL if k != 'face' else 1); cam.location = a; cd.lens = l; cam.rotation_euler = (Vector(b)-Vector(a)).to_track_quat('-Z', 'Y').to_euler(); S.render.resolution_x, S.render.resolution_y = rx, ry; S.render.filepath = os.path.join(OUT, k+'.png'); bpy.ops.render.render(write_still=True); print('DONE', k, flush=True)
    if INK: passes(os.path.join(OUT, k+'_np.exr'))
