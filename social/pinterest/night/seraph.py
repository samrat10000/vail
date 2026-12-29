import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(21)
# ---- materials
def porcelain(name, c, crack=True):
    k = pbr(name, c, .22, 0, .5, coat=.7, sub=.12); B = k.b.inputs; B['Subsurface Radius'].default_value = (.12, .08, .05); B['Subsurface Scale'].default_value = .08; a = k.noise(2, 7); base = k.mix(k.ramp(a, .35, .7), c, tuple(x*.90 for x in c)); base = k.mix(k.math('MULTIPLY', cavity(k, .12), .55), base, (.42, .30, .18))
    if crack:
        vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 1.15; w = k.n('VectorMath', operation='ADD'); nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 1.7; nn.inputs['Detail'].default_value = 8; k.l(k.coord(), nn.inputs['Vector']); k.l(k.co, w.inputs[0]); k.l(nn.outputs['Color'], w.inputs[1]); k.l(w.outputs[0], vo.inputs['Vector']); cr = k.math('MULTIPLY', k.ramp(vo.outputs['Distance'], .020, .011), k.ramp(k.noise(.8, 3), .44, .50)); base = k.mix(cr, base, (.86, .55, .16)); k.l(cr, B['Metallic']); k.l(k.bump(cr, .5, .012), B['Normal'])
    k.l(base, B['Base Color']); return k
porcelain('porc', (.86, .83, .78)); k = pbr('cloud', (.84, .84, .86), .95, 0, .2, sheen=.3, sub=.1); k.l(k.mix(cavity(k, .5, .3, .95), (.86, .85, .84), (.40, .50, .64)), k.b.inputs['Base Color']); k.l(k.bump(k.noise(4, 9, rough=.62), .35, .05), k.b.inputs['Normal']); metal('gold', (.90, .60, .20), (.16, .07, .02), .22, 2.2, .5, .10); metal('goldfine', (.92, .62, .22), (.2, .09, .02), .20, 6, .5, .05); cloth('robe', (.80, .76, .69), (.60, .53, .44), weave=80, dirt=.5)
k = pbr('feather', (.86, .83, .78), .55, 0, .35, sheen=.25); g = k.n('NewGeometry'); uv = k.n('UVMap').outputs[0]; sp = k.n('SeparateXYZ'); k.l(uv, sp.inputs[0]); u, v = sp.outputs[0], sp.outputs[1]; ax = k.math('ABSOLUTE', k.math('SUBTRACT', u, .5)); barb = k.math('SINE', k.math('MULTIPLY', k.math('ADD', v, k.math('MULTIPLY', ax, -.55)), 420.)); c = k.mix(k.ramp(v, .55, 1.), (.88, .85, .80), (.80, .52, .20)); c = k.mix(k.math('MULTIPLY', k.ramp(barb, -.2, .9), .22), c, (.42, .32, .22)); c = k.mix(k.ramp(ax, .035, .015), c, (.70, .48, .22)); h = k.n('HueSaturation'); k.l(k.ramp(g.outputs['Random Per Island'], -1.5, 1.1), h.inputs['Value']); k.l(c, h.inputs['Color']); c = k.mix(k.math('MULTIPLY', cavity(k, .10, .3, .9), .6), h.outputs[0], (.30, .20, .13)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(barb, .35, .004), k.b.inputs['Normal'])
tr = k.n('BsdfTranslucent'); k.l(c, tr.inputs[0]); mx = k.n('MixShader'); mx.inputs[0].default_value = .22; k.l(k.b.outputs[0], mx.inputs[1]); k.l(tr.outputs[0], mx.inputs[2]); k.l(mx.outputs[0], k.out.inputs[0])
k = pbr('eyeball', (.85, .82, .78), .05, 0, .6, coat=1); sp = k.n('SeparateXYZ'); at_ = k.n('Attribute', attribute_name='loc'); k.l(at_.outputs['Vector'], sp.inputs[0]); x_, y_, z_ = sp.outputs; rd = k.math('SQRT', k.math('ADD', k.math('POWER', x_, 2.), k.math('POWER', y_, 2.))); fr = k.math('GREATER_THAN', z_, 0.); an = k.math('ARCTAN2', y_, x_); cb = k.n('CombineXYZ'); k.l(k.math('MULTIPLY', an, 5.), cb.inputs[0]); k.l(k.math('MULTIPLY', rd, 2.), cb.inputs[1]); fb = k.noise(2.5, 5, cb.outputs[0], .75); ir = k.mix(k.ramp(rd, .20, .52), (.80, .55, .16), (.05, .22, .45)); ir = k.mix(k.ramp(fb, .42, .62), ir, (.02, .07, .16)); ir = k.mix(k.ramp(rd, .235, .215), ir, (.002, .002, .003)); ir = k.mix(k.ramp(rd, .50, .56), ir, (.01, .015, .03)); w_ = k.mix(k.ramp(rd, .60, 1.), (.86, .84, .80), (.62, .34, .26)); k.l(k.mix(k.math('MULTIPLY', k.ramp(rd, .60, .57), fr), w_, ir), k.b.inputs['Base Color'])
# ---- feather shape with uv, camber and split barbs
def feather(seed, slim=1.):
    g = rnd(seed); nu, nv = 9, 30; v, uv, f = [], [], []; cuts = sorted(g.uniform(.35, .95) for _ in range(5))
    for j in range(nv):
        t = j/(nv-1); w = .115*slim*(min(1, t*7)**.6)*(1-max(0, (t-.72)/.28)**2.2)**.5+.001
        for i in range(nu):
            s = i/(nu-1)*2-1; asym = 1.0 if s < 0 else .72; no = sum(max(0, 1-abs(t-c-.06*abs(s))/.018) for c in cuts[:3 if s < 0 else 2])*abs(s)**2*.35; v.append((s*w*asym*(1-no)+.05*t*t, .055*(1-s*s)*0+.030*abs(s)**2*1.4*w/.115-.10*t*t*.6, t-.03*abs(s))); uv.append((s*.5+.5, t))
    f = [(j*nu+i, j*nu+i+1, (j+1)*nu+i+1, (j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)]; return np.array(v, 'f4'), np.array(uv, 'f4'), np.array(f, 'i4')
SH = [feather(i) for i in range(5)]
class Coll:
    def __init__(s): s.v, s.uv, s.f, s.o = [], [], [], 0
    def add(s, base, tip, nrm, width, side_curl=0.):
        v, uv, f = SH[q.randrange(5)]; base, tip = np.asarray(base, 'f4'), np.asarray(tip, 'f4'); z = tip-base; L = np.linalg.norm(z); z = z/L; n = np.asarray(nrm, 'f4'); n = n-z*(n@z); n /= np.linalg.norm(n); x = np.cross(n, z)*-1; w = v.copy(); w[:, 0] = w[:, 0]*width/.115*1.+side_curl*L*v[:, 2]**2; w[:, 1] = w[:, 1]*L; w[:, 2] *= L; s.v.append(base+w[:, :1]*x-w[:, 1:2]*n+w[:, 2:]*z); s.uv.append(uv); s.f.append(f+s.o); s.o += len(v)
    def make(s, name, parent=None):
        o = mesh(name, np.vstack(s.v), np.vstack(s.f), 'feather', parent); u = np.vstack(s.uv); l = o.data.uv_layers.new(name='UVMap'); idx = np.empty(len(o.data.loops), 'i4'); o.data.loops.foreach_get('vertex_index', idx); l.data.foreach_set('uv', u[idx].ravel()); return o
def wing(P, tips, n1, len_, seed, yoff):
    """P: control rows of the arm bone (x, y, z). tips: angle in degrees of the feather at root and at wrist end, 90 is straight up"""
    global EYES; C = spline(P, 200); W = Coll(); a0, a1 = tips; T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    for row, (n, l0, l1, wd, y0, up_) in enumerate(((n1, .62, 1.0, .118, .06, 0.), (n1, .46, .62, .108, -.02, .02), (n1+6, .30, .40, .090, -.08, .05), (n1+12, .19, .25, .070, -.13, .08), (n1+20, .12, .15, .050, -.17, .11))):
        for i in range(n):
            t = (i+.5)/n; t2 = min(1, t*1.0); p = C[int(t*199)]; a = D(a0+(a1-a0)*t2**1.25+q.uniform(-1.5, 1.5)); L = len_*(l0+(l1-l0)*sin(min(1, t*1.12)*pi/2)**1.5)*q.uniform(.96, 1.04); d = np.array([cos(a), 0, sin(a)]); b = p+np.array([0, y0-.012*(i % 2), 0])-d*up_*.6; W.add(b, b+d*L+np.array([0, .10*L, 0]), (0, -1, 0), wd*(1.15 if row < 2 else 1)*(.8+.3*t), q.uniform(-.02, .02)+.05*(1 if C[-1][0] > 0 else -1))
    return W, C
EY = []
ALL = []
for s in (-1, 1):
    for P, tp, n, ln, ey in (
        ([(.50, .55, .55), (1.05, .62, 1.55), (1.55, .60, 2.35), (1.50, .55, 3.15), (1.15, .50, 3.75)], (28, 112), 24, 2.0, (.25, .5, .74)),
        ([(.55, .45, .30), (1.25, .40, .85), (1.95, .30, 1.10), (2.50, .25, .98), (2.80, .25, .76)], (-78, -16), 26, 1.98, (.30, .55, .80)),
        ([(.45, .10, -.10), (.85, -.10, -.75), (1.02, -.18, -1.55), (.85, -.20, -2.30), (.55, -.20, -2.75)], (-38, -96), 22, 1.55, (.35, .65))):
        P = [(s*x, y+(.62 if z > -.05 else .25), z) for x, y, z in P]; a = tp if s > 0 else (180-tp[0], 180-tp[1]); W, C = wing(P, a, n, ln, 1, 0); W.make('Wing'); t = np.linspace(0, 1, 200); tubes('Arm bone', [(C+np.array([0, -.16, 0]), .105*(1-t*.62))], 'porc', None, 16); EY += [(C[int(e*199)]+np.array([0, -.245, 0]), .125*(1-.25*e)) for e in ey]
# ---- body: robe over a block torso, porcelain arms, cube head
B = empty('Body', (0, 0, 0)); rb = lambda p: box(p, (0, 0, -.05), (1.0, .50, 1.0), .16)+folds(p*np.array([1, 1, .5], 'f4'), .055, 3, 1.9, .12); sculpt('Torso', rb, (-1.2, -.7, -1.2), (1.2, .7, 1.1), .016, 'robe', B)
def skirt(u, v): a = u*2*pi+.18*sin(v*2.2)*sin(u*31); x, y = rrect(np.array([u]), 1.0+.0*v, .52); f = 1+(.03+.11*v)*sin(a*15+2*sin(v*3))+.045*v*sin(a*37+v*4); return (float(x[0])*(1-.18*v)*f, float(y[0])*(1+.25*v)*f, -.95-2.75*v-.12*v*sin(a*9))
drape('Skirt', skirt, 320, 80, 'robe', B, .015); rim(1.03, .535, -.80, .055, 'gold', B); rim(1.03, .535, -.93, .030, 'gold', B); rim(1.02, .52, .86, .035, 'gold', B)
for s in (-1, 1):
    u_, l_ = ik('Arm', (s*1.44, -.05, .62), (s*1.62, -1.02, -.62), 1.0, 1.0, (s*.9, .35, -.6), B); sculpt('Sleeve', lambda p: box(p, (0, 0, -.5), (.46, .46, .62), .15)+folds(p, .04, 5, 2, .2), (-.65, -.65, -1.3), (.65, .65, .25), .017, 'robe', u_); rbox('Arm', (.40, .40, .52), 'porc', l_, (0, 0, -.50), .13); [rim(.425, .425, -z, .030, 'gold', l_, m=80) for z in (.30, .40, .86)]
    H_ = orient(empty('Hand', parent=B), (s*1.66, -1.10, -.72), (s*.38, -.70, .10), (0, .22, 1)); o = sculpt('Palm', palm, (-.75, -.62, -.85), (.56, .5, .5), .012, 'porc', H_); o.scale = (s, 1, 1)
HD = empty('Head', (0, -.10, 1.86), (6, 0, 0), B); HD.scale = (1.24,)*3; sculpt('Cube', lambda p: box(p, (0, 0, 0), (.64, .62, .64), .13), (-.75,)*3, (.75,)*3, .015, 'porc', HD); rbox('Neck', (.30, .28, .22), 'porc', HD, (0, 0, -.72), .08); rim(.33, .31, -.70, .03, 'gold', HD, m=80)
# stole, sun plate, chains
engraved('stole', (.80, .54, .20), (.93, .80, .55), scale=.62, r=.26, dark=(.16, .07, .02), deep=.03, wear=.4)
for s in (-1, 1):
    def st(u, v, s=s): z = 1.02-4.35*v; w = .15+.05*v; f = (-.555 if z > -.95 else -.60-.13*((-.95-z)/2.6)); return (s*(.50+.02*v)+(u-.5)*2*w, f-.035-.02*sin(v*9+s), z)
    drape('Stole', st, 14, 160, 'stole', B, .035); tubes('Stole edge', [([st(e, v) for v in np.linspace(0, 1, 90)], .016) for e in (0, 1)], 'goldfine', B, 8); it = [([V(st(u, 1)), V(st(u, 1))+V((0, -.01, -.22-.03*sin(u*40)))], .012) for u in np.linspace(.02, .98, 15)]; tubes('Tassels', it, 'goldfine', B, 6); o = drape('Collar', lambda u, v, s=s: (s*(.50+(u-.5)*.30), -.56+1.12*v, 1.045+.02*sin(v*pi)), 8, 30, 'stole', B, .03)
su_ = [(V((cos(a)*r, -.60, sin(a)*r+.18))) for a, r in ()]
sculpt('Sun plate', lambda p: su(ell(p, (0, -.52, .16), (.21, .13, .21)), np.maximum(np.abs(p[..., 1]+.55)-.022, np.hypot(p[..., 0], p[..., 2]-.16)-(.27+.075*np.cos(np.arctan2(p[..., 2]-.16, p[..., 0])*16))), .02), (-.4, -.75, -.25), (.4, -.45, .6), .0075, 'gold', B); EY.append((np.array((0, -.60, .16)), .135))
for r, d_, n_ in ((.42, .50, 40), (.42, .72, 52)): tubes('Chain', [([(x*r/.42, -.575-.02*cos(x*3.5), .86-d_*(1-(x/.42)**2)) for x in np.linspace(-.42, .42, 60)], .012)], 'goldfine', B, 8); rivets([(x, -.60, .86-d_*(1-(x/.42)**2)) for x in np.linspace(-.40, .40, n_//2)], [(0, -1, 0)]*(n_//2), .022, 'goldfine', B)
# one great eye set into the cube, gold lids and lashes
def ring(name, cx, cz, a, b, r, mat, par, y=-.63): t = np.linspace(0, 2*pi, 120); return tubes(name, [([(cx+a*cos(x), y, cz+b*sin(x)*(1-.28*abs(cos(x))**3)) for x in t], r)], mat, par, 10)
sculpt('Lid', lambda p: np.maximum(np.maximum(np.maximum(ell(p, (0, -.42, 0), (.42, .30, .36)), -ell(p, (0, -.60, 0), (.36, .26, .215))), -ell(p, (0, -.36, 0), (.27, .27, .27))), p[..., 1]+.40), (-.6, -.9, -.5), (.6, -.2, .5), .009, 'gold', HD); EY.append((np.array(HD.matrix_world@V((0, 0, 0))), 0)); tubes('Lashes', [([V((.40*cos(a), -.60, .30*sin(a))), V((.52*cos(a), -.66, .43*sin(a))), V((.60*cos(a)*(1.12 if i % 2 else 1), -.66, .53*sin(a)*(1.12 if i % 2 else 1)))], [.022, .015, .002]) for i, a in enumerate(np.linspace(0, 2*pi, 28, endpoint=False))], 'gold', HD, 8)
# ---- all the eyes as one mesh with their own local coordinate
na, nb = 32, 18; sv = np.array([(sin(b)*cos(a), sin(b)*sin(a), cos(b)) for b in np.linspace(.0001, pi, nb) for a in np.linspace(0, 2*pi, na, endpoint=False)], 'f4'); sf = np.array([(j*na+i, (j+1)*na+i, (j+1)*na+(i+1) % na, j*na+(i+1) % na) for j in range(nb-1) for i in range(na)]); X, LID = [], []
def eye(p, r, look=(0, -1, 0), lid=True, roll=0.):
    z = V(look).normalized(); x = V((1, 0, 0)); x = (x-x.dot(z)*z).normalized(); y = z.cross(x); R = Matrix((x, y, z)).transposed(); X.append(np.column_stack([np.array(R)*r, np.array(p)]))
    if lid:
        R2 = R@Matrix.Rotation(roll, 3, 'Z')
        for sg in (1, -1):
            for lay in range(3): t = np.linspace(0, pi, 26); LID.append(([V(p)+R2@V((cos(a)*r*(1.42+.10*lay), sg*sin(a)*r*(.70+.17*lay), r*(.66-.16*lay)*(1-.35*abs(cos(a))**2))) for a in t], r*(.15-.02*lay)*np.sin(np.clip(t*1.0+.25, 0, pi-.12))**.4))
for p, r in EY:
    if r: eye(p, r, (q.uniform(-.25, .25)-p[0]*.12, -1, -.25-p[2]*.06), True, q.uniform(-.5, .5))
hm = B.matrix_world@HD.matrix_basis; eye(np.array(hm@V((0, -.40, 0))), .325, hm.to_3x3()@V((0, -1, -.16)), False)
# ---- three turning rings, eyes along each
RC = V((0, .78, 1.86))
for R0, tilt, n, w in ((1.34, (84, 9, 0), 12, .10), (1.78, (80, -12, 13), 16, .085), (2.20, (87, 5, 40), 0, .030)):
    M3 = Euler([D(a) for a in tilt]).to_matrix(); t = np.linspace(0, 2*pi, 200); prof = [(-w, -.045), (-w*.8, .0), (-w, .045), (w, .045), (w*.8, 0), (w, -.045)]; v = [RC+M3@V(((R0+px)*cos(a), (R0+px)*sin(a), pz)) for a in t[:-1] for px, pz in prof]; o = mesh('Halo', v, [(i*6+j, ((i+1) % 199)*6+j, ((i+1) % 199)*6+(j+1) % 6, i*6+(j+1) % 6) for i in range(199) for j in range(6)], 'gold', None, False); b = o.modifiers.new('b', 'BEVEL'); b.width = .010; b.segments = 2
    for i in range(n): a = 2*pi*i/n+.2; p = RC+M3@V((R0*cos(a), R0*sin(a), 0)); eye(np.array(p), .112, (p-RC)*.55+V((0, -1.2, 0)), True, a)
    if n: rivets([RC+M3@V((R0*cos(a), R0*sin(a), .045)) for a in np.linspace(0, 2*pi, n*4, endpoint=False)], [M3@V((0, 0, 1))]*(n*4), .024, 'goldfine', None)
o = stamp('Eyes', sv, sf, np.array(X), 'eyeball'); at = o.data.attributes.new('loc', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', np.tile(sv, (len(X), 1)).ravel()); tubes('Lids', LID, 'gold', None, 8)
# ---- sunburst: long gold needles and dots behind everything
it = []
for i in range(120): a = 2*pi*i/120; L = (6.2, 4.4, 5.2, 4.4)[i % 4]; it.append(([RC+V((cos(a)*2.55, 1.6, sin(a)*2.55)), RC+V((cos(a)*L, 1.6, sin(a)*L))], [.022 if i % 4 == 0 else .011, .003]))
tubes('Burst', it, 'goldfine', None, 6); [tubes('Burst ring', [([RC+V((cos(a)*r, 1.6, sin(a)*r)) for a in np.linspace(0, 2*pi, 240)], w)], 'goldfine', None, 8) for r, w in ((2.55, .026), (2.68, .010), (4.05, .012))]
rivets([RC+V((cos(a)*4.4+0, 1.58, sin(a)*4.4)) for a in np.linspace(0, 2*pi, 60, endpoint=False)], [(0, -1, 0)]*60, .035, 'goldfine', None)
# ---- porcelain clouds and the visitor
def cloud(name, c, w, h, seed, n=64):
    g = np.random.default_rng(seed); S_ = [(g.uniform(-w, w), g.uniform(-.5, .5), 0) for _ in range(n)]; S_ = [(x, y, h*(1-(x/w)**2)*g.uniform(.15, 1), h*(.12+.42*g.random()**1.6)*(1.15-.6*abs(x/w))) for x, y, _ in S_]
    def f(p):
        d = p[..., 2]+.0; d = np.full(p.shape[:3], 9., 'f4')
        for x, y, z, r in S_: d = su(d, np.linalg.norm(p-np.array([x, y, z], "f4"), axis=-1)-r, .26)
        d = d-.075*h*(1-2.6*np.sqrt(fnoise(p, 2.4/h, seed, 1)**2+.02))-.035*h*(1-2.6*np.sqrt(fnoise(p, 5.5/h, seed+5, 1)**2+.02))
        return np.maximum(d, -p[..., 2]-h*.45)
    o = sculpt(name, f, (-w-h*.8, -.5-h*.8, -h*.8), (w+h*.8, .5+h*.8, h*1.75), max(.018, h*.022), 'cloud'); o.location = c; return o
cloud('Cloud a', (-2.6, .2, -4.0), 1.9, .95, 1); cloud('Cloud b', (2.7, .1, -4.05), 1.9, 1.0, 2); cloud('Cloud c', (0, .7, -4.3), 2.2, .85, 3); cloud('Cloud d', (-1.55, -1.1, -4.75), 1.6, .72, 4); cloud('Cloud e', (1.75, -1.2, -4.8), 1.7, .75, 5); cloud('Cloud f', (.1, -2.1, -5.15), 2.4, .70, 6); cloud('Cloud g', (-3.6, .9, -2.7), .9, .5, 7, 14); cloud('Cloud h', (3.75, .9, -2.35), .8, .45, 8, 14)
for i in range(7): rbox('Step', (.62-.03*i, .16, .055), 'porc', None, (0, -2.55+.20*i, -4.50+.11*i), .02)
G_ = empty('Visitor', (0, -1.30, -3.785), (0, 0, 6)); u = .092; cloth('coat', (.55, .07, .045), (.34, .03, .025), weave=200); cloth('jean', (.05, .08, .16), weave=200); pbr('hairb', (.02, .014, .012), .5); skinmat('skin', (.55, .33, .22))
rbox('T', (1*u, .5*u, 1*u), 'coat', G_, (0, 0, 3*u), .012); rbox('H', (.60*u, .60*u, .58*u), 'skin', G_, (0, 0, 4.62*u), .017); rbox('Hair', (.65*u, .62*u, .42*u), 'hairb', G_, (0, -.06*u, 4.88*u), .02); [rbox('L', (.47*u, .47*u, 1*u), 'jean', G_, (s*.5*u, 0, 1*u), .012) for s in (-1, 1)]; [rbox('A', (.46*u, .46*u, 1*u), 'coat', G_, (s*1.55*u, 0, 3*u), .012, rot_=(0, s*-6, 0)) for s in (-1, 1)]
# loose feathers drifting down
W = Coll()
for _ in range(26): p = np.array([q.uniform(-3, 3), q.uniform(-2.2, .3), q.uniform(-4.2, 2.6)]); p[0] = p[0] if p[2] < 0 or abs(p[0]) > 1.6 else 2.2*np.sign(p[0]); d = np.array([q.gauss(0, 1), q.gauss(0, .5), q.gauss(0, .5)]); d /= np.linalg.norm(d); W.add(p, p+d*q.uniform(.22, .42), (q.gauss(0, .5), -1, q.gauss(0, .5)), .035, q.uniform(-.2, .2))
W.make('Loose')
# ---- sky wall, lights
k = emit('sky', (1, 1, 1), 1); em = [n for n in k.t.nodes if n.type == 'EMISSION'][0]; sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); dx, dz = sp.outputs[0], k.math('SUBTRACT', sp.outputs[2], 1.72); r1 = k.math('SQRT', k.math('ADD', k.math('MULTIPLY', dx, dx), k.math('MULTIPLY', dz, dz))); c = k.mix(k.ramp(r1, .6, 7.5), (.92, .70, .42), (.045, .12, .25)); c = k.mix(k.math('MULTIPLY', k.ramp(k.noise(.55, 9, rough=.62), .42, .72), .28), c, (.42, .46, .52)); k.l(c, em.inputs[0]); mesh('Sky', [(-14, 4.2, -14), (14, 4.2, -14), (14, 4.2, 14), (-14, 4.2, 14)], [(0, 1, 2, 3)], 'sky', None, False)
world((.55, .65, .82), .30); lamp('Key', (-4.5, -7.5, 8.5), (0, 0, .4), 2.0, 1150, (1, .92, .80)); lamp('Fill', (6, -8, -1), (0, 0, 0), 5, 210, (.68, .82, 1)); lamp('Halo back', (0, 3.4, 2.2), (0, -3, 1.4), 2.4, 330, (1, .84, .58)); lamp('Top', (3, 1.5, 7.5), (0, 0, 0), 1.5, 380, (1, .88, .70)); lamp('Low', (0, -5, -6), (0, 0, -1), 3, 90, (.85, .88, 1))
camera((0, -24, -.5), (0, 0, -.22), 73); shoot()
