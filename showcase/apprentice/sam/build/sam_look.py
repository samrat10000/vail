"""Studio pictures of Sam: dark sweep, large soft key and top light, a warm rim from behind on one side and a cool one on the other,
so the black cloth reads by its edges and weave.  blender -b --factory-startup --python sam_look.py -- SAM.blend OUTDIR SCALE SAMPLES VIEW...
views: front back 34 face side low (a low front view like photo 01)"""
import bpy, sys, os
from math import radians, pi, sin, cos, atan2
from mathutils import Vector
A = sys.argv[sys.argv.index('--')+1:]; F, OUT, SC, SA = A[0], A[1], float(A[2]), int(A[3]); WANT = A[4:]
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(F)); S = bpy.context.scene; COL = S.collection; os.makedirs(OUT, exist_ok=True)
S.render.engine = 'CYCLES'; c = S.cycles; c.device = 'CPU'; c.samples = SA; c.use_denoising = True; c.sample_clamp_indirect = 4; c.max_bounces = 8
S.render.resolution_percentage = int(100*SC); S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
w = bpy.data.worlds.new('Studio'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.008, .0075, .0075, 1)
m = bpy.data.materials.new('Studio sweep'); m.use_nodes = True; nt = m.node_tree; B = nt.nodes['Principled BSDF'].inputs; B['Base Color'].default_value = (.007, .0068, .0066, 1); B['Roughness'].default_value = .78
v = []; prof = [(-30, 0), (8, 0)]+[(8+6*sin(a), 6-6*cos(a)) for a in [pi/2*i/16 for i in range(1, 17)]]+[(14, 30)]
for y, z in prof: v += [(-40, y, z), (40, y, z)]
me = bpy.data.meshes.new('Sweep'); me.from_pydata(v, [], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(prof)-1)]); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.materials.append(m)
fl = bpy.data.objects.new('Sweep', me); COL.objects.link(fl)
LS = []
def light(loc, to, e, size, col=(1, 1, 1), sy=None):
    d = bpy.data.lights.new('L', 'AREA'); d.energy = e; d.color = col; d.shape = 'RECTANGLE'; d.size = size; d.size_y = sy or size
    o = bpy.data.objects.new('L', d); COL.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; LS.append(o); return o
cd = bpy.data.cameras.new('C'); cam = bpy.data.objects.new('C', cd); COL.objects.link(cam); S.camera = cam
V = dict(front=((0, -16, 3.0), (0, 0, 2.66), 70, 1200, 1800), back=((0, 16, 3.0), (0, 0, 2.66), 70, 1200, 1800),
         **{'34': ((-8.6, -13.2, 3.6), (0, 0, 2.66), 70, 1200, 1800)}, side=((-16, -.2, 3.0), (0, 0, 2.66), 70, 1200, 1800),
         face=((-1.1, -6.4, 6.2), (0, 0, 5.85), 85, 1600, 1600), low=((1.2, -14.5, 1.6), (0, 0, 2.75), 62, 1200, 1800),
         full=((0, -19, 3.3), (0, 0, 3.15), 70, 1200, 1800), full34=((-10, -15.8, 4.2), (0, 0, 3.3), 70, 1200, 1800), float=((-8.5, -17.5, 5.2), (0, 0, 4.25), 66, 1200, 1800), hand=((-2.3, -2.7, 3.1), (-1.12, 0, 2.62), 85, 1400, 1400), hand2=((-1.55, -1.25, 2.95), (-1.12, -.35, 2.62), 60, 1400, 1400), legs=((-1.5, -7.5, 1.4), (0, 0, 1.15), 70, 1600, 1600), chest=((-.8, -8.5, 4.3), (0, 0, 4.0), 70, 1600, 1600))
for k in WANT:
    for o in LS: bpy.data.objects.remove(o)
    LS.clear(); a, b, l, rx, ry = V[k]; a, b = Vector(a), Vector(b); f = Vector((b.x-a.x, b.y-a.y, 0)).normalized(); sd = f.cross(Vector((0, 0, 1))).normalized()
    fl.rotation_euler = (0, 0, atan2(-f.x, f.y)); c0 = Vector((0, 0, 2.7))
    light(c0-f*9+sd*4+Vector((0, 0, 7)), c0+Vector((0, 0, 1.0)), 820, 5, (1, .97, .93))                       # big soft key, front left and above
    light(c0-f*8-sd*7+Vector((0, 0, 1)), c0, 120, 6, (.92, .95, 1))                                              # fill from the other side
    light(c0+Vector((0, 0, 9)), c0, 420, 6, (1, 1, 1), 4)                                                       # top light: hair and shoulders
    light(c0+f*10-sd*2.6+Vector((0, 0, 3.5)), c0+Vector((0, 0, .8)), 620, 1.2, (1, .76, .50), 9)                  # warm rim from behind, like the low sun in photo 01
    light(c0+f*10+sd*2.6+Vector((0, 0, 3.5)), c0+Vector((0, 0, .8)), 460, 1.2, (.80, .88, 1), 9)                  # cool rim on the other side
    cam.location = a; cd.lens = l; cam.rotation_euler = (b-a).to_track_quat('-Z', 'Y').to_euler(); cd.clip_end = 200
    S.render.resolution_x, S.render.resolution_y = rx, ry; S.render.filepath = os.path.join(OUT, 'sam_'+k+'.png'); bpy.ops.render.render(write_still=True); print('DONE', k, flush=True)
