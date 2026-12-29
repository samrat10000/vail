"""HERMIT CITY: a giant hermit crab wades through a warm sea with a spiral town on its shell"""
import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(77); npa = np.array; g = np.random.default_rng(9)
X_, Y_, Z_ = (lambda p: p[..., 0]), (lambda p: p[..., 1]), (lambda p: p[..., 2])
def toy(name, c, r=.6, var=.3, bump_=.25, sc=6, isl=.25):
    k = pbr(name, c, r, 0, .4); n = k.noise(sc, 6, rough=.65); ge = k.n('NewGeometry'); e = k.mix(k.ramp(n, .3, .7), c, tuple(x*(1-var) for x in c)); e = k.mix(k.math('MULTIPLY', ge.outputs['Random Per Island'], isl*2), e, tuple(x*.55 for x in c)); e = k.mix(k.math('MULTIPLY', cavity(k, .12, .4, .95), .7), e, tuple(x*.14 for x in c)); k.l(e, k.b.inputs['Base Color']); k.l(k.bump(k.noise(sc*4, 5), bump_, .02), k.b.inputs['Normal']); return k
toy('wallw', (.86, .80, .68)); toy('wally', (.88, .60, .26)); toy('wallp', (.86, .42, .34)); toy('wallb', (.30, .56, .62)); toy('roofr', (.62, .11, .045), .7, .4, .6, 9, .4); toy('roofb', (.05, .24, .34), .7, .4, .6, 9, .4); toy('roofo', (.80, .30, .06), .7, .4, .6, 9, .4); toy('wood', (.30, .15, .07), .75, .4, .5, 14); toy('woodl', (.56, .34, .17), .75, .4, .5, 14); toy('white', (.88, .86, .80), .5, .1); toy('red', (.75, .06, .04), .45, .1); toy('teal', (.03, .38, .40), .5, .1); toy('yel', (.92, .60, .08), .5, .1); toy('blue', (.06, .18, .55), .5, .1); toy('dark', (.05, .045, .05), .5, .1); toy('leaf', (.10, .32, .06), .6, .5, .5, 14, .5); toy('stonep', (.52, .44, .36), .85, .4, .7, 7, .4); emit('win', (1., .60, .20), 4.5); emit('lampl', (1., .74, .36), 9.); metal('gold', (.92, .60, .18), scale=3, r=.25, wear=.3); leaf_mat('palm', (.10, .30, .05), (.22, .42, .07), .35)
k = pbr('crab', (.80, .16, .04), .34, 0, .5, coat=.45, sub=.08); m = k.math; sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); n1, n2 = k.noise(1.1, 7, rough=.6), k.noise(6, 6, rough=.7); c = k.mix(k.ramp(n1, .32, .68), (.86, .20, .035), (.50, .035, .025)); c = k.mix(m('MULTIPLY', k.ramp(n2, .54, .66), .75), c, (.98, .56, .22)); c = k.mix(k.ramp(sp.outputs[2], 1.0, -.1), c, (.92, .62, .36)); c = k.mix(m('MULTIPLY', cavity(k, .20, .35, .95), .85), c, (.13, .012, .015)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(n2, .5, .03, k.bump(k.noise(24, 4), .4, .01)), k.b.inputs['Normal'])
pbr('tip', (.10, .025, .03), .25, 0, .5, coat=.6); pbr('horn', (.95, .74, .46), .35, 0, .5, coat=.4); pbr('eye', (.004, .004, .006), .03, 0, .8, coat=1.); pbr('sclera', (.9, .88, .84), .2)
k = pbr('shell', (.9, .7, .55), .38, 0, .5, coat=.35, sub=.06); m = k.math; sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); an = m('ARCTAN2', sp.outputs[1], sp.outputs[0]); n = k.noise(1.2, 7, rough=.6); w = m('SINE', m('ADD', m('MULTIPLY', an, 22), m('MULTIPLY', n, 5))); z_ = m('SINE', m('ADD', m('MULTIPLY', sp.outputs[2], 5.2), m('ADD', m('MULTIPLY', n, 6), m('MULTIPLY', an, -1.4)))); c = k.mix(k.ramp(z_, -.3, .5), (.90, .76, .60), (.78, .34, .25)); c = k.mix(m('MULTIPLY', k.ramp(w, .2, .95), .35), c, (.45, .14, .14)); c = k.mix(m('MULTIPLY', cavity(k, .30, .35, .95), .8), c, (.12, .035, .04)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(w, .35, .05, k.bump(k.noise(14, 6), .35, .02)), k.b.inputs['Normal'])
# ---------------------------------------------------------------- shell: every whorl is a street
Z0, PI_, TOP = 3.45, 1.72, 12.3
SH = empty('ShellE', (.15, .9, 0), (-3, 4, 0)); Rz = lambda z: .62+3.10*np.clip((TOP+.5-z)/(TOP+.5-Z0), 0, 1.25)**.92
def shellf(p):
    rho = np.hypot(X_(p), Y_(p)); th = np.arctan2(Y_(p), X_(p))/(2*pi); z = Z_(p); f = (z-Z0)/PI_-th; fr = f-np.floor(f); lip = np.clip(.34+.115*Rz(z), .30, .80); r = Rz(z)+lip*(.10+.90*fr**1.9)-.10*np.exp(-(fr/.05)**2)+.035*np.cos(th*2*pi*22)*(.25+.75*fr); d = (rho-r)*.72; bot = ell(p, (0, 0, Z0+.9), (4.75, 4.75, 2.1)); d = np.where(z < Z0+.9, np.minimum(np.maximum(d, bot), bot+0), d); return np.maximum(d, z-TOP)
sculpt('Shell', shellf, (-5.2, -5.2, 1.0), (5.2, 5.2, 12.6), .055, 'shell', SH)
BX, PR = {}, {}; 
def frame(x, y, z, ang, s=1.):                       # local x along the street, -y outwards
    o = npa([cos(ang), sin(ang), 0]); t = npa([-sin(ang), cos(ang), 0]); return np.column_stack([t*s, -o*s, npa([0, 0, 1.])*s, npa([x, y, z])])
def bx(F, mat, c, h, tilt=0, store=BX):
    A = F[:, :3]; Rt = npa(Matrix.Rotation(D(tilt), 3, 'X')); store.setdefault(mat, []).append(np.column_stack([A@Rt@np.diag(h), F[:, 3]+A@npa(c, 'f8')]))
def ledge(u): z = Z0+PI_*u; a = 2*pi*u; lip = float(np.clip(.34+.115*Rz(z), .30, .80)); return z, a, float(Rz(z)), lip
def house(u, s, sd_):
    r = rnd(sd_); z, a, R, lip = ledge(u); wdt = r.uniform(.30, .44)*s; dep = .26*s; ht = r.choice((.34, .46, .62, .72))*s; ro = R+.12+dep*.9; F = frame(ro*cos(a), ro*sin(a), z-.03, a); wm = r.choice(('wallw', 'wallw', 'wally', 'wallp', 'wallb')); rm = r.choice(('roofr', 'roofr', 'roofb', 'roofo'))
    bx(F, wm, (0, 0, ht), (wdt, dep, ht)); bx(F, 'stonep', (0, 0, .05*s), (wdt*1.05, dep*1.06, .07*s)); PR.setdefault(rm, []).append(np.column_stack([F[:, 0]*wdt*1.18, F[:, 1]*dep*1.32, F[:, 2]*.36*s, F[:, 3]+F[:, 2]*ht*2])); bx(F, 'woodl', (0, -dep*1.02, ht*2-.01), (wdt*1.1, .02, .025*s))
    bx(F, 'wood', (-wdt*.35, -dep*1.02, .17*s), (.075*s, .015, .17*s)); bx(F, 'gold', (-wdt*.35+.045*s, -dep*1.09, .17*s), (.012, .012, .012))
    fl = 1 if ht < .4*s else 2
    for f in range(fl):
        for x in ((wdt*.42,) if f == 0 else (-wdt*.45, wdt*.42)): zz = (.24+.52*f)*s; bx(F, 'white', (x, -dep*1.01, zz), (.088*s, .015, .105*s)); bx(F, 'win', (x, -dep*1.05, zz), (.066*s, .012, .083*s)); bx(F, 'white', (x, -dep*1.09, zz), (.007, .012, .083*s)); bx(F, r.choice(('teal', 'red', 'blue')), (x-.125*s, -dep*1.03, zz), (.032*s, .014, .105*s)); bx(F, r.choice(('teal', 'red', 'blue')), (x+.125*s, -dep*1.03, zz), (.032*s, .014, .105*s)); bx(F, 'wood', (x, -dep*1.12, zz-.125*s), (.10*s, .035, .022*s)); [bx(F, m_, (x+dx*s, -dep*1.14, zz-.085*s), (.022*s, .022*s, .022*s)) for dx, m_ in ((-.06, 'leaf'), (-.02, 'red'), (.03, 'leaf'), (.065, 'yel'))]
    if r.random() < .55: bx(F, 'stonep', (wdt*.55, .06, ht*2+.27*s), (.055*s, .055*s, .20*s)); bx(F, 'dark', (wdt*.55, .06, ht*2+.48*s), (.065*s, .065*s, .02))
    if r.random() < .45: [bx(F, ('red', 'white')[j % 2], (-wdt*.35-.12*s+.048*s*j, -dep-.10*s, .40*s), (.024*s, .11*s, .010), 24) for j in range(6)]
def person(F, c, m1, m2, s=.075, store=None):
    store = BX if store is None else store; bx(F, m1, (c[0], c[1], c[2]+s*3), (s, s*.5, s), store=store); [bx(F, m2, (c[0]+x*s*.5, c[1], c[2]+s), (s*.46, s*.48, s), store=store) for x in (-1, 1)]; [bx(F, 'yel', (c[0]+x*s*1.5, c[1], c[2]+s*3), (s*.44, s*.46, s), store=store) for x in (-1, 1)]; bx(F, 'yel', (c[0], c[1], c[2]+s*4.7), (s*.62, s*.6, s*.62), store=store); bx(F, r_hat.choice(('wood', 'dark', 'red', 'teal')), (c[0], c[1], c[2]+s*5.35), (s*.68, s*.66, s*.16), store=store)
r_hat = rnd(5); u = -.02; i = 0; rails, posts, ropes, lamps, palms = [], [], [], [], []
UMAX = (TOP-Z0)/PI_
while u < UMAX-.42:
    z, a, R, lip = ledge(u); s = .62+.40*min(1, R/3.4); step = (.86*s+.06)/(2*pi*(R+.4)); front = sin(a) < .45 or R < 1.6
    if front:
        if i % 9 == 6 and R > 1.6: palms.append((u, s))
        elif i % 7 == 4: lamps.append((u, s)); F = frame((R+.30)*cos(a), (R+.30)*sin(a), z, a); person(F, (-.12, -.02, 0), 'red', 'blue'); person(F, (.13, .02, 0), 'teal', 'dark'); bx(F, 'woodl', (.0, .16, .10), (.26, .07, .10)); [bx(F, m_, (dx, .16, .23), (.045, .045, .035)) for dx, m_ in ((-.17, 'red'), (-.06, 'yel'), (.05, 'leaf'), (.16, 'roofo'))]
        else: house(u, s, 40+i)
    u += step*q.uniform(.92, 1.12); i += 1
# rail along the street edge with posts, lamps and bunting
uu = np.linspace(-.05, UMAX-.30, 900); P = []
for u in uu: z, a, R, lip = ledge(u); ro = R+lip*.97; P.append((ro*cos(a), ro*sin(a), z))
P = npa(P); tubes('Rail', [(P+npa([0, 0, h]), .014) for h in (.20, .11)], 'wood', SH, 6); tubes('Posts', [([tuple(P[i]-npa([0, 0, .04])), tuple(P[i]+npa([0, 0, .23]))], .020) for i in range(0, 900, 4) if P[i][1] < 1.5], 'wood', SH, 6)
for u, s in lamps: z, a, R, lip = ledge(u); p = npa([(R+lip*.80)*cos(a), (R+lip*.80)*sin(a), z]); tubes('LampP', [([tuple(p), tuple(p+npa([0, 0, .62]))], .020)], 'dark', SH, 8); rivets([tuple(p+npa([0, 0, .62]))], [(0, 0, 1)], .06, 'lampl', SH)
fl = {}; cs = []
for k_ in range(26):
    u0 = k_*UMAX/27+.05; z, a, R, lip = ledge(u0); z2, a2, R2, l2 = ledge(u0+.42/(R+1.1))
    if sin((a+a2)/2) > .2: continue
    A_ = npa([(R+lip)*cos(a), (R+lip)*sin(a), z+.72]); B_ = npa([(R2+l2)*cos(a2), (R2+l2)*sin(a2), z2+.72]); C = npa([A_*(1-t)+B_*t-npa([0, 0, .22*4*t*(1-t)]) for t in np.linspace(0, 1, 24)]); cs.append((C, .008)); tubes('BP', [([tuple(A_-npa([0, 0, .72])), tuple(A_)], .018)], 'woodl', SH, 6)
    for j in range(2, 22, 3): d_ = C[j+1]-C[j]; fl.setdefault(('red', 'yel', 'teal', 'white')[(j//3+k_) % 4], []).append([tuple(C[j]), tuple(C[j+1]+d_*.6), tuple(C[j]+d_*.8-npa([0, 0, .13]))])
tubes('BuntingL', cs, 'white', SH, 5)
for m_, t_ in fl.items(): mesh('Bunting', [v for t in t_ for v in t], [(3*i, 3*i+1, 3*i+2) for i in range(len(t_))], m_, SH, False)
def palm_(P0, s, par):
    C = spline([(0, 0, 0), (.06, -.03, .45), (.22, -.08, .92)], 20)*s+npa(P0); tubes('PalmT', [(C, .045*s*(1+.18*np.sin(np.linspace(0, 40, 20))))], 'woodl', par, 10); it = []
    for j in range(11):
        a = 2*pi*j/11+.2; n_ = 9; v = []; f = []; L_ = q.uniform(.48, .66)*s
        for t in np.linspace(0, 1, n_): rr = L_*t; h = .22*s*sin(t*2.0)-.42*s*t*t; w = .10*s*sin(pi*min(1, t*.9+.08))**.6; b_ = C[-1]+npa([rr*cos(a), rr*sin(a), h]); sd2 = npa([-sin(a), cos(a), 0]); v += [tuple(b_+sd2*w-npa([0, 0, .03*s])), tuple(b_), tuple(b_-sd2*w-npa([0, 0, .03*s]))]
        for j2 in range(n_-1): f += [(j2*3+k_, j2*3+k_+1, j2*3+k_+4, j2*3+k_+3) for k_ in (0, 1)]
        it.append((v, f))
    vs, fs, o_ = [], [], 0
    for v, f in it: vs += v; fs += [tuple(i+o_ for i in t) for t in f]; o_ += len(v)
    mesh('PalmL', vs, fs, 'palm', par)
for u, s in palms: z, a, R, lip = ledge(u); palm_(((R+.30)*cos(a), (R+.30)*sin(a), z-.03), 1.02*s, SH); F = frame((R+.35)*cos(a), (R+.35)*sin(a), z, a); person(F, (.22, -.06, 0), 'yel', 'dark')
# lighthouse on the peak, windmill half way
z = TOP-.03; F = frame(0, 0, z, -pi/2); a = np.linspace(0, 2*pi, 48); tube('Base', [(0, 0, z), (0, 0, z+.02), (0, 0, z+.16), (0, 0, z+.18)], [.0, .66, .62, .0], 'stonep', SH, 40)
for j in range(5): z1 = z+.16+.34*j; tube('LH', [(0, 0, z1), (0, 0, z1+.34)], [.40-.034*j, .40-.034*(j+1)], ('red', 'white')[j % 2], SH, 40)
zt = z+.16+1.70; tube('Gal', [(0, 0, zt-.02), (0, 0, zt), (0, 0, zt+.05), (0, 0, zt+.06)], [.0, .38, .38, 0], 'dark', SH, 40); tubes('GR', [([(.36*cos(x), .36*sin(x), zt+h) for x in a], .010) for h in (.12, .20)]+[([(.36*cos(x), .36*sin(x), zt), (.36*cos(x), .36*sin(x), zt+.21)], .010) for x in a[::4]], 'white', SH, 6); tube('Lamp', [(0, 0, zt+.05), (0, 0, zt+.06), (0, 0, zt+.34), (0, 0, zt+.35)], [0, .17, .17, 0], 'lampl', SH, 24); tubes('LB', [([(.20*cos(x), .20*sin(x), zt+.05), (.20*cos(x), .20*sin(x), zt+.36)], .014) for x in a[::6]], 'dark', SH, 6); tube('Dome', [(0, 0, zt+.35), (0, 0, zt+.36), (0, 0, zt+.44), (0, 0, zt+.54), (0, 0, zt+.72)], [0, .27, .22, .10, .006], 'red', SH, 36); [bx(F, 'win', (0, -.37+.035*j, .55+.5*j), (.045, .03, .08)) for j in range(3)]; bx(F, 'wood', (0, -.40, .32), (.09, .03, .17)); person(F, (.42, -.30, .16), 'blue', 'dark')
def windmill(u):
    z, a, R, lip = ledge(u); p = npa([(R+.34)*cos(a), (R+.34)*sin(a), z-.03]); o = npa([cos(a), sin(a), 0]); t = npa([-sin(a), cos(a), 0]); e = empty('Mill', tuple(p), (0, 0, math.degrees(a)+90), SH); tube('MT', [(0, 0, 0), (0, 0, 1.15)], [.34, .24], 'wallw', e, 8); tube('MD', [(0, 0, 1.15), (0, 0, 1.16), (0, 0, 1.34), (0, 0, 1.48)], [.0, .30, .20, .01], 'roofb', e, 24); rbox('MDr', (.08, .03, .16), 'wood', e, (0, -.33, .17), .01); rbox('MW', (.05, .03, .07), 'win', e, (0, -.285, .62), .01); H_ = empty('Hub', (0, -.42, 1.10), (0, 22, 0), e); tubes('Ax', [([(0, .2, 0), (0, -.03, 0)], .035)], 'wood', H_, 10)
    for j in range(4): A = empty('Arm', (0, 0, 0), (0, 90*j, 0), H_); rbox('Sp', (.016, .012, .42), 'wood', A, (0, 0, .42), .004, 2); mesh('Cloth', [(.02, -.012, .16), (.19, -.012, .16), (.19, -.012, .82), (.02, -.012, .82)], [(0, 1, 2, 3)], 'white', A, False); tubes('Lat', [([(.02, -.02, z_), (.19, -.02, z_)], .007) for z_ in np.linspace(.18, .80, 6)], 'wood', A, 5)
windmill(1.70); windmill(3.62)
cube = [(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)]; cf = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
def flush(store, par):
    for m_, X in store.items(): o = stamp('Blocks_'+m_, cube, cf, npa(X), m_, par, False); b = o.modifiers.new('b', 'BEVEL'); b.width = .008; b.segments = 1
flush(BX, SH)
for m_, X in PR.items():                                                       # roofs with rows of tiles
    v, f = [], []
    for sd_ in (-1, 1):
        for j in range(5): t0, t1 = j/5, (j+1)/5+.03; b_ = len(v); v += [(-1, sd_*(1-t0), t0+.03), (1, sd_*(1-t0), t0+.03), (1, sd_*(1-t1), t1), (-1, sd_*(1-t1), t1), (-1, sd_*(1-t0), t0-.09), (1, sd_*(1-t0), t0-.09)]; f += [(b_, b_+1, b_+2, b_+3), (b_, b_+4, b_+5, b_+1)]
    b_ = len(v); v += [(-.86, -.86, 0), (-.86, .86, 0), (-.86, 0, .93), (.86, -.86, 0), (.86, .86, 0), (.86, 0, .93)]; f += [(b_, b_+1, b_+2, b_+2), (b_+3, b_+5, b_+5, b_+4)]; stamp('Roof', v, f, npa(X), m_, SH, False)
# ---------------------------------------------------------------- the crab
def seg(d, p, a, b, ra, rb, k=.12): return su(d, cap(p, a, b, ra, rb), k) if d is not None else cap(p, a, b, ra, rb)
def body(p):
    d = ell(p, (0, -2.75, 2.35), (2.35, 1.75, 1.15)); d = su(d, box(p, (0, -3.6, 2.35), (1.35, .75, .70), .40), .4); d = su(d, ell(p, (0, -.8, 2.2), (3.0, 2.3, 1.2)), .5); d = sd(d, box(p, (0, -4.55, 1.86), (.62, .40, .035), .02), .06)
    for i in range(3): d = su(d, path(p, [((.18+.24*i, -4.25, 1.75), .13), ((.22+.26*i, -4.52, 1.40), .10), ((.16+.20*i, -4.62, 1.02), .05)], .04), .06)
    d = su(d, path(p, [((.62, -4.0, 2.7), .24), ((.80, -4.35, 3.35), .17), ((.98, -4.55, 3.95), .19), ((1.0, -4.58, 4.15), .30)], .08), .15); return d+.05*fnoise(p, 1.6, 4, 4)+.02*np.abs(fnoise(p, 6, 7, 2))
sculpt('Body', body, (-3.4, -5.2, .7), (3.4, 1.8, 4.7), .042, 'crab', None, sym=True)
for s in (-1, 1): e = empty('EyeE', (s*1.0, -4.62, 4.42), (0, 0, s*8)); o = sculpt('Eye', lambda p: box(p, (0, 0, 0), (.44, .40, .46), .30), (-.5,)*3, (.5,)*3, .02, 'eye', e); rivets([(-.13, -.38, .18), (.12, -.385, -.12)], [(0, -1, .1)]*2, .10, 'sclera', e); bpy.context.object
an_ = [(spline([(s*.42, -4.35, 2.75), (s*.9, -5.2, 3.6), (s*2.6, -5.9, 5.2), (s*4.5, -5.7, 5.7)], 70), np.linspace(.085, .012, 70)*(1+.16*np.sin(np.linspace(0, 160, 70)))) for s in (-1, 1)]+[(spline([(s*.25, -4.4, 2.6), (s*.38, -5.0, 3.1), (s*.30, -5.3, 3.75)], 40), np.linspace(.07, .02, 40)) for s in (-1, 1)]; tubes('Antennae', an_, 'crab', None, 10)
spk = []
def leg(pts, rs, nm):
    P_ = [npa(p_, 'f4') for p_ in pts]; lo = np.min(P_, 0)-1.1; hi = np.max(P_, 0)+1.1
    def f(p):
        d = None
        for i in range(len(P_)-1): a_, b_ = P_[i], P_[i+1]; d = seg(d, p, tuple(a_+(b_-a_)*.05), tuple(b_-(b_-a_)*.04), rs[i]*1.0, rs[i+1]*.86, .05); d = su(d, ell(p, tuple(b_-(b_-a_)*.04), (rs[i+1]*1.10,)*3), .06) if i < len(P_)-2 else d
        return d+.04*fnoise(p, 2.2, len(nm), 3)+.018*np.abs(fnoise(p, 7, 3, 2))
    sculpt(nm, f, lo, hi, .045, 'crab')
    for i in range(len(P_)-1):
        a_, b_ = P_[i], P_[i+1]; d_ = (b_-a_)/np.linalg.norm(b_-a_); up = npa([0, -.35, 1.])-d_*(npa([0, -.35, 1.])@d_); up /= np.linalg.norm(up)
        for t in np.linspace(.15, .85, 5): r_ = rs[i]*(1-t)+rs[i+1]*t; c0 = a_+(b_-a_)*t+up*r_*.75; spk.append((npa([c0, c0+up*r_*.45, c0+up*r_*.85+d_*.05]), npa([.13, .07, .006])*(.5+r_)))
for s in (-1, 1):
    leg([(s*2.0, -2.2, 2.1), (s*4.3, -2.7, 3.35), (s*5.25, -3.2, 1.2), (s*5.5, -3.5, -.45)], (.55, .50, .36, .07), 'LegA%d' % s); leg([(s*2.2, -1.0, 2.1), (s*4.8, -.9, 3.7), (s*6.2, -1.2, 1.4), (s*6.7, -1.4, -.45)], (.55, .50, .34, .07), 'LegB%d' % s); leg([(s*2.2, .4, 2.1), (s*4.6, 1.4, 3.6), (s*6.0, 1.7, 1.3), (s*6.4, 1.8, -.45)], (.50, .46, .32, .07), 'LegC%d' % s)
def claw(e, sc, op):
    def f(p):
        d = ell(p, (0, 0, .75), (.78, .52, .95)); d = su(d, box(p, (.05, 0, .55), (.58, .40, .60), .3), .2); d = su(d, path(p, [((-.42, 0, 1.2), .42), ((-.62, 0, 1.95), .30), ((-.34, 0, 2.55), .13), ((-.10, 0, 2.75), .04)], .08), .15)
        for i in range(6): d = su(d, ell(p, (-.40+.03*i-.05*(i % 2), -.0, 1.42+.19*i), (.10, .12, .09)), .03)
        return d+.045*fnoise(p, 2.4, 6, 3)+.03*np.abs(fnoise(p, 5, 9, 2))
    sculpt('Claw', f, (-1.2, -.8, -.4), (1.1, .8, 3.0), .034, 'crab', e); H = empty('Jaw', (.52, 0, 1.05), (0, op, 0), e)
    def f2(p):
        d = path(p, [((0, 0, 0), .34), ((.12, 0, .55), .28), ((.02, 0, 1.10), .16), ((-.22, 0, 1.52), .04)], .08)
        for i in range(5): d = su(d, ell(p, (-.20+.05*i*(i < 3), 0, .32+.20*i), (.09, .11, .08)), .03)
        return d+.035*fnoise(p, 2.4, 8, 3)
    sculpt('Jaw', f2, (-.7, -.6, -.5), (.7, .6, 1.8), .032, 'crab', H); rivets([(x, -sqrt_(x, z_), z_) for x, z_ in [(q.uniform(-.55, .55), q.uniform(.1, 1.4)) for _ in range(46)]], [(q.uniform(-.2, .2), -1, .1) for _ in range(46)], .055, 'horn', e)
def sqrt_(x, z): return .50*max(.05, 1-(x/.80)**2-((z-.72)/1.0)**2)**.5
leg([(1.7, -3.3, 2.1), (3.3, -4.7, 2.35), (3.95, -4.85, 4.35)], (.52, .56, .46), 'ArmR'); CE = empty('ClawR', (3.95, -4.9, 4.45), (6, 6, -8)); CE.scale = (1.12,)*3; claw(CE, 1, 28)
leg([(-1.7, -3.3, 2.0), (-3.2, -4.8, 2.5), (-3.55, -5.7, 1.5)], (.48, .48, .40), 'ArmL'); CL = empty('ClawL', (-3.5, -5.7, 1.45), (112, 0, -14)); CL.scale = (.82,)*3; claw(CL, 1, 16)
spk and tubes('Spikes', spk, 'horn', None, 18)
# a little ferry held up in the big claw
BT = empty('Boat', tuple(CE.matrix_world@V((0, 0, 0)))); bpy.context.view_layer.update(); BT.location = CE.matrix_world@V((.18, -.05, 2.30)); BT.rotation_euler = (D(4), D(-9), D(-16)); BT.scale = (.72,)*3
sculpt('Hull', lambda p: np.maximum(np.maximum(ell(p, (0, 0, .42), (1.35, .52, .72)), Z_(p)-.42-.16*X_(p)**2), -np.maximum(ell(p, (0, 0, .5), (1.22, .43, .60)), .30-Z_(p))), (-1.5, -.7, -.4), (1.5, .7, 1.0), .022, 'teal', BT); B2 = {}; F = npa([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]], 'f8'); bx(F, 'white', (.05, 0, .72), (.42, .26, .30), store=B2); bx(F, 'red', (.05, 0, 1.05), (.50, .33, .05), store=B2); [bx(F, 'win', (.05+x, -.27, .78), (.075, .012, .09), store=B2) for x in (-.24, 0, .24)]; bx(F, 'yel', (.28, 0, 1.28), (.10, .10, .22), store=B2); bx(F, 'dark', (.28, 0, 1.48), (.11, .11, .04), store=B2); person(F, (-.72, -.10, .36), 'red', 'dark', .085, B2); [B2.setdefault(k_, []) for k_ in ()]; flush(B2, BT); rivets([(x, -.50*(1-(x/1.38)**2)**.5, .30+.10*x*x) for x in np.linspace(-1, 1, 7)], [(0, -1, 0)]*7, .06, 'white', BT); tubes('MastB', [([(-.45, 0, .4), (-.45, 0, 1.75)], .025)], 'woodl', BT, 8); mesh('FlagB', [(-.45, 0, 1.74), (-.95, .05, 1.62), (-.45, 0, 1.46)], [(0, 1, 2)], 'yel', BT, False)
# life on the bare lower shell: barnacles, starfish, weed, a rope ladder down to a rowing boat
bpy.context.view_layer.update(); pt = surface_points(5200, lambda r_: ((lambda a, z: (V((14*cos(a), 14*sin(a), z)), V((-cos(a)+r_.uniform(-.15, .15), -sin(a), r_.uniform(-.08, .10))).normalized()))(r_.uniform(pi*1.02, 1.98*pi), r_.uniform(1.6, 11.5))), 8); bn, bv, bw = [], [], []
prof_ = ((1, -.15), (.86, .35), (.62, .80), (.50, .86), (.38, .60), (.30, .25)); bv = [(cos(a_)*k_*(1+.10*cos(a_*6)), sin(a_)*k_*(1+.10*cos(a_*6)), h_) for k_, h_ in prof_ for a_ in np.linspace(0, 2*pi, 18, endpoint=False)]; bf = [(j_*18+i_, j_*18+(i_+1) % 18, (j_+1)*18+(i_+1) % 18, (j_+1)*18+i_) for j_ in range(5) for i_ in range(18)]; seen = []; sf = []
for p, n_, o in pt:
    if not o.startswith('Shell'): continue
    lowp = p[2] < 3.6
    if not lowp and q.random() < .72: continue
    if fnoise(p[None].astype('f4'), .9, 3, 2)[0] < (.0 if lowp else .22): continue
    r_ = (.055+.13*q.random()**2)*(1. if lowp else .55)
    if any(np.sum((p-s_)**2) < ((r_+rr)*.9)**2 for s_, rr in seen): continue
    seen.append((p, r_)); z_ = V(n_).normalized(); x_ = z_.orthogonal().normalized(); y_ = z_.cross(x_); bn.append(np.column_stack([npa(x_)*r_, npa(y_)*r_, npa(z_)*r_*1.1, p]))
toy('barn', (.82, .74, .62), .8, .3, .6, 9, .35); stamp('Barnacles', bv, bf, npa(bn), 'barn'); print('barnacles', len(bn))
dg = bpy.context.evaluated_depsgraph_get()
def onshell(x, z): h_, p, n_, *_ = S.ray_cast(dg, V((x, -20, z)), V((0, 1, 0))); return npa(p), npa(n_)
for x, z, s_, m_ in ((-2.7, 2.55, .36, 'red'), (2.35, 2.75, .30, 'yel'), (-1.55, 3.0, .24, 'wallp')):
    p, n_ = onshell(x, z); e = empty('Star', tuple(p+n_*.03)); e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = V(n_).to_track_quat('Z', 'Y'); e.scale = (s_,)*3; sculpt('SF', lambda p: np.min([path(p, [((0, 0, .02), .30), ((cos(a_)*.55, sin(a_)*.55, .02), .19), ((cos(a_)*1.05, sin(a_)*1.05, .0), .07)], .08) for a_ in np.linspace(.3, .3+2*pi, 6)[:-1]], 0)+.02*fnoise(p, 6, 3, 2), (-1.2, -1.2, -.35), (1.2, 1.2, .4), .035, m_, e)
wd = []
for i in range(70): x = q.uniform(-3.9, 3.9); z = q.uniform(2.6, 3.45); p, n_ = onshell(x, z); L_ = q.uniform(.4, 1.3); wd.append((spline([tuple(p), tuple(p+n_*.07+npa([q.gauss(0, .04), 0, -L_*.4])), tuple(p+n_*.03+npa([q.gauss(0, .10), -.05, -L_]))], 16), np.linspace(.045, .012, 16)))
tubes('Weed', wd, 'leaf', None, 6)
lx = -1.62; p0, _ = onshell(lx, 3.62); LY = lambda z: float(np.interp(z, [.2, 1.6, 2.7, 3.2, 3.62, 3.9], [-5.25, -5.15, -4.95, -4.55, p0[1]-.16, p0[1]-.10])); [tubes('LRope', [(npa([(lx+dx, LY(z), z) for z in np.linspace(.25, 3.85, 60)]), .020)], 'woodl', None, 6) for dx in (-.14, .14)]; tubes('LRung', [([(lx-.14, LY(z), z), (lx+.14, LY(z), z)], .018) for z in np.arange(.35, 3.8, .17)], 'woodl', None, 6)
B3 = {}; F = npa([[1, 0, 0, lx], [0, 1, 0, LY(1.4)-.14], [0, 0, 1, 1.15]], 'f8'); person(F, (0, 0, 0), 'red', 'blue', .11, B3); [bx(F, 'red', (sg*.16, .08, .62), (.045, .05, .13), store=B3) for sg in (-1, 1)]; flush(B3, None)
RB = empty('Row', (lx+.1, -5.75, .04), (0, 0, 24)); RB.scale = (.55,)*3; sculpt('RH', lambda p: np.maximum(np.maximum(ell(p, (0, 0, .30), (1.0, .40, .45)), Z_(p)-.30-.14*X_(p)**2), -np.maximum(ell(p, (0, 0, .36), (.90, .32, .38)), .10-Z_(p))), (-1.1, -.5, -.2), (1.1, .5, .6), .025, 'wood', RB)
# ---------------------------------------------------------------- sea, foam, islets, clouds, gulls
k = pbr('sea', (.02, .42, .44), .06, 0, .5); m = k.math; ge = k.n('NewGeometry'); sp = k.n('SeparateXYZ'); k.l(ge.outputs['Position'], sp.inputs[0]); n = k.noise(.22, 6, k.coord(), .6); mr = k.n('MapRange'); mr.inputs[1].default_value = -9; mr.inputs[2].default_value = 26; k.l(sp.outputs[1], mr.inputs[0]); c = k.mix(mr.outputs[0], (.10, .58, .50), (.012, .24, .34)); c = k.mix(k.ramp(n, .52, .66), c, (.32, .74, .60)); vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 1.15; wv = k.n('VectorMath', operation='ADD'); nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 1.1; k.l(k.coord(), nn.inputs['Vector']); k.l(k.coord(), wv.inputs[0]); k.l(nn.outputs['Color'], wv.inputs[1]); k.l(wv.outputs[0], vo.inputs['Vector']); c = k.mix(m('MULTIPLY', k.ramp(vo.outputs['Distance'], .055, .0), .55), c, (.72, .95, .84)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(k.noise(1.5, 5, k.coord(), .55), .22, .10), k.b.inputs['Normal']); mesh('Sea', [(-90, -30, 0), (90, -30, 0), (90, 140, 0), (-90, 140, 0)], [(0, 1, 2, 3)], 'sea', None, False)
pbr('foam', (.92, .97, .95), .6, 0, .3, sub=.2); FM = []
for x, y, r in ((-5.5, -3.5, .32), (5.5, -3.5, .32), (-6.7, -1.4, .3), (6.7, -1.4, .3), (6.4, 1.8, .3), (-6.4, 1.8, .3), (-3.6, -7.0, .55)):
    for j, rr in enumerate((r, r*1.9, r*3.1)): FM.append((npa([((rr+.06*sin(5*t+x+j))*cos(t)+x, (rr+.06*sin(4*t+y+j))*sin(t)*.9+y, .012) for t in np.linspace(0, 2*pi, 70)]), np.abs(np.sin(np.linspace(0, 5+j, 70)))*.045*(1-.25*j)+.004))
tubes('Foam', FM, 'foam', None, 6); rivets([(x+q.gauss(0, .26), y+q.gauss(0, .22), .01+abs(q.gauss(0, .10))) for x, y in ((-5.5, -3.5), (5.5, -3.5), (-3.6, -7.0), (6.7, -1.4), (-6.7, -1.4)) for _ in range(40)], [(0, 0, 1)]*200, .045, 'foam', None)
def sail(x, y, s, rz, c1): e = empty('Sail', (x, y, .0), (0, 0, rz)); e.scale = (s,)*3; sculpt('SH', lambda p: np.maximum(np.maximum(ell(p, (0, 0, .30), (.95, .32, .42)), Z_(p)-.30-.16*X_(p)**2), -9-Z_(p)), (-1, -.4, -.2), (1, .4, .6), .03, 'wood', e); tubes('M', [([(0, 0, .1), (0, 0, 2.1)], .03)], 'woodl', e, 8); drape('S1', lambda u, v: (.06+(.78*(1-v)+.02)*u, -.16*sin(pi*u)*(1-v), .42+1.55*v), 12, 12, c1, e, .01); drape('S2', lambda u, v: (-.06-(.55*(1-v)+.02)*u, -.12*sin(pi*u)*(1-v), .42+1.2*v), 12, 12, 'white', e, .01); return e
sail(-4.3, -8.6, .62, 20, 'red'); sail(3.0, -8.9, .50, -30, 'yel'); sail(-6.8, 9, 1.0, 10, 'white'); sail(8.6, 14, 1.1, -14, 'red'); sail(1.4, -10.4, .36, 15, 'white')
k = pbr('cloud', (.95, .90, .84), .95, 0, .05, sub=.3); k.b.inputs['Emission Color'].default_value = (1., .80, .66, 1); k.b.inputs['Emission Strength'].default_value = .30
def cloud(x, y, z, s, sd_):
    r = rnd(sd_); B_ = [((r.uniform(-1.9, 1.9), r.uniform(-.3, .3), r.uniform(0, .5)*1.2), r.uniform(.42, .85)) for _ in range(11)]
    def f(p):
        d = None
        for c_, r_ in B_: b_ = np.linalg.norm(p-npa(c_, 'f4'), axis=-1)-r_*(1-.18*abs(c_[0])); d = b_ if d is None else su(d, b_, .12)
        return np.maximum(d, -.18-Z_(p))+.07*fnoise(p, 2.2, sd_, 4)
    o = sculpt('Cloud', f, (-3, -1.3, -.5), (3, 1.3, 1.9), .06, 'cloud'); o.location = (x, y, z); o.scale = (s,)*3
for a_ in ((-8.5, 24, 7.0, 1.7, 1), (9.5, 26, 10.2, 1.9, 2), (-9.5, 34, 15.5, 2.1, 3), (11, 40, 3.2, 1.9, 4), (-14, 44, 2.2, 2.1, 5), (3, 46, 19.2, 1.8, 6)): cloud(*a_)
for x, y, z, s, r_ in ((-4.4, -2, 10.4, .34, 14), (-3.7, -1, 11.4, .26, -12), (4.4, -1.5, 11.6, .32, 10), (3.6, -2.5, 9.8, .24, -16), (-4.9, -3, 7.6, .28, 8), (4.9, 1, 13.4, .24, 6)):
    e = empty('Gull', (x, y, z), (12, r_, q.uniform(-30, 30))); e.scale = (s,)*3; [mesh('GW', [(0, .16, 0), (0, -.20, 0), (sg*.62, -.18, .30), (sg*1.4, .10, .08), (sg*.62, .20, .28)], [(0, 1, 2, 4), (4, 2, 3)], 'white', e, False).modifiers.new('s', 'SOLIDIFY') for sg in (-1, 1)]; sculpt('GB', lambda p: ell(p, (0, 0, 0), (.13, .42, .13)), (-.2, -.5, -.2), (.2, .5, .2), .03, 'white', e)
def flat(name, pts, a, b, z0, z1, e): k = N(name); x = k.n('Emission'); sp = k.n('SeparateXYZ'); ge = k.n('NewGeometry'); k.l(ge.outputs['Position'], sp.inputs[0]); mr = k.n('MapRange'); mr.inputs[1].default_value = z0; mr.inputs[2].default_value = z1; k.l(sp.outputs[2], mr.inputs[0]); k.l(k.mix(mr.outputs[0], a, b), x.inputs[0]); x.inputs[1].default_value = e; k.l(x.outputs[0], k.out.inputs[0]); M[name] = k.m; return mesh(name, pts, [tuple(range(len(pts)))], name, None, False)
flat('Sky', [(-120, 120, -5), (120, 120, -5), (120, 120, 90), (-120, 120, 90)], (1., .56, .30), (.06, .40, .52), 2, 34, .85)
world((.50, .74, .84), .30); studio(.6, (1., .84, .62), (.45, .80, .90)); s_ = bpy.data.lights.new('Sun', 'SUN'); s_.energy = 3.4; s_.color = (1, .82, .60); s_.angle = D(1.2); o = link('Sun', s_); o.rotation_euler = (D(52), 0, D(-42)); lamp('Fill', (9, -18, 8), (0, 0, 5), 9, 800, (.70, .90, 1)); lamp('Rim', (9, 12, 14), (0, 0, 7), 5, 2600, (1, .72, .48)); lamp('Front', (-3, -20, 3), (0, -3, 3), 6, 380, (1, .90, .78))
camera((0, -46, 10.5), (0, 0, 6.35), 88, fstop=16); shoot()
