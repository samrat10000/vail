"""Lay the bike over the studio photo (reference 04).  blender -b --factory-startup --python overlay.py -- BIKE.blend PHOTO.png OUT
Writes OUT-render.png, OUT-blend.png (half and half) and OUT-edges.png (your outline in red over the photo)."""
import bpy, sys, os
import numpy as np
from math import radians
F, PHOTO, OUT = [os.path.abspath(a) for a in sys.argv[sys.argv.index('--')+1:][:3]]; bpy.ops.wm.open_mainfile(filepath=F); os.makedirs(os.path.dirname(OUT), exist_ok=True)
W, H = 1199, 816; FX, RX, GROUND = 963., 229., 747.5; PPM = (FX-RX)/1.510                           # photo 04: axle columns, ground row, pixels per metre
ph = bpy.data.images.load(PHOTO); assert tuple(ph.size) == (W, H), f'photo is {tuple(ph.size)}, expected {(W, H)}: use the original file, not a resized copy'
px = lambda im: np.array(im.pixels[:], 'f4').reshape(im.size[1], im.size[0], -1)
S = bpy.context.scene; keep = set(bpy.data.objects['Bike'].children_recursive)
for o in bpy.data.objects:
    if o.type == 'LIGHT' or (o not in keep and o.type not in ('EMPTY', 'CAMERA')): o.hide_render = True
def add(n, d, loc, rot): o = bpy.data.objects.new(n, d); S.collection.objects.link(o); o.location = loc; o.rotation_euler = [radians(a) for a in rot]; return o
cd = bpy.data.cameras.new('Overlay'); cd.type = 'ORTHO'; cd.ortho_scale = W/PPM; cd.clip_end = 50; S.camera = add('Overlay', cd, (-10, ((FX+RX)/2-W/2)/PPM, (GROUND-H/2)/PPM), (90, 0, -90))
for loc, rot, e, s in (((0, 0, 4), (0, 0, 0), 160, 3), ((-4, -2, 2.5), (60, 0, -60), 120, 2), ((-4, 2.5, 2), (65, 0, -120), 90, 2)): l = bpy.data.lights.new('Overlay', 'AREA'); l.energy = e; l.size = s; add('Overlay light', l, loc, rot)
w = bpy.data.worlds.new('Overlay'); w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.03, .03, .03, 1); S.world = w
S.render.engine = 'CYCLES'; S.cycles.samples = 24; S.cycles.use_denoising = False; S.render.film_transparent = True; S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage = W, H, 100; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'; S.render.filepath = OUT+'-render.png'; S.render.use_compositing = False; bpy.ops.render.render(write_still=True)
a, r = px(ph)[..., :3], px(bpy.data.images.load(OUT+'-render.png')); m = r[..., 3] > .5; assert m.any(), 'the bike is not in the picture: check that it faces -Y and is built in metres'
def save(n, rgb): im = bpy.data.images.new(n, W, H); im.pixels = np.dstack([np.clip(rgb, 0, 1), np.ones((H, W), 'f4')]).astype('f4').ravel(); im.filepath_raw = OUT+n; im.file_format = 'PNG'; im.save()
save('-blend.png', np.where(m[..., None], a*.5+r[..., :3]*.5, a)); e = np.zeros_like(m)
for ax in (0, 1):
    for k in (1, -1): e |= m & ~np.roll(m, k, ax)
e |= np.roll(e, 1, 0) | np.roll(e, 1, 1); g = np.clip(a*1.7, 0, 1); g[e] = (1, .08, .05); save('-edges.png', g); ys, xs = np.where(m); print(f'overlay: your bike covers columns {xs.min()}-{xs.max()} and rows {H-1-ys.max()}-{H-1-ys.min()}. In the photo it covers about 63-1130 and 45-745, mirror included.'); print('wrote', OUT+'-render.png, -blend.png, -edges.png')
