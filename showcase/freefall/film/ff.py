"""FREEFALL, shot frames. shot.sh N SCALE SAMPLES. Veil is 5.6 tall, the Seraph 5.4, the Eclipse 7 times bigger. Veil's chest is placed in world units. CPU unless GPU=1."""
import sys, os, json; from pathlib import Path; R_ = Path(sys.argv[-1]); ME = Path(__file__).parent; q_ = os.environ.get; N_ = int(q_('SHOT', 1)); FL = lambda n, d: float(q_(n, d))
_h = (ME.parents[1]/'hunt/film/hunt.py').read_text(encoding='utf8'); exec(compile((ME/('ff%s_shots.py' % ('' if q_('SET', '1') == '1' else q_('SET')))).read_text(encoding='utf8'), 'shots', 'exec')); SH_ = SHOTS_[N_]
_a = _h[_h.index('SOC = R_.parent'):_h.index('Y_ = 180')].split('\n', 1); _pre = 'SOC = R_.parent\n'+_h[_h.index("FIG = SOC/"):_h.index('Y_ = 180')]; exec(compile(_pre, 'hunt-a', 'exec')); SHOTS = SHOTS_; SH = SH_
def UW(sx, sy, d):
    """world point at screen place (0..1 from left, 0..1 from top) and depth d"""
    m = ((V(SH['at'])-V(SH['cam'])).to_track_quat('-Z', 'Y')@Quaternion((0, 0, 1), D(SH.get('roll', 0)))).to_matrix(); h = d*18/SH['lens']; return tuple(V(SH['cam'])+m@V(((sx*2-1)*h*.5625, (1-sy*2)*h, -d)))
if 'sv' in SH: SH['v'] = UW(*SH['sv'])
os.environ.setdefault('CE', str(SH.get('ce', 1.5)))
_v = _h[_h.index("F['SHOTS'][38] = "):_h.index('OLD, OLDM =')].replace(".3 if N_ in (6, 7, 11) else 1.7", "SH.get('wind', 1.7)").replace("power=(), rise=0)", "power=(), rise=0, **(dict(seams=SH['seams']) if 'seams' in SH else {}))"); exec(compile(_v, 'hunt-veil', 'exec')); JV = J
if 'bd' in SH and not q_('ANIM'):                                         # elbows and knees in a still
    F.setdefault('COL', COL); exec(compile((ME/'../../../skills/vail/engine/fight/joints.py').read_text(encoding='utf8'), 'joints', 'exec'), F); _c = (ME.parents[1]/'hunt/film/chase.py').read_text(encoding='utf8'); exec(compile(_c[_c.index('def limbs():'):_c.index("if 'COL' not in F")], 'limbs', 'exec')); KL = limbs(); [KL[n].bend(float(b), *((-14.,) if n[0] == 'L' else ())) for n, b in zip(('Arm_R', 'Arm_L', 'Leg_L', 'Leg_R'), SH['bd'])]; bpy.context.view_layer.update(); VEIL = [o for o in bpy.data.objects if o.type == 'MESH' and not o.hide_render]
if SH.get('noveil'): [setattr(o, 'hide_render', True) for o in VEIL]
for o in VEIL: o.pass_index = 1
exec(compile(_h[_h.index("k = metal('iron', (.30"):_h.index('def snout(')], 'hunt-chain', 'exec'))
def wrist(n):
    o = [c for c in JV[n].children_recursive if c.type == 'MESH' and not c.hide_render]; p = [o_.matrix_world@V(c) for o_ in o for c in o_.bound_box]; ax = (JV[n].matrix_world.to_3x3()@V((0, 0, -1))).normalized(); o0 = JV[n].matrix_world.translation; k = max((x-o0).dot(ax) for x in p); c = sum((x for x in p), V())/len(p); c = c-ax*(c-o0).dot(ax); return np.array(c+ax*k), np.array(ax)
# ---------------------------------------------------------------- the enemies
_KIT = lambda *a: None; _s = (ME/'foes.py').read_text(encoding='utf8'); _t = _s[_s.index('# ---------------------------------------------------------------- materials'):_s.index('# ================================================================ A.')]; g_ = np.random.default_rng(5); exec(compile(_t, 'foes', 'exec'))
_f = (ME/'foes2.py').read_text(encoding='utf8'); PARTS = lambda: []; _t = _f[_f.index('def seams('):_f.index('# ---------------------------------------------------------------- the picture')]
_t = _t.replace("Matrix.Rotation(D(s*(14+4*i)), 4, 'Z'), L", "Matrix.Rotation(D(s*(14+4*i)), 4, 'Z')@Matrix.Scale(WS, 4), L").replace('for i in range(6): th', 'for i in WING: th'); i = _t.index('    def sword('); j = _t.index("    for s in (-1, 1):\n        for i in WING"); SW = '\n'.join(l[4:] for l in _t[i:j].split('\n')); exec(compile(_t, 'foes2', 'exec')); exec(compile(SW, 'sword', 'exec'))
_body, _cloth, _light = body, clothsim, lightning; POSE, FLY, WS, WING, BOLTS = {}, None, 1.9, range(6), 1
def body(P):
    global POSE0
    Q = dict(P); Q.update(POSE); POSE0 = {n: Q.get(n, (0, 0, 0)) for n in ('Hip', 'Torso', 'Head', 'ArmL', 'ForeL', 'ArmR', 'ForeR', 'LegL', 'ShinL', 'LegR', 'ShinR')}; _body(Q)
def clothsim(name, *a, **k):
    if FLY is not None: k['fly'] = FLY
    return _cloth(name, *a, **k)
def lightning(name, *a, **k): return _light(name, *a, **k) if (name != 'Bolt' or BOLTS) else empty('x')
FOES = {}; T_ = None; CACHE, CNT, KEEP = {}, {}, set()
def cached(kind, make):
    k = (kind, CNT.get(kind, 0)); CNT[kind] = k[1]+1
    if k not in CACHE: a = set(bpy.data.objects); CACHE[k] = make(); KEEP.update(set(bpy.data.objects)-a)
    return CACHE[k]
_rockm, _emit = rockm, emit
def rockm(n, *a, **k): return M[n] if n in M and T_ is not None else _rockm(n, *a, **k)
def emit(n, *a, **k): return M[n] if n in M and T_ is not None else _emit(n, *a, **k)
def swarm(kind, name, v, f, X, mat, smooth, mo, spin):
    """many small things in one mesh. mo(P) moves their places, spin(degrees) turns each one round its own axis"""
    def make(): o = stamp(name, v, f, X, mat, None, smooth); g = np.random.default_rng(len(X)); ax = g.normal(size=(len(X), 3)); return o, np.asarray(v, 'f4'), np.asarray(X, 'f4'), ax/np.linalg.norm(ax, axis=1)[:, None], g.uniform(.3, 1.4, len(X)), g.normal(size=(len(X), 3))
    o, v_, X0, ax, sp, rn = cached(kind, make)
    if T_ is None or (mo is None and not spin): return o
    P = X0[:, :, 3] if mo is None else np.asarray(mo(X0[:, :, 3].astype('f8'), rn), 'f4'); a = np.radians(spin)*sp; K = np.zeros((len(ax), 3, 3)); K[:, 0, 1], K[:, 0, 2], K[:, 1, 0], K[:, 1, 2], K[:, 2, 0], K[:, 2, 1] = -ax[:, 2], ax[:, 1], ax[:, 2], -ax[:, 0], -ax[:, 1], ax[:, 0]; R0 = np.eye(3)+np.sin(a)[:, None, None]*K+(1-np.cos(a))[:, None, None]*(K@K); w = np.einsum('nij,njk,vk->nvi', R0, X0[:, :, :3], v_)+P[:, None]; o.data.vertices.foreach_set('co', w.astype('f4').ravel()); o.data.update(); return o
def foe(kind, pos=(0, 0, 0), sp=None, anchor=('Torso', (0, 0, 1.2)), rot_=(0, 0, 0), s=1., pose={}, fly=None, wing=range(6), bolts=0, ws=1.9):
    global ROOT_, J, POSE, FLY, WS, WING, BOLTS
    old, om = set(bpy.data.objects), set(M); POSE, FLY, WS, WING, BOLTS = pose, fly, ws, wing, bolts; ROOT_ = empty('Root'); J = {}; before = {id(m) for m in M.values()}; K_ = dict(A=king, B=seraph)[kind](); new = set(bpy.data.objects)-old
    for o in new:
        if o.parent is None and o is not ROOT_: o.parent = ROOT_
        if o.type == 'MESH': o.pass_index = 2 if kind == 'B' else 3
    for m in M.values():
        if id(m) in before or s == 1: continue
        for x in m.node_tree.nodes:
            if x.type in ('BUMP', 'AMBIENT_OCCLUSION'): x.inputs['Distance'].default_value *= s
            if x.type == 'BEVEL': x.inputs['Radius'].default_value *= s
    ROOT_.location = pos; ROOT_.rotation_euler = [D(a) for a in rot_]; ROOT_.scale = (s,)*3; bpy.context.view_layer.update()
    if sp or anchor[0] != 'Torso': ROOT_.location += V(UW(*sp) if sp else pos)-J[anchor[0]].matrix_world@V(anchor[1]); bpy.context.view_layer.update()
    FOES[kind] = dict(pose0=dict(POSE0), root=ROOT_, J=J, K=K_, s=s, obs=[o for o in new if o.type == 'MESH']); return FOES[kind]
def freesword(tip, d, s=1.9, L=3.9, roll=0, seed=3, w=.20):
    """one giant sword, point at tip, flying along d"""
    global T
    d = V(d).normalized(); Q = d.to_track_quat('Z', 'Y')
    def make():
        global T
        n0 = set(bpy.data.objects); T = empty('Swordroot'); sword(Matrix.Identity(4), L, w, seed); [setattr(o, 'pass_index', 2) for o in set(bpy.data.objects)-n0 if o.type == 'MESH']; return T
    o = cached('sword', make); o.matrix_world = Matrix.Translation(V(tip)-d*(L+.42)*s)@Q.to_matrix().to_4x4()@Matrix.Rotation(D(roll), 4, 'Z')@Matrix.Scale(s, 4); bpy.context.view_layer.update(); return o
def swordmats():
    if 'steel' not in M or 'guardgold' not in M: metal('gold', (.72, .44, .15), dark=(.035, .016, .006), r=.30, wear=.8, hammer=.35, tone=(1., .80, .45)); metal('steel', (.46, .47, .49), dark=(.20, .205, .22), r=.17, wear=.25, hammer=.05, scale=1.3, tone=(.95, .96, 1.)); cloth('grip', (.055, .040, .032), None, 120); emit('hot', (1., .36, .06), 13.); M['guardgold'] = M['gold']
def bolt(a, b, c='b', w=.05, seed=1, depth=2, e=30.):
    n = 'bolt'+c; 
    if n not in M: emit(n, dict(b=(.22, .50, 1.), r=(1., .06, .012), g=(1., .42, .09))[c], e)
    return _light('Zap', a, b, n, seed, w, .15, depth)
# ---------------------------------------------------------------- the places
CUBE = ([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], np.array([(0, 1, 3, 2), (2, 3, 7, 6), (6, 7, 5, 4), (4, 5, 1, 0), (2, 6, 4, 0), (7, 3, 1, 5)]))
def rocks(n, c, r, size, mat, seed, power=3., flat=1., mo=None, spin=0):
    """many broken stones; r = spread per axis"""
    g = np.random.default_rng(seed); base = []
    def protos():
      for b in range(5):
        o = hewn('proto', None, (0, 0, 0), (1, .8, .7), mat, seed*7+b, .10, .8, 14); m = o.data; v = np.empty(len(m.vertices)*3, 'f4'); m.vertices.foreach_get('co', v); f = np.array([tuple(p.vertices) for p in m.polygons]); base.append((v.reshape(-1, 3), f)); bpy.data.objects.remove(o)
      return base
    base = cached('proto', protos)
    for b in range(5):
        X = []
        for _ in range(n//5): p = np.array(c)+g.normal(size=3)*np.array(r); q = size*(.08+g.random()**power); R0 = np.array(Euler(g.uniform(0, 6, 3)).to_matrix()); X.append(np.column_stack([R0*q*np.array([1, 1, flat]), p]))
        swarm('rocks', 'Rocks', *base[b], np.array(X), mat, False, mo, spin)
def shards(n, c, r, size, seed, mat='shard', keep=None, mo=None, spin=0):
    g = np.random.default_rng(seed); X = []
    if mat not in M: k = pbr(mat, (.75, .88, .95), .03, 0, .8, coat=.4); k.b.inputs['Transmission Weight'].default_value = .85; k.b.inputs['IOR'].default_value = 1.25
    for _ in range(n):
        p = np.array(c)+g.normal(size=3)*np.array(r)
        if keep and not keep(p): continue
        X.append(np.column_stack([np.array(Euler(g.uniform(0, 6, 3)).to_matrix())*size*(.10+g.random()**2.5)*np.array([1, .8, 1]), p]))
    v = [(0, -.02, 1.), (.55, -.02, -.3), (-.4, -.02, -.6), (0, .02, 1.), (.55, .02, -.3), (-.4, .02, -.6)]; swarm('glass', 'Glass', v, np.array([(0, 2, 1), (3, 4, 5), (0, 1, 4), (0, 4, 3), (1, 2, 5), (1, 5, 4), (2, 0, 3), (2, 3, 5)]), np.array(X), mat, False, mo, spin)
def drops(n, c, r, size, seed, stretch=1., mat='water', mo=None):
    g = np.random.default_rng(seed); 
    if mat not in M: k = pbr(mat, (.8, .9, 1.), .02, 0, .8); k.b.inputs['Transmission Weight'].default_value = .9; k.b.inputs['IOR'].default_value = 1.33; k.b.inputs['Emission Color'].default_value = (.5, .7, 1., 1); k.b.inputs['Emission Strength'].default_value = .10
    P = np.array(c)+g.uniform(-1, 1, (n, 3))*np.array(r); na, nb = 12, 8; ico = [(cos(a)*sin(b), sin(a)*sin(b), cos(b)) for b in np.linspace(.02, pi-.02, nb) for a in np.linspace(0, 2*pi, na, endpoint=False)]; f = np.array([(k*na+i, (k+1)*na+i, (k+1)*na+(i+1) % na, k*na+(i+1) % na) for k in range(nb-1) for i in range(na)]); s = size*(.4+g.random(n)); return swarm('drops', 'Drops', ico, f, np.array([np.column_stack([np.diag([a, a, a*stretch]), p]) for a, p in zip(s, P)]), mat, True, mo, 0)
def sparks(n, c, d, seed, sp=8., w=.02, col='g', cone=.6, tb=None, life=.9):
    g = np.random.default_rng(seed); nm = 'spark'+col
    if nm not in M: emit(nm, dict(g=(1., .50, .14), r=(1., .10, .02), b=(.3, .6, 1.))[col], 30.)
    d = unit(d); it = []; age = .3 if T_ is None or tb is None else T_-tb
    if age < 0 or age > life: return
    e_ = (1-math.exp(-age*4.2))/(1-math.exp(-.3*4.2)); w = w*min(1, 2.2*(1-age/life))
    for _ in range(n): v = unit(d+g.normal(size=3)*cone); a = g.random()**1.6*sp*e_; l = (.1+.5*g.random()*a*.3)*max(.15, math.exp(-age*3.)*2.2); it.append(([npa(c)+v*a, npa(c)+v*(a+l)], [w*g.uniform(.3, 1), w*.2]))
    tubes('Sparks', it, nm, None, 5)
def space():
    """the planet below, a thin blue skin of air, stars"""
    RP = 900.; C = npa((0, 260, -RP-FL('EH', SH.get('earth', 150)))); a, b = np.meshgrid(np.linspace(0, 2*pi, 400), np.linspace(0, pi, 220), indexing='ij'); P = np.stack([np.cos(a)*np.sin(b), np.sin(a)*np.sin(b), np.cos(b)], -1)*RP; n, m = a.shape; i, j = np.meshgrid(np.arange(n-1), np.arange(m-1), indexing='ij'); Q = np.stack([i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1], -1).reshape(-1, 4)
    k = pbr('planet', (.02, .05, .12), .5, 0, .3); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (.0042,)*3; k.l(k.coord(), mp.inputs[0]); w = k.n('TexNoise'); w.inputs['Scale'].default_value = 1.6; w.inputs['Detail'].default_value = 12; k.l(mp.outputs[0], w.inputs['Vector']); wv = k.n('VectorMath', operation='SCALE'); wv.inputs['Scale'].default_value = .9; k.l(w.outputs['Color'], wv.inputs[0]); ad = k.n('VectorMath', operation='ADD'); k.l(mp.outputs[0], ad.inputs[0]); k.l(wv.outputs[0], ad.inputs[1])
    land = k.noise(1.1, 14, mp.outputs[0], .62); cl = k.noise(2.1, 15, ad.outputs[0], .66); cl2 = k.noise(7., 14, ad.outputs[0], .70); clo = k.math('MULTIPLY', k.ramp(cl, .47, .66), k.ramp(cl2, .32, .60)); col = k.mix(k.ramp(land, .50, .54), (.010, .035, .095), (.075, .070, .040)); k.l(k.mix(clo, col, (.80, .84, .90)), k.b.inputs['Base Color']); k.l(k.math('ADD', .25, k.math('MULTIPLY', clo, .7)), k.b.inputs['Roughness']); k.l(k.bump(clo, .6, 6.), k.b.inputs['Normal'])
    o = mesh('Planet', P.reshape(-1, 3), Q, 'planet'); o.location = C
    for r, e, pw in ((1.012, 1.1, 5.), (1.035, .30, 3.)):
        k = N('air%d' % int(r*1000)); e_ = k.n('Emission'); e_.inputs[0].default_value = (.16, .42, 1., 1); tr = k.n('BsdfTransparent'); mx = k.n('AddShader'); lw = k.n('NewGeometry'); dt = k.n('VectorMath', operation='DOT_PRODUCT'); k.l(lw.outputs['Incoming'], dt.inputs[0]); k.l(lw.outputs['Normal'], dt.inputs[1]); c0 = math.sqrt(max(0, 1-(1/r)**2)); x = k.math('ABSOLUTE', dt.outputs['Value']); f = k.math('MULTIPLY', k.ramp(x, 0., c0), k.math('POWER', k.math('SUBTRACT', 1, k.math('MAXIMUM', 0, k.math('SUBTRACT', x, c0))), pw*3)); k.l(k.math('MULTIPLY', f, e*.5), e_.inputs[1]); k.l(e_.outputs[0], mx.inputs[0]); k.l(tr.outputs[0], mx.inputs[1]); k.l(mx.outputs[0], k.out.inputs[0]); M[k.m.name] = k.m; o = mesh('Air', P.reshape(-1, 3)*r, Q, k.m.name); o.location = C; o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
    g = np.random.default_rng(4); d = g.normal(size=(2600, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; d = d[d[:, 2] > -.35]; emit('star', (.85, .92, 1.), 14.); s = 3000; X = [np.column_stack([np.eye(3)*(.5+3.2*g.random()**9), p*s]) for p in d]; st = stamp('Stars', *CUBE, np.array(X), 'star', None, False); st.visible_diffuse = st.visible_glossy = False
def cars(L_):
    BK = R_.parent/'work/night/getaway'
    def load():
        with bpy.data.libraries.load(str(BK/'car.blend'), link=False) as (a, b): b.objects = [o for o in a.objects]
        return [o for o in b.objects if o and o.type not in ('LIGHT', 'CAMERA')]
    for p, r, s in L_:
        def make():
            if not hasattr(cars, 'src'): cars.src = load(); first = True
            else: first = False
            e = empty('Car'); cp = {}
            for o in cars.src: c = o if first else o.copy(); COL.objects.link(c); cp[o] = c
            for o, c in cp.items(): c.parent = cp.get(o.parent, e) if o.parent else e
            for o, c in cp.items():
                for m_ in c.modifiers:
                    if getattr(m_, 'object', None) in cp: m_.object = cp[m_.object]
            return e
        e = cached('car', make); e.location = p; e.rotation_euler = [D(a) for a in r]; e.scale = (s,)*3
def windows(name, sx, sz, lit=.33, tint=(1., .66, .32), e=5., glass=(.010, .016, .026), frame=.10):
    """night glass front: a grid of panes, some rooms lit, each with its own brightness"""
    k = pbr(name, glass, .07, 0, .8, coat=.3); c = k.n('TexCoord').outputs['Object']; g = k.n('NewGeometry'); s = k.n('SeparateXYZ'); k.l(c, s.inputs[0]); nn = k.n('SeparateXYZ'); k.l(g.outputs['Normal'], nn.inputs[0]); hor = k.mix(k.math('GREATER_THAN', k.math('ABSOLUTE', nn.outputs[0]), .5), (0, 0, 0), (1, 1, 1)); hx = k.n('SeparateXYZ'); k.l(hor, hx.inputs[0]); u = k.math('ADD', k.math('MULTIPLY', s.outputs[0], k.math('SUBTRACT', 1, hx.outputs[0])), k.math('MULTIPLY', s.outputs[1], hx.outputs[0])); a, b = k.math('DIVIDE', u, sx), k.math('DIVIDE', s.outputs[2], sz); fu, fv = k.math('FRACT', a), k.math('FRACT', b); cb = k.n('CombineXYZ'); k.l(k.math('FLOOR', a), cb.inputs[0]); k.l(k.math('FLOOR', b), cb.inputs[1]); k.l(k.math('ADD', hx.outputs[0], 3.5), cb.inputs[2]); wn = k.n('TexWhiteNoise'); k.l(cb.outputs[0], wn.inputs['Vector']); cb2 = k.n('CombineXYZ'); k.l(k.math('FLOOR', b), cb2.inputs[0]); k.l(k.math('FLOOR', k.math('DIVIDE', a, 7)), cb2.inputs[1]); w2 = k.n('TexWhiteNoise'); k.l(cb2.outputs[0], w2.inputs['Vector'])
    fr = k.math('MAXIMUM', k.math('GREATER_THAN', k.math('ABSOLUTE', k.math('SUBTRACT', fu, .5)), .5-frame*.5), k.math('GREATER_THAN', k.math('ABSOLUTE', k.math('SUBTRACT', fv, .5)), .5-frame*.9)); on = k.math('GREATER_THAN', k.math('ADD', k.math('MULTIPLY', wn.outputs['Value'], .55), k.math('MULTIPLY', w2.outputs['Value'], .45)), 1-lit*.75); up = k.math('ADD', .35, k.math('MULTIPLY', fv, .9)); rm = k.noise(1.6/sx, 3, c); br = k.math('MULTIPLY', k.math('MULTIPLY', on, k.math('SUBTRACT', 1, fr)), k.math('MULTIPLY', up, k.math('ADD', .25, k.math('MULTIPLY', k.math('POWER', wn.outputs['Value'], 3.), 1.1)))); side = k.math('LESS_THAN', k.math('ABSOLUTE', nn.outputs[2]), .5)
    k.l(k.mix(fr, glass, (.030, .032, .036)), k.b.inputs['Base Color']); k.l(k.math('ADD', .06, k.math('MULTIPLY', fr, .45)), k.b.inputs['Roughness']); k.l(k.mix(w2.outputs['Value'], tint, (1., .74, .48)), k.b.inputs['Emission Color']); k.l(k.math('MULTIPLY', k.math('MULTIPLY', br, side), e*.34), k.b.inputs['Emission Strength']); k.l(k.bump(fr, .5, .08, k.bump(k.noise(.25/sx, 2, c), .12, .4)), k.b.inputs['Normal']); return k
def tower(x, y, wx, wy, h, mat, z=0, crown=True):
    rbox('Tower', (wx, wy, h/2), mat, None, (x, y, z+h/2), .25, 2)
    if crown: rbox('Crown', (wx*.7, wy*.7, 3), 'concrete', None, (x, y, z+h+2.5), .3, 2); rbox('Base', (wx+.6, wy+.6, 1.1), 'concrete', None, (x, y, z+9), .2, 2)
def city(n=9, wet=1, street=True, seed=3, gap=17., tall=(70, 190)):
    g = np.random.default_rng(seed); stone('concrete', (.060, .060, .064), (.030, .031, .035), .25); [windows('win%d' % i, *a) for i, a in enumerate(((2.6, 3.6, .30, (1., .46, .13), 4.5), (4.2, 4.4, .24, (1., .56, .22), 4.0), (1.7, 4.0, .30, (1., .80, .56), 2.6), (3.2, 3.2, .20, (1., .36, .09), 5.0)))]
    for s in (-1, 1):
        y = -70.
        while y < 420: w = g.uniform(11, 20); d = g.uniform(12, 20); h = g.uniform(*tall)*(1+.0012*max(y, 0)); tower(s*(gap+d+g.uniform(0, 3)), y+w, d, w, h, 'win%d' % g.integers(4)); y += 2*w+g.uniform(2, 7)
    for _ in range(26): tower(g.uniform(-260, 260), g.uniform(430, 700), g.uniform(14, 30), g.uniform(14, 30), g.uniform(110, 330), 'win%d' % g.integers(4), crown=False)
    if not street: return
    k = pbr('road', (.020, .021, .023), .5, 0, .5); a, f = k.noise(.06, 9, rough=.62), k.noise(3.5, 8, rough=.75); pd = k.ramp(a, .44, .54); k.l(k.mix(k.math('MULTIPLY', k.ramp(f, .4, .7), .5), (.017, .018, .020), (.040, .041, .044)), k.b.inputs['Base Color']); k.l(k.math('SUBTRACT', .50, k.math('MULTIPLY', pd, .47)), k.b.inputs['Roughness']); k.l(k.bump(f, .35, .05), k.b.inputs['Normal']); pbr('paintw', (.42, .42, .40), .6); stone('kerb', (.075, .075, .078), (.045, .045, .048), .5)
    if SH.get('crater'):                                                    # the street broken round the blow
        c = npa(SH['crater'][:2]); Rc, dp = SH['crater'][2:]; n_ = 520; x_, y_ = np.meshgrid(np.linspace(-gap+3, gap-3, 260), np.linspace(-60, 160, n_), indexing='ij'); r_ = np.hypot(x_-c[0], y_-c[1]); P = np.stack([x_, y_, 0*x_], -1).astype('f4'); an = np.arctan2(y_-c[1], x_-c[0]); cell = np.floor(r_/3.2+.35*fnoise(P, .25, 3, 2))*7+np.floor(an*(2.2+.12*np.floor(r_/3.2))+.6*fnoise(P, .2, 5, 2)); h1 = np.modf(np.abs(np.sin(cell*12.9898)*43758.5))[0]; z_ = -dp*np.exp(-(r_/(Rc*.55))**2)+dp*.55*np.exp(-((r_-Rc)/(Rc*.30))**2)*(.35+1.1*h1)+.12*fnoise(P, 1.2, 8, 3)*np.exp(-(r_/(Rc*1.8))**2)+(h1-.5)*1.1*np.exp(-(r_/(Rc*1.5))**4); i, j = np.meshgrid(np.arange(259), np.arange(n_-1), indexing='ij'); mesh('Road', np.stack([x_, y_, z_], -1).reshape(-1, 3), np.stack([i*n_+j, (i+1)*n_+j, (i+1)*n_+j+1, i*n_+j+1], -1).reshape(-1, 4), 'road', None, False); mesh('Road far', [(-gap+3, 160, 0), (gap-3, 160, 0), (gap-3, 440, 0), (-gap+3, 440, 0)], np.array([(0, 1, 2, 3)]), 'road')
    else: mesh('Road', [(-gap+3, -90, 0), (gap-3, -90, 0), (gap-3, 440, 0), (-gap+3, 440, 0)], np.array([(0, 1, 2, 3)]), 'road'); stamp('Lines', *CUBE, np.array([np.column_stack([np.diag([.22, 2.6, .012]), (x, y, .012)]) for x in (-4.6, 4.6) for y in np.arange(-80, 430, 11)]), 'paintw', None, False)
    for s in (-1, 1): rbox('Kerb', (2.6, 260, .30), 'kerb', None, (s*(gap-.4), 180, .15), .06, 2)
    metal('pole', (.05, .052, .056), r=.45); emit('lampc', (1., .72, .42), 40.); 
    for i, y in enumerate(np.arange(-40, 330, 27)):
        s = 1 if i % 2 else -1; tubes('Lamp', [([(s*(gap-2.2), y, 0), (s*(gap-2.2), y, 13), (s*(gap-2.6), y, 14.6), (s*(gap-6.4), y, 15.2)], [.20, .13, .12, .08])], 'pole'); rbox('Lamphead', (.9, .32, .10), 'lampc', None, (s*(gap-6.8), y, 15.1), .05, 2)
        if y < 130: spot('Lampspot', (s*(gap-6.8), y, 14.9), (s*(gap-7.5), y, 0), 5200, (1., .70, .40), 105, .4, .8)
def floors():
    """a slice through an office tower: floors with a hole punched through all of them"""
    stone('concrete', (.115, .112, .108), (.060, .060, .062), .6); pbr('carpet', (.045, .050, .060), .95); pbr('ceil', (.30, .30, .29), .8); emit('tube', (.86, .94, 1.), 13.); emit('tubew', (1., .72, .42), 8.); pbr('desk', (.20, .13, .08), .4, coat=.2); pbr('dark', (.012, .012, .014), .35); emit('screen', (.25, .55, 1.), 3.); metal('rebar', (.16, .10, .07), r=.6); metal('mull', (.10, .105, .11), r=.35); k = pbr('pane', (.8, .9, .95), .02, 0, .5); k.b.inputs['Transmission Weight'].default_value = 1.; k.b.inputs['IOR'].default_value = 1.05
    g = np.random.default_rng(9); H = 8.6; W_, D0, D1 = 17., .3, 24.
    for i in range(int(FL('F0', -4)), 5):
        z = i*H; cx, cy, rr = g.normal()*.8, 4.2+g.normal()*.6, 5.2+g.normal()*.5
        def slab(P, z=z, cx=cx, cy=cy, rr=rr): an = np.arctan2(P[..., 1]-cy, P[..., 0]-cx); q = np.stack([np.cos(an), np.sin(an), 0*an+z], -1).astype('f4'); return np.maximum(box(P, (0, (D0+D1)/2, z), (W_, (D1-D0)/2, .55), .04), rr+1.5*fnoise(q, 1.6, 4+i, 3)+.35*fnoise(P, 1.1, i+9, 3)-np.hypot(P[..., 0]-cx, P[..., 1]-cy))
        sculpt('Slab', slab, (-W_-.2, D0-.2, z-.8), (W_+.2, D1+.2, z+.8), .16, 'concrete')
        it = [([(cx+cos(a)*(rr+.9), cy+sin(a)*(rr+.9), z+g.uniform(-.3, .3)), (cx+cos(a)*(rr-.6), cy+sin(a)*(rr-.6), z+g.uniform(-.7, .1)), (cx+cos(a)*(rr-1.6-g.random()), cy+sin(a)*(rr-1.6), z-g.uniform(.4, 1.9))], .055) for a in g.uniform(0, 2*pi, 34)]; tubes('Rebar', it, 'rebar', None, 6)
        lit = (i+4) % 4 != 2
        for x in (-12.5, -7.5, 7.5, 12.5):
            for y in (3., 10., 17.):
                if math.hypot(x-cx, y-cy) > rr+2.2: rbox('Tube', (1.5, .22, .05), ('tube' if g.random() < .7 else 'tubew') if lit and g.random() < .82 else 'dark', None, (x, y, z+H-.66), .02, 1)
        for x in (-13., -8.6, 8.6, 13.):
            for y in (2.4, 8.6, 15.):
                if math.hypot(x-cx, y-cy) < rr+2.6: continue
                r0 = g.normal()*7; e = empty('Desk', (x, y, z+.55), (0, 0, r0)); rbox('Top', (1.9, .95, .07), 'desk', e, (0, 0, 2.05), .03, 2); [rbox('Leg', (.06, .85, 1.), 'dark', e, (s*1.75, 0, 1.0), .02, 1) for s in (-1, 1)]; rbox('Screen', (.72, .04, .42), 'dark', e, (.2, .3, 2.75), .03, 2); rbox('Glow', (.66, .01, .36), 'screen', e, (.2, .25, 2.75), .01, 1); rbox('Chair', (.5, .5, .10), 'dark', e, (g.normal()*.5, -1.5, 1.25), .06, 2); rbox('Back', (.46, .07, .65), 'dark', e, (g.normal()*.5, -1.95, 2.05), .06, 2)
        for x in (-W_+.6, W_-.6):
            for y in (0., 12., 23.): rbox('Column', (.6, .6, H/2-.5), 'concrete', None, (x, y, z+H/2), .05, 2)
        for x in np.arange(-W_, W_+.1, 3.4): rbox('Mullion', (.09, .16, H/2-.5), 'mull', None, (x, D1, z+H/2), .02, 1)
    windows('win0', 2.6, 3.6, .30, (1., .62, .28), 3.); g2 = np.random.default_rng(2); [tower(g2.uniform(-90, 90), g2.uniform(70, 160), g2.uniform(10, 20), 12, 260, 'win0', -130, False) for _ in range(9)]
def facade():
    """the outside of the tower, seen along it: glass, steel ribs, broken where the swords hit"""
    windows('front', 4.4, 5.2, .30, (1., .62, .30), 3.2, frame=.05); metal('mull', (.16, .165, .175), r=.30, scale=.4); mesh('Front', [(-60, 0, -200), (60, 0, -200), (60, 0, 420), (-60, 0, 420)], np.array([(0, 1, 2, 3)]), 'front'); X = [np.column_stack([np.diag([.14, .42, 310]), (x, -.30, 110)]) for x in np.arange(-57.2, 58, 4.4)]+[np.column_stack([np.diag([60, .20, .16]), (0, -.12, z)]) for z in np.arange(-197.6, 420, 5.2)]; stamp('Ribs', *CUBE, np.array(X), 'mull', None, False)
    k = pbr('ground', (.03, .031, .034), .35, 0, .5); g = np.random.default_rng(8); mesh('Ground', [(-500, -900, -200), (500, -900, -200), (500, 60, -200), (-500, 60, -200)], np.array([(0, 1, 2, 3)]), 'ground'); emit('lampc', (1., .62, .28), 26.); emit('carw', (1., .93, .80), 26.); emit('carr', (1., .06, .03), 20.)
    ST = [-34, -150, -270]; stamp('Lamps', *CUBE, np.array([np.column_stack([np.diag([.9, .9, .4]), (x, y+o_, -192)]) for y in ST for o_ in (-15, 15) for x in np.arange(-300, 300, 17)]+[np.column_stack([np.diag([.9, .9, .4]), (x+o_, y, -192)]) for x in (-95, 95) for o_ in (-11, 11) for y in np.arange(-500, 0, 17)]), 'lampc', None, False)
    for m_, o_ in (('carw', 5), ('carr', -5)): stamp('Cars', *CUBE, np.array([np.column_stack([np.diag([1.4, .5, .3]), (g.uniform(-300, 300), y+o_+g.choice((-3.4, 0, 3.4)), -198)]) for y in ST for _ in range(60)]), m_, None, False)
    for y in ST:
        for x in np.arange(-280, 280, 34): spot('Pool', (x, y, -188), (x, y, -200), 60000, (1., .66, .34), 130, 1, 1.)
    stone('concrete', (.060, .060, .064), (.030, .031, .035), .25); [windows('win%d' % i, *a) for i, a in enumerate(((2.6, 3.6, .30, (1., .62, .28), 4.), (4.2, 4.4, .24, (1., .74, .44), 3.5)))]; g = np.random.default_rng(6)
    for _ in range(46): x, y = g.uniform(-190, 190), g.choice((-92, -210, -330)); w = g.uniform(12, 26); (tower(x, y, w, 30, g.uniform(60, 150), 'win%d' % g.integers(2), -200) if abs(abs(x)-95) > w+10 else None)
# ---------------------------------------------------------------- build the shot
globals().update(dict(space=space, city=city, floors=floors, facade=facade)); PL = SH.get('place'); _o0 = set(bpy.data.objects); (PL and globals()[PL](*SH.get('pargs', ())))
for o in set(bpy.data.objects)-_o0:
    if o.parent is None: o.location.z -= SH.get('lift', 0)
for f in SH.get('foes', ()): foe(**f)
_b0 = set(bpy.data.objects)
if SH.get('build'): SH['build'](globals())
_bt = set(bpy.data.objects)-_b0-KEEP
cam_, at_ = npa(SH['cam']), npa(SH['at']); c = camera(tuple(cam_), tuple(at_), SH['lens'], SH.get('roll', 0), SH.get('fst'), tuple(SH.get('focus', SH['v']))); c.data.clip_start = .05; c.data.clip_end = 1e5
def sun(n, d, e, c_, a=3): l = bpy.data.lights.new(n, 'SUN'); l.energy = e; l.color = c_; l.angle = D(a); o = link(n, l); o.rotation_euler = V(d).to_track_quat('-Z', 'Y').to_euler(); return o
W0 = SH.get('world', ((.020, .026, .040), 1.)); world(*W0); vd = unit(at_-cam_)
for a in SH.get('suns', ()): sun(*a)
LITC = {}
def rig3(P, k, key, rim_, ck, cr, size, side=1, only=None):
    sd = unit(np.cross(vd, (0, 0, 1)) if abs(vd[2]) < .97 else (1, 0, 0))*side; u_ = np.cross(sd, vd)*side; L_ = [lamp('Key', P-vd*9*k+sd*5.5*k+u_*5.5*k, P, 3*k*size, key*k*k, ck), lamp('RimL', P+vd*6.5*k-sd*6*k+u_*4*k, P, 2*k*size, rim_*k*k, cr), lamp('RimR', P+vd*6*k+sd*6.5*k-u_*1*k, P, 2*k*size, rim_*.8*k*k, cr), lamp('Low', P-vd*7*k-sd*3*k-u_*6*k, P, 4*k*size, key*.18*k*k, cr)]
    C_ = LITC.get(id(only)) or bpy.data.collections.new('Lit')
    if id(only) not in LITC: LITC[id(only)] = C_; [C_.objects.link(o) for o in only]
    for l in L_: l.light_linking.receiver_collection = C_; l.light_linking.blocker_collection = C_
if not SH.get('noveil'): vk = SH.get('vk', 1.15); rig3(npa(SH['v']), 1, 800*vk, 2500*vk**.5, (.86, .93, 1.), (.45, .70, 1.), 1, SH.get('vs', 1), VEIL)
for kd, fk in SH.get('fl', {}).items(): f = FOES[kd]; p = np.array(f['J']['Torso'].matrix_world@V((0, 0, 1.2))); rig3(p, 1.25*f['s'], fk[0], fk[1], (.86, .92, 1.), f['K']['rim'], 1, fk[2] if len(fk) > 2 else -1, f['obs'])
S.view_layers[0].use_pass_object_index = True; S.view_layers[0].use_pass_z = True
from bpy_extras.object_utils import world_to_camera_view as w2c
S.render.resolution_x, S.render.resolution_y = 1080, 1920; bpy.context.view_layer.update(); pr_ = lambda p: (lambda q: [q.x*2-1, q.y*2-1, q.z])(w2c(S, c, V(p)))
mw = c.matrix_world.to_3x3(); J_ = dict(eye=list(cam_), R=list(mw.col[0]), U=list(mw.col[1]), F=list(-mw.col[2]), lens=SH['lens'], sky=SH.get('sky'), core={'1': pr_(SH['v'])}, amt=SH.get('aura', {}), flow=SH.get('flow', (.1, 1.)), haze=SH.get('haze'), ev=SH.get('ev', 1.), grade=SH.get('grade', []))
for kd, f in FOES.items(): J_['core']['2' if kd == 'B' else '3'] = pr_(f['J']['Torso'].matrix_world@V((0, 0, 1.2)))[:2]+[pr_(f['J']['Torso'].matrix_world@V((0, 0, 1.2)))[2]/f['s']]
json.dump(J_, open(OUT+'/pos.json', 'w')); u = np.array([w2c(S, c, o.matrix_world@V(c_)) for o in VEIL for c_ in o.bound_box]); print('AT veil frame x %.2f..%.2f y %.2f..%.2f' % (u[:, 0].min(), u[:, 0].max(), 1-u[:, 1].max(), 1-u[:, 1].min()), {k_: [round((v_[0]+1)/2, 2), round((1-v_[1])/2, 2), round(v_[2], 1)] for k_, v_ in J_['core'].items()})
src_ = _k[_k.index('def shoot('):_k.index('# ------------------------------------------------------------ bodies')].replace('1440, 2160', '1080, 1920').replace('r.threads = 13', "r.threads = int(FL('TH', 13))")
if q_('GPU'): p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'OPTIX'; p.get_devices(); [setattr(d, 'use', d.type == 'OPTIX') for d in p.devices]; src_ = src_.replace("c.device = 'CPU'", "c.device = 'GPU'")
if q_('ANIM'): exec(compile((ME/'ff_move.py').read_text(encoding='utf8'), 'move', 'exec'))
else: exec(src_, globals()); shoot(bounces=6, transparent=bool(SH.get('sky')), z=True)
