"""Cover still on the film dragon: Veil close to the lens hauls the chained dragon. blender -b --python poster.py -- OUT SCALE SAMPLES NIGHT   env: VARS = json list of overrides, CPU=1
Positions are in the frame of the dragon's head (right, forward, up), in metres, measured from the nose."""
import os, json; from pathlib import Path
os.environ.update(S0='1400', S1='1412', ANIM='466:467:1'); HERE_ = Path(__file__).resolve().parent; t0 = 19.42
_s = (HERE_/'chase.py').read_text(encoding='utf8').replace('transparent=False', 'transparent=True'); _s = _s[:_s.index("bpy.context.preferences.edit.keyframe_new")]
__file__ = str(HERE_/'chase.py'); exec(compile(_s, 'chase', 'exec'), globals())
r.use_motion_blur = False; r.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; r.image_settings.color_depth = '16'; r.image_settings.color_mode = 'RGBA'; S.view_layers[0].use_pass_object_index = True; r.use_persistent_data = False
for o in bpy.data.objects:
    if o.name.split('.')[0] in ('Wall', 'River', 'Chunk', 'Arch', 'Boulder', 'Bolt', 'Drops'): o.hide_render = True
for o in VEIL+[KL[k].low for k in KL]: o.pass_index = 1
for o in DRAG: o.pass_index = 2
BASE = dict(v=(-1.5, 11, -5.5), c=(1.2, 21, -8.2), a=(-.3, 6, -2.2), lens=27, roll=-3, rot=(14, 5, 8), L=(-40, 52, 14), R=(-34, 50, 20), legs=(18, -30), knees=(20, 46), head=-10, tw=6, csz=.62, cr=.20, eye=9., key=1., rimc=(.62, .38, 1.), rimw=(1., .62, .30), mk=1., turns=3.4, lsz=.052, yaw=0)
rigid(t0); dragpose(t0); S.frame_set(1); rigid(t0); headset(t0, *dragpose(t0)); sway(t0); bpy.context.view_layer.update()
for o in MOUTH: o.hide_render = True
FLA.data.energy = 0; THR.data.energy = 0; BEL.data.energy = 0
for i, ov in enumerate(json.loads(os.environ.get('VARS', '[{}]'))):
    q = dict(BASE, **ov); H3 = HD.matrix_world.to_3x3().normalized(); rt3, fw3, up3 = [npa(H3.col[j]) for j in range(3)]; nose = hl((0, 1.55, 0)); w = lambda p: nose+rt3*p[0]+fw3*p[1]+up3*p[2]
    p, at = w(q['c']), w(q['a'])
    if 'scr' in q:                                                     # Veil by his place in the picture: right, up, distance; turned by 'yaw' from looking into the lens
        vd = unit(at-p); sd = unit(np.cross(vd, up3)); u = np.cross(sd, vd); v = p+vd*q['scr'][2]+sd*q['scr'][0]+u*q['scr'][1]; f_ = unit(p-v); q['rot'] = (q['rot'][0], q['rot'][1], degrees(atan2(-(f_@rt3), f_@fw3))+q['yaw'])
    else: v = w(q['v'])
    cfg.update(T=17.6+t0, s=t0, pose=dict(L=tuple(q['L'][:2]), R=tuple(q['R'][:2]), legs=(9, 12), head=float(q['head']), lean=0, twist=(0, 0, float(q['tw'])))); VV.update(cfg)
    J['Leg_L'].rotation_quaternion = Euler((D(q['legs'][0]), D(8), 0)).to_quaternion(); J['Leg_R'].rotation_quaternion = Euler((D(q['legs'][1]), D(-9), 0)).to_quaternion()
    B3 = Matrix((V(-rt3), V(-fw3), V(up3))).transposed()@Euler([D(a) for a in q['rot']]).to_matrix(); VV.rig.rotation_euler = B3.to_euler(); VV.rig.location = V(v)-B3@V((0, 0, 2.9)); bpy.context.view_layer.update(); VV.flutter(dict(cfg, T=17.6+t0, s=t0))
    KL['Arm_L'].bend(q['L'][2]); KL['Arm_R'].bend(q['R'][2]); KL['Leg_L'].bend(q['knees'][0], -14.); KL['Leg_R'].bend(q['knees'][1], -14.); bpy.context.view_layer.update()
    vd = unit(at-p); sd = unit(np.cross(vd, up3)); u = np.cross(sd, vd); q3 = Matrix((V(sd), V(u), V(-vd))).transposed().to_quaternion()@Quaternion((0, 0, 1), D(q['roll'])); c.location = V(p); c.rotation_quaternion = q3; c.data.lens = q['lens']; c.data.clip_start = .1
    for o in [o for o in bpy.data.objects if o.name.startswith('Chain') and o.type == 'MESH']: d_ = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(d_)
    lp = snout(q['turns'], y0=.62, y1=1.35, sz=.9); chain(lp, q['lsz']*DS, r=.22)
    for n_, sg in (('Arm_R', 1), ('Arm_L', -1)):                      # each fist holds a taut chain that runs to its own side of the snout; the tail hangs from the fist
        h_ = hand(n_); s_ = np.sign(np.dot(h_-v, rt3)) or 1.; e = min(lp, key=lambda x: np.linalg.norm(x-(hl((s_*.52*q.get('sx', 1), 1.2, 0))))); m = lambda k: h_+(e-h_)*k-up3*.5*sin(pi*k); chain([m(k) for k in np.linspace(-.02, 1, 9)], q['csz'], r=q['cr'])
        chain([h_, h_+rt3*s_*.25-up3*.9+fw3*.2, h_+rt3*s_*.5-up3*1.9+fw3*.1, h_+rt3*s_*.35-up3*2.9-fw3*.3], q['csz'], r=q['cr'])
    for o in bpy.data.objects:
        if o.name.startswith('Chain') and o.type == 'MESH': o.pass_index = 3
    hc = hl((0, .7, 0)); cols = ((1., .95, .88), q['rimc'], q['rimw'])
    for (o, of), cl, k in zip(LV, cols, (1.1*q['key'], 1.5, 1.3)): o.data.color = cl; o.data.energy = {0: 2600, 1: 5200, 2: 4200}[LV.index((o, of))]*k; aim(o, v+vd*of[0]+sd*of[1]+u*of[2], v)
    for (o, of), cl, k in zip(LM, ((.85, .90, 1.), q['rimc'], q['rimw']), (2.4, 1.6, 4.)): o.data.color = cl; o.data.energy = {0: 26, 1: 105, 2: 9}[LM.index((o, of))]*DS*DS*k*q['mk']; aim(o, hc+(vd*of[0]+sd*of[1]+u*of[2])*DS, hc)
    AL.location = V(v-fw3*2.5); AL.data.energy = 5200; EYE.inputs['Emission Strength'].default_value = q['eye']
    from bpy_extras.object_utils import world_to_camera_view as w2c
    bpy.context.view_layer.update(); f2 = lambda x: tuple(round(float(k), 2) for k in ((lambda z: (z.x, 1-z.y, z.z))(w2c(S, c, V(x))))); print('AT', i, 'veil', f2(v), 'head', f2(v+up3*1.7), 'nose', f2(nose), 'eyes', f2(hl((.45, .5, .28))), f2(hl((-.45, .5, .28))), flush=True)
    a_ = time.time(); r.filepath = OUT+'/p%d.exr' % i; bpy.ops.render.render(write_still=True); print('POSTER', i, '%.0f s' % (time.time()-a_), flush=True)
