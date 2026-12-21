"""THE LAST BOW, Blender pass. blender -b --factory-startup --python fight.py -- OUTDIR SCALE SAMPLES SHOT...   VAIL_HERO = the enemy's hero.blend"""
import sys, os
from pathlib import Path
ME = Path(__file__).resolve().parent; ENG = Path(os.environ.get('VAIL_ENGINE') or Path.home()/'.claude/skills/vail/engine'); FOE = os.environ.pop('VAIL_HERO')
import importlib.util; sp_ = importlib.util.spec_from_file_location('bowshots', ME/'shots.py'); bow = importlib.util.module_from_spec(sp_); sp_.loader.exec_module(bow)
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
        for n, i, k in (('Leg_R', 0, 'LL'), ('Leg_L', 1, 'LR')): FL[n] = (P['kn'][i], max(-56, min(56, P[k][0]-P['kn'][i]-P['lean'])) *(1-off(P, k))-25*off(P, k)); s.K[n].bend(*FL[n])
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
EYE = (1, .03, .02)                                                            # light that falls from the enemy's eyes
exec(compile((ME/'hall.py').read_text(encoding='utf8'), 'hall.py', 'exec'))

S.world.node_tree.nodes['Background'].inputs[1].default_value = .55
for w in WANT:
    n = int(w); sh = bow.S[n]
    for c in (bpy.data.objects, bpy.data.lights, bpy.data.cameras, bpy.data.curves, bpy.data.meshes):
        for x in list(c): c.remove(x)
    base = dict(n=1, T=3+n*.37, s=0, z=0, yaw=0, wind=.2, macro=0, core=sh.get('core', .32), pull=0, seams=0); cv, ce = dict(base, P=sh['v']), dict(base, P=sh['e'], core=0)
    A_ = V_(cv); B_ = E_(ce)
    for f, c in ((A_, cv), (B_, ce)): f.update(c); f.flutter(c)
    if 'inch' in sh:                                                               # the fist stops exactly this far from the mask
        arm = A_.J['Arm_L']
        for _ in range(12):
            bpy.context.view_layer.update(); face = B_.J['Head'].matrix_world @ Vector((0, -.69, .60)); tips = np.array(A_.K['Arm_L'].tip(cv['P']['el'][1])); f_ = [arm.matrix_world @ Vector(q_) for q_ in tips]; c_ = sum(f_, Vector())/4; p_ = cv['P']; r_ = p_['R']
            p_['pos'] = (p_['pos'][0]+face.x-c_.x, p_['pos'][1]+face.y+sh['inch']-min(v.y for v in f_)); p_['R'] = (r_[0]+(face.z-c_.z)*14, r_[1], r_[2]); A_.update(cv)
        A_.flutter(cv); print('FIST', [round(v, 2) for v in c_], 'FACE', [round(v, 2) for v in face], 'pitch', round(p_['R'][0], 1), 'pos', p_['pos'])
    B_.lamp.data.energy = 0; hall(sh); bpy.context.view_layer.update()
    hv, he = (Vector((*sh[k]['pos'], 4.2)) for k in 've'); cp, ct, fov, roll = sh['cam']; cp, ct = Vector(cp), Vector(ct); d = sh['lit']
    lamp('Eyes', 'POINT', B_.J['Head'].matrix_world @ Vector((0, -1.05, .70)), EYE, 7 if n == 8 else 1.4, .12)
    for o_ in (hv, he): lamp('Rim', 'AREA', o_+Vector((0, -5.5, 4.5)), (.55, .72, 1), 420*min(1.2, sh['moon']+.12), 2.5, o_)                              # moon edge from the window side
    aim = (hv+he)/2 if sh.get('lift') else ct; to = (cp-aim).normalized(); side = to.cross(Vector((0, 0, 1))).normalized(); lamp('Fill', 'AREA', aim+to*6+side*4.5+Vector((0, 0, 2.5)), (.90, .93, 1), 130*d+30, 4, aim); lamp('Fill2', 'AREA', aim+to*5-side*5+Vector((0, 0, 1)), (.45, .62, 1), (60+60*(1-d))*sh.get('lift', 1), 4, aim)
    if sh.get('sparks'):
        q = random.Random(n); c = Vector(sh['sparks']); lamp('Clash', 'POINT', c, (1, .55, .2), 110, .1)
        for i_ in range(120): v = Vector((q.gauss(0, 1), q.gauss(.3, .8), q.gauss(.2, 1))).normalized(); r_ = abs(q.gauss(0, .9))+.08; l = q.uniform(.03, .30)/(1+r_); o = bx('Spark', c+v*r_-Vector((0, 0, .18*r_*r_)), (.010, .010, l), 'spark', 0); o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); o.visible_shadow = False
    cd = bpy.data.cameras.new('Cam'); co = bpy.data.objects.new('Cam', cd); COL.objects.link(co); S.camera = co; co.location = cp; co.rotation_euler = ((ct-cp).to_track_quat('-Z', 'Y').to_matrix() @ Matrix.Rotation(radians(roll), 3, 'Z')).to_euler()
    cd.sensor_fit = 'VERTICAL'; cd.angle_y = radians(fov); cd.clip_start = .05; cd.clip_end = 400; cd.dof.use_dof = True; cd.dof.focus_distance = sh.get('focus', (ct-cp).length); cd.dof.aperture_fstop = sh.get('fstop', 1.6)*.6
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.visible_camera = False
    S.cycles.max_bounces = 6; S.render.use_motion_blur = False; S.render.film_transparent = False; bpy.context.view_layer.update()
    Path(OUT, f'{n:02}.json').write_text(json.dumps(dict(star=list(A_.J['Torso'].matrix_world @ Vector((0, -.92, .237))), cam=[list(r) for r in co.matrix_world], fov=fov)))
    S.render.filepath = f'{OUT}/{n:02}.exr'; bpy.ops.render.render(write_still=True); print('DONE', n, flush=True)
