"""Pictures of the Gaoler.  blender -b --factory-startup --python look.py -- HERO.blend OUTDIR SCALE SAMPLES VIEW...
views: pose (pale studio) front face side back dark cell (his dungeon, 9:16)"""
import bpy, sys, os
from math import radians, pi, sin, cos
from mathutils import Vector
A = sys.argv[sys.argv.index('--')+1:]; HERO, OUT, SC, SA = A[0], A[1], float(A[2]), int(A[3]); WANT = A[4:]
bpy.ops.wm.open_mainfile(filepath=HERO); S = bpy.context.scene; COL = S.collection; p = bpy.context.preferences.addons['cycles'].preferences
for o in list(bpy.data.objects):
    if o.type in ('CAMERA', 'LIGHT'): bpy.data.objects.remove(o)
p.compute_device_type = 'OPTIX'; p.get_devices()
for d in p.devices: d.use = d.type == 'OPTIX'
S.render.engine = 'CYCLES'; c = S.cycles; c.device = 'GPU'; c.samples = SA; c.use_denoising = True; c.sample_clamp_indirect = 3; c.denoiser = 'OPTIX'; S.render.resolution_percentage = int(100*SC); S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
w = bpy.data.worlds.new('W'); S.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background'].inputs
m = bpy.data.materials.new('Floor'); m.use_nodes = True; FB = m.node_tree.nodes['Principled BSDF'].inputs; v = []                                   # a sweep: floor that curves up into the wall
prof = [(-60, 0), (9, 0)]+[(9+9*sin(a), 9-9*cos(a)) for a in [pi/2*i/16 for i in range(1, 17)]]+[(18, 60)]
for y, z in prof: v += [(-70, y, z), (70, y, z)]
me = bpy.data.meshes.new('Floor'); me.from_pydata(v, [], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(prof)-1)]); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.materials.append(m); fl = bpy.data.objects.new('Floor', me); COL.objects.link(fl)
J = {o.name: o for o in bpy.data.objects if o.type == 'EMPTY'}; LS = []
def pose(**k):
    for n_, r in k.items(): J[n_].rotation_mode = 'XYZ'; J[n_].rotation_euler = [radians(a) for a in r]
PR = [o for o in bpy.data.objects if o.name.startswith('Prop skull')]
for i, (x, y, z, r, s) in enumerate(((-3.45, 2.2, .46, (0, 0, -55), 1.), (-3.75, 3.1, .44, (8, 0, -85), .95), (-3.0, 4.4, .42, (-10, 12, -60), .9), (-4.35, 2.55, .40, (0, -14, -30), .85), (-3.72, 2.6, 1.10, (-6, 8, -70), .85), (-.2, 3.3, .42, (10, -20, 20), .9))):  # the ones who came before
    for o in PR: c_ = o.copy(); COL.objects.link(c_); c_.parent = None; c_.location = (x, y, z); c_.rotation_euler = [radians(a) for a in r]; c_.scale = (s,)*3
for o in PR: o.hide_render = True
def light(loc, to, col, e, size): d = bpy.data.lights.new('L', 'AREA'); d.energy = e; d.color = col; d.size = size; o = bpy.data.objects.new('L', d); COL.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; LS.append(o)
cd = bpy.data.cameras.new('C'); cam = bpy.data.objects.new('C', cd); COL.objects.link(cam); S.camera = cam
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cell.py'), encoding='utf8').read(), 'cell.py', 'exec')) if any(k.startswith('cell') for k in WANT) else None
V = dict(cell=((-2.7, -13.2, .95), (-.72, .6, 3.72), 40, 1080, 1920), cellface=((-2.5, -6.2, 3.5), (-.1, -.2, 4.25), 62, 1080, 1350), pose=((-14, -11.5, 3.2), (-.75, .9, 2.6), 57, 1100, 1400), front=((-2.6, -16.5, 3.2), (-.75, 0, 2.6), 62, 900, 1200), face=((-1.9, -6.9, 4.1), (-.02, -.2, 4.42), 80, 900, 1200), side=((15.5, -6.5, 3.4), (-.2, .9, 2.7), 62, 900, 1200), back=((7.5, 17, 4.4), (-.85, 1.2, 2.6), 52, 900, 1200), dark=((-5.6, -11.5, 1.5), (-.75, .6, 2.75), 45, 1080, 1350))
for k in WANT:
    for o in LS: bpy.data.objects.remove(o)
    LS.clear(); ce = k.startswith('cell'); fl.hide_render = ce; [setattr(o, 'hide_render', not ce) for o in globals().get('CELL', [])]; fl.location.y = 0 if k == 'pose' else 18; fl.scale = (4, 4, .001) if k in ('side', 'back') else (1, 1, 1); pale = k == 'pose'; dk = k == 'dark'; BG[0].default_value = (.62, .62, .63, 1) if pale else (.010, .011, .014, 1); BG[1].default_value = .62 if pale else 1; S.view_settings.exposure = .35 if pale else 0.15 if dk else .25
    FB['Base Color'].default_value = (.80, .80, .80, 1) if pale else (.020, .020, .023, 1); FB['Roughness'].default_value = .9 if pale else .30
    pose(Torso=(15, 0, 0), Head=dict(face=(2, 0, -18), dark=(6, 0, -38), cell=(3, 0, -16), cellface=(2, 0, -26), pose=(16, 0, -34), front=(10, 0, -14)).get(k, (20, 0, -12)), Arm_L=(-16, 5, 0), Arm_R=(-22, -10, 0), Leg_L=(-12, 2, 0), Leg_R=(9, -2, 0)); J['Torso'].location = (0, -.20, 2.97); J['Head'].rotation_euler.x -= 0
    if pale: light((-9, -8, 11), (0, 0, 3), (1, .97, .94), 2600, 5); light((8, 8, 9), (0, 0, 3.4), (.9, .95, 1), 1500, 5); light((0, 2, 16), (0, 12, 6), (1, 1, 1), 2200, 16)
    elif ce: BG[0].default_value = (.004, .006, .010, 1); cell_lights(light); S.view_settings.exposure = .35
    elif dk: light((-5, 7, 8), (0, 0, 3.8), (.45, .62, 1), 2600, 2); light((7, 5, 5), (0, 0, 3.4), (1, .30, .12), 1700, 2); light((-7, -7, 7), (0, 0, 3.6), (.86, .90, 1), 1700, 2.5); light((0, 9, 2), (0, 16, 5), (.30, .10, .05), 500, 8)
    else: light((-5, -8, 9), (0, 0, 3.6), (1, .94, .88), 1500, 2.5); light((6, -6, 4), (0, 0, 3.2), (.66, .78, 1), 420, 4); light((6, 7, 7), (0, 0, 4), (.60, .76, 1), 1900, 2); light((-7, 6, 6), (0, 0, 4), (1, .42, .25), 900, 2); light((0, 9, 3), (0, 16, 4), (.10, .11, .14), 500, 8); light((3, 9, 4), (0, 0, 3), (.8, .85, 1), 350 if k == 'back' else 1, 4)
    a, b, l, rx, ry = V[k]; cam.location = a; cd.lens = l; cam.rotation_euler = (Vector(b)-Vector(a)).to_track_quat('-Z', 'Y').to_euler(); S.render.resolution_x, S.render.resolution_y = rx, ry; S.render.filepath = os.path.join(OUT, k+'.png'); bpy.ops.render.render(write_still=True); print('DONE', k, flush=True)
