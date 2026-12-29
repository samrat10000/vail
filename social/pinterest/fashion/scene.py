"""Fashion card renders. blender -b --factory-startup --python scene.py -- OUT SCALE SAMPLES 38 A B C [bust|full]
Veil.glb stays as shipped. Every fashion piece is a separate object hung on his joints: A none, B street, C full look.
Env CROP=x0,y0,x1,y1 (0..1 from the top left) renders one window for detail checks."""
import sys, os
from pathlib import Path
FH = Path(__file__).resolve().parent; FIGURE = FH.parent/'figure/scene.py'
_a = sys.argv[sys.argv.index('--')+1:]; LOOKS = [x for x in _a[4:] if len(x) == 1]; VIEWS = [x for x in _a[4:] if len(x) > 1] or ['full', 'bust']
sys.argv = sys.argv[:sys.argv.index('--')+1]+_a[:4]; __file__ = str(FIGURE); sys.path.insert(0, str(FIGURE.parent))
exec(compile(FIGURE.read_text(encoding='utf8').split('\nbpy.context.preferences.edit.keyframe')[0], 'figure', 'exec'))
statue_materials()
def simple(name, c, ro, metal=0, bump=0, sc=30, coat=0):
    k = N(name); k.co = k.n('NewGeometry').outputs['Position']; B = k.b.inputs; B['Metallic'].default_value = metal; B['Coat Weight'].default_value = coat; f = k.noise(sc, 6, rough=.7); g = k.noise(3, 6)
    k.l(k.mix(k.ramp(g, .3, .7), tuple(q*.72 for q in c), c), B['Base Color']); k.l(k.math('ADD', ro, k.math('MULTIPLY', f, .14)), B['Roughness'])
    if bump: k.l(k.bump(f, bump, .01), B['Normal'])
    M[name] = k.m
def metal(name, hi, lo, ro, engrave=0):
    """polished silver with hairline scratches and black oxide in the recesses"""
    k = N(name); k.co = k.n('TexCoord').outputs['Object'] if engrave else k.n('NewGeometry').outputs['Position']; B = k.b.inputs; B['Metallic'].default_value = 1
    g = k.noise(5, 7, rough=.7); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (9, 9, 160); mp.inputs['Rotation'].default_value = (.5, .4, .3); k.l(k.co, mp.inputs[0]); sc = k.noise(1, 5, mp.outputs[0], .75)
    ao = k.n('AmbientOcclusion', samples=8); ao.inputs['Distance'].default_value = .035; oc = k.ramp(ao.outputs['AO'], .35, .85); c = k.mix(oc, lo, hi); c = k.mix(k.math('MULTIPLY', k.ramp(g, .55, .72), .45), c, tuple(q*.45 for q in hi)); nr = k.bump(sc, .10, .004)
    if engrave:                                                              # hand-cut scrollwork
        w = k.n('TexWave', wave_type='RINGS', rings_direction='SPHERICAL'); w.inputs['Scale'].default_value = 7; w.inputs['Distortion'].default_value = 9; w.inputs['Detail'].default_value = 1; w.inputs['Detail Scale'].default_value = 2.2; k.l(k.co, w.inputs['Vector']); cutt = k.ramp(w.outputs['Fac'], .30, .12); c = k.mix(k.math('MULTIPLY', cutt, .85), c, lo); nr = k.bump(k.math('SUBTRACT', 1., cutt), .9, .012, nr)
    k.l(c, B['Base Color']); k.l(k.math('ADD', ro, k.math('MULTIPLY', g, .16)), B['Roughness']); k.l(nr, B['Normal']); M[name] = k.m
metal('chrome', (.70, .70, .72), (.03, .03, .034), .07); metal('forged', (.60, .60, .63), (.02, .02, .024), .13); metal('brushed', (.62, .62, .64), (.05, .05, .055), .34); simple('charm', (.62, .62, .64), .38, .45, .1, 20); metal('engraved', (.70, .70, .72), (.012, .012, .014), .12, 1)
def hide():
    k = N('leather'); k.co = k.n('NewGeometry').outputs['Position']; B = k.b.inputs
    v = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = 62; wv = k.n('VectorMath', operation='ADD'); nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 26; k.l(k.co, nn.inputs[0]); sc = k.n('VectorMath', operation='SCALE'); sc.inputs['Scale'].default_value = .022; k.l(nn.outputs['Color'], sc.inputs[0]); k.l(k.co, wv.inputs[0]); k.l(sc.outputs[0], wv.inputs[1]); k.l(wv.outputs[0], v.inputs['Vector'])
    grain = k.ramp(v.outputs['Distance'], 0, .16); cr = k.noise(7, 9, rough=.75); wear = k.math('MULTIPLY', k.edge(.022), k.ramp(k.noise(19, 7, rough=.7), .38, .58)); c = k.mix(k.ramp(cr, .35, .7), (.010, .010, .011), (.034, .033, .034)); c = k.mix(k.math('MULTIPLY', wear, .8), c, (.23, .22, .21))
    k.l(c, B['Base Color']); k.l(k.math('ADD', .30, k.math('MULTIPLY', cr, .30)), B['Roughness']); B['Specular IOR Level'].default_value = .6; k.l(k.bump(grain, .45, .006, k.bump(cr, .45, .035)), B['Normal']); M['leather'] = k.m
hide(); simple('lens', (.004, .004, .006), .015, 0, 0, 5, 1); simple('waxed', (.46, .455, .44), .6, 0, .3, 90); simple('blackthread', (.02, .02, .021), .7, 0, .3, 90); simple('enamel', (.008, .008, .009), .12, 0, 0, 5, 1)
def fibre(name, c, ro=.5):
    k = N(name); hi = k.n('HairInfo') if 0 else None; k.co = k.n('NewGeometry').outputs['Position']; g = k.noise(9, 3); k.l(k.mix(k.ramp(g, .3, .7), tuple(q*.75 for q in c), c), k.b.inputs['Base Color']); k.b.inputs['Roughness'].default_value = ro; M[name] = k.m
fibre('strand', (.66, .66, .68), .45); fibre('lint', (.20, .20, .20), .9); fibre('frayw', (.74, .73, .70), .9)
def cloth(nm, ro, warps, wefts, twill):
    """printed cloth with a real thread count, taken from the UVs"""
    k = N('p'+nm); t = k.n('TexImage', image=bpy.data.images.load(str(FH/f'tex/{nm}.png'))); t.image.colorspace_settings.name = 'sRGB'; u = k.n('UVMap'); k.l(u.outputs[0], t.inputs[0]); sp = k.n('SeparateXYZ'); k.l(u.outputs[0], sp.inputs[0]); B = k.b.inputs; k.co = k.n('NewGeometry').outputs['Position']
    sn = lambda a: k.math('ADD', k.math('MULTIPLY', k.math('SINE', a), .5), .5); U, V_ = k.math('MULTIPLY', sp.outputs[0], warps*2*pi), k.math('MULTIPLY', sp.outputs[1], wefts*2*pi)
    weave = sn(k.math('ADD', U, V_)) if twill else k.math('MAXIMUM', k.math('MULTIPLY', sn(U), sn(k.math('MULTIPLY', V_, .5))), k.math('MULTIPLY', sn(V_), sn(k.math('MULTIPLY', U, .5))))
    slub = k.noise(70, 5, rough=.7); ao = k.n('AmbientOcclusion', samples=8); ao.inputs['Distance'].default_value = .16; dirt = k.ramp(ao.outputs['AO'], .25, .95)
    x = k.n('Mix', data_type='RGBA', blend_type='MULTIPLY'); x.inputs[0].default_value = 1; k.l(t.outputs[0], x.inputs[6]); k.l(k.mix(dirt, (.34, .34, .34), k.mix(k.math('MULTIPLY', weave, .5), (1, 1, 1), (.72, .72, .72))), x.inputs[7]); c = x.outputs[2]
    if twill: c = k.mix(k.math('MULTIPLY', k.math('MULTIPLY', k.edge(.05), k.ramp(k.noise(6, 8, rough=.7), .40, .6)), .55), c, (.42, .42, .43))      # faded on the raised folds
    k.l(c, B['Base Color']); B['Roughness'].default_value = ro; B['Sheen Weight'].default_value = .12; k.l(k.bump(weave, .45, .005, k.bump(slub, .30, .010, k.bump(k.noise(5, 8, rough=.65), .35, .05))), B['Normal']); M['p'+nm] = k.m
for a in 'LR': cloth('sleeve_'+a, .82, 420, 78, 0); cloth('denim_'+a, .62, 330, 150, 1)
k = N('pearlmoon'); t = k.n('TexImage', image=bpy.data.images.load(str(FIGURE.parent/'tex/moon_color.png')), projection='SPHERE'); k.l(k.n('TexCoord').outputs['Object'], t.inputs[0]); cv = k.mix(k.ramp(t.outputs[0], .2, .8), (.10, .10, .11), (.85, .85, .87)); k.l(cv, k.b.inputs['Base Color']); k.b.inputs['Roughness'].default_value = .35; k.b.inputs['Coat Weight'].default_value = .6; M['pearlmoon'] = k.m

def links(path, size, parent, name='Links'):
    chainrun(path, size, name); o = [x for x in bpy.data.objects if x.name.startswith(name) and x.parent is None and x.type == 'MESH' and not x.get('done')]
    for x in o: x['done'] = 1; x.parent = parent; x.pass_index = 1; x.data.materials.clear(); x.data.materials.append(M['forged'])
def swag(a, b, sag, size, parent, y=None):
    t = np.linspace(0, 1, 120)[:, None]; a, b = np.array(a, float), np.array(b, float); links(a+(b-a)*t+np.array([0, 0, -sag])*4*t*(1-t)+np.array([0, -.06, 0])*np.sin(t*pi), size, parent)
def shell(name, prof, mat, parent, hx=None, n=360, uv=False, warp=None, keep=None):
    """rounded-square sleeve: prof = (offset, z) rows from the outside top, right round to the inside"""
    v = []
    for o, z in prof:
        for i in range(n):
            x, y = rr(i/n, hx[0]+o, hx[1]+o, 11.); p = Vector((x, y, z)); v.append(warp(p, i/n) if warp else p)
    f = [((j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n, j*n+i) for j in range(len(prof)-1) for i in range(n)]; zz = [z for _, z in prof]
    if uv:                                                                    # keep = function that says which faces survive (rips)
        J_, I_ = np.meshgrid(np.arange(len(prof)-1), np.arange(n), indexing='ij'); z1, z0 = max(zz), min(zz); vz = (np.array(zz)-z0)/(z1-z0)
        gu = []                                                               # true distance across each face, so printed circles stay round
        for i in range(n+1): x, y = rr(i/n, 1, 1, 11.); fc = int(i/n*4+.5); gu.append((fc+.5*max(-1, min(1, (y, -x, -y, x)[fc % 4]/.939)))/4)
        gu = np.array(gu)
        q = np.stack([np.stack([gu[I_+a]+.125, vz[J_+b]], -1) for a, b in ((0, 1), (1, 1), (1, 0), (0, 0))], 2).reshape(-1, 4, 2); q[..., 0] -= np.floor(q[..., 0].min(1))[:, None]
        if keep is not None: ok = [keep(v[a[0]]) for a in f]; f = [a for a, b in zip(f, ok) if b]; q = q[np.array(ok)]
    ob = mesh(name, v, f, mat, parent)
    if uv: ob.data.uv_layers.new().data.foreach_set('uv', q.ravel())
    return ob
def cones(P, r, h, mat, parent, seg=20, rnd=True):
    v, f = [], []
    for c, d in P:
        c, d = Vector(c), Vector(d).normalized(); a = d.orthogonal().normalized(); b = d.cross(a); k = len(v); rows = ((0, 1.15), (.10, 1.12), (.12, .92), (.5, .52), (.93, .10)) if rnd else ((0, 1), (.35, .82), (.8, .35))
        for z, w in rows: v += [c+d*h*z+(a*cos(2*pi*i/seg)+b*sin(2*pi*i/seg))*r*w for i in range(seg)]
        v.append(c+d*h); m = len(rows); f += [(k+j*seg+i, k+j*seg+(i+1) % seg, k+(j+1)*seg+(i+1) % seg, k+(j+1)*seg+i) for j in range(m-1) for i in range(seg)]+[(k+(m-1)*seg+i, k+(m-1)*seg+(i+1) % seg, k+m*seg) for i in range(seg)]
    return mesh('Studs', v, f, mat, parent)
def strap(z0, h, th=.035): return [(0, z0+h), (th*.7, z0+h), (th, z0+h-.012), (th, z0+.012), (th*.7, z0), (0, z0)]

def stitch(parent, path, step=.034, r=.0042, mat='waxed', name='Stitches'):
    """saddle stitch along a path: short thread that dives into the cloth at both ends"""
    P = np.array([tuple(p) for p in path]); ds = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = max(2, int(ds[-1]/step)); at_ = lambda s: Vector([np.interp(s, ds, P[:, i]) for i in range(3)]); L = []
    for i in range(n): a = (i+.14)*ds[-1]/n; b = (i+.86)*ds[-1]/n; L.append([at_(a+(b-a)*t) for t in (0, .15, .5, .85, 1)])
    d = bpy.data.curves.new(name, 'CURVE'); d.dimensions = '3D'; d.bevel_depth = r; d.bevel_resolution = 2; d.use_fill_caps = True
    for l in L:
        s = d.splines.new('POLY'); s.points.add(4)
        for i, p in enumerate(l): s.points[i].co = (*p, 1); s.points[i].radius = (.35, .9, 1.1, .9, .35)[i]
    o = bpy.data.objects.new(name, d); COL.objects.link(o); o.parent = parent; o.pass_index = 1; d.materials.append(M[mat]); return o
def ringpath(z, hx, hy, warp=None, n=720, a=0, b=1):
    P = [Vector((*rr(a+(b-a)*i/n, hx, hy, 11.), z)) for i in range(n+1)]; return [warp(p, 0) for p in P] if warp else P
def ball(parent, P, r, mat='chrome', flat=1.):
    """domed rivets / beading at points"""
    import bmesh; bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=8, radius=1); v0 = [x.co.copy() for x in bm.verts]; f0 = [[x.index for x in q.verts] for q in bm.faces]; bm.free(); v, f = [], []
    for p in P: k_ = len(v); v += [Vector(p)+Vector((c.x*r, c.y*r*flat, c.z*r)) for c in v0]; f += [[k_+i for i in q] for q in f0]
    return mesh('Beads', v, f, mat, parent)
def dring(parent, loc, r=.055, w=.011, rot=(0, 0, 0)):
    e = empty('D', loc, parent); e.rotation_euler = rot; yarn('Ring', [[Vector((r*sin(t), 0, r*cos(t))) for t in np.linspace(0, 2*pi, 41)]], w, 'chrome', e); return e
def clip(parent, loc, s=.075, rot=0):
    """swivel snap hook: eye, barrel, hook and sprung gate"""
    e = empty('Clip', loc, parent); e.rotation_euler = (0, rot, 0); e.scale = (s,)*3
    yarn('Eye', [[Vector((.42*sin(t), 0, .42*cos(t)+1.05)) for t in np.linspace(0, 2*pi, 33)]], .13, 'chrome', e); cones([((0, 0, .75), (0, 0, -1))], .24, .55, 'chrome', e, 20, False)
    yarn('Hook', [[Vector((x, 0, z)) for x, z in ((0, .35), (.34, .12), (.46, -.35), (.36, -.85), (0, -1.10), (-.34, -.90), (-.42, -.55))]], .15, 'chrome', e); yarn('Gate', [[Vector((-.42, 0, -.55)), Vector((-.30, 0, -.05)), Vector((-.05, 0, .30))]], .09, 'chrome', e); ball(e, [(-.20, -.12, .12)], .09)
def fray(parent, roots, ln, r=.0022, mat='frayw', down=(0, 0, -1), seed=1, curl=.5):
    q = random.Random(seed); L = []
    for p in roots:
        p = Vector(p); d = (Vector(down)+Vector((q.gauss(0, .35), q.gauss(0, .3), q.gauss(0, .2)))).normalized(); l = ln*q.uniform(.3, 1.25); P = [p]
        for _ in range(6): d = (d+Vector((q.gauss(0, curl*.4), q.gauss(0, curl*.3), q.gauss(0, curl*.25)))).normalized(); P.append(P[-1]+d*l/6)
        L.append(P)
    return yarn('Fray', L, r, mat, parent, True)

def glasses(J):
    g = empty('Shades', (0, -.79, 1.25), J['Head']); g.rotation_euler = (radians(-14), 0, 0); wrap = lambda x: .42*x*x
    for s in (-1, 1):
        out = []
        for t in np.linspace(0, 2*pi, 73):
            c, d = cos(t), sin(t); x = .335+.285*np.sign(c)*abs(c)**.72; z = .135*np.sign(d)*abs(d)**.80*(1-.22*c)+.085*(x-.33)/.3; out.append((x, z))
        yarn('Rim', [[Vector((s*x, wrap(x), z)) for x, z in out]], .030, 'chrome', g); yarn('RimIn', [[Vector((s*(.335+(x-.335)*.93), wrap(x)-.022, z*.92)) for x, z in out]], .014, 'chrome', g)
        v, f = [], []                                                       # domed dark lens
        for j in range(9):
            for x, z in out[:-1]: q = 1-j/9; X = .335+(x-.335)*q; v.append((s*X, wrap(X)-.035*(1-q*q), z*q+.0*j))
        v.append((s*.335, wrap(.335)-.035, 0)); n = 72; f = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(8) for i in range(n)]+[(8*n+i, 8*n+(i+1) % n, 9*n) for i in range(n)]; mesh('Lens', v, f, 'lens', g)
        P = [Vector((s*.60, wrap(.60), .09)), Vector((s*.70, .26, .10)), Vector((s*.745, .45, .09)), Vector((s*.75, .95, .03))]                      # temple, broad at the hinge
        d = yarn('Temple', [[P[0].lerp(P[1], t) for t in np.linspace(0, 1, 6)]+[P[1].lerp(P[2], t) for t in np.linspace(.2, 1, 5)]+[P[2].lerp(P[3], t) for t in np.linspace(.1, 1, 10)]], .052, 'chrome', g, True)
        crescent(g, (s*.700, .20, .10), .034); ball(g, [(s*.625, wrap(.62)-.035, .135), (s*.625, wrap(.62)-.035, .06)], .012); yarn('Pad', [[Vector((s*.085, .05, -.03)), Vector((s*.10, .10, -.10))]], .022, 'chrome', g)
        for j in range(5): yarn('Groove', [[Vector((s*(.655+.012*j), wrap(.63)+.02+.045*j, .10+.058*cos(t))) + Vector((s*.058*abs(sin(t)), 0, 0)) for t in np.linspace(0, pi, 9)]], .0045, 'enamel', g)
    yarn('Bridge', [[Vector((x, wrap(x)-.012, .045-.5*x*x)) for x in np.linspace(-.075, .075, 9)]], .030, 'chrome', g)

def belt(J, z, tilt, big):
    T = J['Torso']; w = lambda p, t: p+Vector((0, 0, tilt*p.x+.006*sin(p.x*9))); shell('Belt', strap(z, .22, .05), 'leather', T, (1.035, .54), warp=w); P = []
    for q in (.022, .198): stitch(T, ringpath(z+q, 1.087, .592, w), .030, .0040)
    for i in range(72):
        x, y = rr(i/72, 1.085, .59, 11.)
        if y < 0 and abs(x-big) < .30: continue
        d = Vector((abs(x/1.085)**10*np.sign(x), abs(y/.59)**10*np.sign(y), 0))
        for q in (.072, .148): P.append(((x, y, z+q+tilt*x), d))
    cones(P, .026, .050, 'chrome', T, 4, False)
    if big > 2: return
    e = empty('Buckle', (big, -.632, z+.11+tilt*big), T); a, b = .235, .185; se = lambda k_, t, y=0: Vector((a*k_*np.sign(cos(t))*abs(cos(t))**.42, y, b*k_*np.sign(sin(t))*abs(sin(t))**.42)); TT = np.linspace(0, 2*pi, 129)[:-1]; v = []
    for k_, y in ((1., .02), (1., -.012), (.97, -.026), (.72, -.026), (.69, -.012), (.69, .02)): v += [se(k_, t, y) for t in TT]
    mesh('Plate', v, [(j*128+i, j*128+(i+1) % 128, (j+1)*128+(i+1) % 128, (j+1)*128+i) for j in range(5) for i in range(128)], 'engraved', e)
    ball(e, [se(.965, t, -.028) for t in np.linspace(0, 2*pi, 73)[:-1]], .0085); ball(e, [se(.735, t, -.028) for t in np.linspace(0, 2*pi, 57)[:-1]], .0065)
    yarn('Prong', [[Vector((-.21, -.030, 0)), Vector((-.1, -.055, 0)), Vector((.05, -.058, 0)), Vector((.20, -.036, 0))]], .019, 'chrome', e); crescent(e, (-.0, -.066, 0), .055); ball(e, [(x, -.034, z_) for x in (-.2, .2) for z_ in (-.15, .15)], .017, flat=.7)
    for x in (-.40, .40, -.88):                                               # keepers and an eyelet row
        shell('Keeper', strap(z-.012+tilt*(big+x), .244, .016), 'leather', empty('K', (big+x, -.60, 0), T), (.036, .014)); stitch(T, [Vector((big+x-.026, -.632, z+.02+tilt*(big+x))), Vector((big+x-.026, -.632, z+.20+tilt*(big+x)))], .026, .0032)
def crescent(parent, loc, R=.17):
    v, f = [], []; n = 48                                                       # a hooked moon, bevelled
    for i in range(n+1):
        t = i/n; a = radians(-140+280*t)+pi; w = R*.36*sin(pi*t)**.8+.004; c = Vector((cos(a)*R, 0, sin(a)*R)); d = Vector((cos(a), 0, sin(a)))
        v += [c+d*w*.2, c-d*w*.4+Vector((0, -.035*sin(pi*t)-.004, 0)), c-d*w, c-d*w*.4+Vector((0, .035*sin(pi*t)+.004, 0))]
    f = [(4*i+j, 4*i+(j+1) % 4, 4*i+4+(j+1) % 4, 4*i+4+j) for i in range(n) for j in range(4)]; o = mesh('Crescent', v, f, 'charm', parent, False); o.location = loc
def moonball(parent, loc, r=.20):
    import bmesh; bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=32, radius=1); m = bpy.data.meshes.new('Moon charm'); bm.to_mesh(m); bm.free(); m.polygons.foreach_set('use_smooth', [True]*len(m.polygons)); o = obj('Moon charm', m, 'pearlmoon', parent); o.scale = (r,)*3; o.location = loc
    cones([(Vector(loc)+Vector((0, 0, r*.92)), (0, 0, 1))], .05, .09, 'chrome', parent)
def tag(parent, loc, txt, w=.17, h=.27, rot=0):
    """stamped steel tag"""
    e = empty('Tag', loc, parent); e.rotation_euler = (0, rot, 0); TT = np.linspace(0, 2*pi, 65)[:-1]; v = []; se = lambda k_, y: [Vector((w/2*k_*np.sign(cos(t))*abs(cos(t))**.5, y, h/2*k_*np.sign(sin(t))*abs(sin(t))**.5)) for t in TT]
    for k_, y in ((.0, .012), (1., .012), (1., -.012), (.95, -.018), (.90, -.018), (.88, -.010), (0., -.010)): v += se(k_, y)
    mesh('TagPlate', v, [(j*64+i, j*64+(i+1) % 64, (j+1)*64+(i+1) % 64, (j+1)*64+i) for j in range(6) for i in range(64)], 'brushed', e)
    for i, (t, sz) in enumerate(txt):
        d = bpy.data.curves.new('T', 'FONT'); d.body = t; d.font = bpy.data.fonts.load('C:/Windows/Fonts/impact.ttf'); d.size = sz; d.align_x = d.align_y = 'CENTER'; d.extrude = .008; d.space_character = 1.1; o = bpy.data.objects.new('T', d); COL.objects.link(o); o.parent = e; o.location = (0, -.014, -.065*i); o.rotation_euler = (pi/2, 0, 0); o.pass_index = 1; d.materials.append(M['enamel'])
    dring(e, (0, 0, h/2+.015), .026, .007); return e
def neck(J):
    T = J['Torso']
    for w, d, s in ((.54, .92, .030), (.70, 1.04, .038), (.80, 1.50, .046)):          # run up behind the scarf, so no loose ends
        t = np.linspace(-1, 1, 260); links(np.stack([w*t, -.565-.05*(1-t**2)-.02*(s > .04), .74-d*(1-np.abs(t)**1.7)], 1), s, T)
    dring(T, (0, -.625, -.33), .036, .010); crescent(T, (0, -.650, -.48), .115); tag(T, (-.02, -.655, -.90) if 0 else (-.44, -.71, -.50), (('VEIL', .115),), .24, .20, .10); links([(-.42, -.64, -.29), (-.43, -.70, -.37)], .02, T)
def pouch(J):
    T = J['Torso']; e = empty('Pouch', (-.66, -.72, -1.32), T); prof = [(-.14, .30), (-.03, .30), (-.008, .29), (0, .265), (0, -.265), (-.008, -.29), (-.03, -.30), (-.14, -.30)]; sag = lambda p, t: p+Vector((0, -.018*cos(p.x*5)*cos(p.z*4), .006*sin(p.x*14)))
    shell('Bag', prof, 'leather', e, (.30, .15), warp=sag); mesh('Caps', [(-.17, -.02, .30), (.17, -.02, .30), (.17, .02, .30), (-.17, .02, .30)], [(0, 1, 2, 3)], 'leather', e)
    def flapz(x): return .02-.09*(1-(x/.31)**2)                               # shaped flap over the front
    v = []; nx = 48; rows = ((-.02, .315, 0), (-.13, .318, 0), (-.172, .30, 0), (-.180, .16, 0), (-.183, None, .0), (-.176, None, -.012), (-.160, None, -.012))
    for y, zt, dz in rows:
        for i in range(nx+1): x = -.312+.624*i/nx; v.append((x, y-.016*cos(x*5), (zt if zt is not None else flapz(x)+dz)))
    mesh('Flap', v, [(j*(nx+1)+i, (j+1)*(nx+1)+i, (j+1)*(nx+1)+i+1, j*(nx+1)+i+1) for j in range(6) for i in range(nx)], 'leather', e); X = np.linspace(-.29, .29, 50); yf = lambda x: -.187-.016*cos(x*5)
    stitch(e, [Vector((x, yf(x), flapz(x)+.026)) for x in X], .026, .0040); stitch(e, [Vector((x, yf(x)+.012, .275)) for x in X], .026, .0040)
    for s in (-1, 1): stitch(e, [Vector((s*.290, yf(.29), z)) for z in np.linspace(.05, .27, 8)], .026, .0040); stitch(e, [Vector((s*.275, -.160, z)) for z in np.linspace(-.26, -.02, 10)], .026, .0040)
    stitch(e, [Vector((x, -.160-.01*cos(x*5), -.262)) for x in X], .026, .0040)
    cones([((x, yf(x)+.004, .205), (0, -1, 0)) for x in np.linspace(-.24, .24, 13)], .015, .028, 'chrome', e, 4, False)
    Z = np.linspace(-.235, .235, 48); ball(e, [(x, yf(x)-.001, .118+(.006 if i % 2 else -.006)) for i, x in enumerate(Z)], .0068); yarn('Tape', [[Vector((x, yf(x)+.004, .118+dz)) for x in (-.25, 0, .25)] for dz in (-.02, .02)], .006, 'blackthread', e)   # zip teeth and pull
    ball(e, [(.12, yf(.12)-.012, .118)], .020); yarn('Pull', [[Vector((.12+.018*sin(t), yf(.12)-.026, .075+.036*cos(t))) for t in np.linspace(0, 2*pi, 25)]], .0055, 'chrome', e); links([(.12, -.225, .045), (.12, -.225, -.03)], .013, e); moonball(e, (.12, -.228, -.065), .030)
    ds = [(x, -.186, -.105) for x in (0,)]; o = mesh('Lock', [Vector((.075*cos(t)*k_, y, -.10+.075*sin(t)*k_)) for k_, y in ((1, -.155), (1, -.190), (.9, -.200), (0, -.200)) for t in np.linspace(0, 2*pi, 49)[:-1]], [(j*48+i, j*48+(i+1) % 48, (j+1)*48+(i+1) % 48, (j+1)*48+i) for j in range(3) for i in range(48)], 'engraved', e); crescent(e, (0, -.206, -.10), .038); ball(e, [(.068*cos(t), -.200, -.10+.068*sin(t)) for t in np.linspace(0, 2*pi, 25)[:-1]], .006)
    for s in (-1, 1):                                                       # metal corners
        mesh('Corner', [(s*.31, -.165, -.31), (s*.19, -.172, -.31), (s*.31, -.172, -.19), (s*.312, -.02, -.31), (s*.312, -.02, -.20)], [(0, 1, 2), (0, 2, 4, 3)], 'engraved', e, False); ball(e, [(s*.275, -.176, -.275)], .012)
        dring(e, (s*.2, -.03, .335), .04, .010); clip(e, (s*.2, -.03, .43), .055); links([(s*.2, -.02, .48), (s*.2, .02, .64)], .032, e); dring(T, (-.66+s*.2, -.655, -.70), .045, .011)
def pin(parent, loc, rot, s=.26):
    """safety pin"""
    e = empty('Pin', loc, parent); e.rotation_euler = rot; e.scale = (s,)*3; L = [Vector((-.5, 0, .07)), Vector((.45, 0, .08))]; C = [Vector((.5+.06*sin(t), -.01*t/3, .02+.06*cos(t))) for t in np.linspace(0, 4*pi, 40)]
    yarn('Wire', [L+C+[Vector((.45, -.03, -.05)), Vector((0, -.09, -.085)), Vector((-.48, -.02, -.04))]], .020, 'chrome', e); yarn('Cap', [[Vector((-.44, 0, -.05)), Vector((-.50, 0, .01)), Vector((-.50, 0, .03)), Vector((-.44, 0, .08))]], .060, 'chrome', e); ball(e, [(-.53, 0, .015)], .085)
def bolt_charm(parent, loc, s=.16):
    P = [(.1, 1), (-.45, -.05), (-.05, -.05), (-.25, -1), (.45, .25), (.05, .25), (.35, 1)]; v = [Vector((x*s, y, z*s)) for y in (-.014, .014) for x, z in P]; n = 7; mesh('Bolt', v, [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i, i+n, (i+1) % n+n, (i+1) % n) for i in range(n)], 'charm', empty('B', loc, parent), False); dring(parent, Vector(loc)+Vector((.03, 0, s+.02)), .024, .006)
def wear(V, look):
    J = V.J
    if look == 'A': return
    glasses(J); belt(J, -.84, -.05, .05); T = J['Torso']
    E = [((.40, -.63, -.86), (1.03, -.63, -.90), .40, .056), ((.34, -.64, -.86), (1.06, -.56, -.90), .66, .062), ((.46, -.64, -.86), (.98, -.63, -.88), .98, .040)]
    for a, b, sg, sz in E: swag(a, b, sg, sz, T); dring(T, a, .05, .012); dring(T, b, .05, .012); clip(T, (a[0], a[1]-.02, a[2]-.06), .052, .2); clip(T, (b[0], b[1]-.02, b[2]-.06), .052, -.2)
    dring(T, (.70, -.715, -1.58), .05, .011); clip(T, (.70, -.735, -1.66), .055); moonball(T, (.70, -.79, -1.92), .165); links([(.70, -.75, -1.71), (.70, -.78, -1.77)], .025, T); bolt_charm(T, (.46, -.74, -1.36), .10); tag(T, (.96, -.72, -1.40), (), .16, .24, -.15); crescent(T, (.96, -.755, -1.40), .045)
    neck(J); pouch(J)
    if look != 'C': return
    belt(J, -1.12, .16, 9)
    for a in ('Arm_L', 'Arm_R'):
        q = 7 if a == 'Arm_L' else 19; A = J[a]
        def baggy(p, t, q=q):
            k_ = (-.28-p.z)/.77; n = Vector((p.x, p.y, 0)).normalized(); e = Vector((p.x*1.5+q, p.y*1.5, p.z*2.2)); w = e+Vector((fbm(e*1.3, 2), 0, fbm(e*1.3+Vector((5, 0, 0)), 2)))*.35; r1 = (1-abs(noise.noise(Vector((w.x*1.4+w.z*1.5, w.y*1.4+w.z*.6, w.z*1.7-w.x*.6)))))**5; r2 = (1-abs(noise.noise(Vector((w.x*2.6-w.z*2.2, w.y*2.6, w.z*3.1+w.x)))))**6
            return p+n*(.055*k_*k_+.030*r1*(.35+.65*k_)+.022*r2*(.4+k_)+.010*fbm(e*4, 3)-.012)
        z = np.linspace(-.28, -1.05, 170); shell('Over-sleeve', [(-.02, -.28)]+[(.035, b_) for b_ in z]+[(.022, -1.056), (.0, -1.05), (-.02, -.95)], 'psleeve_'+a[-1], A, (.52, .53), n=960, uv=True, warp=baggy)
        for dz in (.045, .062): stitch(A, ringpath(-1.05+dz, .557, .567, baggy, 1200), .024, .0034, 'blackthread')
        fray(A, [baggy(Vector((*rr(random.random(), .553, .563, 11.), -1.052)), 0) for _ in range(900)], .055, .0020, seed=q)
        cap = [(-.519, .125), (-.30, .122), (-.08, .112), (-.015, .098), (.020, .070), (.036, .030), (.040, -.01), (.040, -.325), (.034, -.336), (.018, -.340), (0, -.340)]; crease = lambda p, t, q=q: p+Vector((p.x, p.y, 0)).normalized()*.008*fbm((p.x*4+q, p.y*4, p.z*5), 3)
        shell('Shoulder cap', cap, 'leather', A, (.525, .535), n=480, warp=crease); P = []
        for z_ in (-.312, .010): stitch(A, ringpath(z_, .568, .578, crease), .030, .0042)
        yarn('Piping', [ringpath(-.340, .556, .566)], .012, 'leather', A)
        for i in range(32):
            x, y = rr(i/32, .565, .575, 11.); d = Vector((abs(x/.565)**10*np.sign(x), abs(y/.575)**10*np.sign(y), .10)); P += [((x, y, z_), d) for z_ in (-.085, -.235)]
        P += [((x, y, .112), (x*.45, y*.45, 1)) for x in (-.39, -.13, .13, .39) for y in (-.39, -.13, .13, .39)]; cones(P, .036, .150, 'chrome', A, 28); ball(A, [(x, -.578, -.160) for x in np.linspace(-.46, .46, 15)], .013, flat=.7)
        for sg, sz in ((.07, .030), (.15, .038)): swag((-.42, -.625, -.29), (.42, -.625, -.29), sg, sz, A)
        for x in (-.42, .42): dring(A, (x, -.61, -.275), .036, .010); ball(A, [(x, -.59, -.250)], .022, flat=.6)
        crescent(A, (0, -.70, -.49), .05)
    for a in ('Leg_L', 'Leg_R'):
        s = -1 if a == 'Leg_L' else 1; Lg = J[a]
        def flare(p, t, s=s):
            k_ = max(0, (-.2-p.z)/1.7); n = Vector((p.x, p.y, 0)).normalized(); e = Vector((p.x*1.3+s*5, p.y*1.3, p.z*1.25)); w = e+Vector((fbm(e*1.2, 2), 0, fbm(e*1.2+Vector((5, 0, 0)), 2)))*.40
            stack = (1-abs(noise.noise(Vector((w.x*.9, w.y*.9, w.z*3.6+w.x*.8*s)))))**5; drag = (1-abs(noise.noise(Vector((w.x*2.3+w.z*1.5*s, w.y*2.3, w.z*.9)))))**6; fine = (1-abs(noise.noise(w*4.2)))**6; low = min(1, max(0, (-1.05-p.z)/.7))
            g = .135*k_+(.075*stack*(.30+.70*low)+.055*drag*(1-.5*low)+.018*fine)*min(1, .25+k_)+.010*fbm(e*4, 3)-.02*k_; q = p+n*g; q.x = max(q.x, -.500) if s > 0 else min(q.x, .500); return q
        RIP = [(-.10, -1.00, .25, .105), (.14, -1.30, .15, .070)] if s < 0 else [(.08, -1.40, .23, .095)]
        def keep(p):
            if p.y > -.3: return True
            return all(((p.x-x)/rx)**2+((p.z-z_)/rz)**2+.95*fbm((p.x*9, 1, p.z*13), 4) > 1 for x, z_, rx, rz in RIP)
        z = np.linspace(-.02, -1.90, 330); shell('Wide leg', [(-.02, -.02)]+[(.05, b_) for b_ in z]+[(.036, -1.906), (.0, -1.90), (-.02, -1.8)], 'pdenim_'+a[-1], Lg, (.51, .53), n=960, uv=True, warp=flare, keep=keep); on = lambda x, z_: flare(Vector((x, -.580, z_)), 0)+Vector((0, -.004, 0)); q = random.Random(40+s)
        for x, z_, rx, rz in RIP:                                              # white weft left across each rip
            for j in range(30):
                h = rz*1.05*(2*j/29-1)+q.gauss(0, .004); w_ = rx*1.08*max(.05, 1-(h/(rz*1.15))**2)**.5; a0, b0 = on(x-w_, z_+h), on(x+w_, z_+h); sg = q.uniform(0, .035)
                if q.random() < .62: yarn('Weft', [[a0.lerp(b0, t)+Vector((0, .018*sin(pi*t), -sg*sin(pi*t)+.004*sin(t*19+j))) for t in np.linspace(0, 1, 14)]], q.uniform(.0016, .0034), 'frayw', Lg)
            fray(Lg, [on(x+rx*.98*cos(t), z_+rz*1.0*sin(t)) for t in np.linspace(0, 2*pi, 200)], .06, .0018, seed=5, curl=.9)
        stitch(Lg, [flare(Vector((*rr(u, .563, .583, 11.), -1.80)), 0) for u in np.linspace(.5, 1, 1000)], .030, .0045); stitch(Lg, [flare(Vector((*rr(u, .563, .583, 11.), -1.83)), 0) for u in np.linspace(.5, 1.25, 1400)], .030, .0045)
        for dx in (.0, .035): stitch(Lg, [flare(Vector((s*(.44-dx), -.583, z_)), 0)+Vector((0, -.003, 0)) for z_ in np.linspace(-.05, -1.80, 400)], .030, .0045)            # twin-needle outer seam
        for dr in (0, .035): stitch(Lg, [on(s*(.40-(.44-dr)*sin(u)), -.06-(.50-dr)*(1-cos(u))) for u in np.linspace(0, pi/2, 60)], .030, .0045)     # curved pocket
        ball(Lg, [on(s*.39, -.10), on(-s*.03, -.53)], .020, flat=.6)
        fray(Lg, [flare(Vector((*rr(q.random(), .556, .576, 11.), -1.904)), 0) for _ in range(1500)], .055, .0023, seed=11+s)

def surface(objs, frame):
    """triangles of some objects as one tree, in the frame of a joint"""
    from mathutils.bvhtree import BVHTree; dg = bpy.context.evaluated_depsgraph_get(); V_, F_ = [], []; Fi = frame.matrix_world.inverted()
    for o in objs:
        m = o.evaluated_get(dg).to_mesh(); k_ = len(V_); X = Fi @ o.matrix_world; V_ += [X @ v.co for v in m.vertices]; F_ += [tuple(k_+i for i in p.vertices) for p in m.polygons]
    return BVHTree.FromPolygons(V_, F_), V_, F_
def mats(o): return {m.name.split('.')[0] for m in o.data.materials if m} if o.type == 'MESH' else set()
def groom(V, look):
    """loose single hairs over the shipped locks, and lint standing off hood and scarf"""
    J = V.J; bpy.context.view_layer.update(); H_ = J['Head']; kids = [o for o in bpy.data.objects if o.type == 'MESH' and o.parent == H_]; tree, _, _ = surface([o for o in kids if mats(o) & {'Frosted ends', 'Shadow root', 'Moonlight'}], H_); q = random.Random(3); L = []
    for _ in range(1100):
        x = q.uniform(-.68, .68); z = q.uniform(.55, 1.30); P = []; dx = x*q.uniform(.0, .10)+q.gauss(0, .02); ph = q.uniform(0, 6); lift = .0015+.006*q.random()**6; n = 26; ln = q.uniform(.35, 1.05)
        for i in range(n):
            t = i/n; X = x+dx*t+.010*sin(ph+t*5); Z = z-ln*t; h = tree.ray_cast(Vector((X, -2, Z)), Vector((0, 1, 0)))[0]
            if h is None or h.y > -.44 or (P and abs(h.y-P[-1].y) > .026): break
            P.append(Vector((X, h.y-lift*(1+2*t), Z)))
        if len(P) > 6: L.append(P)
    for i in range(3): yarn('Hair', L[i::3], (.0013, .0018, .0024)[i], 'strand', H_, True)
    cloth_ = [o for o in bpy.data.objects if o.type == 'MESH' and mats(o) & {'knit', 'hood'}]; tree, vv, ff = surface(cloth_, V.rig); q = random.Random(8); ar = np.array([(vv[f[1]]-vv[f[0]]).cross(vv[f[2]]-vv[f[0]]).length for f in ff]); C = np.cumsum(ar); C /= C[-1]; L = []
    for u in np.random.default_rng(5).random(16000):
        f = ff[int(np.searchsorted(C, u))]; a, b, c = (vv[i] for i in f[:3]); r1, r2 = q.random()**.5, q.random(); p = a*(1-r1)+b*r1*(1-r2)+c*r1*r2; n_ = (b-a).cross(c-a).normalized(); n_ = -n_ if n_.y > 0 else n_; d = (n_*.6+Vector((q.gauss(0, .7), q.gauss(0, .5), q.gauss(0, .7)))).normalized(); P = [p]
        for _ in range(4): d = (d+Vector((q.gauss(0, .5), q.gauss(0, .4), q.gauss(0, .5)-.12))).normalized(); P.append(P[-1]+d*q.uniform(.003, .0075))
        L.append(P)
    yarn('Lint', L, .0008, 'lint', V.rig, True)
    if look == 'A': return
    for x, z, rz, sz in ((.70, 3.05, -.35, .24), (-.55, 3.62, .25, .26)):
        h = tree.ray_cast(Vector((x, -3, z)), Vector((0, 1, 0)))
        if h[0]: pin(V.rig, h[0]+Vector((0, -.050, 0)), (0, rz, 0), sz)

def white_studio(full):
    w = S.world.node_tree.nodes['Background']; 
    for l in list(w.inputs[0].links): S.world.node_tree.links.remove(l)
    w.inputs[0].default_value = (1, 1, 1, 1); w.inputs[1].default_value = .30; T = Vector((0, 0, 3.6))
    lamp('Key', 'AREA', T+Vector((6.5, 9, 6)), (1, 1, 1), 1700, 2.4, T); lamp('Fill', 'AREA', T+Vector((-9, 9, 1)), (1, 1, 1), 230, 5, T); lamp('Top', 'AREA', T+Vector((0, 0, 9)), (1, 1, 1), 700, 4, T)
    for x in (-7, 7): lamp('Edge', 'AREA', T+Vector((x, -5, 1)), (1, 1, 1), 420, 1.4, T, sy=8)
    for x, y, w_ in ((-4.5, 11, 1.3), (3.2, 13, 1.0), (12, 3, 3), (-12, 3, 3)):
        c = mesh('Card', [(x-w_, y, -3), (x+w_, y, -3), (x+w_, y, 12), (x-w_, y, 12)], [(0, 1, 2, 3)], 'void', None, False, 2); c.visible_camera = c.visible_diffuse = c.visible_shadow = False
    if full: f = mesh('Floor', [(-40, -40, 0), (40, -40, 0), (40, 40, 0), (-40, 40, 0)], [(0, 1, 2, 3)], 'table', None, False, 2); f.is_shadow_catcher = True
if os.environ.get('CROP'): c = [float(v) for v in os.environ['CROP'].split(',')]; S.render.use_border = True; S.render.border_min_x, S.render.border_max_x, S.render.border_min_y, S.render.border_max_y = c[0], c[2], 1-c[3], 1-c[1]
import bpy as _b; S.cycles.use_denoising = True; S.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; S.cycles.denoising_prefilter = 'ACCURATE'; S.cycles.adaptive_threshold = .01
S.render.use_motion_blur = False; Path(OUT).mkdir(parents=True, exist_ok=True)
CAM = dict(full=((-1.5, 25, 4.3), (0, 0, 3.0), 17.2), bust=((-2.4, 17, 5.3), (-.05, 0, 4.55), 16.0))
for look_ in LOOKS:
    for v_ in VIEWS:
        for c in (bpy.data.objects, bpy.data.lights, bpy.data.cameras, bpy.data.curves):
            for x in list(c): c.remove(x)
        L = dict(L=(4, 7), R=(-3, 9), legs=(3, 3), head=5, lean=0, twist=(0, 0, 4)); pos, to, fov = CAM[v_]; d = Vector(to)-Vector(pos); f0 = d.normalized(); pitch = np.degrees(np.arcsin(f0.z)); yaw = np.degrees(np.arctan2(-f0.x, -f0.y))
        SHOTS[38] = dict(name='card', cam=dict(pos=pos, pitch=pitch, yaw=yaw, roll=0, fov=fov), yaw=168 if v_ == 'full' else 160, z=0, wind=.10, core=0, pose=L, res=(1440, 2160), T=17.6, moon=(24, 28, 5), power=(), rise=0)
        cfg = dict(SHOTS[38], n=38, s=0, T=17.6); V = Veil(cfg); wear(V, look_); white_studio(v_ == 'full'); cam = Camera(); V.update(cfg); cam.update(cfg); V.flutter(cfg); groom(V, look_); bpy.context.view_layer.update()
        S.render.filepath = f'{OUT}/{look_}-{v_}.exr'; bpy.ops.render.render(write_still=True); print('DONE', look_, v_, flush=True)
