"""TWO KNOTS, ONE THREAD: Veil and his girl in black in front of a round gothic window. One red thread is strung peg n to peg 2n round the ring, so straight lines draw a heart. CPU only."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1]); BK = R_.parent/'work/night/couple'; q_ = os.environ.get
for f_ in ('kit.py', 'folk.py', 'gothkit.py', 'getaway_station.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
silver(); g = np.random.default_rng(4); FL = lambda n, d: float(q_(n, d))
def asset(name, loc, yaw, s=1.):
    with bpy.data.libraries.load(str(BK/(name+'.blend')), link=False) as (a, b): b.objects = [o for o in a.objects]
    e = empty('A_'+name, loc, (0, 0, yaw)); e.scale = (s, s, s); obs = [o for o in b.objects if o and o.type not in ('LIGHT', 'CAMERA')]
    for o in obs:
        COL.objects.link(o)
        if o.parent is None: o.parent = e
    bpy.context.view_layer.update(); return e, obs
def cen(obs, nm): return npa([o.matrix_world@w.co for o in obs if o.name.startswith(nm) and o.type == 'MESH' for w in o.data.vertices])
GS = FL('GS', 1.22); VE, vo = asset('veil', (FL('VX', 1.0), 0, 0), FL('VYAW', -10), FL('VS', 1.3)); GE, go = asset('girl', (FL('GX', -1.85), FL('GY', -2.1), FL('GZ', .6)), FL('GYAW', 16), GS)
he = [o for o in go if o.type == 'EMPTY' and o.name.startswith('HeadE')][0]; he.rotation_euler = (D(5), D(FL('GTILT', 13)), D(-6)); bpy.context.view_layer.update()
hd = cen(vo, 'Hoodie'); print('AT veil box', hd.min(0).round(2), hd.max(0).round(2), 'girl head', [round(a, 2) for a in he.matrix_world.translation], 'names', sorted({o.name.split('.')[0] for o in vo if o.type == 'MESH'})[:60])
P0 = cen(vo, 'Tassel2'); P1 = cen(go, 'Thread'); print('AT wrists', P0.mean(0).round(2) if len(P0) else None, P1.mean(0).round(2))
for m_ in {s_.material for o in vo+go for s_ in o.material_slots if s_.material}:            # nothing pink stays: greys keep their value, the only colour is the thread red
    red = m_.name.startswith(('gred', 'gribbon')); 
    if m_.name.startswith(('gskin', 'gface', 'glip', 'giris', 'glid', 'gspark', 'gwhite')) or not m_.node_tree: continue
    for nd in m_.node_tree.nodes:
        for i_ in nd.inputs:
            if i_.type == 'RGBA' and not i_.is_linked and nd.type != 'NORMAL_MAP':
                c = tuple(i_.default_value)
                if max(c[:3])-min(c[:3]) > .03: i_.default_value = (.60, .004, .012, 1) if red else ((sum(c[:3])/3*.35,)*3+(1,) if c[0] > c[1]*1.3 and not m_.name.startswith('red') else c)
for o in go+vo:
    if o.type == 'MESH' and (any(sl.material and sl.material.name.startswith(('gpants', 'gink', 'gskirt')) for sl in o.material_slots) or o.name.startswith('MaskFray') or (o in go and o.name.startswith('Stitch') and any(sl.material and sl.material.name.startswith('gribbon') for sl in o.material_slots))): o.hide_render = True
for m_ in bpy.data.materials:
    for lk in (m_.node_tree.links if m_.node_tree else ()):
        if lk.from_node.type == 'TEX_WAVE' and lk.to_node.type == 'BUMP': lk.to_node.inputs['Strength'].default_value = .06
for n_ in ('pink', 'black', 'suede', 'fuzz', 'rib'):
    for m_ in bpy.data.materials:
        if m_.name.split('.')[0] == n_ and m_.node_tree and 'Principled BSDF' in m_.node_tree.nodes: m_.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value = .08
        if n_ == 'fuzz' and m_.name.split('.')[0] == 'fuzz': m_.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.045, .044, .050, 1)
CX, CZ, RR, WY = FL('RX', 0), FL('RZ', 11.7), FL('RR', 4.15), 3.2
# ---- materials: black, white, one red
def stonem(name, a, b, sc=1.):
    k = pbr(name, a, .85, 0, .3); n1 = k.noise(1.2*sc, 10, rough=.68); n2 = k.noise(11*sc, 8, rough=.74); c = k.mix(k.ramp(n1, .32, .68), a, b); c = k.mix(k.math('MULTIPLY', k.ramp(n2, .52, .72), .5), c, tuple(x*.45 for x in a)); c = k.mix(k.math('MULTIPLY', cavity(k, .20, .40, .95), .85), c, tuple(x*.10 for x in a)); c = k.mix(k.math('MULTIPLY', k.edge(.03), .35), c, tuple(min(1, x*2.2) for x in b)); gi = k.n('NewGeometry'); c = k.mix(k.math('MULTIPLY', k.ramp(gi.outputs['Random Per Island'], 0, 1), .45), c, tuple(x*.5 for x in a)); vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = .9*sc; wv = k.n('VectorMath', operation='ADD'); nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 2.2; nn.inputs['Detail'].default_value = 8; k.l(k.coord(), nn.inputs['Vector']); k.l(k.co, wv.inputs[0]); k.l(nn.outputs['Color'], wv.inputs[1]); k.l(wv.outputs[0], vo.inputs['Vector']); crk = k.math('MULTIPLY', k.math('SUBTRACT', 1, k.ramp(vo.outputs['Distance'], .002, .016)), k.ramp(k.noise(.8, 4), .50, .60)); n3 = k.noise(34*sc, 6, rough=.75); pit = k.math('SUBTRACT', 1, k.ramp(k.noise(15*sc, 3, rough=.5), .30, .40)); c = k.mix(k.math('MULTIPLY', crk, .9), c, tuple(x*.08 for x in a)); c = k.mix(k.math('MULTIPLY', pit, .7), c, tuple(x*.18 for x in a)); c = k.mix(k.math('MULTIPLY', k.ramp(n3, .5, .75), .35), c, tuple(min(1, x*1.9) for x in b))
    k.l(c, k.b.inputs['Base Color']); k.l(k.bump(n3, .5, .02, k.bump(pit, -.9, .05, k.bump(crk, -.9, .06, k.bump(n2, .9, .05, k.bump(n1, .5, .10))))), k.b.inputs['Normal'])
stonem('ston', (.050, .049, .054), (.11, .108, .115)); stonem('trac', (.085, .083, .090), (.17, .168, .175), 1.6); metal('iron_', (.05, .05, .055), scale=3, r=.38); cloth('redline', (.46, .002, .008), (.20, .001, .004), weave=120, r=.55)
k = pbr('glassp', (0, 0, 0), .2, 0, .5, coat=.5); gi = k.n('NewGeometry'); n = k.noise(.9, 9, rough=.62); f = k.noise(7, 6, rough=.7); s_ = k.n('SeparateXYZ'); k.l(k.coord(), s_.inputs[0]); r_ = k.math('SQRT', k.math('ADD', k.math('POWER', k.math('SUBTRACT', s_.outputs[0], CX), 2.), k.math('POWER', k.math('SUBTRACT', s_.outputs[2], CZ), 2.))); br = k.math('MULTIPLY', k.math('ADD', .45, k.math('MULTIPLY', k.ramp(gi.outputs['Random Per Island'], 0, 1), .55)), k.math('ADD', .55, k.math('MULTIPLY', n, .9))); br = k.math('MULTIPLY', br, k.mix(k.ramp(r_, 0, RR*1.05), (1.15,)*3, (.42,)*3)); br = k.math('MULTIPLY', br, k.math('ADD', .8, k.math('MULTIPLY', f, .4))); k.b.inputs['Emission Color'].default_value = (.90, .93, 1., 1); vb = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vb.inputs['Scale'].default_value = 5.5; nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 1.6; nn.inputs['Detail'].default_value = 6; k.l(k.co, nn.inputs['Vector']); wv = k.n('VectorMath', operation='ADD'); k.l(k.co, wv.inputs[0]); k.l(nn.outputs['Color'], wv.inputs[1]); k.l(wv.outputs[0], vb.inputs['Vector']); cr_ = k.math('SUBTRACT', 1, k.math('MULTIPLY', k.math('SUBTRACT', 1, k.ramp(vb.outputs['Distance'], .004, .03)), .42))
sd_ = k.n('TexVoronoi'); sd_.inputs['Scale'].default_value = 16; k.l(k.co, sd_.inputs['Vector']); bb_ = k.ramp(sd_.outputs['Distance'], .05, .16); br = k.math('MULTIPLY', k.math('MULTIPLY', br, cr_), k.math('ADD', .62, k.math('MULTIPLY', bb_, .38))); st_ = k.n('Mapping'); st_.inputs['Scale'].default_value = (.7, 1, 6); st_.inputs['Rotation'].default_value = (0, .5, 0); k.l(k.co, st_.inputs[0]); br = k.math('MULTIPLY', br, k.math('ADD', .55, k.math('MULTIPLY', k.noise(1.3, 9, st_.outputs[0], .7), .9)))
k.l(k.math('MULTIPLY', br, FL('GLOW', .95)), k.b.inputs['Emission Strength']); k.l(k.bump(f, .3, .02), k.b.inputs['Normal'])
wax = pbr('wax', (.86, .83, .78), .45, 0, .4, sub=.3); emit('flame', (1., .80, .52), 14.); emit('flamec', (1., .93, .82), 30.)
petal_mat('rosw', (.60, .585, .58), (.34, .32, .325)); petal_mat('rosb', (.030, .022, .026), (.008, .006, .007), back=.1); petal_mat('rosr', (.62, .010, .020), (.20, .002, .006)); leaf_mat('lefb', (.030, .036, .032), (.075, .085, .075), back=.15)
# ---- window: glass panes between rings, radial leads, tracery of quatrefoils in the outer band
ring = lambda r, n=240, y=WY: [(CX+r*cos(a), y, CZ+r*sin(a)) for a in np.linspace(0, 2*pi, n)]
Rs = [0, .55, 1.25, 2.05, 2.95, RR-.02]; Ns = [1, 12, 24, 36, 48]; vv, ff = [], []
for i in range(1, 5):
    for j in range(Ns[i]):
        a0, a1 = 2*pi*(j+.5*(i % 2))/Ns[i], 2*pi*(j+1+.5*(i % 2))/Ns[i]; m = 8; b = len(vv); vv += [(CX+r*cos(a), WY+.10, CZ+r*sin(a)) for r in (Rs[i], Rs[i+1]) for a in np.linspace(a0, a1, m)]; ff += [(b+t, b+t+1, b+m+t+1, b+m+t) for t in range(m-1)]
b = len(vv); vv += [(CX+Rs[1]*cos(a), WY+.10, CZ+Rs[1]*sin(a)) for a in np.linspace(0, 2*pi, 48, endpoint=False)]; ff.append(tuple(range(b, b+48))); me = bpy.data.meshes.new('Glass'); me.from_pydata(vv, [], ff); me.materials.append(M['glassp']); o = link('Glass', me)
Ld = [(ring(r), .030) for r in Rs[1:5]]
for i in range(1, 5): Ld += [([(CX+r*cos(a), WY, CZ+r*sin(a)) for r in (Rs[i], Rs[i+1])], .024) for j in range(Ns[i]) for a in (2*pi*(j+.5*(i % 2))/Ns[i],)]
Ld += [([(CX+(Rs[4]+.52+.24*cos(b))*cos(a)-.24*sin(b)*sin(a)*1., WY-.01, CZ+(Rs[4]+.52+.24*cos(b))*sin(a)+.24*sin(b)*cos(a)) for b in np.linspace(0, 2*pi, 26)], .022) for a in 2*pi*(np.arange(24)+.5)/24]; tubes('Lead', Ld, 'iron_', None, 8)
O1, O2 = RR+.02, RR+1.15; Tc = []                                               # the stone rose: twenty-four cusped openings
for r, w in ((O1+.02, .13), (O1+.18, .07), (O2, .15), (O2-.17, .07), (O2+.30, .11)): Tc.append((ring(r, 300, WY-.12-.10*(w > .1)), w))
nq = 20
for j in range(nq):
    a = 2*pi*(j+.5)/nq; c = npa([CX+(O1+.60)*cos(a), WY-.10, CZ+(O1+.60)*sin(a)]); er, et = npa([cos(a), 0, sin(a)]), npa([-sin(a), 0, cos(a)]); Tc.append(([c+(er*cos(b)+et*sin(b))*(.235+.085*cos(4*b)) for b in np.linspace(0, 2*pi, 60)], .050)); Tc.append(([c+(er*cos(b)+et*sin(b))*.40 for b in np.linspace(0, 2*pi, 50)], .055))
    a = 2*pi*j/nq; Tc.append(([(CX+r*cos(a), WY-.14, CZ+r*sin(a)) for r in (O1+.1, O2-.1)], npa([.085, .060])))
tubes('Tracery', Tc, 'trac', None, 14); v = [(CX+r*cos(a), WY+.16, CZ+r*sin(a)) for r in (O1, O2+.3) for a in np.linspace(0, 2*pi, 160, endpoint=False)]; mesh('Back', v, [(i, (i+1) % 160, 160+(i+1) % 160, 160+i) for i in range(160)], 'iron_')
bosses = []; bv, bf = blk = lathe([(0, .17), (.05, .16), (.09, .10), (.12, .11), (.17, .06), (.19, 0)], 24)
for j in range(nq): a = 2*pi*j/nq; bosses.append(np.column_stack([npa([1., 0, 0]), npa([0, 0, 1.]), npa([0, -1., 0]), npa([CX+(O2+.13)*cos(a), WY-.26, CZ+(O2+.13)*sin(a)])]))
stamp('Boss', npa(bv), bf, npa(bosses), 'trac')
# wall: coursed blocks round the window, with an arch of long voussoirs
bvv = []; [bvv.append((x*(1-(.10 if d else 0)), y*(1-(.10 if d else 0)), z)) for d, z in ((0, -1), (0, .7), (1, 1)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; BV, BF = npa(bvv), [(j*4+i, j*4+(i+1) % 4, (j+1)*4+(i+1) % 4, (j+1)*4+i) for j in range(2) for i in range(4)]+[(8, 9, 10, 11)]; X = []; R3 = O2+.45; hh = .62
for k_ in range(34):
    z = -1+hh*k_; x = -11.-.5*(k_ % 2)
    while x < 11:
        L = g.uniform(.9, 1.5); xm = x+L/2
        for (xa, xb) in ((x, x+L),):
            dz = min(abs(z-CZ-hh/2), abs(z-CZ+hh/2)); cut = np.sqrt(max(0, (R3+.62)**2-dz*dz)); 
            if xb > CX-cut and xa < CX+cut: xa, xb = (xa, CX-cut) if xm < CX else (CX+cut, xb)
            if xb-xa > .12: X.append(npa([[(xb-xa)/2-.018, 0, 0, (xa+xb)/2], [0, 0, -.16, WY+.10+g.uniform(-.03, .03)], [0, hh/2-.018, 0, z]]))
        x += L
for j in range(44): a = 2*pi*j/44; er, et = npa([cos(a), 0, sin(a)]), npa([-sin(a), 0, cos(a)]); X.append(np.column_stack([et*(pi*(R3+.32)/44-.016), er*.33, npa([0, -.24, 0]), npa([CX, WY+.02, CZ])+er*(R3+.33)]))
stamp('Wall', BV, BF, npa(X), 'ston'); mesh('Mortar', [(-14, WY+.14, -2), (14, WY+.14, -2), (14, WY+.14, 24), (-14, WY+.14, 24)], [(0, 1, 2, 3)], 'iron_') if 0 else None
v = [(CX+r*cos(a), WY+.13, CZ+r*sin(a)) for r in (R3-.05, 26) for a in np.linspace(0, 2*pi, 160, endpoint=False)]; mesh('Mortar', v, [(i, (i+1) % 160, 160+(i+1) % 160, 160+i) for i in range(160)], 'ston')
# ---- the string heart: one thread, n to 2n, cusp at the top
NP = int(q_('NP', 180)); peg = lambda i, r=RR-.06, y=WY-.34: npa([CX+r*cos(-pi/2+2*pi*i/NP), y, CZ+r*sin(-pi/2+2*pi*i/NP)])
tubes('IronRing', [(ring(RR-.02, 300, WY-.24), .055), (ring(RR+.10, 300, WY-.20), .035)], 'iron_', None, 14); pv, pf = lathe([(0, .022), (.13, .020), (.135, .040), (.165, .036), (.175, 0)], 12); stamp('Peg', npa(pv), pf, npa([np.column_stack([npa([1., 0, 0]), npa([0, 0, 1.]), npa([0, -1., 0]), peg(i)+npa([0, .09, 0])]) for i in range(NP)]), 'silver')
St = []
def ply(a, m, b):
    """two-ply twisted yarn between two pegs"""
    L = np.linalg.norm(b-a); n = max(6, int(L/FL('PLY', .05))); u = np.linspace(0, 1, n)[:, None]; c = a*(1-u)+b*u+(m-(a+b)/2)*4*u*(1-u); d = (b-a)/L; e1 = np.cross(d, npa([0, 1., 0])); e2 = np.cross(d, e1); t = u*L*2*pi/.13
    return [(c+(e1*np.cos(t+f_)+e2*np.sin(t+f_))*.0075, .0095) for f_ in (0, pi)]
for i in range(1, NP):
    a, b = peg(i), peg((2*i) % NP); o_ = npa([0, -.03+g.uniform(-.03, .03), 0]); m = (a+b)/2+o_+npa([0, 0, -.006]); St += ply(a+o_, m, b+o_); St.append(([a+npa([.032*cos(t), -.02+.010*sin(3*t), .032*sin(t)]) for t in np.linspace(0, 2*pi, 14)], .0125))
tubes('Strings', St, 'redline', None, 6)
def rope(c, r=.0105, tw=22):
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]; T = np.gradient(c, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; A = np.cross(T, npa([.1, 1., .2])); A /= np.linalg.norm(A, axis=1)[:, None]; B = np.cross(T, A)
    for k_ in range(3): p = s*tw+k_*2*pi/3; tubes('Rope', [(c+r*1.15*(A*np.cos(p)[:, None]+B*np.sin(p)[:, None]), r)], 'redline', None, 6)
pv_ = P0.mean(0) if len(P0) else npa([2, -2, 5]); pg = P1.mean(0)
rope(spline([tuple(pg+npa([.05, -.3, -.2])), (pg[0]+1.0, -4.9, 5.30), (pg[0]*.45+pv_[0]*.55, -5.3, 4.98), (pv_[0]-1.0, -4.9, 5.35), tuple(pv_+npa([0, -.05, .1]))], 300)[:, :3], .016, 16)
# ---- candles: wax with drips on iron spikes, both sides, stepping up
fl_v, fl_f = lathe([(-.02, .012), (.02, .040), (.07, .056), (.13, .046), (.21, .020), (.28, 0)], 20); FX, FC, LP = [], [], []
def candle(x, y, z, r, h, seed):
    q = rnd(seed); D1 = [(q.uniform(0, 2*pi), q.uniform(.25, .85)*h, q.uniform(.022, .045)) for _ in range(9)]
    def f(p):
        a = np.arctan2(p[..., 1], p[..., 0]); rr = np.hypot(p[..., 0], p[..., 1]); d = np.maximum(rr-r*(1+.03*np.sin(3*a+seed)+.02*np.sin(p[..., 2]*5+a)), np.maximum(-p[..., 2], p[..., 2]-h-.03*np.sin(2*a+seed))); d = np.maximum(d, -np.maximum(rr-r*.72, h-.09-p[..., 2]))
        for an, ln, w in D1: c_ = (r*cos(an), r*sin(an)); d = su(d, cap(p, (c_[0], c_[1], h-.03), (c_[0]*1.03, c_[1]*1.03, h-ln), w), .03); d = su(d, ell(p, (c_[0]*1.05, c_[1]*1.05, h-ln), (w*1.35, w*1.35, w*1.9)), .03)
        return d
    o = sculpt('Candle', f, (-r*1.5, -r*1.5, -.02), (r*1.5, r*1.5, h+.1), .016, 'wax'); o.location = (x, y, z); tubes('Wick', [([(x, y, z+h-.1), (x+.008, y, z+h+.07)], .010)], 'iron_', None, 6); FX.append(np.column_stack([np.eye(3)*npa([1.25, 1.25, 1.35]), (x, y, z+h+.05)])); FC.append(np.column_stack([np.eye(3)*npa([.55, .55, .6]), (x, y, z+h+.06)])); LP.append((x, y, z+h+.2))
i = 0
for sx in (-1, 1):
    for x, y, z, r, h in ((4.55, 1.9, 6.4, .24, 1.7), (3.95, 1.5, 5.6, .20, 1.5), (5.05, 1.1, 5.4, .27, 1.3), (4.35, .7, 4.9, .22, 1.15), (5.0, .2, 4.3, .24, 1.1), (3.75, .3, 4.3, .17, 1.2), (4.45, -.3, 3.9, .2, .9)): i += 1; candle(sx*(x-.72)+g.uniform(-.1, .1), y, z+g.uniform(-.15, .25), r, h+g.uniform(-.2, .3), i); v_, f2 = lathe([(-.10, 0), (-.09, .10), (-.05, .16), (-.03, r*1.6), (.02, r*1.7), (.02, r*1.5), (0, 0)], 30); stamp('Pan', npa(v_), f2, npa([np.column_stack([np.eye(3), FX[-1][:, 3]-npa([0, 0, 0])])]), 'iron_').location.z = -(LP[-1][2]-.2)+(LP[-1][2]-.2-0) if 0 else 0
stamp('Flame', npa(fl_v), fl_f, npa(FX), 'flame'); stamp('FlameC', npa(fl_v), fl_f, npa(FC), 'flamec')
for p in LP[::2]: point('CL', p, 26, (1., .66, .36), .06)
# ---- roses banked up at the bottom
def rose(m_, seed=1):
    """hand-built rose: a tight spiral bud, then layers that open and roll their lips outward"""
    q = rnd(seed); P = []; U, T_ = np.meshgrid(np.linspace(-1, 1, 21), np.linspace(0, 1, 19)); fc = [(j*21+i, j*21+i+1, (j+1)*21+i+1, (j+1)*21+i) for j in range(18) for i in range(20)]; a0 = 0
    for la, (n_, L_, R0, op, sp) in enumerate(((3, .50, .045, .02, 1.75), (3, .56, .085, .06, 1.45), (4, .62, .13, .14, 1.15), (5, .70, .17, .30, .98), (5, .78, .21, .52, .92), (6, .84, .24, .66, .82), (6, .84, .26, .84, .74))):
        a0 += .9
        for i in range(n_):
            a = a0+2*pi*i/n_+q.uniform(-.12, .12); L = L_*q.uniform(.92, 1.08); o_ = op*q.uniform(.85, 1.15); lip = (.10+.16*op)*q.uniform(.7, 1.3); t = T_*(1-.20*np.abs(U)**3.2-.035*np.exp(-(U/.16)**2)*T_); wv = .022*np.sin(U*7+q.uniform(0, 6))*T_**3; roll = np.clip((t-.70)/.30, 0, 1)**2; th = o_*1.25*t**.8                                        # leans out as it rises
            rad = R0*(.35+.65*np.clip(t*3, 0, 1))+L*np.sin(th)*t*.95+lip*roll*(1+.35*U*U)*L*1.3+.10*L*np.sin(pi*t)*(1-o_*.6)+wv+.012*la; z = L*np.cos(th)*t-lip*roll**1.5*L*.9-.05*la-.10*o_*U*U*t; ang = a+U*sp*np.sin(pi*(.12+.60*T_))**.8/(1+.8*o_*t); P.append((np.stack([rad*np.cos(ang), rad*np.sin(ang), z], -1).reshape(-1, 3), fc, m_))
    return bloom('Rose', P)
def leafm():
    U, T_ = np.meshgrid(np.linspace(-1, 1, 17), np.linspace(0, 1, 41)); w = .36*np.sin(pi*T_**.80)**.85*(1+.10*(((T_*14) % 1)-.5)*(np.abs(U) > .95)); z = .10*np.abs(U)-.30*T_**2+.028*np.sin((T_*11-np.abs(U)*2.2)*2*pi*.5)*np.abs(U); return npa(np.stack([U*w, T_*1.15, z], -1).reshape(-1, 3)), [(j*17+i, j*17+i+1, (j+1)*17+i+1, (j+1)*17+i) for j in range(40) for i in range(16)]
RW, RB, RD = rose('rosw'), rose('rosb'), rose('rosr'); Lv = bloom('Leaf', [(*leafm(), 'lefb')]); Pp = []
for _ in range(9000):
    x, y = g.uniform(-6, 6), g.uniform(-5.2, -2.6); z = FL('RSZ', 5.15)+.10*abs(x)**1.45-.50*(-y-2.6)+.15*sin(x*2.3+y); s = g.uniform(.38, .66); p = npa([x, y, z])
    if all(np.linalg.norm(p-c)*1.0 > (s+t)*.66 for c, t in Pp): Pp.append((p, s))
for i, (p, s) in enumerate(Pp): m_ = RD if i % 17 == 3 else (RW if g.random() < .60 else RB); nr = npa([p[0]*.12+g.normal()*.22, -1.05+g.normal()*.2, .85]); put(m_, tuple(p), tuple(nr), s, g.uniform(0, 6.3)); [put(Lv, tuple(p+npa([g.normal()*s*.8, .12, g.normal()*s*.7])), (g.normal(), -1, g.normal()+.6), s*g.uniform(.5, .9), g.uniform(0, 6.3)) for _ in range(6)]
print('AT roses', len(Pp)); mesh('Under', [(-9, -4.8, 1.2), (9, -4.8, 1.2), (9, -1.2, 3.3), (-9, -1.2, 3.3)], [(0, 1, 2, 3)], 'iron_')
U_, V_ = np.meshgrid(np.linspace(-1, 1, 15), np.linspace(0, 1, 17)); w_ = .34*np.sin(pi*(.10+.80*V_**.8))**.75; pvv = np.stack([U_*w_, V_*.85-.06*(1-np.abs(U_))**2*(V_ > .9)-.42, .30*U_**2*w_/.34+.42*(V_-.45)**2-.10*np.clip(V_-.75, 0, 1)*4*np.abs(U_)+.015*np.sin(U_*9+V_*5)], -1).reshape(-1, 3); PM = bloom('Petal', [(pvv, [(j*15+i, j*15+i+1, (j+1)*15+i+1, (j+1)*15+i) for j in range(16) for i in range(14)], 'rosr')]); [put(PM, (lambda x: (x, g.uniform(-1.5, 1.8), g.uniform(10.6, 16) if abs(x) < 3.4 else g.uniform(6, 16)))(g.uniform(-4.6, 4.6)), tuple(g.normal(size=3)), g.uniform(.28, .46), g.uniform(0, 6.3)) for _ in range(int(q_('PETALS', 26)))]
# ---- light: cold window from behind, soft white key so black cloth reads, thin rims
world((.10, .10, .12), .35); lamp('Key', (-5, -13, 13), (0, -1, 8), 5, FL('KEY', 1500), (1, .97, .95)); lamp('Fill', (8, -12, 6), (0, -1, 7), 7, 520, (.85, .90, 1)); lamp('RimL', (-7, 2.6, 13), (-1, -1, 8), 2., 1500, (.92, .95, 1)); lamp('RimR', (7.5, 2.6, 13), (1.5, 0, 8), 2., 1700, (.92, .95, 1)); lamp('Top', (0, -2, 18), (0, 2, 9), 4, 700, (.9, .93, 1)); lamp('WallL', (0, -7, 20), (0, 3, 12), 8, 1500, (.9, .93, 1))
camera((FL('CX', 0), FL('CY', -25), FL('CH', 8.2)), (FL('CX', 0), 0, FL('AZ', 10.1)), FL('LENS', 69.5), fstop=FL('FST', 9), focus=(0, -1.6, 8)); shoot(bounces=6)
