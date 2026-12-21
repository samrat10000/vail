"""Every expression on the real head.  blender -b --factory-startup --python portrait_faces.py -- HERO.blend OUTDIR SAMPLES   (faces are painted into OUTDIR/faces first)"""
import sys; from pathlib import Path; H = Path(__file__).resolve().parent; A0 = sys.argv[sys.argv.index('--')+1:]; sys.argv = sys.argv[:sys.argv.index('--')+1]+A0[:3]+['none']
exec(compile((H/'portrait.py').read_text(encoding='utf8'), 'portrait.py', 'exec')); sys.path.insert(0, str(H)); import faces
N = [(nd, 'g' if 'glow' in nd.image.name else 'c') for m in bpy.data.materials if m.use_nodes for nd in m.node_tree.nodes if nd.type == 'TEX_IMAGE' and nd.image and nd.image.name.startswith('face')]; a, b, l = V['2-face']; cam.location = a; cd.lens = l*1.1; cam.rotation_euler = (Vector(b)-Vector(a)).to_track_quat('-Z', 'Y').to_euler(); S.render.resolution_x = 640; S.render.resolution_y = 720
TILT = dict(cocky=(-6, 7, -4), grin=(5, -8, 4), anger=(9, 0, 0), shout=(2, 4, 4), shock=(-5, 0, -8), pain=(8, 8, 12), fear=(-6, 0, -10), respect=(10, 0, 0))
for i, k in enumerate(faces.FACE):
    for nd, e in N: nd.image = bpy.data.images.load(str(Path(OUT)/'faces'/f'{faces.key(faces.FACE[k])}.{e}.jpg'))
    J['Head'].rotation_euler = [radians(v) for v in TILT.get(k, (-2, 0, -6))]; S.render.filepath = os.path.join(OUT, f'{i+1}-{k}.png'); bpy.ops.render.render(write_still=True)
