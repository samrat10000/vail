# Saves the MOONFALL Veil (shipped Veil.glb, riveted iron, red braid, weathered cloth, cracks that can glow) to work/moonveil.blend for this film.
import sys, os
F = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../moonfall/film')); src = open(F+'/scene.py', encoding='utf8').read(); src = src[:src.index('for w in WANT:')]
OUTB = os.path.abspath(sys.argv[sys.argv.index('--')+1]); sys.argv = ['x', '--', 'x', '1', '8', '6']
g = {'__file__': F+'/scene.py', '__name__': 'scene'}; exec(compile(src, F+'/scene.py', 'exec'), g); import bpy
g['merge'] = lambda o: None; V = g['Veil'](g['at'](6, g['REF'][6]))
for p in g['PIV']: V.J[p].location = V.rest[p]; V.J[p].rotation_quaternion = (1, 0, 0, 0)
V.rig.location = (0, 0, 0); V.rig.rotation_euler = (0, 0, 0)
for v in V.seams: v.name = 'SEAM'
for o in (V.star, V.lamp): bpy.data.objects.remove(o)
O = [o for o in bpy.data.objects if o != V.rig]; print('OBJ', len(O), sorted({o.name.split('.')[0] for o in O})); print('MAT', [m.name for m in bpy.data.materials if m.users])
for o in O:
    if o.parent == V.rig: o.parent = None
bpy.data.libraries.write(OUTB, set(O), fake_user=True); print('SAVED')
