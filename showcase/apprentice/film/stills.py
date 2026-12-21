"""THE APPRENTICE, shot stills. blender -b --factory-startup --python stills.py -- OUTDIR SCALE SAMPLES SHOT...   Made by make_stills.py from fight.py + stills_loop.py"""
import sys, os
from pathlib import Path
ME = Path(__file__).resolve().parent; ENG = Path(os.environ.get('VAIL_ENGINE') or Path.home()/'.claude/skills/vail/engine'); FOE = os.environ.pop('VAIL_HERO', str(ME.parent/'sam/models/Sam.blend')); SAM = FOE; SAMS = .92
import importlib.util; sp_ = importlib.util.spec_from_file_location('apshots', ME/os.environ.get('APSHOTS', 'ap_shots.py')); bow = importlib.util.module_from_spec(sp_); sp_.loader.exec_module(bow)
sys.path = [p for p in sys.path if Path(p).resolve() != ME]; __file__ = str(ENG/'moonfall/film/scene.py'); exec(compile(Path(__file__).read_text(encoding='utf8').split('for w in WANT:')[0], 'scene.py', 'exec'))
os.environ['VAIL_HERO'] = FOE; exec(compile((ENG/'hero/hero.py').read_text(encoding='utf8').replace('VeilBase = Veil\nclass Veil(VeilBase)', 'class Foe_(Veil)'), 'hero.py', 'exec')); exec(compile((ME/'joints.py').read_text(encoding='utf8'), 'joints.py', 'exec'))

class Fighter:
    """adds elbows, knees, ankles and planted feet to any character class of the engine"""
    def __init__(s, cfg):
        s.K = None; super().__init__(cfg); s.pose(cfg); bpy.context.view_layer.update(); skip = {c[0] for c in s.cloth}; mov = [o for o in s.moving if o.parent in (s.J['Arm_L'], s.J['Arm_R'])]
        kids = {o for m in mov for o in [m]+list(m.children_recursive)}; s.K = {p: Limb(s.J[p], p[:3], skip | kids) for p in ('Arm_L', 'Arm_R', 'Leg_L', 'Leg_R')}
        mov += [o for p in ('Arm_L', 'Arm_R') for o in s.J[p].children if o.type == 'CURVE']                                      # the rakhi yarn rides on the forearm
        for o in mov: par = o.parent; M_ = o.matrix_parent_inverse.copy(); o.parent = s.K[par.name.split('.')[0]].low; o.matrix_parent_inverse = M_
    def pose(s, cfg):
        P, J = cfg['P'], s.J
        for p in PIV: J[p].location = s.rest[p]; J[p].rotation_quaternion = (1, 0, 0, 0)
        def turn(n, x, y=0, z=0): J[n].rotation_quaternion = Euler([radians(v) for v in (x, y, z)]).to_quaternion()
        s.rig.rotation_mode = 'QUATERNION'; s.rig.rotation_quaternion = (Matrix.Rotation(radians(P['yaw']), 4, 'Z') @ Matrix.Rotation(radians(P['roll']), 4, 'Y') @ Matrix.Rotation(radians(P['lean']), 4, 'X')).to_quaternion(); s.rig.location = (*P['pos'], 0)
        turn('Torso', *P['torso']); turn('Head', *P['head'])
        tp = radians(P['torso'][0]); J['Torso'].location = s.rest['Torso']+Vector((0, -sin(tp), cos(tp)-1))*.75                      # the body folds at the belt, not in mid chest
        for n, k, g in (('Arm_R', 'L', 1), ('Arm_L', 'R', -1), ('Leg_R', 'LL', 1), ('Leg_L', 'LR', -1)): a = P[k]; turn(n, -a[0], -g*a[1], -g*a[2])
        if not s.K: return
        low = 9; FL = {}; off = lambda P, k: min(1, max(0, (abs(P[k][0])-55)/15))*min(1, max(0, (P['up'] or 0)/.35))                     # a kicking foot in the air points, a standing one lies flat
        for n, i, k in (('Leg_R', 0, 'LL'), ('Leg_L', 1, 'LR')): FL[n] = (P['kn'][i], P['toe'] if P.get('toe') is not None else max(-56, min(56, P[k][0]-P['kn'][i]-P['lean'])) *(1-off(P, k))-25*off(P, k)); s.K[n].bend(*FL[n])
        for n, i in (('Arm_R', 0), ('Arm_L', 1)): s.K[n].bend(P['el'][i])
        bpy.context.view_layer.update()
        for n in FL: W = np.array(J[n].matrix_world); q = s.K[n].tip(*FL[n]); low = min(low, (q@W[:3, :3].T+W[:3, 3])[:, 2].min())
        s.rig.location.z = -low+(P['up'] or 0)
        if (P['up'] or 0) < .05:                                                   # the foot that hangs above the floor straightens its knee until it stands
            for n, k in (('Leg_R', 'LL'), ('Leg_L', 'LR')):
                W = np.array(J[n].matrix_world); kn, an = FL[n]; h = lambda a: float((s.K[n].tip(a, max(-56, min(56, P[k][0]-a-P['lean'])))@W[:3, :3].T+W[:3, 3])[:, 2].min()-low); g0 = h(kn); w_ = 1-min(1, max(0, (g0-.45)/.35))
                if g0 < .012 or w_ <= 0 or kn < 4: continue
                A0 = np.linspace(kn, max(0, kn-75), 26); H_ = [h(a) for a in A0]; i = next((i for i, v_ in enumerate(H_) if v_ < .006), None)
                if i is None: i = int(np.argmin(H_)); a = A0[i]
                else: a = A0[i-1]+(A0[i]-A0[i-1])*(H_[i-1]-.004)/max(1e-6, H_[i-1]-H_[i])
                a = kn+(a-kn)*w_; s.K[n].bend(a, max(-56, min(56, P[k][0]-a-P['lean'])))
    def flutter(s, cfg):
        """loose ends hang in world space and trail behind the move"""
        bpy.context.view_layer.update(); W, T = cfg['P']['wind'], cfg['T']*5
        for i, (o, p, Ri, t0) in enumerate(s.cloth):
            x, y, z = p.T; top = z.max(); d = np.maximum(0, top-z); a = np.minimum(1.6, d/1.5)**1.4; R = np.array(o.parent.matrix_world.to_3x3()); n = o.name.lower(); dn = np.array([0, 0, -1.])@R
            lift = min(.9, abs(W)*.55); flow = np.array([0, 1. if W > 0 else -1., .12]); g = dn*(1-lift)+flow*lift; g /= np.linalg.norm(g); f = np.minimum(1, d/.45)
            q = np.stack([x, y, np.full_like(z, top)], -1)+(g[None]*d[:, None])*f[:, None]+np.stack([0*d, 0*d, -d], -1)*(1-f[:, None])
            q = q+np.stack([.10*np.sin(3.1*d-T+i), .13*np.sin(2.7*d-T*1.1+1.3*i+x)*(.4+abs(W)), .05*np.sin(5*d-T)], -1)*a[:, None]
            if 'coat' in n and np.median(y) > .3: q[:, 1] = np.maximum(q[:, 1], .56+.04*np.sin(9*x))
            o.data.vertices.foreach_set('co', ((q-t0)@Ri.T).ravel()); o.data.update()
class V_(Fighter, Veil): pass
class E_(Fighter, Foe_): pass
# ---- THE APPRENTICE stills: valley set, Veil and Sam, effects per shot (appended to the fight engine's character code by make_stills.py)
exec(compile((ME/'valley.py').read_text(encoding='utf8'), 'valley.py', 'exec'))
def glass(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links; out = N['Material Output']; N.remove(N['Principled BSDF'])
    g = N.new('ShaderNodeBsdfRefraction'); g.inputs['IOR'].default_value = 1.035; g.inputs['Roughness'].default_value = .0; tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .85
    L.new(tr.outputs[0], mx.inputs[1]); L.new(g.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0]); return m
def air_burst(c, d, k):
    """bent air: rings of compressed air thrown ahead of the fist, seen only by how they bend the view behind. No smoke."""
    m = glass('Bent air'); c, d = Vector(c), Vector(d).normalized()
    for i in range(4):
        R = (.35+i*.42)*k; o = c+d*(.3+i*.85)*k; r = (.05+.03*i)*k
        bm_ = bmesh.new(); bmesh.ops.create_cone(bm_, cap_ends=False, segments=64, radius1=R, radius2=R*1.25, depth=r*3)
        me = bpy.data.meshes.new('Air'); bm_.to_mesh(me); bm_.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
        ob = bpy.data.objects.new('Air', me); COL.objects.link(ob); ob.location = o; ob.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); ob.visible_shadow = False
        sd = ob.modifiers.new('S', 'SOLIDIFY'); sd.thickness = r; ss = ob.modifiers.new('Sub', 'SUBSURF'); ss.levels = 2; ss.render_levels = 2
def debris(kind, q):
    """rocks thrown out by the blow"""
    if kind == 'crater':
        for i in range(70):
            a = q.uniform(-pi, pi); r = q.uniform(2, 9); h = q.uniform(.1, 3.5)*(1-r/11); s = q.uniform(.05, .35)
            rock('Debris', Vector((CR['x']+r*DT*cos(a), CR['y']+r*DT*sin(a), h*4*DT*max(0, 1.2-DT))), s, q.uniform(0, 6), M_['boulder'], 1)
        for i in range(16):                                                          # slabs of the plateau lifted on edge round the bowl
            a = q.uniform(-pi, pi); r = CR['r']*q.uniform(.85, 1.15); bm_ = bmesh.new(); bmesh.ops.create_cube(bm_, size=1.); me = bpy.data.meshes.new('Slab'); bm_.to_mesh(me); bm_.free(); me.materials.append(M_['ground'])
            o = bpy.data.objects.new('Slab', me); COL.objects.link(o); o.location = (CR['x']+r*cos(a), CR['y']+r*sin(a), .15); o.scale = (q.uniform(.8, 1.8), q.uniform(.15, .3), q.uniform(.6, 1.2)); o.rotation_euler = (q.uniform(.3, .9), 0, a+pi/2)
    if kind in ('dent', 'hole'):
        c = Vector((DENT['x'], MTN.y+2300, DENT['z'])) if kind == 'dent' else Vector((TUN['x'], MTN.y+2500, TUN['z']))
        n, R = (18, 420) if kind == 'dent' else (80, 1300)
        for i in range(n):
            v = Vector((q.gauss(0, 1), abs(q.gauss(0, 1))*.5+.1, q.gauss(.2, 1))).normalized(); r = q.uniform(.5, 1.2)*R
            rock('Debris', c+v*r*DT+Vector((0, 0, -260*DT*DT)), q.uniform(12, 70)*(1 if kind == 'dent' else 1.8), q.uniform(0, 6), M_['range'], 3)
BAND_ = [None]
def slide_band(V_, tip, u, t):
    """the band leaves the arm: u 0..1 slides it along the forearm past the fingertips, then t seconds of free fall with a slow tumble"""
    G, OFF, V0 = 30., 1.0, 0.                                                 # 30 units/s2 is real gravity at this scale; OFF = how far past the fingertips it lets go
    obs = [o for o in bpy.data.objects if o.name.startswith(('Iron band', 'Rivet')) and o.parent and ('Arm_R' in o.parent.name or (o.parent.parent and 'Arm_R' in o.parent.parent.name))]
    main = next(o for o in obs if o.name.startswith('Iron band')); c = sum((main.matrix_world @ Vector(k) for k in main.bound_box), Vector())/8
    ax = tip-c; run = ax.length; ax.normalize(); mv = ax*(run+OFF)*u; v = ax*4.5
    if t > 0: mv += v*t+Vector((0, 0, -G*t*t/2))
    R = Matrix.Rotation(-2.2*t, 4, 'Y') @ Matrix.Rotation(1.1*t, 4, 'X'); X = Matrix.Translation(c+mv) @ R @ Matrix.Translation(-c)
    for o in obs:
        BACK_.append((o, o.parent, o.matrix_parent_inverse.copy(), o.matrix_basis.copy())); mw = o.matrix_world.copy(); o.parent = None; o.matrix_world = X @ mw
    print('BAND', round(u, 3), round(t, 3), 'centre', [round(k, 2) for k in c+mv], 'arm run', round(run, 2), flush=True)
def drop_band(V_, pos, rot):
    """the iron band of Veil's left arm, off the arm and falling"""
    for o in [o for o in bpy.data.objects if o.name.startswith(('Iron band', 'Rivet')) and o.parent and 'Arm_R' in o.parent.name or (o.name.startswith(('Iron band', 'Rivet')) and o.parent and o.parent.parent and 'Arm_R' in o.parent.parent.name)]:
        BACK_.append((o, o.parent, o.matrix_parent_inverse.copy(), o.matrix_basis.copy())); mw = o.matrix_world.copy(); arm = V_.J['Arm_R'].matrix_world; o.parent = None; o.matrix_world = Matrix.Translation(pos) @ Euler([radians(a) for a in rot]).to_matrix().to_4x4() @ arm.inverted() @ mw
        o.location = o.location
        print('BAND moved', o.name, flush=True)
if WANT and WANT[0] == 'all': WANT = [str(f) for f in range(0, bow.FRAMES, int(os.environ.get('REEL_STEP', '1')))]
CH_, VA_, KEY_, BACK_ = set(), set(), None, []                            # kept from frame to frame: the two bodies, and the set while its state stays the same
def drop(objs):
    for o in list(objs):
        d_ = o.data; bpy.data.objects.remove(o, do_unlink=True)
        if d_ is not None and d_.users == 0 and isinstance(d_, (bpy.types.Mesh, bpy.types.Light, bpy.types.Camera, bpy.types.Curve)): bpy.data.batch_remove([d_])
for w in WANT:
    n = int(w); sh = bow.S[n]; key_ = repr(sorted((k, round(v, 4)) for k, v in sh.get('st', {}).items()))
    if not CH_:
        for c in (bpy.data.objects, bpy.data.lights, bpy.data.cameras, bpy.data.curves, bpy.data.meshes):
            for x in list(c): c.remove(x)
    else:
        drop(set(bpy.data.objects)-CH_-VA_)
        if key_ != KEY_: drop(VA_); VA_ = set()
    for o_, par_, inv_, bas_ in BACK_: o_.parent = par_; o_.matrix_parent_inverse = inv_; o_.matrix_basis = bas_          # a dropped band goes back on the arm
    BACK_.clear(); before_ = set(bpy.data.objects)
    base = dict(n=1, T=sh.get('T', 3+n*.37), s=0, z=0, yaw=0, wind=.2, macro=0, core=.32, pull=0, seams=0); cv, ce = dict(base, P=sh['v']), dict(base, P=sh['e'], core=0)
    if not CH_:
        A_ = V_(cv); os.environ['VAIL_HERO'] = SAM; B_ = E_(ce); B_.rig.scale = (SAMS,)*3; B_.update(ce); CH_ = set(bpy.data.objects)-before_
    for f, c in ((A_, cv), (B_, ce)): f.update(c); f.flutter(c)
    B_.lamp.data.energy = 0; A_.lamp.data.energy = 0
    st = dict(sh.get('st', {}), ev=sh.get('ev', 1.)); pre_ = set(bpy.data.objects)
    if not VA_: sun = valley(st); VA_ = set(bpy.data.objects)-pre_; KEY_ = key_
    q = random.Random(n)
    dg_ = bpy.context.evaluated_depsgraph_get()
    def ground_z(x, y):
        """height of the plateau itself; asks only that object, so hair and clothes in between never stop the ray"""
        h_ = bpy.data.objects['Plateau'].ray_cast(Vector((x, y, 60.)), Vector((0, 0, -1)), depsgraph=dg_); return h_[1].z if h_[0] else None
    for F_ in (A_, B_):                                                  # stand on the real ground, not on z = 0
        bpy.context.view_layer.update(); zs = [ground_z(*(F_.J[j].matrix_world.translation.xy+d_)) for j in ('Leg_L', 'Leg_R') for d_ in (Vector((0, .3)), Vector((0, -.4)))]
        zs = [z for z in zs if z is not None and z > -3]
        if zs: F_.rig.location.z += max(zs); print('GROUND', n, round(max(zs), 3), flush=True)
    bpy.context.view_layer.update()
    DT = sh.get('debt', 1.)
    if sh.get('debris') and DT > .01: debris(sh['debris'], q)
    def spot(k):
        """a named point on a body, in world space"""
        if not isinstance(k, str): return Vector(k)
        F_, cfg_ = (A_, cv) if k[0] == 'v' else (B_, ce)
        if k == 'band': return spot('v_handL')+Vector((0, 0, sh['band'][1]))
        if k == 'dent': return Vector(DENT.get('pos', (DENT['x'], MTN.y+2300, DENT['z'])))
        if k.endswith('head'): return F_.J['Head'].matrix_world @ Vector((0, 0, .55))
        n_ = 'Arm_R' if k.endswith('L') else 'Arm_L';                      # the engine mirrors: pose L drives joint Arm_R
        e_ = cfg_['P']['el'][1 if n_ == 'Arm_L' else 0]
        W_ = F_.J[n_].matrix_world; return sum((W_ @ Vector(tuple(x)) for x in F_.K[n_].tip(e_)), Vector())/4
    bpy.context.view_layer.update()
    if sh.get('band'):
        b_ = sh['band']
        if b_[0] == 'slide': slide_band(A_, spot('v_handL'), b_[1], b_[2])
        else: drop_band(A_, spot('band') if isinstance(b_[0], str) else Vector(b_[0]), b_[-1])
    if sh.get('air'): air_burst(spot(sh['air'][0]), *sh['air'][1:])
    gm = bpy.data.materials.get('Dragon glow')
    if gm: [x for x in gm.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'][0].inputs['Emission Strength'].default_value = 1.6*sh.get('glow', 1.)
    if sh.get('glow', 0) > 1.5:
        for a in ('Arm_L', 'Arm_R'): lamp('Ring', 'POINT', B_.J[a].matrix_world @ Vector((0, -.3, -1.9*1.38)), (1, .35, .08), 18*sh['glow'], .1)
    bpy.context.view_layer.update()
    cp, ct, fov, roll = sh['cam']; ct = spot(ct) if ct != 'fit' else Vector((0, 0, 0)); cp = ct+Vector(cp[1:]) if cp[0] == 'rel' else Vector(cp)
    hv, he = Vector((*sh['v']['pos'], 4.2)), Vector((*sh['e']['pos'], 4.2)); aim = (hv+he)/2
    to = (cp-aim); to.z = 0; to = to.normalized(); side = to.cross(Vector((0, 0, 1))).normalized()
    for o_ in (hv, he): lamp('Rim', 'AREA', o_-sun*6+Vector((0, 0, 1.5)), (1, .66, .40), 300, 2.5, o_)                                         # the low sun's edge
    lamp('Fill', 'AREA', aim+to*7+side*4+Vector((0, 0, 3)), (.80, .86, 1), 150, 5, aim); lamp('Bounce', 'AREA', aim+to*5-side*5+Vector((0, 0, -.5)), (1, .80, .62), 60, 5, aim)
    g_ = S.ray_cast(bpy.context.evaluated_depsgraph_get(), cp+Vector((0, 0, 200)), Vector((0, 0, -1)))
    if g_[0] and g_[4].name in ('Plateau', 'Valley') and cp.z < g_[1].z+.5: print('LIFT camera', round(g_[1].z+.5-cp.z, 2)); cp.z = g_[1].z+.5      # never under the ground
    cd = bpy.data.cameras.new('Cam'); co = bpy.data.objects.new('Cam', cd); COL.objects.link(co); S.camera = co; co.location = cp; co.rotation_euler = ((ct-cp).to_track_quat('-Z', 'Y').to_matrix() @ Matrix.Rotation(radians(roll), 3, 'Z')).to_euler()
    if sh.get('fit'):                                                      # fit the named body points into the frame, with a margin
        from math import atan, degrees; pts = []
        for k_ in sh['fit'][0]:
            if k_ in ('v', 'e'):
                F_ = A_ if k_ == 'v' else B_; pts += [spot(k_+'_handL'), spot(k_+'_handR')]+[o_.matrix_world @ Vector(c_) for o_ in F_.rig.children_recursive if o_.type == 'MESH' and o_.visible_get() for c_ in o_.bound_box]   # the whole body, hair and feet included
            else: pts.append(spot(k_))
        if ct == 'fit' or sh['cam'][1] == 'fit': ct = sum(pts, Vector())/len(pts)+Vector(sh['fit'][2] if len(sh['fit']) > 2 else (0, 0, 0))
        co.location = cp; co.rotation_euler = ((ct-cp).to_track_quat('-Z', 'Y').to_matrix() @ Matrix.Rotation(radians(roll), 3, 'Z')).to_euler(); bpy.context.view_layer.update()
        iv = co.matrix_world.inverted(); th = max(max(abs(q_.y)/-q_.z, abs(q_.x)/-q_.z*16/9) for q_ in (iv @ p_ for p_ in pts) if q_.z < 0)
        fov = degrees(2*atan(th*(1+sh['fit'][1]))); print('FIT', n, round(fov, 1), flush=True)
    cd.sensor_fit = 'VERTICAL'; cd.angle_y = radians(fov); cd.clip_start = .05; cd.clip_end = 90000; cd.dof.use_dof = True
    cd.dof.focus_distance = sh.get('focus', min((cp-hv).length, (cp-he).length) if (ct-cp).length > 60 else (ct-cp).length); cd.dof.aperture_fstop = sh.get('fstop', 2.)
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.visible_camera = False
    S.cycles.max_bounces = 6; S.render.use_persistent_data = True; S.render.use_motion_blur = False; S.render.film_transparent = False; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; bpy.context.view_layer.update()
    from bpy_extras.object_utils import world_to_camera_view as w2c
    S.render.resolution_x, S.render.resolution_y = 1080, 1920
    for k_ in ('v_head', 'e_head', 'v_handL', 'e_handR'):
        p_ = spot(k_); s_ = w2c(S, co, p_); print('SPOT', n, k_, [round(x, 2) for x in p_], 'screen', round(s_.x, 2), round(s_.y, 2), round(s_.z, 1), flush=True)
    for F_, nm_ in ((A_, 'v'), (B_, 'e')): print('RIG', n, nm_, [round(x, 2) for x in F_.rig.location], 'fwd(-Y rest)', [round(x, 2) for x in F_.rig.matrix_world.to_3x3() @ Vector((0, -1, 0))], 'handL', [round(x, 2) for x in spot(nm_+'_handL')], 'handR', [round(x, 2) for x in spot(nm_+'_handR')], flush=True)
    hl_ = S.ray_cast(bpy.context.evaluated_depsgraph_get(), cp, (ct-cp).normalized()); print('LOOK', n, hl_[4].name if hl_[0] else 'sky', round((hl_[1]-cp).length, 1) if hl_[0] else '', [round(x) for x in hl_[1]] if hl_[0] else '', flush=True); hit_ = S.ray_cast(bpy.context.evaluated_depsgraph_get(), cp+Vector((0, 0, 200)), Vector((0, 0, -1))); print('CAM', n, [round(x, 2) for x in cp], [round(x, 2) for x in ct], 'ground under cam', round(hit_[1].z, 2) if hit_[0] else None, hit_[4].name if hit_[0] else '', flush=True)
    if os.environ.get('SPOTS'): continue
    S.render.image_settings.file_format = 'PNG'; S.render.filepath = f'{OUT}/{n:04}.png' if os.environ.get('APSHOTS') else f'{OUT}/{n:02}.png'; bpy.ops.render.render(write_still=True); print('DONE', n, flush=True)
