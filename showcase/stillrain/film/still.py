"""STILL RAIN, Blender pass. blender -b --factory-startup --python still.py -- OUTDIR SCALE SAMPLES SHOT...   VAIL_HERO = the hunter's hero.blend"""
from pathlib import Path as P_; ROOT_ = P_(__file__).resolve().parent; LB_ = ROOT_.parents[1]/'lastbow/film'
__file__ = str(LB_/'fight.py'); exec(compile((LB_/'fight.py').read_text(encoding='utf8').split("S.world.node_tree.nodes['Background']")[0].replace("ME/'shots.py'", "ROOT_/'shots.py'"), 'fight.py', 'exec'))
exec(compile((ROOT_/'street.py').read_text(encoding='utf8'), 'street.py', 'exec')); W_ = S.world.node_tree.nodes['Background']; W_.inputs[1].default_value = .5
def flow(sh, v_, cam_):
    """which drops stay and where the power pushes them"""
    cp = np.array(cam_)
    def keep(p):
        ok = np.linalg.norm(p-cp, axis=1) > 1.1
        for f in (sh['v'], sh['e']):                                              # nothing hangs inside a body
            if f: ok &= ~((np.hypot(p[:, 0]-f['pos'][0], p[:, 1]-f['pos'][1]) < 1.0) & (p[:, 2] < 5.6))
        if 'tunnel' in sh: x, y = sh['tunnel']; ok &= ~((p[:, 1] > y) & (np.abs(p[:, 0]-x) < 1.25+.25*np.sin(p[:, 2]*3)) & (p[:, 2] < 5.5))
        return ok
    def shift(p):
        if 'part' in sh or 'burst' in sh:                                         # pushed out to the skin of a ball
            c, R = sh.get('part', sh.get('burst')); d = p-np.array(c); r = np.linalg.norm(d, axis=1); n = d/np.maximum(r, 1e-6)[:, None]; r2 = np.where(r < R*1.5, R+(r/(R*1.5))**3*R*.5, r); p = np.array(c)+n*r2[:, None]
        if 'swirl' in sh:                                                         # all rain nearby winds up round his fist
            c, R = sh['swirl']; c = np.array(c); d = p-c; r = np.linalg.norm(d, axis=1); k = np.clip(1-r/(R*1.6), 0, 1); a = k**1.2*5.5; f = 1-.62*k; x, y = d[:, 0]*np.cos(a)-d[:, 1]*np.sin(a), d[:, 0]*np.sin(a)+d[:, 1]*np.cos(a); p = c+np.stack([x*f, y*f, d[:, 2]*f*(1-.45*k)], -1)
            g = np.random.default_rng(3); m = g.random(len(p)) < .5; u = g.random(m.sum())**.8; a = u*2.6*2*pi+g.integers(0, 2, m.sum())*pi; R_ = .55+u*4.4; p[m] = c+np.stack([R_*np.cos(a), R_*np.sin(a), (u-.35)*2.6], -1)+g.normal(0, .07+.15*u[:, None], (m.sum(), 3))          # two arms of water that coil round the fist
        return p[p[:, 2] > .02]
    return keep, shift
for w in WANT:
    n = int(w); sh = bow.S[n]
    for c in (bpy.data.objects, bpy.data.lights, bpy.data.cameras, bpy.data.curves, bpy.data.meshes):
        for x in list(c): c.remove(x)
    base = dict(n=1, T=3+n*.37, s=0, z=0, yaw=0, wind=.2, macro=0, core=sh.get('core', .4), pull=0, seams=0); A_ = V_(dict(base, P=sh['v'])); cv = dict(base, P=sh['v']); A_.update(cv); A_.flutter(cv); cp, ct, fov, roll = sh['cam']; cp, ct = Vector(cp), Vector(ct)
    if sh['e']: ce = dict(base, P=sh['e'], core=0); B_ = E_(ce); B_.update(ce); B_.flutter(ce); B_.lamp.data.energy = 0; lamp('Eyes', 'POINT', B_.J['Head'].matrix_world @ Vector((0, -1.2, .80)), (1, .62, .25), 1.6, .15)
    if 'hat' in sh:
        sk = next(o for o in B_.J['Head'].children_recursive if o.type == 'MESH'); hat = sk.copy(); hat.data = sk.data.copy(); COL.objects.link(hat); own = {i for i, m_ in enumerate(sk.data.materials) if any(w_ in m_.name for w_ in ('Hat felt', 'Strap', 'Dark leather', 'Brass', 'Steel'))}
        for o, take in ((sk, False), (hat, True)):                                # the hat leaves his head as its own piece
            o.data = o.data.copy(); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if (f.material_index in own) != take], context='FACES'); bm.to_mesh(o.data); bm.free()
        hat.parent = None; p_, r_ = sh['hat']; hat.matrix_world = Matrix.Translation(Vector(p_)) @ Euler([radians(a) for a in r_]).to_matrix().to_4x4() @ Matrix.Translation((0, 0, -1.2))
    street(sh); bpy.context.view_layer.update(); k = sh.get('n', 1); y0 = min(cp.y, sh['v']['pos'][1]); keep, shift = flow(sh, None, cp); fwd = (ct-cp).normalized(); mid = cp+fwd*9; st = 14 if sh.get('fall') else 1.18
    rain(int(5200*k*(1.5 if 'swirl' in sh else 1)), n, ((mid.x-7.2, mid.y-11, .05), (mid.x+7.2, mid.y+11, 12)), st, .024 if st < 3 else .011, keep, shift); near = cp+fwd*2.6
    rain(int(150*k), n+50, (tuple(near-Vector((1.6, 1.6, 1.8))), tuple(near+Vector((1.6, 1.6, 1.8)))), st, .015 if st < 3 else .010, keep, shift)
    if 'bolt' in sh: b_ = bolt(*sh['bolt']); lamp('Glint', 'AREA', Vector(sh['bolt'][0])+Vector((.6, .5, 1.1)), (.8, .9, 1), 22, .5, Vector(sh['bolt'][0]))
    fs = [f for f in (sh['v'], sh['e']) if f]
    for f in fs: h = Vector((*f['pos'], 4.2)); lamp('RimA', 'AREA', h+Vector((-4.2, -4.6, 3.6)), (.10, .75, 1), 330, 2, h); lamp('RimB', 'AREA', h+Vector((4.4, -4.2, 3.2)), (1, .20, .14), 110, 2, h)
    if 'swirl' in sh: lamp('Core swirl', 'POINT', sh['swirl'][0], (.35, .75, 1), 900, .35)
    to = (cp-ct).normalized(); side = to.cross(Vector((0, 0, 1))).normalized(); foc = cp+fwd*min(sh.get('focus', (ct-cp).length), 9); lamp('Key', 'AREA', foc+to*4+side*3.5+Vector((0, 0, 3)), (1, .90, .80), 200, 3, foc); lamp('Soft', 'AREA', foc+to*5-side*4+Vector((0, 0, 1)), (.45, .68, 1), 80, 4, foc)
    cd = bpy.data.cameras.new('Cam'); co = bpy.data.objects.new('Cam', cd); COL.objects.link(co); S.camera = co; co.location = cp; co.rotation_euler = ((ct-cp).to_track_quat('-Z', 'Y').to_matrix() @ Matrix.Rotation(radians(roll), 3, 'Z')).to_euler()
    cd.sensor_fit = 'VERTICAL'; cd.angle_y = radians(fov); cd.clip_start = .05; cd.clip_end = 400; cd.dof.use_dof = True; cd.dof.focus_distance = sh.get('focus', (ct-cp).length*.9); cd.dof.aperture_fstop = sh.get('fstop', 2.)*.6; cd.dof.aperture_blades = 0
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.visible_camera = False
        if o.name.startswith(('Neon', 'Street', 'Key', 'Soft')) and o.type == 'LIGHT': o.visible_glossy = False
    S.cycles.max_bounces = 8; S.cycles.transmission_bounces = 6; S.render.use_motion_blur = False; S.render.film_transparent = False; bpy.context.view_layer.update()
    Path(OUT, f'{n:02}.json').write_text(json.dumps(dict(star=list(A_.J['Torso'].matrix_world @ Vector((0, -.92, .237))), cam=[list(r) for r in co.matrix_world], fov=fov)))
    S.render.filepath = f'{OUT}/{n:02}.exr'; bpy.ops.render.render(write_still=True); print('DONE', n, flush=True)
