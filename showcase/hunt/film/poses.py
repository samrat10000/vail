"""Pose sheet: Veil alone in every flying pose, one camera. blender -b --python poses.py -- OUT SCALE SAMPLES NIGHT ; env PART=k,n"""
import os, sys; from pathlib import Path; H_ = Path(__file__).resolve().parent
os.environ['SHOT'] = '1'; s = (H_/'hunt.py').read_text(encoding='utf8'); __file__ = str(H_/'hunt.py'); exec(compile(s[:s.index("OLD, OLDM =")], 'pre', 'exec'), globals())
ch = (H_/'chase.py').read_text(encoding='utf8'); exec(compile((H_/'../../../skills/vail/engine/fight/joints.py').read_text(encoding='utf8'), 'joints', 'exec'), F)
exec(compile(ch[ch.index('def limbs():'):ch.index('def bends(t)')], 'limbs', 'exec'), globals())
# lean, roll, turn | L pitch, spread, elbow | R | leg L, R | knees | head
P = [((38, 0, 24), (-48, 26, 12), (-44, 30, 20), (20, 4), (8, 34), -26),        # 1 both arms swept back
     ((26, -8, 24), (74, 78, 18), (78, 80, 20), (-24, -8), (60, 44), -8),        # 2 arms wide open
     ((40, 0, 24), (174, 2, 2), (174, 2, 2), (22, 18), (2, 4), -34),             # 3 both arms ahead
     ((40, -6, 24), (168, 6, 4), (-50, 26, 10), (30, 14), (4, 12), -34),         # 4 one arm ahead
     ((6, 0, 24), (-4, 16, 12), (-6, 20, 18), (-7, 8), (15, 22), -10),           # 5 upright, calm float
     ((14, -14, 40), (70, 62, 46), (-34, 52, 30), (-14, 24), (60, 10), -6),      # 6 looks back, one arm out
     ((-14, 6, 10), (62, 24, 92), (78, 22, 88), (-36, 4), (78, 50), 6),          # 7 flies backwards, guard up
     ((34, 22, 24), (62, 74, 20), (-40, 44, 18), (28, 2), (6, 40), -26),         # 8 leans into a turn
     ((24, 0, 24), (36, 40, 50), (32, 44, 54), (-34, 16), (70, 20), -20),        # 9 knee up, fists low
     ((30, 0, 24), (-30, 62, 6), (-30, 62, 6), (16, 10), (10, 18), -24)]         # 10 arms open, behind
world((.30, .38, .52), .9, (.62, .72, .9)); cam_ = npa((0, -13.5, 1.2)); c = camera(tuple(cam_), (0, 0, .1), 50, 0, None, None)
lamp('Key', (-7, -9, 7), (0, 0, 0), 4, 1700, (1., .96, .9)); lamp('RimL', (-6, 7, 5), (0, 0, 0), 3, 3600, (.5, .75, 1.)); lamp('RimR', (7, 6, 2), (0, 0, 0), 3, 3000, (.5, .75, 1.)); lamp('Fill', (6, -9, -1), (0, 0, 0), 6, 700, (.7, .8, 1.))
for o in bpy.data.objects:
    if o.type == 'MESH' and o not in VEIL: o.hide_render = True
KL = limbs(); src_ = _k[_k.index('def shoot('):_k.index('# ------------------------------------------------------------ bodies')].replace('1440, 2160', '900, 1100').replace('r.threads = 13', 'r.threads = 4').replace('bpy.ops.render.render(write_still=True)', 'None'); exec(src_, globals()); shoot(bounces=3, transparent=True)
r = S.render; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.image_settings.color_depth = '8'; S.view_settings.view_transform = 'AgX'; S.view_settings.exposure = .6; k0, n0 = [int(x) for x in os.environ.get('PART', '0,1').split(',')]
for i, (rot, L, R, lg, kn, hd) in enumerate(P):
    if i % n0 != k0: continue
    cfg.update(T=17.6+i, s=i, pose=dict(L=L[:2], R=R[:2], legs=(9, 12), head=hd, lean=0, twist=(0, 0, 0))); VV.update(cfg); J['Leg_L'].rotation_quaternion = Euler((D(lg[0]), D(8), 0)).to_quaternion(); J['Leg_R'].rotation_quaternion = Euler((D(lg[1]), D(-9), 0)).to_quaternion()
    M3 = Euler([D(a) for a in rot]).to_matrix(); VV.rig.rotation_euler = M3.to_euler(); VV.rig.location = V((0, 0, 0))-M3@V((0, 0, 2.9)); bpy.context.view_layer.update(); VV.flutter(cfg); KL['Arm_L'].bend(L[2]); KL['Arm_R'].bend(R[2]); KL['Leg_L'].bend(kn[0], -14.); KL['Leg_R'].bend(kn[1], -14.); bpy.context.view_layer.update()
    r.filepath = OUT+'/%02d.png' % (i+1); bpy.ops.render.render(write_still=True); print('POSE', i+1, flush=True)
