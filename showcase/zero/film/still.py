"""ZERO, Blender pass. blender -b --factory-startup --python still.py -- OUTDIR SCALE SAMPLES SHOT...   VAIL_HERO = the Zero's hero.blend"""
from pathlib import Path as P_; ROOT_ = P_(__file__).resolve().parent; LB_ = ROOT_.parents[1]/'lastbow/film'
__file__ = str(LB_/'fight.py'); exec(compile((LB_/'fight.py').read_text(encoding='utf8').split("S.world.node_tree.nodes['Background']")[0].replace("ME/'shots.py'", "ROOT_/'shots.py'"), 'fight.py', 'exec'))
exec(compile((ROOT_/'temple.py').read_text(encoding='utf8'), 'temple.py', 'exec')); evening(); import bmesh
def hand(F, n='Arm_L', d=.45):
    """just past the fist, in world space"""
    bpy.context.view_layer.update(); L_ = F.K[n].low; return L_.matrix_world @ Vector((0, 0, -2.0-d))
for w in WANT:
    n = int(w); sh = bow.S[n]; q = random.Random(n)
    for c in (bpy.data.objects, bpy.data.lights, bpy.data.cameras, bpy.data.curves, bpy.data.meshes):
        for x in list(c): c.remove(x)
    base = dict(n=1, T=3+n*.37, s=0, z=0, yaw=0, wind=.2, macro=1 if n == 9 else 0, core=sh.get('core', .4), pull=0, seams=0)
    A_ = V_(dict(base, P=sh['v'])); cv = dict(base, P=sh['v']); A_.update(cv); A_.flutter(cv); ce = dict(base, P=sh['e'], core=0, macro=0); B_ = E_(ce); B_.update(ce); B_.flutter(ce); B_.lamp.data.energy = 0
    for m_ in bpy.data.materials:                                                  # his face for this moment
        for nd in (m_.node_tree.nodes if m_.use_nodes else ()):
            if nd.type == 'TEX_IMAGE' and nd.image and nd.image.name.split('.')[0] in ('cocky', 'grin', 'anger', 'shout', 'shock', 'fear'): nd.image = bpy.data.images.load(str(ROOT_/f'tex/{sh["face"]}.png'), check_existing=True)
    if sh.get('dead'):
        A_.lamp.data.energy = 0
        if A_.star.type == 'MESH': A_.star.hide_render = True
    temple(sh); bpy.context.view_layer.update(); hp = hand(B_)
    wh = ([[hp+Vector(p) for p in W_] for W_ in sh.get('whips', [sh['whip']] if 'whip' in sh else [])])+([[Vector(p) for p in sh['whipabs']]] if 'whipabs' in sh else [])
    if 'coil' in sh: (cx, cy), R_, tn, (z0, z1) = sh['coil']; a0 = np.arctan2(hp.y-cy, hp.x-cx); wh = [[hp, hp+(Vector((cx, cy, 4))-hp)*.35+Vector((0, 0, 1.1+.5*k))]+[Vector((cx+cos(a0+.5+.2*k+t*tn*2*pi)*(R_+.25*k+.35*sin(t*9+k)), cy+sin(a0+.5+.2*k+t*tn*2*pi)*(R_+.25*k+.35*cos(t*7)), z0+(z1-z0)*(1-t)+.25*k)) for t in np.linspace(0, 1, 26)] for k in range(2)]
    for i, W_ in enumerate(wh):
        W_ = W_ if 'whipabs' in sh or 'coil' in sh else [hp]+W_
        for p in W_: p.z = max(p.z, .06)
        ribbon(W_, .17, 'Urumi', i*.7)
    rot_ = lambda: (q.uniform(0, 6), q.uniform(0, 6), q.uniform(0, 6))
    if 'plinth' in sh: x, y, h = sh['plinth']; bx('Plinth', (x, y, .4), (3.4, 3.4, .8), 'gran', .06); bx('Plinth', (x, y, h*.5), (2.5, 2.5, h-.9), 'gran', .07); bx('Plinth', (x, y, h-.25), (3.0, 3.0, .5), 'gran2', .08); [put(q.choice(CH), (x+q.uniform(-3.4, 3.4), y+q.uniform(1.4, 3.2), .3), rot_(), q.uniform(.3, .9)) for _ in range(12)]
    if 'burst' in sh:
        c, d, k = sh['burst']; c, d = Vector(c), Vector(d).normalized()
        for i in range(k):
            v = (Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, .9))).normalized()*.8+d*q.uniform(.1, 1.5)); r = q.random()**.8*5.5; s_ = q.uniform(.06, .22) if q.random() < .72 else q.uniform(.35, .85); put(q.choice(CH), c+v*r+Vector((0, 0, q.uniform(-3, 3)*(1-r/7))), rot_(), s_)
        for z_ in (.4, 1.6, 9.2): put(q.choice(CH), (c.x, c.y, z_), rot_(), 1.15)
    if 'float' in sh:
        k, lo, hi = sh['float']
        for i in range(k):
            p = Vector([q.uniform(a, b) for a, b in zip(lo, hi)]); s_ = q.choice((.25, .35, .5, .8, 1.2, 1.7))*q.uniform(.8, 1.3)
            if p.y > -8: s_ = min(s_, .55)
            if abs(p.x) < 2 and p.z < 6: continue
            put(q.choice(CH), p, rot_(), s_)
        for x, y, z, a in ((-6.5, -16, 9, .5), (6.8, -24, 12, -.7), (-3.5, -34, 14, 1.1)):
            o = weld([p for p in pillar_parts()], 'Flying pillar', 'gran'); o.location = (x, y, z); o.rotation_euler = (a, .4*a, .7)
            for s__ in (0, 1): d_ = lathe('Waist', [(.001, 2.5), (.80, 2.65), (.74, 3.0), (.74, 4.2), (.80, 4.5), (.80, 5.6), (.70, 5.9), (.72, 6.9), (.80, 7.1), (.70, 7.7), (.80, 8.), (.001, 8.2)], (x, y, z), 'gran', 16); d_.rotation_euler = o.rotation_euler; break
    if 'path' in sh:                                                              # stones hurled along one line, he steps on them
        a, b, k = sh['path']; a, b = Vector(a), Vector(b); foot = Vector((*sh['e']['pos'], sh['e']['up']))
        put(CH[0], foot+Vector((-.5, .95, -1.05)), (.3, .2, .4), (1.5, 1.9, .95)); put(CH[2], foot+Vector((.9, -3.4, -2.2)), (1, .2, 2), 1.3)
        for i in range(k):
            t = q.random(); p = a.lerp(b, t)+Vector((q.gauss(0, 2.5), 0, q.gauss(0, 1.6)))*(1.25-.5*t)
            cw = Vector(sh['cam'][0]); ax_ = (foot+Vector((0, 0, 3))-cw); lt = ax_.length; ax_.normalize(); u_ = (p-cw).dot(ax_)
            if (p-cw).length < 3.6 or (0 < u_ < lt+1 and (p-cw-ax_*u_).length < 1.2+2.4*u_/lt) or ((p-foot-Vector((0, 0, 2.5))).length < 3.2): continue
            put(q.choice(CH), p, rot_(), q.choice((.16, .28, .45, .7, 1.0)))
    if 'ring' in sh:
        c, k = sh['ring']; c = Vector(c); nrm = Vector((.25, 1, .18)).normalized(); e1 = nrm.cross(Vector((0, 0, 1))).normalized(); e2 = nrm.cross(e1)
        for i in range(k): a = q.uniform(0, 2*pi); r = 5.6+abs(q.gauss(0, 1.5))*(1+(q.random() < .25)*1.6); s_ = q.choice((.12, .2, .32, .5, .8)); put(q.choice(CH), c+(e1*cos(a)+e2*sin(a))*r+nrm*q.gauss(0, .5), rot_(), s_)
        for i in range(60): p = Vector((q.uniform(-9, 9), q.uniform(-30, -3), q.uniform(.6, 7))); put(q.choice(CH), p, rot_(), q.choice((.08, .14, .22, .4)))
        lamp('Halo', 'POINT', c+Vector((0, 1.9, .4)), (.35, .70, 1), 1100, .5)
    if 'bits' in sh:                                                              # his sword, in pieces, hanging in the air
        c, k = sh['bits']; c = Vector(c); cm = Vector(sh['cam'][0])
        for i in range(k):
            p = c+Vector((q.gauss(0, 1.1), q.gauss(0, .9), q.gauss(0, .95)))
            if (p-cm).length < 1.1 or (abs(p.x+.28*(p.y-.0)) < .50 and abs(p.z-4.95) < .6): continue
            l = q.uniform(.10, .34); d = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))).normalized(); u = d.orthogonal()*.5; ribbon([p, p+d*l*.5+u*l*.15, p+d*l], .105, 'Bit', q.uniform(0, 3), .008)
        for i in range(26): p = Vector((q.uniform(-7, 7), q.uniform(-18, -2.5), q.uniform(1, 11))); put(q.choice(CH), p, rot_(), q.choice((.15, .25, .4, .7)))
    if sh.get('blue'): lamp('Coming light', 'AREA', (-2.6, 6.5, 6.6), (.22, .58, 1), 900, 2.2, (0, 0, 4.8))
    if 'beam' in sh:
        a, b = map(Vector, sh['beam']); d = (b-a); L_ = d.length; d.normalize()
        for m_, r in (('beam0', .30), ('beam1', .55)):
            o = lathe('Beam', [(.05, 0), (r, .8), (r, L_*.5), (r*1.25, L_)], (0, 0, 0), m_, 24); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); o.location = a; o.visible_shadow = False; o.pass_index = 4
            if m_ == 'beam1': o.scale = (1, 1, 1); o.visible_camera = False
        for t in np.linspace(.04, .97, 12): lamp('Beam light', 'POINT', a+d*L_*t, (.30, .68, 1), 480, .6)
        for i in range(330):                                                       # floor and pillars thrown out on both sides of the line
            t = q.random(); p = a.lerp(b, .45+.55*t**.8); sd = q.choice((-1, 1)); r = abs(q.gauss(0, 1))*(1.2+2.8*t)+.9; z = max(.15, (5.5*t)*q.random()**1.3*max(.1, 1-r/8)); put(q.choice(CH), (p.x+sd*r, p.y+q.gauss(0, 1.4), z), rot_(), q.choice((.10, .16, .25, .4, .7, 1.0))*(1 if r > 1.6 else .5))
        for k in range(26):
            y = -8+k*.85; e_ = 1.2+.5*q.random()
            for sd in (-1, 1): bx('Torn slab', (sd*(e_+.5)+.6*(y+29)/39, y, .35+.5*q.random()), (1.6, 1.3, .4), 'slab', .03, (q.gauss(0, .2), -sd*q.uniform(.35, 1.0), q.gauss(0, .3)))
    if sh.get('sparks'):
        c = Vector(sh['sparks']); lamp('Clash', 'POINT', c+Vector((0, .3, 0)), (1, .55, .2), 25, .1)
        for i_ in range(220): v = Vector((q.gauss(-.3, 1), q.gauss(.5, .9), q.gauss(.2, 1))).normalized(); r_ = abs(q.gauss(0, 1.2))+.08; l = q.uniform(.05, .42)/(1+.6*r_); o = bx('Spark', c+v*r_-Vector((0, 0, .14*r_*r_)), (.012, .012, l), 'spark2', 0); o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); o.visible_shadow = False
    cp, ct, fov, roll = sh['cam']; cp, ct = Vector(cp), Vector(ct); bpy.context.view_layer.update()
    if 'aim' in sh: off, to_, fov, roll = sh['aim']; wr = A_.K['Arm_R'].low.matrix_world @ Vector((0, -.2, -1.78)); ct = wr+Vector(to_); cp = wr+Vector(off); print('WRIST', [round(v, 2) for v in wr])
    if sh.get('wake'):
        lamp('Thread', 'POINT', wr+Vector((0, .0, .75)), (1, .04, .03), 12, .12)
        for o in A_.K['Arm_R'].low.children_recursive+list(A_.J['Arm_R'].children_recursive):
            if o.type == 'CURVE': o.data.materials.clear(); o.data.materials.append(M['threadg'] if o.name.startswith(('Plait', 'Knot', 'End')) else M['cotton'])
    sun = lamp('Sun', 'SUN', SUN*50, (1, .70, .40), 7.0, radians(.9), (0, 0, 0)); fwd = (ct-cp).normalized(); foc = cp+fwd*min(sh.get('focus', (ct-cp).length), 12); to = (cp-foc).normalized(); side = to.cross(Vector((0, 0, 1))).normalized() if abs(to.z) < .97 else Vector((1, 0, 0)); d_ = max(3.5, min(9, (cp-foc).length)); lamp('Bounce', 'AREA', foc+to*d_*.8-side*d_*.5+Vector((0, 0, 1)), (1, .80, .58), 16*d_*d_*.85, d_*.6, foc)
    cd = bpy.data.cameras.new('Cam'); co = bpy.data.objects.new('Cam', cd); COL.objects.link(co); S.camera = co; co.location = cp; co.rotation_euler = ((ct-cp).to_track_quat('-Z', 'Y').to_matrix() @ Matrix.Rotation(radians(roll), 3, 'Z')).to_euler()
    cd.sensor_fit = 'VERTICAL'; cd.angle_y = radians(fov); cd.clip_start = .05; cd.clip_end = 900; cd.dof.use_dof = True; cd.dof.focus_distance = sh.get('focus', (ct-cp).length); cd.dof.aperture_fstop = sh.get('fstop', 3.2)*.6; cd.dof.aperture_blades = 0
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.visible_camera = False
        if o.type == 'LIGHT' and o.name.startswith('Bounce'): o.visible_glossy = False
    S.cycles.max_bounces = 5; S.render.use_motion_blur = False; S.render.film_transparent = False; bpy.context.view_layer.update()
    Path(OUT, f'{n:02}.json').write_text(json.dumps(dict(cam=[list(r) for r in co.matrix_world], fov=fov, sun=list(SUN))))
    S.render.filepath = f'{OUT}/{n:02}.exr'; bpy.ops.render.render(write_still=True); print('DONE', n, flush=True)
