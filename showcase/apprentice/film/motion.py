"""THE LAST BOW, moving. blender -b --factory-startup --python motion.py -- OUTDIR SCALE SAMPLES SHOT:STEP[:FROM:TO]   VAIL_HERO = the enemy's hero.blend
One scene per shot. Joints, camera and debris carry keys, so fast moves get real motion blur. Cloth, bends and light are set for each frame."""
from pathlib import Path as P_; ROOT_ = P_(__file__).resolve().parent
__file__ = str(ROOT_/'fight.py'); exec(compile((ROOT_/'fight.py').read_text(encoding='utf8').split("S.world.node_tree.nodes['Background']")[0], 'fight.py', 'exec'))
import importlib.util; sp_ = importlib.util.spec_from_file_location('bowfilm', ROOT_/'film.py'); fm = importlib.util.module_from_spec(sp_); sp_.loader.exec_module(fm)
S.world.node_tree.nodes['Background'].inputs[1].default_value = .55; bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
for k_, e_ in (('star', 5), ('spark', 16), ('flame', 9), ('core_', 16)):                             # brighter than this and their edges turn jagged
    for nd in M.get(k_, M['star']).node_tree.nodes if k_ in M else []:
        if nd.type == 'EMISSION': nd.inputs[1].default_value = e_
MOTE = simple('Mote', (.75, .72, .66), .9); M['mote'] = MOTE
def motes(seed):
    """fine dust drifting in the hall: gives the air depth and the lens something near to blur"""
    q = random.Random(seed); out = []
    for g in range(6):
        v, f = [], []
        for i in range(150): c, r = Vector((q.uniform(-7, 7), q.uniform(-20, 22), q.uniform(.4, 11))), q.uniform(.004, .011); b = len(v); v += [c+Vector(d)*r for d in ((1, 0, -.6), (-.5, .87, -.6), (-.5, -.87, -.6), (0, 0, 1))]; f += [(b, b+1, b+2), (b, b+1, b+3), (b+1, b+2, b+3), (b+2, b, b+3)]
        o = obj('Motes', newmesh('Motes', [tuple(p) for p in v], f), 'mote', None, 6); o.visible_shadow = False; out.append((o, Vector((q.uniform(-.12, .12), q.uniform(-.10, .16), q.uniform(-.06, .03)))))
    return out
def aimed(o, loc, at_): o.location = loc; o.rotation_euler = (Vector(at_)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
def keyed(o, f):
    for p in ('location', 'rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler'): o.keyframe_insert(p, frame=f)
FW = fm.FPS; sp_ = importlib.util.spec_from_file_location('bowfaces', ROOT_/'faces.py'); acting = importlib.util.module_from_spec(sp_); sp_.loader.exec_module(acting); FACES = Path(OUT).parent/'faces'
def wear(nodes, k):
    """swaps the painted face for this frame"""
    for nd, e in nodes:
        p_ = FACES/f'{k}.{e}.jpg'
        if p_.exists(): nd.image = bpy.data.images.load(str(p_), check_existing=True)
        else: print('Error: face not painted', k)
for w in WANT:
    part = w.split(':'); n, step = int(part[0]), int(part[1]); tot = fm.frames(n); lo, hi = (int(part[2]), min(tot, int(part[3]))) if len(part) > 3 else (0, tot); sh = fm.F[n]
    for c in (bpy.data.objects, bpy.data.lights, bpy.data.cameras, bpy.data.curves, bpy.data.meshes, bpy.data.actions):
        for x in list(c): c.remove(x)
    base = lambda p, t, core: dict(n=1, T=3+n*.37+t, s=t, z=0, yaw=0, wind=.2, macro=0, core=core, pull=0, seams=0, P=p); end = None
    start = dict(bow.S[9]['v'] if 'inch' in sh else fm.poses(n, 0)[0]); A_ = V_(base(start, 0, sh.get('core', .32))); B_ = E_(base(dict(bow.S[9]['e']) if 'inch' in sh else fm.poses(n, 0)[1], 0, 0)); B_.lamp.data.energy = 0
    if 'inch' in sh:                                                               # find the pose where the fist stops exactly this far from the face
        ce = base(dict(bow.S[9]['e']), 0, 0); B_.update(ce); cv = base(start, 0, 0); arm = A_.J['Arm_L']; A_.update(cv)
        for _ in range(12):
            bpy.context.view_layer.update(); face = B_.J['Head'].matrix_world @ Vector((0, -.69, .60)); f_ = [arm.matrix_world @ Vector(q_) for q_ in np.array(A_.K['Arm_L'].tip(start['el'][1]))]; c_ = sum(f_, Vector())/4; r_ = start['R']
            start['pos'] = (start['pos'][0]+face.x-c_.x, start['pos'][1]+face.y+sh['inch']-min(v.y for v in f_)); start['R'] = (r_[0]+(face.z-c_.z)*14, r_[1], r_[2]); A_.update(cv)
        end = start; print('END', end['pos'], end['R'])
    skin_ = {id(nd): (nd, 'g' if 'glow' in nd.image.name else 'c') for o in bpy.data.objects if o.type == 'MESH' for m_ in o.data.materials if m_ and m_.use_nodes for nd in m_.node_tree.nodes if nd.type == 'TEX_IMAGE' and nd.image and nd.image.name.startswith('face')}.values(); print('FACE NODES', len(skin_))
    hall(dict(sh, gust=0)); rest = lambda k: [o for o in bpy.data.objects if o.name.split('.')[0] == k]; LM = {}
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.visible_camera = False; LM[o.name] = o.data.energy
    flames = [(o, o.scale.copy(), o.rotation_euler.x, (hash_ := (abs(o.location.x*7.13+o.location.y*3.77) % 1))) for o in rest('Flame')+rest('Core') if o.type == 'MESH']; candles = [(o, abs(o.location.x*7.13+o.location.y*3.77) % 1) for o in rest('Candle') if o.type == 'LIGHT']; lanterns = [o for o in rest('Lantern') if o.type == 'LIGHT']
    paper_ = [l_ for nd in M['paper'].node_tree.nodes if nd.type == 'BSDF_PRINCIPLED' for l_ in [nd]]; chips = [(o, o.location.copy(), o.rotation_euler.copy()) for o in rest('Chip')]; rub = [(o, o.location.copy()) for o in rest('Rubble')] if sh.get('broken') == 1 else []
    eyes = lamp('Eyes', 'POINT', (0, 0, 0), EYE, 1, .12); eyes.parent = B_.J['Head']; eyes.location = (0, -1.05, .70)
    rim = [lamp('Rim', 'AREA', (0, 0, 9), (.55, .72, 1), 1, 2.5, (0, 5, 0)) for _ in range(2)]; fill = lamp('Fill', 'AREA', (0, 5, 5), (.90, .93, 1), 1, 4, (0, 0, 4)); fill2 = lamp('Fill2', 'AREA', (0, 5, 5), (.45, .62, 1), 1, 4, (0, 0, 4)); SP = []
    for i_, (t0, c, a) in enumerate(sh.get('sparks', [])):
        q = random.Random(n+i_); L_ = lamp('Clash', 'POINT', c, (1, .55, .2), 0, .1); R_ = []
        for _ in range(int(130*a)+10): d_ = Vector((q.gauss(0, 1), q.gauss(.3, .8), q.gauss(.35, 1))).normalized(); o = bx('Spark', c, (.010, .010, .16), 'spark', 0); o.visible_shadow = False; R_.append((o, d_, abs(q.gauss(0, 7))+2.5, q.uniform(.15, .6)))
        SP.append((t0, Vector(c), a, L_, R_))
    cd = bpy.data.cameras.new('Cam'); co = bpy.data.objects.new('Cam', cd); COL.objects.link(co); S.camera = co; cd.sensor_fit = 'VERTICAL'; cd.clip_start = .05; cd.clip_end = 400; cd.dof.use_dof = True; co.rotation_mode = 'QUATERNION'
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.visible_camera = False
    mv = [o for f_ in (A_, B_) for o in f_.moving+[l.low for l in f_.K.values()]]+[co]+[c[0] for c in chips]
    def live(t):
        """everything that moves as a whole"""
        pv, pe = fm.poses(n, t, end); cp, ct, fov, roll = fm.camera(n, t); core = fm.light(n, t)['core']; cv, ce = base(pv, t, core), base(pe, t, 0)
        for f_, c in ((A_, cv), (B_, ce)): f_.update(c)
        co.location = cp; co.rotation_quaternion = ((Vector(ct)-Vector(cp)).to_track_quat('-Z', 'Y').to_matrix() @ Matrix.Rotation(radians(roll), 3, 'Z')).to_quaternion()
        for o, p, r in chips: k = (1-2.718**(-3.2*(t+.02)))*1.5+2.2*t; s_ = Vector((p.x*.8, WY-.2, WZ+(p.z-WZ)*.8)); o.location = s_+(p-s_)*k+Vector((0, 0, -1.6*t*t)); o.rotation_euler = [a*(1+.9*t) for a in r]
        return cv, ce, Vector(cp), Vector(ct), fov
    MO = motes(n)
    for f in range(lo-1, hi+1):
        live(f/FW)
        for o in mv: keyed(o, f)
    S.render.use_motion_blur = True; S.render.motion_blur_shutter = .5; S.cycles.max_bounces = 6; S.render.film_transparent = False; S.render.use_persistent_data = True; S.render.image_settings.color_depth = '16'
    for f in range(lo, hi, step):
        S.frame_set(f); t = f/FW; wear(skin_, acting.key(acting.at(n, t))); cv, ce, cp, ct, fov = live(t); A_.flutter(cv); B_.flutter(ce); L = fm.light(n, t); d, m_ = L['lit'], L['moon']; cd.angle_y = radians(fov); cd.dof.focus_distance = (ct-cp).length; cd.dof.aperture_fstop = sh.get('fstop', 1.6)*.6
        hv, he = (Vector((*c['P']['pos'], 4.2+c['P']['up'])) for c in (cv, ce)); eyes.data.energy = L['eye']
        for o, h in zip(rim, (hv, he)): aimed(o, h+Vector((0, -5.5, 4.5)), h); o.data.energy = 560*min(1.2, m_+.12)
        aim = (hv+he)/2 if sh.get('lift') else ct; to = (cp-aim).normalized(); side = to.cross(Vector((0, 0, 1))).normalized(); aimed(fill, aim+to*6+side*4.5+Vector((0, 0, 2.5)), aim); fill.data.energy = 165*d+60; aimed(fill2, aim+to*5-side*5+Vector((0, 0, 1)), aim); fill2.data.energy = (80+70*(1-d))*sh.get('lift', 1)
        for o in bpy.data.objects:
            if o.type == 'LIGHT' and o.name.startswith('Moon'): o.data.energy = LM[o.name]*m_/sh['moon']
        g = min(1.4, L['gust'])
        for i, (o, s0, r0, h) in enumerate(flames):                                # a flame leans in the wind, shrinks and dies. h: the order in which they go
            k = min(1, max(0, (d*1.12-h)/.12)); fl_ = 1+.10*sin(t*19+i*2.1)+.07*sin(t*31+i); o.scale = (s0.x*k**.5*(1-.2*g)+1e-4, s0.y*k**.5*(1-.2*g)+1e-4, s0.z*k*fl_*(1-.35*min(1, g))+1e-4); o.rotation_euler.x = r0+.06*sin(t*7+i)+.9*min(1, g); o.hide_render = k < .02
        for i, (o, h) in enumerate(candles): k = min(1, max(0, (d*1.12-h)/.12)); o.data.energy = LM[o.name]*k*(1+.10*sin(t*17+i*1.7)+.06*sin(t*29+i))
        lk = 1. if 'lantern' not in sh or t < sh['lantern'] else max(0, 1-(t-sh['lantern'])/.45)*(.6+.4*(sin(t*60) > 0)); lk = lk if 'relight' not in sh else .0+min(1, max(0, (t-sh['relight']-.3)/.5))
        if sh['lit'] > .5:
            for nd in paper_:
                if nd.inputs['Emission Strength'].is_linked: M['paper'].node_tree.links.remove(nd.inputs['Emission Strength'].links[0])
                nd.inputs['Emission Strength'].default_value = .85*lk
        for o in lanterns: o.data.energy = LM[o.name]*lk
        for t0, c, a, L_, R_ in SP:
            u = t-t0; on = 0 <= u < .6; L_.data.energy = 130*a*2.718**(-max(0, u)*11) if on else 0
            for o, d_, v_, life in R_: o.hide_render = not (on and u < life); u_ = u+.02; o.location = c+d_*v_*.16*(1-2.718**(-u_*6))+Vector((0, 0, -3.2*u_*u_)); vel = d_*v_*.96*2.718**(-u_*6)+Vector((0, 0, -6.4*u_)); o.rotation_euler = vel.to_track_quat('Z', 'Y').to_euler(); z_ = max(.08, min(1.6, vel.length*.25))*(1-u/life if on and u < life else 0)+.01; o.scale = (1, 1, z_)
        for o, v_ in MO: o.location = v_*(t+n)+Vector((0, .25*g*t, 0))
        for o, p in rub: o.location = (p.x, p.y, max(p.z, p.z+7*(1-(t/.55)**2)) if t < .55 else p.z)
        bpy.context.view_layer.update(); tag = f'{n:02}_{f:03}'; Path(OUT, tag+'.json').write_text(json.dumps(dict(star=list(A_.J['Torso'].matrix_world @ Vector((0, -.92, .237))), cam=[list(r) for r in co.matrix_world], fov=float(fov))))
        S.render.filepath = f'{OUT}/{tag}.exr'; bpy.ops.render.render(write_still=True); print('DONE', tag, flush=True)
