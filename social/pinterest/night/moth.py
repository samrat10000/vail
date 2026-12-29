import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(31); npa = np.array
def scale_mat(name, c, c2, sheen=.35):
    k = pbr(name, c, .55, 0, .35, sheen=sheen); g = k.n('NewGeometry'); r = g.outputs['Random Per Island']; col = k.mix(r, c, c2); k.l(col, k.b.inputs['Base Color']); return k
scale_mat('dark', (.018, .010, .008), (.050, .026, .018)); scale_mat('rust', (.30, .060, .018), (.44, .115, .030)); scale_mat('ochre', (.62, .33, .070), (.74, .44, .12)); scale_mat('cream', (.78, .68, .50), (.66, .55, .38)); scale_mat('brown', (.13, .060, .028), (.21, .10, .045)); scale_mat('teal', (.030, .22, .22), (.06, .34, .31)); scale_mat('rose', (.62, .20, .16), (.72, .30, .22)); emit('eyeg', (1., .62, .16), 3.2); emit('flame', (1., .60, .20), 26)
cloth('robe', (.050, .012, .010), (.018, .005, .005), weave=60, r=.75, sheen=.15); cloth('under', (.70, .60, .44), (.42, .32, .20), weave=60, sheen=.2); metal('gold', (.86, .56, .20), scale=4, r=.24); engraved('corset', (.30, .10, .05), (.90, .62, .24), scale=.95, r=.32, deep=.018, dark=(.03, .008, .005)); engraved('hem', (.85, .56, .20), (.95, .76, .42), scale=1.3, r=.26, deep=.016, dark=(.10, .03, .01))
pbr('fur', (.72, .60, .42), .8, 0, .2, sheen=.6); pbr('fur2', (.34, .16, .07), .8, 0, .2, sheen=.6); skinmat('skin', (.70, .55, .44)); hairmat('hair', (.030, .014, .010), (.11, .040, .020), .34); facemats((.55, .22, .02)); pbr('black', (.004, .003, .003), .12, 0, .6, coat=1.); pbr('lip', (.34, .035, .02), .4)
k = pbr('glass', (1, .93, .8), .03, 0, .5); k.b.inputs['Transmission Weight'].default_value = 1; k.b.inputs['IOR'].default_value = 1.15
# ---------------------------------------------------------------- wings: thousands of loose scales, coloured by pattern
def poly(ctrl, n=500): P_ = spline([(x, z, 0) for x, z in ctrl+[ctrl[0]]], n)[:, :2]; return P_
def inside(p, P_): x, y = p[:, 0:1], p[:, 1:2]; a, b = P_, np.roll(P_, -1, 0); c = ((a[None, :, 1] > y) != (b[None, :, 1] > y)) & (x < (b[None, :, 0]-a[None, :, 0])*(y-a[None, :, 1])/(b[None, :, 1]-a[None, :, 1]+1e-9)+a[None, :, 0]); return c.sum(1) % 2 == 1
def edged(p, P_): return np.concatenate([np.sqrt(((p[i:i+2000, None]-P_[None])**2).sum(-1)).min(1) for i in range(0, len(p), 2000)])
FORE = [(.25, .10), (.95, 1.55), (2.05, 2.85), (3.25, 3.62), (3.95, 3.62), (3.98, 3.05), (3.62, 2.10), (3.42, 1.10), (3.05, .25), (2.10, -.22), (1.10, -.42), (.35, -.32)]
HIND = [(.25, -.05), (1.10, .05), (2.10, .02), (2.90, -.32), (3.10, -1.05), (2.75, -1.80), (2.30, -2.35), (2.12, -3.05), (2.22, -3.80), (2.42, -4.35), (2.10, -4.72), (1.68, -4.45), (1.50, -3.70), (1.42, -2.95), (1.10, -2.15), (.62, -1.35), (.30, -.70)]
g = np.random.default_rng(5)
def wing(par, ctrl, eyes_, name, bend, sp=.036):
    P_ = poly(ctrl); lo, hi = P_.min(0), P_.max(0); xs = np.arange(lo[0], hi[0], sp); zs = np.arange(lo[1], hi[1], sp*.80); X, Z = np.meshgrid(xs, zs, indexing='ij'); X = X+(np.arange(len(zs)) % 2)[None]*sp*.5; p = np.column_stack([X.ravel(), Z.ravel()]); p = p[inside(p, P_)]; p += g.normal(size=p.shape)*sp*.10; e = edged(p, P_); R0 = npa([.1, -.1]); v = p-R0; r = np.hypot(v[:, 0], v[:, 1]); th = np.arctan2(v[:, 1], v[:, 0]); L = r+e; u = r/L
    wob = .045*np.sin(th*34)+.03*np.sin(th*11+1); band = e+wob*np.clip(r*.5, 0, 1); nz = fnoise(np.column_stack([p, p[:, :1]*0]).astype('f4'), 1.3, 3, 4)
    c = np.full(len(p), 4); c[(u > .30+.02*nz) & (u < .36+.02*nz)] = 0; c[u < .30+.02*nz] = 1; c[(u >= .36+.02*nz) & (u < .40+.03*nz)] = 3; vein = np.abs(np.sin(th*17+.35*np.sin(r*1.4)))
    c[(vein < .085+.03*u) & (u > .12)] = 0; c[(nz > .22) & (c == 4)] = 2 if name == 'F' else 1; zig = .52+.05*np.abs(((th*12) % 1)-.5)*2
    c[band < .46] = 1; c[(band < .40) & (band > .33)] = 3; c[(band < .33) & (band > .29)] = 0; c[(band < .29) & (band > .15)] = 2; sc = np.abs(((th*17) % 1)-.5)*2; c[(band < .22+.05*sc) & (band > .13)] = 1; c[band < .13] = 0; c[(e < .045)] = 3
    dots = (np.hypot((((th*17) % 1)-.5)*.22*np.clip(r, .5, 4), band-.215) < .034); c[dots] = 3
    for (ex, ez, er, sq) in eyes_:
        d = np.hypot((p[:, 0]-ex), (p[:, 1]-ez)*sq)/er; tt = np.arctan2(p[:, 1]-ez, p[:, 0]-ex)
        for a, b, m in ((1.0, 1.28, 1), (.92, 1.02, 0), (.74, .92, 3), (.66, .74, 0), (.48, .66, 2), (0, .48, 0)): c[(d >= a) & (d < b)] = m
        c[(d < .43) & (d > .20) & (p[:, 0] < ex+.02*er)] = 5; c[np.hypot(p[:, 0]-ex+.10*er, p[:, 1]-ez-.13*er) < .085*er] = 3; c[(d > 1.06) & (d < 1.22) & (np.sin(tt*26) > .1)] = 6
    dep = bend(p[:, 0], p[:, 1]); eps = .01; dx = (bend(p[:, 0]+eps, p[:, 1])-dep)/eps; dz = (bend(p[:, 0], p[:, 1]+eps)-dep)/eps; nr = np.column_stack([dx, -np.ones(len(p)), dz]); nr /= np.linalg.norm(nr, axis=1)[:, None]; dr = np.column_stack([v[:, 0]/r, 0*r, v[:, 1]/r]); dr[:, 1] = dx*dr[:, 0]+dz*dr[:, 2]; dr += g.normal(size=dr.shape)*.07; nr2 = nr+dr*-.0+g.normal(size=nr.shape)*.05; dr -= nr2*(dr*nr2).sum(1)[:, None]/(nr2**2).sum(1)[:, None]; dr /= np.linalg.norm(dr, axis=1)[:, None]; nr2 /= np.linalg.norm(nr2, axis=1)[:, None]; tilt = .22; d3 = dr+nr2*tilt; sd3 = np.cross(dr, nr2)
    sv = [(0, 0, 0), (-.42, .30, .02), (0, .32, .10), (.42, .30, .02), (-.48, .85, .01), (0, .88, .12), (.48, .85, .01), (-.30, 1.28, 0), (0, 1.36, .06), (.30, 1.28, 0)]; sf = [(0, 2, 1, 1), (0, 3, 2, 2), (1, 2, 5, 4), (2, 3, 6, 5), (4, 5, 8, 7), (5, 6, 9, 8)]; sz = sp*1.18*g.uniform(.88, 1.16, len(p)); base = np.column_stack([p[:, 0], dep, p[:, 1]])
    MX = np.stack([sd3*sz[:, None], d3*sz[:, None], nr2*sz[:, None], base], -1).astype('f4'); order = ['dark', 'rust', 'ochre', 'cream', 'brown', 'teal', 'rose']
    sf3 = [(0, 2, 1), (0, 3, 2), (1, 2, 5), (1, 5, 4), (2, 3, 6), (2, 6, 5), (4, 5, 8), (4, 8, 7), (5, 6, 9), (5, 9, 8)]
    for i, m in enumerate(order):
        if (c == i).any(): stamp('Scales '+m, sv, sf3, MX[c == i], m, par)
    n = len(P_); vb = np.column_stack([P_[:, 0], bend(P_[:, 0], P_[:, 1])+.02, P_[:, 1]]); cen = np.linspace(0, 1, 12); vv = np.concatenate([np.column_stack([R0[0]+(P_[:, 0]-R0[0])*t, bend(R0[0]+(P_[:, 0]-R0[0])*t, R0[1]+(P_[:, 1]-R0[1])*t)+.025, R0[1]+(P_[:, 1]-R0[1])*t]) for t in cen]); mesh('Membrane', vv, npa([(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(11) for i in range(n)]), 'brown', par)
    for a in np.linspace(th.min()+.06, th.max()-.06, 11):
        rr_ = np.linspace(.1, 6, 260); q_ = R0+np.column_stack([np.cos(a)*rr_, np.sin(a)*rr_]); ok = inside(q_, P_); last = np.argmax(~ok[3:])+3 if (~ok[3:]).any() else len(ok); q_ = q_[:max(8, last)]; tubes('Vein', [(np.column_stack([q_[:, 0], bend(q_[:, 0], q_[:, 1])-.022, q_[:, 1]]), np.linspace(.034, .007, len(q_)))], 'dark', par, 6)
    fr = []   # soft fringe on the rim
    for i in range(0, n, 1): t_ = P_[(i+1) % n]-P_[i-1]; o = npa([t_[1], -t_[0]])/(np.linalg.norm(t_)+1e-9); o = o if (o@(P_[i]-npa([1.8, .3])) > 0) else -o; b0 = vb[i]; fr += [([b0+npa([g.normal()*.012, 0, g.normal()*.012]), b0+npa([o[0]*.05+g.normal()*.012, .0, o[1]*.05]), b0+npa([o[0]*.10+g.normal()*.02, .01, o[1]*.10+g.normal()*.02])], [.007, .006, .001]) for _ in range(3)]
    tubes('Fringe', fr, 'fur' if name == 'F' else 'fur', par, 4)
G = empty('Queen', (0, 0, 0)); WY = .62; WZ = 5.05
for s in (-1, 1):
    A_ = empty('WingF', (s*.10, WY, WZ+.15), (0, s*-4, s*-9), G); A_.scale = (s*1.02, 1, 1.02); wing(A_, FORE, [(2.38, 1.72, .56, 1.0)], 'F', lambda x, z: .10+.035*x**1.9-.10*np.sin(x*1.1)*.6)
    B_ = empty('WingH', (s*.10, WY+.10, WZ-.62), (0, s*2, s*-7), G); B_.scale = (s*1.0, 1, 1.0); wing(B_, HIND, [(1.90, -.98, .44, 1.0)], 'H', lambda x, z: .22+.030*x**1.9+.012*np.clip(-z-2, 0, 5)**2)
# ---------------------------------------------------------------- the queen
P = Person(G, dict(top='under', sleeve='under', hand='skin', pants='robe', boot='robe', sole='robe', skin='skin'), hip=(0, 0, 2.9), chest=(0, 0, 0), head=(3, 0, 0), hands=((-.36, -1.32, 3.62), (.36, -1.32, 3.62)), poles=((-1.3, .5, -.7), (1.3, .5, -.7)), feet=((-.5, 0, .6), (.5, 0, .6)), seed=6, boots=False, hand=('palm', 'palm'), hand_dir=(((.55, -.80, .10), (.25, .10, 1)), ((-.55, -.80, .10), (-.25, .10, 1))), clamp=True)
eyes(P.HB, 'iris', tilt=-.02, z=-.02, h=.150, w=.125, brow='hair', brow_tilt=.0); mouth(P.HB, z=-.33, w=.075, bend=.010, t=.028, mat='lip'); [plate_on_face('Mark', [(x+a*.030*w_, z+b*.05) for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0))][::-1], 'lip', P.HB, d=.006) for x, z, w_ in ((0, .235, 1), (-.075, .215, .7), (.075, .215, .7), (0, -.44, .8), (-.235, -.215, .8), (.235, -.215, .8))]
C_ = P.C; Lh = [];
sculpt('Scalp', lambda p: np.maximum(box(p, (0, .05, .06), (.645, .63, .61), .22), -(p[..., 2]-.20-np.clip(-p[..., 1]-.2, 0, 1)*.50+np.clip(p[..., 1], 0, 1)*2.2)), (-.75, -.75, -.7), (.75, .8, .8), .018, 'hair', P.HB)
for i in range(74): x = -.60+1.20*(i+.5)/74; Lh.append(shard((x*.97, -.55, .56), (x*.05, -.5, -.05), .46+.02*q.random(), .028, .016, q.uniform(-.05, .05), (1, 0, 0), g=(0, .6, -3.2), sharp=9))
for s in (-1, 1):
    for i in range(70): y = -.56+1.15*i/69; Lh.append(shard((s*.60, y, .48), (s*.30, 0, -.5), 1.55+.05*q.random(), .034, .018, q.uniform(-.05, .05), (0, 1, 0), 22, g=(0, 0, -1.4), sharp=7))
for i in range(70): x = -.6+1.2*i/69; Lh.append(shard((x, .60, .45), (0, .25, -.6), 1.8, .034, .018, q.uniform(-.05, .05), (1, 0, 0), 20, g=(0, 0, -1), sharp=7))
locks('Hair', Lh, 'hair', P.HB)
for s in (-1, 1):   # feathered antennae
    AN = spline([(s*.20, -.42, .60), (s*.42, -.55, 1.02), (s*.86, -.50, 1.48), (s*1.42, -.36, 1.62), (s*1.86, -.24, 1.42)], 90); tubes('Antenna', [(AN, np.linspace(.040, .012, 90))], 'fur2', P.HB, 10); T_, N1, N2 = frames(AN); it = []
    for i in range(6, 89):
        l_ = .40*sin(pi*(i/90)**.75)**.8+.03
        for sg in (-1, 1): b_ = np.cross(T_[i], (0, -1, 0)); b_ /= np.linalg.norm(b_); a = AN[i]; it.append(([a, a+(b_*sg+T_[i]*.45)*l_*.5, a+(b_*sg+T_[i]*.95)*l_*.92+npa([0, -.04, 0])], [.010, .008, .002]))
    tubes('Barbs', it, 'fur', P.HB, 5)
# crown: thin gold with a moon
rim(.705, .690, .42, .026, 'gold', P.HB); ms = [(.17*cos(a), .17*sin(a)) for a in np.linspace(-pi/2-1.05, -pi/2+1.05, 30)]
def crescent(r, k_, n=50): a = np.linspace(-pi*.80, -pi*.20, n); return [(r*cos(t), r*sin(t)) for t in np.linspace(-pi*.92, -pi*.08, n)]+[(r*.98*cos(t), r*(sin(t)*k_-(1-k_)*.12)) for t in np.linspace(-pi*.08, -pi*.92, n)]
def relief(name, pts, y, d, mat, par, loc=(0, 0, 0), s=1.): n = len(pts); o = mesh(name, [(x*s, -d, z*s) for x, z in pts]+[(x*s, d, z*s) for x, z in pts], [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i, i+n, (i+1) % n+n, (i+1) % n) for i in range(n)], mat, par, False); o.location = loc; b = o.modifiers.new('b', 'BEVEL'); b.width = .008; b.segments = 2; return o
relief('Moon', crescent(.24, .45), 0, .025, 'gold', P.HB, (0, -.735, .62)); rivets([(0, -.76, .56)], [(0, -1, 0)], .05, 'eyeg', P.HB); tubes('Brow chain', [([(x, -.715, .41-.09*cos(x/.62*pi/2)) for x in np.linspace(-.62, .62, 50)], .010)], 'gold', P.HB, 6); rivets([(x, -.72, .41-.09*cos(x/.62*pi/2)-.02) for x in np.linspace(-.5, .5, 11)], [(0, -1, 0)]*11, .022, 'gold', P.HB)
# fur mantle
F1, F2 = [], []
for i in range(15000):
    a = g.uniform(0, 2*pi); t = g.random()**.8; hx, hy = 1.02+.55*t, .60+.42*t; x, y = [float(v[0]) for v in rrect(npa([a/(2*pi)]), hx, hy, 4.)]; z = 1.16-.62*t**1.35-.05*sin(a*2); n_ = npa([x/hx, y/hy*.9, .55-.45*t]); n_ /= np.linalg.norm(n_); dn = npa([x*.25, y*.25, -1.]); d = n_*.42+dn*.62+g.normal(size=3)*.17; l_ = g.uniform(.16, .30); p0 = npa([x, y, z])-n_*.10; it = ([p0, p0+d*l_*.5, p0+d*l_+npa([0, 0, -.05])], [.0085, .007, .0012]); (F2 if (t > .80 and g.random() < .75) or g.random() < .06 else F1).append(it)
tubes('Mantle', F1, 'fur', C_, 4); tubes('Mantle dark', F2, 'fur2', C_, 4); sculpt('Mantle core', lambda p: np.maximum(box(p, (0, 0, .70), (1.20, .74, .34), .32), -9), (-1.6, -1.1, .2), (1.6, 1.1, 1.4), .04, 'fur', C_)
rbox('Corset', (1.03, .54, .62), 'corset', C_, (0, 0, -.42), .10); [rim(1.045, .555, z, .024, 'gold', C_) for z in (.20, -1.03)]; [tubes('Bone', [([(x, -.552, z) for z in np.linspace(-1.0, .18, 10)], .016)], 'gold', C_, 6) for x in (-.66, -.33, .33, .66)]
relief('Moth brooch', [(0, .10), (.10, .20), (.34, .26), (.30, .06), (.12, -.02), (.20, -.22), (.06, -.14), (0, -.20), (-.06, -.14), (-.20, -.22), (-.12, -.02), (-.30, .06), (-.34, .26), (-.10, .20)], 0, .03, 'gold', C_, (0, -.60, -.18), 1.0); rivets([(0, -.63, -.15)], [(0, -1, 0)], .06, 'eyeg', C_)
def skirt(r0, r1, z0, z1, amp, k_, ph, fr=1.):
    def f(u, v): a = u*2*pi; e = v**1.25; hx, hy = r0[0]+(r1[0]-r0[0])*e, r0[1]+(r1[1]-r0[1])*e; x, y = [float(t[0]) for t in rrect(npa([u]), hx, hy, 5-2.2*v)]; w = amp*e*(sin(a*k_+ph)+.35*sin(a*(k_*2+1)+ph*2)); n_ = np.hypot(x, y); return (x*(1+w/n_), y*(1+w/n_), z0+(z1-z0)*v)
    return f
s1 = skirt((1.02, .54), (2.35, 1.75), 2.95, .02, .13, 13, .4); drape('Skirt', s1, 420, 110, 'robe', G, .02); s2 = skirt((1.05, .57), (1.75, 1.25), 2.92, 1.45, .09, 11, 1.4)
def cut(fn, hem): return lambda u, v: fn(u, v*(1-hem*(.5+.5*cos(u*2*pi*8))))
drape('Over', cut(s2, .16), 400, 70, 'under', G, .016); hb = [cut(s2, .16)(u, 1.) for u in np.linspace(0, 1, 401)]; tubes('Over hem', [(npa(hb), .022)], 'gold', G, 8); h2 = [[s1(u, v) for u in np.linspace(0, 1, 421)] for v in (.90, .985)]; vb = npa(h2[0]+h2[1]); cxy = vb*npa([1.012, 1.012, 1]); HR = np.concatenate([npa([s1(u, v) for u in np.linspace(0, 1, 421)]) for v in np.linspace(.90, .985, 9)])*npa([1.016, 1.018, 1]); mesh('Hem band', HR, npa([(j*421+i, j*421+i+1, (j+1)*421+i+1, (j+1)*421+i) for j in range(8) for i in range(420)]), 'hem', G); [tubes('Hem rim', [(npa(h)*npa([1.018, 1.020, 1]), .020)], 'gold', G, 8) for h in h2]
# embroidery: a crescent, a moth and stars on every panel, scrolls between
sf = s2
def onskirt(fn, u0, v0, pts, mat, r, off=.022):
    out = []
    for x, z in pts: u = u0+x; v = v0-z; p = npa(fn(u, v)); a = npa(fn(u+.002, v))-p; b = npa(fn(u, v+.004))-p; n_ = np.cross(a, b); n_ /= np.linalg.norm(n_)+1e-9; n_ = n_ if n_@npa([p[0], p[1], 0]) > 0 else -n_; out.append(p+n_*off)
    return out, r
MO = [(0, .10), (.10, .20), (.34, .26), (.30, .06), (.12, -.02), (.20, -.22), (.06, -.14), (0, -.20), (-.06, -.14), (-.20, -.22), (-.12, -.02), (-.30, .06), (-.34, .26), (-.10, .20), (0, .10)]
E1, E2, E3 = [], [], []; per = 9.4; hgt = 1.47
for i in range(16):
    u0 = (i+.5)/16
    if u0 < .02 or u0 > .98: continue
    if i % 2 == 0: E1.append(onskirt(sf, u0, .62, [(x*.62/per, z*.62/hgt) for x, z in spline([(a, b, 0) for a, b in MO], 90)[:, :2]], 'gold', .011)); E1.append(onskirt(sf, u0, .62, [(x*.36/per, z*.36/hgt) for x, z in spline([(a, b, 0) for a, b in MO], 90)[:, :2]], 'gold', .007))
    else: cr = crescent(.13, .45, 26); E2.append(onskirt(sf, u0, .50, [(x/per, (z+.05)/hgt) for x, z in cr+cr[:1]], 'gold', .010)); E1 += [onskirt(sf, u0, .50, [(rr0*cos(t)/per, (rr1*sin(t)+.03)/hgt) for t in np.linspace(a0, a0+.16, 4)], 'gold', .008) for a0 in np.arange(0, 6.2, .393) for rr0, rr1 in ((.20, .20),)]
    for k_ in range(3): E3 += [onskirt(sf, u0+g.uniform(-.022, .022), g.uniform(.16, .40), [(0, -.022/hgt), (0, .022/hgt)], 'gold', .008), ]
tubes('Embroidery', E1+E2, 'gold', G, 6); tubes('Stars', E3, 'gold', G, 6); E4 = []
for i in range(26):
    u0 = (i+.5)/26; L_ = .42+.20*(i % 2); E4 += [onskirt(s1, u0, .885, [(sg*.10*sin(t*pi)*(1-t*.5)/12, t*L_/2.93) for t in np.linspace(0, 1, 26)], 'gold', .010) for sg in (-1, 1)]; E4.append(onskirt(s1, u0, .885, [(0, t*L_*1.25/2.93) for t in np.linspace(0, 1, 16)], 'gold', .006)); E4 += [onskirt(s1, u0, .885-L_*(.35+.22*j)/2.93, [(sg*t*.16/12, (t*.10+.05*sin(t*3))/2.93) for t in np.linspace(0, 1, 12)], 'gold', .006) for j in range(3) for sg in (-1, 1)]
tubes('Hem flowers', E4, 'gold', G, 6)
ts = [cut(s2, .16)(u, 1.) for u in np.linspace(0, 1, 8, endpoint=False)+1/16]; tubes('Tassels', [([(x*1.01+g.normal()*.022, y*1.01+g.normal()*.02, z-.02), (x*1.02+g.normal()*.03, y*1.02+g.normal()*.03, z-.24)], .007) for x, y, z in ts for _ in range(16)], 'gold', G, 5); rivets([(x*1.015, y*1.015-.02, z) for x, y, z in ts], [(0, -1, 0)]*8, .055, 'gold', G)
for i in (0, 1): rim(.475, .475, -.88, .030, 'gold', P.lo[i]); rim(.47, .47, -.70, .016, 'gold', P.lo[i]); fr = []; [fr.append(([(x, y, -.92), (x*1.12+g.normal()*.02, y*1.12+g.normal()*.02, -1.0-.08*g.random())], [.012, .002])) for x, y in zip(*rrect(g.random(900), .455, .455, 6.))]; tubes('Cuff fur', fr, 'fur', P.lo[i], 4)
# ---------------------------------------------------------------- the lantern
LN = empty('Lantern', (0, -1.86, 3.90), (0, 0, 22), G); LN.scale = (1.15,)*3
for z, r_, h_ in ((-.02, .30, .035), (.04, .25, .03), (.66, .27, .03), (.72, .20, .04), (.79, .12, .04)): tubes('Lantern plate', [([(0, 0, z-h_), (0, 0, z-h_), (0, 0, z+h_), (0, 0, z+h_)], [.001, r_, r_, .001])], 'gold', LN, 6)
tubes('Lantern posts', [([(.235*cos(a), .235*sin(a), .05), (.245*cos(a), .245*sin(a), .64)], .016) for a in np.arange(6)*pi/3], 'gold', LN, 8); tubes('Lantern ring', [([(0, .10*cos(a), .92+.10*sin(a)) for a in np.linspace(0, 6.3, 30)], .014)], 'gold', LN, 8); tubes('Lantern glass', [([(0, 0, .07), (0, 0, .63)], .205)], 'glass', LN, 6); tubes('Flame', [([(0, 0, .16), (0, 0, .22), (0, 0, .30), (.01, 0, .44)], [.02, .055, .05, .003])], 'flame', LN, 14); tubes('Candle', [([(0, 0, .06), (0, 0, .15)], .07)], 'cream', LN, 20)
bpy.context.view_layer.update(); fl = LN.matrix_world@V((0, 0, .30)); point('Lantern light', tuple(fl), 190, (1, .56, .20), .10).visible_glossy = False; point('Lantern front', tuple(fl+V((0, -.75, .1))), 55, (1, .60, .26), .25).visible_glossy = False
# ---------------------------------------------------------------- small moths drawn to the light
def small(seed): 
    v, f = [], []
    for s in (-1, 1):
        for sh in ([(0, .05), (.35, .45), (.85, .62), (.95, .50), (.70, .10), (.30, -.05)], [(0, 0), (.45, -.02), (.62, -.25), (.45, -.52), (.18, -.42)]):
            b = len(v); P2 = spline([(x, z, 0) for x, z in sh+[sh[0]]], 26); v += [(s*.18, .0, .0)]+[(s*x, .22*x, z) for x, z, _ in P2]; f += [(b, b+i+1, b+(i+1) % 26+1) for i in range(26)]
    return v, f
def smallmoth(loc, size, rx, rz, flap, mat): e = empty('Moth', loc, (rx, g.uniform(-25, 25), rz)); e.scale = (size,)*3; v, f = small(1); v = npa(v); ax_ = np.abs(v[:, 0]); v[:, 1] = -ax_*sin(flap); v[:, 0] *= cos(flap); mesh('Moth wings', v, f, mat, e); v2 = v*npa([.80, 1, .80]); v2[:, 1] -= .012; mesh('Moth pattern', v2, f, 'cream' if mat != 'cream' else 'ochre', e); v3 = v*npa([.55, 1, .55]); v3[:, 1] -= .024; mesh('Moth pattern', v3, f, mat, e); tubes('Moth body', [([(0, -.03, .16), (0, -.05, .05), (0, -.04, -.15), (0, -.02, -.36)], [.05, .075, .07, .02])], 'fur', e, 10); tubes('Moth feelers', [([(0, -.03, .16), (s*.10, -.06, .30), (s*.22, -.08, .36)], .009) for s in (-1, 1)], 'dark', e, 5)
for x, y, z, s_, m in ((-.95, -2.2, 4.55, .20, 'ochre'), (1.05, -2.3, 4.70, .17, 'rust'), (-.55, -2.5, 3.35, .15, 'rust'), (1.15, -2.1, 3.85, .19, 'cream'), (-1.55, -2.0, 3.55, .16, 'cream'), (1.75, -1.9, 4.75, .15, 'ochre'), (-2.0, -1.8, 2.35, .22, 'rust'), (2.15, -1.8, 2.1, .20, 'ochre'), (-2.65, -1.0, 6.9, .16, 'ochre'), (2.8, -.6, .95, .22, 'cream'), (-2.9, -.8, .8, .18, 'ochre'), (-1.35, -1.5, 8.35, .15, 'cream'), (1.6, -1.4, 8.6, .13, 'rust')): smallmoth((x, y, z), s_*1.15, g.uniform(-30, 30), g.uniform(-40, 40), g.uniform(.1, .9), m)
dv = g.normal(size=(420, 3))*npa([1.5, .8, 2.])+npa([0, -1.6, 4.4]); tubes('Dust', [([p, p+npa([.004, 0, .006])], .0055*g.uniform(.4, 1.3)) for p in dv], 'eyeg', None, 5)
# ---------------------------------------------------------------- backdrop: bottle green, pale moon, engraved ring
k = pbr('wall', (.010, .045, .036), .9, 0, .1); a = k.noise(.55, 9, rough=.66); f = k.noise(7, 6, rough=.7); sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); dz = k.math('SUBTRACT', sp.outputs[2], 5.75); r1 = k.math('SQRT', k.math('ADD', k.math('MULTIPLY', sp.outputs[0], sp.outputs[0]), k.math('MULTIPLY', dz, dz))); wl = k.mix(k.ramp(a, .3, .7), (.006, .026, .022), (.016, .060, .046)); wl = k.mix(k.math('MULTIPLY', k.ramp(f, .5, .7), .25), wl, (.03, .09, .07)); mo = k.mix(k.ramp(k.noise(.8, 9, rough=.62), .38, .64), (.80, .66, .42), (.50, .36, .19)); mo = k.mix(k.math('MULTIPLY', k.ramp(f, .55, .7), .3), mo, (.42, .28, .14)); mk = k.ramp(r1, 3.62, 3.60); k.l(k.mix(mk, wl, mo), k.b.inputs['Base Color']); k.l(k.bump(a, .3, .1, k.bump(f, .25, .02)), k.b.inputs['Normal']); mesh('Wall', [(-12, 3.2, -4), (12, 3.2, -4), (12, 3.2, 18), (-12, 3.2, 18)], [(0, 1, 2, 3)], 'wall', None, False)
cz = 5.75; rg = lambda r, w, m: tubes('Ring', [([(r*cos(t), 3.08, cz+r*sin(t)) for t in np.linspace(0, 2*pi, 241)], w)], m, None, 8); rg(3.66, .030, 'gold'); rg(3.82, .012, 'gold'); rg(4.42, .012, 'gold'); rg(4.50, .022, 'gold'); tubes('Rays', [([(r0*cos(t), 3.08, cz+r0*sin(t)), (r2*cos(t), 3.08, cz+r2*sin(t))], [.012, .003]) for i, t in enumerate(np.linspace(0, 2*pi, 144, endpoint=False)) for r0, r2 in [(4.55, 4.55+(.75 if i % 12 == 0 else .42 if i % 4 == 0 else .20))]], 'gold', None, 6)
for i, t in enumerate(np.linspace(0, 2*pi, 24, endpoint=False)+pi/2):   # moon phases round the ring
    ph = abs(i-12)/12; c_ = V((4.12*cos(t), 3.06, cz+4.12*sin(t))); r_ = .155; tubes('Phase ring', [([(c_.x+r_*cos(a), 3.05, c_.z+r_*sin(a)) for a in np.linspace(0, 2*pi, 40)], .010)], 'gold', None, 6); sgn = 1 if i <= 12 else -1; kx = 1-2*ph; a_ = np.linspace(-pi/2, pi/2, 24); pts = [(sgn*r_*.86*cos(a), r_*.86*sin(a)) for a in a_]+[(sgn*r_*.86*kx*cos(a)*-1, r_*.86*sin(a)) for a in a_[::-1]]; (ph < .97) and mesh('Phase', [(c_.x+x, 3.045, c_.z+z) for x, z in pts], [tuple(range(48))] if True else [], 'cream', None, False)
text('THE MOTH QUEEN', .44, 'gold', (0, -2.15, -.86), font='georgiab.ttf', depth=.012, spacing=1.12); tubes('Rule', [([(s*.35, -2.15, -1.12), (s*2.3, -2.15, -1.12)], [.010, .002]) for s in (-1, 1)], 'gold', None, 6); relief('Rule moon', crescent(.13, .45), 0, .012, 'gold', None, (0, -2.15, -1.07))
k = pbr('floor', (.012, .05, .04), .5, 0, .3); mesh('Floor', [(-12, -2.05, -.02), (12, -2.05, -.02), (12, 3.2, -.02), (-12, 3.2, -.02)], [(0, 1, 2, 3)], 'wall', None, False); mesh('Front', [(-12, -2.05, -.02), (12, -2.05, -.02), (12, -2.05, -4), (-12, -2.05, -4)], [(3, 2, 1, 0)], 'wall', None, False)
world((.30, .34, .30), .22); studio(.7, (1, .75, .45), (.35, .6, .55)); lamp('Key', (-4.5, -8, 10), (0, 0, 4.6), 2.4, 980, (1, .88, .70)); lamp('Fill', (6, -9, 4), (0, 0, 4), 4, 330, (.65, .90, .82)); lamp('Rim L', (-5, 2.4, 8), (0, .3, 5), 1.4, 420, (1, .80, .5), None, 80); lamp('Rim R', (5, 2.4, 8), (0, .3, 5), 1.4, 420, (1, .80, .5), None, 80); lamp('Moon wash', (0, .9, 11.5), (0, 3.2, 5.6), 3, 420, (1, .86, .6)); lamp('Title', (0, -6, 1), (0, -2.1, -.8), 2, 170, (1, .85, .6))
camera((0, -24, 4.2), (0, 0, 4.08), 66.5, fstop=5.6, focus=(0, -.7, 5)); shoot()
