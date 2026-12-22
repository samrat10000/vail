"""MIRROR LAKE renderer. One scene per shot; poses, camera and effects set for every frame.
python3 film.py OUT SCALE SAMPLES SHOT[:STEP[:FROM:TO]] ...     frames: OUT/NN_FFF.png (frame numbers inside the shot)
python3 film.py OUT SCALE SAMPLES still:SHOT ...                one picture at the shot's key time: OUT/shot_NN.png"""
import sys, os, importlib.util, math, random
from pathlib import Path
ME = Path(__file__).resolve().parent; sys.path.insert(0, str(ME))
import bpy, numpy as np
from mathutils import Vector, Matrix
import lake as L
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
sp = importlib.util.spec_from_file_location('mlshots', ME/'shots.py'); SH = importlib.util.module_from_spec(sp); sp.loader.exec_module(SH)
ARGS = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]      # works as 'python3 film.py ...' (bpy module) and 'blender -b --python film.py -- ...'
OUT = Path(ARGS[0]); SC = float(ARGS[1]); SA = int(ARGS[2]); WANT = ARGS[3:]; OUT.mkdir(parents=True, exist_ok=True)
GPU = os.environ.get('GPU')            # GPU=OPTIX or GPU=CUDA on an NVIDIA card (Sam's RTX 3050)
BLUR = os.environ.get('BLUR', '1') == '1'          # motion blur; BLUR=0 turns it off
SKIP = os.environ.get('SKIP')          # SKIP=1: leave frames that already exist (resume a stopped render)
G = 30.                                            # gravity, units/s^2 (1 unit is about 0.21 m; a little slow for weight)


def glide(keys, t):
    T = np.array([k[0] for k in keys]); X = np.array([np.concatenate([np.atleast_1d(np.array(v, float)).ravel() for v in k[1:]]) for k in keys]); t = min(max(t, T[0]), T[-1])
    if len(T) == 1: return X[0]
    D = np.diff(X, axis=0)/np.diff(T)[:, None]; M = np.zeros_like(X); M[0], M[-1] = D[0]*.6, D[-1]*.6
    for i in range(1, len(T)-1): a, b = D[i-1], D[i]; M[i] = np.where(a*b > 0, 2*a*b/(a+b+1e-12), 0)
    i = min(len(T)-2, max(0, np.searchsorted(T, t)-1)); h = T[i+1]-T[i]; u = (t-T[i])/h
    return (1+2*u)*(1-u)**2*X[i]+u*(1-u)**2*h*M[i]+u*u*(3-2*u)*X[i+1]+u*u*(u-1)*h*M[i+1]


def verts(o):
    v = np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); mw = np.array(o.matrix_world); return v @ mw[:3, :3].T + mw[:3, 3]


class Particles:
    """objects thrown from a point at time t0: ballistic, spinning; ice lands and lies, water vanishes into the lake"""
    def __init__(s, objs, p0, v, t0, spin, land=True, stretch=False):
        s.o, s.p0, s.v, s.t0, s.spin, s.land, s.stretch = objs, np.array(p0), np.array(v), t0, np.array(spin), land, stretch
        s.r0 = [o.rotation_euler.copy() if o.rotation_mode != 'QUATERNION' else None for o in objs]; s.sc = [o.scale.copy() for o in objs]
        for o in objs: o.hide_render = True

    def at(s, t):
        for i, o in enumerate(s.o):
            u = t - s.t0; rest = 0.                                           # each piece has its own clock
            if u < 0: o.hide_render = True; continue
            p = s.p0[i] + s.v[i]*u + np.array([0, 0, -.5*G*u*u])
            if not s.land:
                if p[2] < 0: o.hide_render = True; continue
            else:
                tl = (s.v[i][2] + math.sqrt(max(0, s.v[i][2]**2 + 2*G*s.p0[i][2])))/G     # time it lands
                sl = min(max(0., u-tl), .5); slide = sl-sl*sl                              # it skids a little on the ice, then lies still
                if u > tl: p = s.p0[i] + s.v[i]*(tl+.35*slide); p[2] = .03; u = tl
                p[2] = max(p[2], .03); rest = min(1., max(0., (t-s.t0-tl+.10)/.16))
            o.hide_render = False; o.location = p.tolist()
            if s.stretch:
                vel = s.v[i] + np.array([0, 0, -G*u]); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(Vector(vel.tolist()))
            elif s.r0[i] is not None:
                e_ = [a + w*u for a, w in zip(s.r0[i], s.spin[i])]
                if rest:                                                       # thrown ice ends lying on its flat side
                    thin = math.pi/2 if o.name.startswith('Plate') else 0.; aim = (thin+.09*math.sin(i*3.1), .09*math.sin(i*1.7), e_[2])
                    e_ = [a+((b-a+math.pi) % (2*math.pi)-math.pi)*rest for a, b in zip(e_, aim)]
                o.rotation_euler = e_


def burst_dirs(rnd, n, up=(.5, 1.), speed=(4, 10)):
    v = []
    for _ in range(n):
        a = rnd.uniform(0, 2*math.pi); e = rnd.uniform(*up); sp_ = rnd.uniform(*speed)
        v.append([math.cos(a)*math.cos(e)*sp_, math.sin(a)*math.cos(e)*sp_, math.sin(e)*sp_])
    return v


def grow(o, c, t0, dur=.22):
    """crack mesh re-centred on its origin so it can spread from the hit"""
    me = o.data; v = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); v[:, 0] -= c[0]; v[:, 1] -= c[1]; me.vertices.foreach_set('co', v.ravel()); o.location = (c[0], c[1], 0)
    def at(t):
        u = (t-t0)/dur; o.hide_render = u < 0; k = 1-(1-min(1, max(0, u)))**3; o.scale = (k+1e-3, k+1e-3, 1)
    return at


def run(n, times, still=False):
    s = SH.S[n]; bpy.ops.wm.read_factory_settings(use_empty=True); scn = bpy.context.scene
    SET, MIR, FX, LT = L.col('Set'), L.col('Mirror world'), L.col('FX'), L.col('Lights')
    L.world(); L.mountains(SET, MIR); hx, hy, hr = SH.HOLE
    L.ice(SET, hole=(hx, hy, hr) if s.get('hole') else None)
    if s.get('hole'): L.water(SET, hx, hy, hr)
    if s.get('scar'):
        L.cracks(SET, hx-1.2, hy, n=22, rmax=hr*1.25, rings=3, seed=11, width=.05, mname='Scar')
        L.cracks(SET, hx-1.2, hy, n=9, rmax=7.5, rings=1, seed=12, width=.03, mname='Scar')
    K = L.load_kitsune(); D, DC = L.double_of(K); KC = bpy.data.collections['Kitsune']
    L.arm_weapons(FX, K, sword=s.get('ksword'), flail=s.get('kflail'))
    L.arm_weapons(FX, D, sword=s.get('dsword'), sdir=s.get('dsdir', (0, -1, 0)))
    JK, JD = L.rig(K), L.rig(D)
    dmodes = {(s['D'](t) or {}).get('mode', 'below') for t in np.linspace(0, s['dur'], 25)}
    def put(R, J, p, mirror):
        L.bend(J, p); L.pose(R, p, mirror=mirror)
    def set_t(t):
        pk = s['K'](t); pd = s['D'](t)
        KC.hide_render = pk is None
        if pk: put(K, JK, pk, False)
        mode = pd.get('mode', 'below'); put(D, JD, pd, mode == 'below'); return pk, pd, mode
    # ---- effects (anchored where the bodies are at the effect's moment)
    FXU = []
    for e in s.get('fx', []):
        t0 = e['t']; set_t(t0); bpy.context.view_layer.update(); rnd = random.Random(int(t0*100)+n)
        if e['kind'] in ('burst', 'slam'):
            if e['at'] == 'dblade': h = verts(D['Blade edge']); c = h[h[:, 2].argmax()].copy(); c[2] = 0
            else: h = verts(K['Flail head']); c = h[h[:, 2].argmin()].copy(); c[2] = 0
            print(e['kind'], 'at', c.round(2))
            big = e['kind'] == 'slam'
            FXU.append(grow(L.cracks(FX, c[0], c[1], n=20 if big else 12, rmax=12 if big else 8, rings=2 if big else 1, seed=5 if big else 3, width=.05 if big else .04), c, t0))
            sh_ = L.shards(FX, (c[0], c[1], .1), n=70 if big else 34, spread=(.4, .4, .05), size=(.10, .5) if big else (.15*e.get('k', 1), .6*e.get('k', 1)), seed=31, flat=.3)
            FXU.append(Particles(sh_, [o.location[:] for o in sh_], burst_dirs(rnd, len(sh_), (.6, 1.3), (5, 14) if big else (3*e.get('k', 1), 9*e.get('k', 1))), t0, [[rnd.uniform(-9, 9) for _ in range(3)] for _ in sh_]).at)
            if big:
                pl = []; L.ice_ring(FX, (c[0], c[1]), r=(.8, 1.9), n=58, size=(.2, .75), height=(.08, .22))
                pl = [o for o in FX.objects if o.name.startswith('Plate')]
                vv = []
                for o in pl:
                    d = Vector((o.location.x-c[0], o.location.y-c[1], 0)).normalized(); sp_ = rnd.uniform(9, 17); vv.append([d.x*sp_, d.y*sp_*(.45 if d.y < 0 else 1.), rnd.uniform(9, 16)])
                FXU.append(Particles(pl, [o.location[:] for o in pl], vv, t0, [[rnd.uniform(-5, 5) for _ in range(3)] for _ in pl]).at)
                sp_o = spark_objs(FX, 28); FXU.append(spark_run(sp_o, (c[0], c[1], .4), t0, rnd, up=True))
                lt = L.lamp(LT, 'Hit glow', 'POINT', (c[0], c[1], 1.2), (0, 0, 0), (1, .62, .3), 0); FXU.append(flash(lt, t0, 2600))
            dr = drop_objs(FX, 90 if big else 60); FXU.append(Particles(dr, [(c[0]+rnd.gauss(0, .3), c[1]+rnd.gauss(0, .3), .3) for _ in dr], burst_dirs(rnd, len(dr), (.8, 1.4), (6, 15)), t0, [[0, 0, 0]]*len(dr), land=False, stretch=True).at)
        elif e['kind'] == 'clash':
            a, b = verts(K['Blade edge'])[::3], verts(D['Blade edge'])[::3]
            dd = ((a[:, None, :]-b[None, :, :])**2).sum(-1); i, j = np.unravel_index(dd.argmin(), dd.shape); c = (a[i]+b[j])/2; print('clash', t0, c.round(2), 'gap', round(math.sqrt(dd.min()), 2))
            sp_o = spark_objs(FX, 34); FXU.append(spark_run(sp_o, tuple(c), t0, rnd))
            lt = L.lamp(LT, 'Clash glow', 'POINT', tuple(c), (0, 0, 0), (1, .6, .3), 0); FXU.append(flash(lt, t0, 1400))
        elif e['kind'] == 'gouge':
            x0 = s['K'](t0)['pos'][0]; x1 = s['K'](e['t1'])['pos'][0]; Lg = x0-x1; y0 = s['K'](t0)['pos'][1]
            import bmesh; bm = bmesh.new()
            for yy in (-.55, .55):
                for i in range(24):
                    a, b = -Lg*i/24, -Lg*(i+1)/24; w = .16*(1-.5*i/24); j = .03*math.sin(i*2.3)
                    bm.faces.new([bm.verts.new(v) for v in ((a, yy-w/2+j, .008), (a, yy+w/2+j, .008), (b, yy+w/2+j, .008), (b, yy-w/2+j, .008))])
            me = bpy.data.meshes.new('Gouge'); bm.to_mesh(me); bm.free(); go = L.obj('Gouge', me, FX, bpy.data.materials.get('Crack') or L.mat('Crack', (.20, .24, .29), .8, trans=.5, ior=1.31)); go.location = (x0, y0, 0)
            def gouge_at(t, go=go, x0=x0, Lg=Lg, t0=t0, who=e['who']):
                p_ = s['K'](t) if who == 'K' else s['D'](t); k = (x0-p_['pos'][0])/Lg; go.hide_render = t < t0; go.scale = (max(.001, min(1, k)), 1, 1)
            FXU.append(gouge_at)
            dr = drop_objs(FX, 70); FXU.append(Particles(dr, [(x0-rnd.uniform(0, Lg), y0+rnd.choice((-.55, .55)), .1) for _ in dr], burst_dirs(rnd, len(dr), (.2, .8), (2, 6)), t0, [[0, 0, 0]]*len(dr), land=False, stretch=True).at)
        elif e['kind'] == 'spray':
            dr = drop_objs(FX, 40); FXU.append(Particles(dr, [(e['at'][0]+rnd.gauss(0, .6), e['at'][1]+rnd.gauss(0, .6), .1) for _ in dr], burst_dirs(rnd, len(dr), (.3, .9), (3, 7)), t0, [[0, 0, 0]]*len(dr), land=False, stretch=True).at)
        elif e['kind'] == 'drops':
            dr = drop_objs(FX, e.get('n', 80)); FXU.append(Particles(dr, [(e['at'][0]+rnd.gauss(0, .8), e['at'][1]+rnd.gauss(0, .8), e['at'][2]) for _ in dr], burst_dirs(rnd, len(dr), (.5, 1.4), (3, 9)), t0, [[0, 0, 0]]*len(dr), land=False, stretch=True).at)
        elif e['kind'] == 'crown':
            cr = L.crown(FX, e['at'][0], e['at'][1], hr*.9, 1.0); cr.hide_render = True
            def crown_at(t, cr=cr, t0=t0, h=e['h'], life=e['life']):
                u = (t-t0)/life; cr.hide_render = not (0 <= u < 1); k = math.sin(math.pi*min(1, max(0, u)))**.6; cr.scale = (1+.25*u, 1+.25*u, max(.01, h*k))
            FXU.append(crown_at)
        elif e['kind'] == 'pour':
            dr = drop_objs(FX, 140); off = [(rnd.gauss(0, 1.2), rnd.gauss(0, 1.0), rnd.uniform(0, 7)) for _ in dr]
            def pour_at(t, dr=dr, off=off, t0=t0):
                hd = D['Torso'].matrix_world.translation
                for o, (ox, oy, ph) in zip(dr, off):
                    z = hd.z + 2.6 - ((t-t0)*9 + ph) % 7.5
                    o.hide_render = t < t0 or z < -.2; o.location = (hd.x+ox, hd.y+oy, z); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(Vector((0, 0, -1)))
            FXU.append(pour_at)
    # ---- light: one moon; its mirror image lights the reflection
    RL = bpy.data.collections.new('Real receivers'); ML = bpy.data.collections.new('Mirror receivers')
    dset = {o.name for o in DC.objects}
    for o in scn.objects:
        if o.type == 'MESH' and o.name not in dset: RL.objects.link(o)
    BL = bpy.data.collections.new('Body receivers')                       # the studio lamps light the bodies and the flying ice only: no square lamp glare on the lake
    keep_ = {o.name for o in SET.objects}
    for o in RL.objects:
        if o.name not in keep_: BL.objects.link(o)
    def link_d(mode):
        for o in DC.objects:
            if o.type != 'MESH': continue
            want, other = (ML, RL) if mode == 'below' else (RL, ML)
            if o.name not in want.objects: want.objects.link(o)
            if (o.name in BL.objects) != (mode != 'below'): (BL.objects.link if mode != 'below' else BL.objects.unlink)(o)
            if o.name in other.objects: other.objects.unlink(o)
            o.visible_glossy = o.visible_diffuse = mode != 'below'
        for o in KC.objects:
            if o.type == 'MESH': o.visible_glossy = mode != 'below'          # under the ice the double IS his reflection: no second, true one
    cam0 = s['cam'][0]; cl, ct = Vector(cam0[1]), Vector(cam0[2]); side = cl-ct; side.z = 0; side = side.normalized()
    mir = 'below' in dmodes
    def both(name, kind, loc, to, col, e, size=1.):
        L.lamp(LT, name, kind, loc, to, col, e, size, recv=RL if kind == 'SUN' else BL)
        if mir: L.lamp(LT, name+' mirror', kind, (loc[0], loc[1], -loc[2]), (to[0], to[1], -to[2]), col, e*(1. if kind == 'SUN' else 1.7), size, recv=ML)     # seen through ice: a little more light
    both('Moon', 'SUN', tuple(L.MOON*200), (0, 0, 0), (.74, .84, 1.), 4.6)
    both('Fill', 'AREA', tuple(ct+side*16+Vector((0, 0, 10))), tuple(ct+Vector((0, 0, 3))), (.62, .74, 1.), 3000, 14)
    both('Kick', 'AREA', tuple(ct-side*20+Vector((-4, 0, 5))), tuple(ct+Vector((0, 0, 3))), (.55, .66, 1.), 6500, 8)
    # ---- camera, render settings
    cd = bpy.data.cameras.new('Cam'); cam = bpy.data.objects.new('Cam', cd); scn.collection.objects.link(cam); scn.camera = cam
    cd.sensor_fit = 'AUTO'; cd.clip_start = .1; cd.clip_end = 20000; cd.dof.use_dof = True; cd.dof.aperture_fstop = 2.8
    r = scn.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = 1080, 1920; r.resolution_percentage = int(100*SC); r.use_persistent_data = True
    c = scn.cycles; c.device = 'CPU'; c.denoiser = 'OPENIMAGEDENOISE'
    if GPU:
        pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = GPU; pr.get_devices()
        for d_ in pr.devices: d_.use = d_.type != 'CPU'
        c.device = 'GPU'; c.denoiser = 'OPTIX' if GPU == 'OPTIX' else 'OPENIMAGEDENOISE'
    c.use_denoising = True; c.samples = SA; c.max_bounces = 8; c.transparent_max_bounces = 32; c.transmission_bounces = 8; c.sample_clamp_indirect = 4
    c.use_adaptive_sampling = True; c.adaptive_threshold = .03
    scn.view_settings.view_transform = 'AgX'; scn.view_settings.look = 'AgX - Medium High Contrast'; scn.view_settings.exposure = 1.2
    r.image_settings.file_format = 'PNG'; r.image_settings.color_depth = '8'; r.dither_intensity = 1.
    rs = random.Random(n)
    for f, t in times:
        dst = OUT/(f'shot_{n:02}.png' if still else f'{n:02}_{f:03}.png')
        if SKIP and dst.exists(): continue
        def everything(t):
            pk, pd, mode = set_t(t)
            for u in FXU: u(t)
            v = glide(s['cam'], t); loc, tgt, lens, roll = Vector(v[:3]), Vector(v[3:6]), v[6], v[7]
            if 'shake' in s:
                t0, a = s['shake']; u = t-t0
                if u > 0: k = a*math.exp(-u*7); loc += Vector((math.sin(u*71)*.35, math.sin(u*53+1)*.2, math.sin(u*89+2)*.3))*k; tgt += Vector((math.sin(u*61+3)*.25, 0, math.sin(u*47)*.25))*k
            cam.location = loc; e_ = (tgt-loc).to_track_quat('-Z', 'Y').to_euler(); e_.rotate_axis('Z', math.radians(roll)); cam.rotation_euler = e_; cd.lens = lens
            wt = bpy.data.materials.get('Lake water')
            if wt: wt.node_tree.nodes['Rings'].inputs['Phase Offset'].default_value = -9.*(t+s['t0'])       # rings run outwards
            return pk, pd, mode, loc
        MOV = [cam]+[o for R, J in ((K, JK), (D, JD)) for o in [R[n_] for n_ in L.JOINTS]+[j.low for j in J.values()]]+[o for o in FX.objects if o.parent is None]
        fr = f+10; scn.frame_set(fr); A_ = C_ = None
        if BLUR: everything(max(0., t-1/SH.FPS)); A_ = snap(MOV); everything(t+1/SH.FPS); C_ = snap(MOV)
        pk, pd, mode, loc = everything(t); link_d(mode); keyed = key_blur(MOV, fr, A_, snap(MOV), C_) if BLUR else []
        r.use_motion_blur = BLUR; r.motion_blur_shutter = .36
        bpy.context.view_layer.update()
        hd = (K['Head'] if pk else D['Head']).matrix_world.translation; cd.dof.focus_distance = s.get('focus') or (hd-loc).length
        r.filepath = str(dst); bpy.ops.render.render(write_still=True); print('DONE', n, f, flush=True)
        for o in keyed: o.animation_data_clear()


def snap(objs):
    """where everything is right now: (location, rotation, scale, hidden)"""
    return [(o.location.copy(), (o.rotation_quaternion if o.rotation_mode == 'QUATERNION' else o.rotation_euler).copy(), o.scale.copy(), o.hide_render) for o in objs]


def key_blur(objs, f, A, B, C):
    """keys on f-1, f, f+1 so Cycles can blur the move. A thing that appears, vanishes, wraps or flips keeps still instead of streaking."""
    out = []
    for o, a, b, c in zip(objs, A, B, C):
        if b[3]: continue
        fix = lambda q: b if q[3] or (q[0]-b[0]).length > 2.5 or q[2].z*b[2].z < 0 else q
        a, c = fix(a), fix(c); quat = o.rotation_mode == 'QUATERNION'; path = 'rotation_quaternion' if quat else 'rotation_euler'
        if all((x[0]-b[0]).length < 1e-5 and (x[2]-b[2]).length < 1e-5 and sum(abs(p-q) for p, q in zip(x[1], b[1])) < 1e-5 for x in (a, c)): continue
        for k, q in ((f-1, a), (f+1, c), (f, b)):
            rot = q[1].copy()
            if quat and rot.dot(b[1]) < 0: rot.negate()
            o.location = q[0]; setattr(o, path, rot); o.scale = q[2]
            for pth in ('location', path, 'scale'): o.keyframe_insert(pth, frame=k)
        out.append(o)
    return out


def drop_objs(c, k):
    m = bpy.data.materials.get('Water drop') or L.mat('Water drop', (.85, .92, 1.), .03, trans=1., ior=1.33)
    me = bpy.data.meshes.get('DropMesh')
    if not me:
        import bmesh; bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=8, v_segments=5, radius=1.); me = bpy.data.meshes.new('DropMesh'); bm.to_mesh(me); bm.free(); me.materials.append(m)
    rnd = random.Random(k); out = []
    for i in range(k):
        o = bpy.data.objects.new('Drop', me); c.objects.link(o); s_ = rnd.uniform(.014, .045); o.scale = (s_, s_, s_*rnd.uniform(3, 7)); out.append(o)
    return out


def spark_objs(c, k):
    m = bpy.data.materials.get('Spark') or L.mat('Spark', (1, .7, .35), .5, emit=(1., .62, .28), es=10.)
    me = bpy.data.meshes.get('SparkMesh')
    if not me:
        import bmesh; bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=5, radius1=.014, radius2=.014, depth=1.); me = bpy.data.meshes.new('SparkMesh'); bm.to_mesh(me); bm.free(); me.materials.append(m)
    out = []
    for i in range(k): o = bpy.data.objects.new('Spark', me); c.objects.link(o); L.camonly(o); o.visible_glossy = True; out.append(o)
    return out


def spark_run(objs, c, t0, rnd, up=False):
    D = [Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), abs(rnd.gauss(.6, 1)) if up else rnd.gauss(.3, 1))).normalized()*rnd.uniform(8, 22) for _ in objs]; life = [rnd.uniform(.15, .45) for _ in objs]
    def at(t):
        u = t-t0
        for o, d, lf in zip(objs, D, life):
            on = 0 <= u < lf; o.hide_render = not on
            if not on: continue
            p = Vector(c) + d*u + Vector((0, 0, -.5*G*u*u)); vel = d + Vector((0, 0, -G*u)); o.location = p - vel.normalized()*min(1.4, vel.length*.05)*.5
            o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(vel); o.scale = (1, 1, min(1.4, vel.length*.05)*(1-u/lf)+.05)
    return at


def flash(lt, t0, e):
    def at(t): u = t-t0; lt.data.energy = e*math.exp(-u*10) if u >= 0 else 0
    return at


for w in WANT:
    if w.startswith('still:'):
        n = int(w.split(':')[1]); run(n, [(0, SH.S[n]['key'])], still=True); continue
    p = w.split(':'); n = int(p[0]); step = int(p[1]) if len(p) > 1 else 1; tot = round(SH.S[n]['dur']*SH.FPS)
    lo, hi = (int(p[2]), min(tot, int(p[3]))) if len(p) > 3 else (0, tot)
    run(n, [(f, f/SH.FPS) for f in range(lo, hi, step)])
