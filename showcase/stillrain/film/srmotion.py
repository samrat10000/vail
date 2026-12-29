"""STILL RAIN, moving. blender -b --factory-startup --python srmotion.py -- OUTDIR SCALE SAMPLES LO:HI:STEP | f,f,f    VAIL_HERO = Hunter.blend
One street, one scene. Bodies, camera, bolts and hat carry keys (true motion blur). The rain is a simulation that is worked out once and kept in OUTDIR/sim_*.npz."""
from pathlib import Path as P_; import hashlib, time; ROOT_ = P_(__file__).resolve().parent; LB_ = ROOT_.parents[1]/'lastbow/film'
__file__ = str(LB_/'fight.py'); exec(compile((LB_/'fight.py').read_text(encoding='utf8').split("S.world.node_tree.nodes['Background']")[0].replace("ME/'shots.py'", "ROOT_/'shots.py'"), 'fight.py', 'exec'))
exec(compile((ROOT_/'street.py').read_text(encoding='utf8'), 'street.py', 'exec')); sp_ = importlib.util.spec_from_file_location('srfilm', ROOT_/'srfilm.py'); fm = importlib.util.module_from_spec(sp_); sp_.loader.exec_module(fm)
S.world.node_tree.nodes['Background'].inputs[1].default_value = .5; bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; FW = fm.FPS
import math
A3 = lambda *x: np.array(x, 'f8')
for c in (bpy.data.objects, bpy.data.lights, bpy.data.cameras, bpy.data.curves, bpy.data.meshes):
    for x in list(c): c.remove(x)
base = lambda p, t, core: dict(n=1, T=3+t, s=t, z=0, yaw=0, wind=.2, macro=0, core=core, pull=0, seams=0, P=p); p0, p1 = fm.poses(0); A_ = V_(base(p0, 0, .4)); old_ = set(bpy.data.objects); B_ = E_(base(p1, 0, 0)); [setattr(o, 'pass_index', 3) for o in bpy.data.objects if o not in old_]; B_.lamp.data.energy = 0; eyes = lamp('Eyes', 'POINT', (0, 0, 0), (1, .62, .25), 1.6, .15); eyes.parent = B_.J['Head']; eyes.location = (0, -1.2, .80)
sk = next(o for o in B_.J['Head'].children_recursive if o.type == 'MESH'); hat = sk.copy(); hat.data = sk.data.copy(); COL.objects.link(hat); own = {i for i, m_ in enumerate(sk.data.materials) if any(w_ in m_.name for w_ in ('Hat felt', 'Strap', 'Dark leather', 'Brass', 'Steel'))}
for o, take in ((sk, False), (hat, True)): o.data = o.data.copy(); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if (f.material_index in own) != take], context='FACES'); bm.to_mesh(o.data); bm.free()
hat.parent = None; hat.rotation_mode = 'QUATERNION'; hat.name = 'Hat'; HB = sum((Vector(c) for c in hat.bound_box), Vector())/8
skin_ = list({id(nd): (nd, 'glow' if 'glow' in nd.image.name else 'eye') for o in bpy.data.objects if o.type == 'MESH' for m_ in o.data.materials if m_ and m_.use_nodes for nd in m_.node_tree.nodes if nd.type == 'TEX_IMAGE' and nd.image and any(w_ in nd.image.name.lower()+nd.image.filepath.lower() for w_ in ('hunter_face', 'hunter_glow'))}.values()); print('FACE NODES', [(a.image.name, b) for a, b in skin_])
street(dict(crowns=60)); BO = [bolt((0, 0, 0), (0, 1, 0), s) for s in (1.25, 1.2)]
for o in BO: o.rotation_mode = 'QUATERNION'
lit = [lamp(n_, 'AREA', (0, 0, 9), c_, e_, sz, (0, 5, 0)) for n_, c_, e_, sz in (('RimA0', (.10, .75, 1), 330, 2), ('RimB0', (1, .20, .14), 110, 2), ('RimA1', (.10, .75, 1), 330, 2), ('RimB1', (1, .20, .14), 110, 2), ('Key', (1, .90, .80), 200, 3), ('Soft', (.45, .68, 1), 80, 4), ('Core swirl', (.35, .75, 1), 0, .6), ('Glint', (.8, .9, 1), 22, .5), ('Aura', (.22, .50, 1.), 0, .9))]
cd = bpy.data.cameras.new('Cam'); co = bpy.data.objects.new('Cam', cd); COL.objects.link(co); S.camera = co; co.rotation_mode = 'QUATERNION'; cd.sensor_fit = 'VERTICAL'; cd.clip_start = .05; cd.clip_end = 400; cd.dof.use_dof = True
for o in bpy.data.objects:
    if o.type == 'LIGHT':
        o.visible_camera = False
        if o.name.startswith(('Neon', 'Street', 'Key', 'Soft')): o.visible_glossy = False
def aimed(o, loc, at_): o.location = loc; o.rotation_euler = (Vector(at_)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
def setcam(t, g=None):
    p, q, fov, roll = fm.camera(t, g); d = Vector(q)-Vector(p); co.location = p; co.rotation_quaternion = (d.to_track_quat('-Z', 'Y').to_matrix() @ Matrix.Rotation(radians(roll), 3, 'Z')).to_quaternion(); return Vector(p), Vector(q), fov
from mathutils import Quaternion
HM = None
def rigid(t):
    global HM
    pv, pe = fm.poses(t); cv, ce = base(pv, t, 1.6*fm.lb.EASE['io'](min(1, max(0, (t-17.05)/.8))) if 17.05 < t < 19.4 else .5), base(pe, t if t >= 10.6 else 0., 0); A_.update(cv); B_.update(ce); bpy.context.view_layer.update()
    for o, (tip, d, s, on) in zip(BO, fm.bolts(t)): o.rotation_quaternion = Vector(d).to_track_quat('Z', 'Y'); o.location = Vector(tip)-Vector(d)*1.38*s; o['on'] = on
    if t < fm.HAT: M_ = sk.matrix_world.copy(); hat.matrix_world = M_
    else:
        if HM is None: HM = headmat(fm.HAT)
        u = t-fm.HAT; off, tw = fm.hatfly(u); c0 = HM@HB; k = min(1, u/1.1); k = k*k*(3-2*k); z = max(.50, c0.z+off[2]); sc = HM.to_scale(); tilt = Euler([radians(a) for a in (tw[1]*.5*(1-k)+7*k, tw[2]*.12*(1-k)-5*k, 0)]).to_quaternion(); q = Quaternion((0, 0, 1), radians(tw[0]*.6))@tilt@HM.to_quaternion().slerp(Quaternion((0, 0, 1), radians(150)), k)
        hat.matrix_world = Matrix.Translation((c0.x+off[0], c0.y+off[1], z))@q.to_matrix().to_4x4()@Matrix.Diagonal((*sc, 1))@Matrix.Translation(-HB)
    return cv, ce
def headmat(t): pe = fm.poses(t)[1]; B_.update(base(pe, t, 0)); bpy.context.view_layer.update(); return sk.matrix_world.copy()
MOV = [o for f_ in (A_, B_) for o in f_.moving+[l.low for l in f_.K.values()]]+BO+[hat]; MOV = list(dict.fromkeys(MOV))
def keyed(o, f): o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler', frame=f)
# ---------------------------------------------------------------- the rain
def hands(F_): return [np.mean([np.array(F_.J[n].matrix_world@Vector(q_)) for q_ in np.array(F_.K[n].tip(0 if 'el' not in F_.P_ else F_.P_['el'][i]))], 0) for i, n in enumerate(('Arm_R', 'Arm_L'))]
def feet(F_): return [np.array(F_.K[n].low.matrix_world@Vector((0, 0, -1.6))) for n in ('Leg_R', 'Leg_L')]
def body(t):
    cv, ce = rigid(t); out = []
    for F_, c_ in ((A_, cv), (B_, ce)):
        F_.P_ = c_['P']; tor = np.array(F_.J['Torso'].matrix_world.translation); hd = np.array(F_.J['Head'].matrix_world@Vector((0, 0, .6))); out += [tor, hd, *hands(F_), *feet(F_)]
    return np.array(out+[fm.bolts(t)[0][0], fm.bolts(t)[1][0]])
RAD = np.array([1.12, .98, .62, .62, .62, .62]*2+[.17, .17]); LO, HI = A3(-7.4, -33, .02), A3(7.4, 12, 11.5)
def simulate():
    src = (ROOT_/'srfilm.py').read_text(encoding='utf8'); key = hashlib.md5((src[:src.index('SEG = [')]+src[src.index('def kick'):]+SIMV).encode()).hexdigest()[:10]; f_ = Path(OUT, f'sim_{key}.npz')
    if f_.exists(): d = np.load(f_); return d['P'], d['V'], d['R']
    a_ = time.time(); BD = np.array([body(f/FW) for f in range(fm.NF)]); print('bodies %.0fs' % (time.time()-a_), flush=True); g = np.random.default_rng(8); n = 26000; p = g.uniform(LO, HI, (n, 3)); r = .021*g.lognormal(0, .38, n); v = np.tile(A3(.5, 0, -13)*fm.RATE(0), (n, 1)); thr = np.zeros(n, bool); PP, VV_ = [], []; dt = 1/96
    for f in range(fm.NF):
        for k in range(4):
            t = f/FW+k*dt; b = BD[f]*(1-k/4)+BD[min(f+1, fm.NF-1)]*k/4; bv = (BD[min(f+1, fm.NF-1)]-BD[f])*FW; bv[np.linalg.norm(bv, axis=1) > 60] = 0; R_ = fm.RATE(t)
            if R_ > .015: v += (A3(.5, 0, -13)*R_-v)*min(1, dt*(26 if t < 3 else 12))
            else: v *= np.exp(-dt*np.where(thr & (t < 19.05), .7, 4.6 if t > 1.5 else 22))[:, None]
            for j in range(14):
                if (j == 13 and not fm.bolts(t)[1][3]) or (j == 12 and (R_ > .02 and t < 2)): continue
                d = p-b[j]; z = 0
                if j in (0, 6): z = np.clip(d[:, 2], -1.7, .9); d = np.stack([d[:, 0], d[:, 1], d[:, 2]-z], 1)            # the trunk is tall
                if j == 12 and abs(bv[j]).max() < .5: continue
                q = np.linalg.norm(d, axis=1); i = np.where(q < RAD[j])[0]
                if len(i): nn = d[i]/np.maximum(q[i], 1e-4)[:, None]; p[i] += nn*(RAD[j]-q[i])[:, None]; out_ = nn*(1.0+.16*np.linalg.norm(bv[j]))+bv[j]*.20; v[i] = v[i]*.4+out_*(1 if R_ < .1 else .4); thr[i] = False
            for h, c, A, L in fm.BURST:
                if h <= t < h+dt: d = p-A3(*c); q = np.linalg.norm(d, axis=1); v += d/np.maximum(q, .2)[:, None]*(A*np.exp(-(q/L/1.3)**2*.5)*g.uniform(.6, 1.35, n))[:, None]
            s0, s1, c = fm.SWIRL
            if s0 < t < s1: d = p-A3(*c); q = np.linalg.norm(d, axis=1); w = np.clip(1-q/8.5, 0, 1)**.7*min(1, (t-s0)/.35); nn = d/np.maximum(q, .1)[:, None]; tg = np.cross(A3(.25, .35, 1.), nn); Rw = .7+(p[:, 2]*7.3 % 1)*1.5; tgt = tg*(5+7*np.exp(-q/2.5))[:, None]-nn*((q-Rw)*3.2)[:, None]-A3(0, 0, 1)*((d[:, 2]-.22*q*np.sin(q*1.7+p[:, 0]))*1.6)[:, None]; v += (tgt-v)*(w*min(1, dt*9))[:, None]
            if fm.BLAST <= t < fm.BLAST+dt: d = p-A3(*c); q = np.linalg.norm(d, axis=1); i = q < 4.2; thr = i.copy(); goal = A3(-.1, -21.5, 4.)+g.normal(size=(n, 3))*A3(1.0, 2.5, 1.0); dr = goal-p; v[i] = (dr/np.linalg.norm(dr, axis=1)[:, None]*g.uniform(26, 62, n)[:, None])[i]
            p += v*dt; lo = p[:, 2] < LO[2]
            if R_ > .015: p[lo] = np.stack([g.uniform(LO[0], HI[0], lo.sum()), g.uniform(LO[1], HI[1], lo.sum()), HI[2]+g.uniform(0, 11 if fm.BACK <= t < fm.BACK+.25 else .6, lo.sum())], 1)
            else: p[lo, 2] = LO[2]; v[lo] *= .2
        PP.append(p.astype('f4')); VV_.append(v.astype('f2'))
    P_a, V_a = np.array(PP), np.array(VV_); np.savez(f_, P=P_a, V=V_a, R=r); print('rain %.0fs' % (time.time()-a_), flush=True); return P_a, V_a, r
SIMV = 'v2'; PR, VR, RR = simulate(); g = np.random.default_rng(4); HI_, dF = droplet(12, 8, hang=.16); dF = np.array(dF); ME_ = {}
def rainmesh(name, n, seg):
    dv, df = droplet(*seg, hang=.16); df = np.array(df); F_ = (df[None]+np.arange(n)[:, None, None]*len(dv)).reshape(-1, 4); me = bpy.data.meshes.new(name); me.vertices.add(n*len(dv)); me.loops.add(F_.size); me.polygons.add(len(F_)); me.loops.foreach_set('vertex_index', F_.ravel().astype('i4')); me.polygons.foreach_set('loop_start', np.arange(0, F_.size, 4, dtype='i4')); me.polygons.foreach_set('use_smooth', np.ones(len(F_), bool)); me.update(calc_edges=True); o = obj(name, me, 'dropm', None, 4); o.visible_shadow = False; return o, dv
NR = len(RR); NA = 9000; o1, d1 = rainmesh('RainFar', NR, (7, 5)); o2, d2 = rainmesh('RainNear', NA, (16, 11))
def setrain(f, cp):
    """near drops are finely shaped, far ones coarse. a drop stretches along its own path"""
    p, v = PR[f].astype('f8'), VR[f].astype('f8'); sp = np.linalg.norm(v, axis=1); dist = np.linalg.norm(p-np.array(cp), axis=1); ax = np.where(sp[:, None] > .6, v/np.maximum(sp, 1e-3)[:, None], A3(0, 0, -1)); st = 1+np.maximum(0, sp-.8)*.5/FW*.5/RR; st = np.minimum(st, 26); r = RR/np.maximum(1, st)**.25; r = np.where(dist < .75, 0, r)
    a = -ax; h = np.where(abs(a[:, 2:3]) > .95, A3(1, 0, 0), A3(0, 0, 1)); x = np.cross(h, a); x /= np.linalg.norm(x, axis=1)[:, None]; y = np.cross(a, x); nr = np.argsort(dist)[:NA]; far = np.ones(NR, bool); far[nr] = False
    for o, dv, I_ in ((o1, d1, np.arange(NR)), (o2, d2, nr)):
        k = r[I_]*(far[I_] if o is o1 else 1.); q = p[I_][:, None]+(dv[None, :, :1]*x[I_][:, None]+dv[None, :, 1:2]*y[I_][:, None])*k[:, None, None]+dv[None, :, 2:]*a[I_][:, None]*(k*np.maximum(1, st[I_])*1.12)[:, None, None]; o.data.vertices.foreach_set('co', q.astype('f4').ravel()); o.data.update()
# ---------------------------------------------------------------- frames
if os.environ.get('CPU'): S.cycles.device = 'CPU'; S.cycles.denoiser = 'OPENIMAGEDENOISE'; S.render.threads_mode = 'FIXED'; S.render.threads = 7      # stills while the graphics card is busy
a_ = os.environ['FRAMES']; lst = [int(x) for x in a_.split(',')] if ':' not in a_ else list(range(*[min(int(x), fm.NF) if i < 2 else int(x) for i, x in enumerate(a_.split(':'))]))
def auraj(t, cv, au):
    """what the finisher needs for the aura: place of the chest in the picture, which way the flames lean, does he face the lens"""
    from bpy_extras.object_utils import world_to_camera_view as wv; w = A_.J['Torso'].matrix_world; a = wv(S, co, w.translation); q0, q1 = (np.array(fm.poses(max(0, t+k))[0]['pos']) for k in (-.05, .05)); dv = co.matrix_world.to_3x3().inverted()@Vector((*(q1-q0)*10, 0)); fl = np.array([-dv.x*.10, 1.-dv.y*.10]); fl = fl/np.linalg.norm(fl); return dict(aura=au, core=[a.x*2-1, a.y*2-1, a.z], flow=[float(x) for x in fl], chest=float((co.matrix_world.translation-w.translation).normalized()@(w.to_3x3()@Vector((0, -1, 0))).normalized()))
lst = [f for f in lst if not os.path.exists(f'{OUT}/{f:03}.exr')]
if lst:
    for f in sorted({g_ for f in lst for g_ in (f-1, f, f+1)}):
        rigid(f/FW); [keyed(o, f) for o in MOV]
    for J_ in (19.40, 21.20, 23.0):                                          # a cut that jumps in place: no smear across it
        n_ = int(J_*FW)
        if {n_, n_+1} & set(lst): rigid(J_-.004); [keyed(o, n_+.46) for o in MOV]; rigid(J_+.004); [keyed(o, n_+.54) for o in MOV]
    for f in lst:
        for e_ in (-.45, .45): setcam((f+e_)/FW, fm.SG(f/FW+1e-4)); co.keyframe_insert('location', frame=f+e_); co.keyframe_insert('rotation_quaternion', frame=f+e_)
    r_ = S.render; r_.use_motion_blur = True; r_.motion_blur_shutter = .4; S.cycles.max_bounces = 8; S.cycles.transmission_bounces = 6; r_.film_transparent = False; r_.use_persistent_data = True; r_.image_settings.color_depth = '16'
for f in lst:
    t0, t = time.time(), f/FW; S.frame_set(f); cv, ce = rigid(t); A_.flutter(cv); B_.flutter(ce); cp, ct, fov = setcam(t+1e-4); s_ = fm.SEG[fm.SG(t+1e-4)]; hv, he = (Vector((*c['P']['pos'], 4.2+c['P']['up'])) for c in (cv, ce)); setrain(f, cp)
    for nd, k in skin_: nd.image = bpy.data.images.load(str(ROOT_.parent/f'work/eyes/{k}{int(round(fm.LOOKX(t)*8))}.png'), check_existing=True); nd.image.colorspace_settings.name = 'sRGB'
    for i, h in enumerate((hv, he)): aimed(lit[i*2], h+Vector((-4.2, -4.6, 3.6)), h); aimed(lit[i*2+1], h+Vector((4.4, -4.2, 3.2)), h)
    tip = Vector(fm.bolts(t)[0][0]); foc_ = dict(v=hv, e=he, b=tip, h=Vector((1.35, -2.0, 4.3)))[s_[4]]; fwd = (ct-cp).normalized(); fd = max(1.2, (foc_-cp).dot(fwd)); foc = cp+fwd*min(fd, 9); to = -fwd; side = to.cross(Vector((0, 0, 1))).normalized(); aimed(lit[4], foc+to*4+side*3.5+Vector((0, 0, 3)), foc); aimed(lit[5], foc+to*5-side*4+Vector((0, 0, 1)), foc)
    fk = {1: 1.4, 3: 1.5, 6: 2.3, 7: 1.8, 8: 2.3, 9: 2.2, 10: 1.3, 11: 2.2, 12: 1.4, 13: 2.2, 14: 2.0}.get(fm.SG(t+1e-4), 1.); lit[4].data.energy = 200*fk; lit[5].data.energy = 80*fk; [setattr(lit[i].data, 'energy', (330, 110)[i % 2]*(1+.35*(fk-1))) for i in range(4)]
    lit[6].location = fm.SWIRL[2]; lit[6].data.energy = 900*min(1, max(0, (t-17.2)/.5)) if 17.2 < t < 18.6 else 0; aimed(lit[7], tip+Vector((.6, .5, 1.1)), tip); au = fm.AURA(t); fh = Vector((fwd.x, fwd.y, 0)).normalized(); lit[8].location = hv+fh*2.1+Vector((0, 0, .6)); lit[8].data.energy = 420*au*(1+.18*math.sin(t*41)+.12*math.sin(t*67))
    for o, b_ in zip(BO, fm.bolts(t)): o.hide_render = not b_[3]; [setattr(c, 'hide_render', not b_[3]) for c in o.children]
    cd.angle_y = radians(fov); S.render.motion_blur_shutter = fm.CLEAR(t); cd.dof.focus_distance = fd; cd.dof.aperture_fstop = s_[3]*.6; bpy.context.view_layer.update(); Path(OUT, f'{f:03}.json').write_text(json.dumps(dict(t=t, **auraj(t, cv, au), star=list(A_.J['Torso'].matrix_world @ Vector((0, -.92, .237))), cam=[list(r) for r in co.matrix_world], fov=float(fov), ev=fm.EV(t))))
    S.render.filepath = f'{OUT}/{f:03}.tmp.exr'; bpy.ops.render.render(write_still=True); os.replace(f'{OUT}/{f:03}.tmp.exr', f'{OUT}/{f:03}.exr'); print('FRAME %d %.1fs' % (f, time.time()-t0), flush=True)
