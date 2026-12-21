"""Studio pictures of a hero.blend.  blender -b --factory-startup --python portrait.py -- HERO.blend OUTDIR [SAMPLES] [views...]"""
import bpy, sys, os
from math import radians
from mathutils import Vector
A = sys.argv[sys.argv.index('--')+1:]; HERO, OUT = A[:2]; SA = int(A[2]) if len(A) > 2 else 96; WANT = A[3:]
bpy.ops.wm.open_mainfile(filepath=HERO); S = bpy.context.scene; COL = S.collection; p = bpy.context.preferences.addons['cycles'].preferences
for o in list(bpy.data.objects):
    if o.type in ('CAMERA', 'LIGHT'): bpy.data.objects.remove(o)
p.compute_device_type = 'OPTIX'; p.get_devices()
for d in p.devices: d.use = d.type == 'OPTIX'
S.render.engine = 'CYCLES'; c = S.cycles; c.device = 'GPU'; c.samples = SA; c.use_denoising = True; c.denoiser = 'OPTIX'; S.render.resolution_x, S.render.resolution_y = 720, 960; S.render.resolution_percentage = 100; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .25
w = bpy.data.worlds.new('W'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.010, .012, .018, 1)
me = bpy.data.meshes.new('Floor'); me.from_pydata([(-40, -40, 0), (40, -40, 0), (40, 40, 0), (-40, 40, 0)], [], [(0, 1, 2, 3)]); m = bpy.data.materials.new('Floor'); m.use_nodes = True; B = m.node_tree.nodes['Principled BSDF'].inputs; B['Base Color'].default_value = (.020, .020, .024, 1); B['Roughness'].default_value = .28; me.materials.append(m); o = bpy.data.objects.new('Floor', me); COL.objects.link(o)
def light(loc, to, col, e, size): d = bpy.data.lights.new('L', 'AREA'); d.energy = e; d.color = col; d.size = size; o = bpy.data.objects.new('L', d); COL.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False
light((-5, -8, 9), (0, 0, 3.6), (1, .92, .84), 1150, 2.5); light((6, -5, 4), (0, 0, 3.4), (.62, .76, 1), 260, 4); light((6, 7, 7), (0, 0, 4), (.60, .76, 1), 1700, 2); light((-7, 6, 6), (0, 0, 4), (1, .25, .20), 900, 2); light((0, 9, 3), (0, 14, 4), (.25, .05, .06), 300, 6)
J = {o.name: o for o in bpy.data.objects if o.type == 'EMPTY'}
for n, r in dict(Arm_L=(6, 7, 0), Arm_R=(-8, -7, 0), Leg_L=(5, 2, 0), Leg_R=(-5, -2, 0), Head=(-2, 0, -6)).items(): J[n].rotation_mode = 'XYZ'; J[n].rotation_euler = [radians(v) for v in r]
cd = bpy.data.cameras.new('C'); cam = bpy.data.objects.new('C', cd); COL.objects.link(cam); S.camera = cam; cd.lens = 75
V = {'1-front': ((-4.6, -15.8, 3.6), (0, 0, 2.75), 75), '2-face': ((-2.3, -7.5, 4.75), (0, 0, 4.56), 92), '3-side': ((7.6, -5.2, 4.7), (0, 0, 4.1), 75), '4-back': ((5.4, 15.6, 4.4), (0, 0, 2.75), 75)}
for n, (a, b, l) in V.items():
    if WANT and n[0] not in WANT: continue
    cam.location = a; cd.lens = l; cam.rotation_euler = (Vector(b)-Vector(a)).to_track_quat('-Z', 'Y').to_euler(); S.render.filepath = os.path.join(OUT, n+'.png'); bpy.ops.render.render(write_still=True)
