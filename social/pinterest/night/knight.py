import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(8)
engraved('plate', (.40, .405, .42), (.66, .42, .15), scale=.36, r=.25, deep=.035); engraved('plate2', (.40, .405, .42), (.47, .47, .48), scale=.62, r=.27, deep=.020, dark=(.055, .054, .055), offset=(.3, .1, .2))
metal('plain', (.36, .365, .38), scale=1.4, r=.28, hammer=.18); metal('gold', (.72, .45, .15), (.05, .02, .005), .26, 2.5, .6, .12); metal('mail', (.22, .22, .235), scale=5, r=.36); metal('blade', (.55, .56, .58), scale=1.5, r=.20, hammer=.05)
pbr('dark', (.004, .004, .004), .9); cloth('under', (.05, .045, .05), weave=60); cloth('cape', (.030, .085, .26), (.012, .025, .075), weave=55, dirt=.8); cloth('lining', (.42, .33, .20), weave=55); pbr('leather', (.10, .045, .020), .5, 0, .5); pbr('wood', (.34, .20, .09), .6); pbr('fletch', (.75, .70, .60), .8)
petal_mat('white', (.88, .85, .78), (.80, .74, .50)); petal_mat('blue', (.10, .17, .72), (.22, .10, .50)); petal_mat('rose', (.86, .36, .34), (.75, .55, .35)); pbr('pollen', (.85, .48, .05), .8); leaf_mat('green', (.10, .19, .035), (.23, .28, .06)); leaf_mat('dry', (.42, .33, .10), (.24, .25, .07)); leaf_mat('vine', (.075, .16, .035), (.15, .23, .05), .3); pbr('stem', (.12, .15, .04), .7)
G = empty('Knight', (0, 0, 0), (0, 0, 20))
# ---- torso
T_ = empty('Torso', (0, 0, 3), (4, 0, 0), G); rbox('Core', (.94, .44, .98), 'under', T_, (0, 0, 0), .08)
def breast(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; d = box(p, (0, 0, .18), (1.0, .53, .84), .17); d = su(d, ell(p, (0, -.26, .22), (.86, .50, .70)), .16); d = su(d, ell(p, (.40, -.40, .42), (.40, .26, .34)), .14); d = su(d, path(p, [((0, -.66, .82), .03), ((0, -.80, .30), .05), ((0, -.72, -.50), .03)], .05), .10)
    d = np.maximum(d, -(z+.58-.30*x)); d = sd(d, ell(p, (0, -.1, 1.10), (.44, .62, .22)), .03); rim_ = np.abs(z+.47-.30*x)-.05; return np.where(z < .3, su(d, np.maximum(d-.028, rim_), .012), d)
sculpt('Breastplate', breast, (-1.2, -.95, -.75), (1.2, .7, 1.15), .0125, 'plate', T_, sym=True)
for s_ in (-1, 1): rbox('Strap', (.13, .56, .03), 'leather', T_, (s_*.66, .02, 1.03), .02)
xs = np.linspace(-.9, .9, 19); rivets([(x, -.60-.16*(1-x*x)-.05, -.50+.30*abs(x)) for x in xs], [(x*.3, -1, 0) for x in xs], .026, 'gold', T_)
def lame(i, hx, hy, z0, z1, v_=.12, th=.045):
    def f(p):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]; fl = (z0-z)*.16; a = box(p, (0, 0, 0), (hx, hy, 2), .14); a = a-fl; e = np.maximum(a, -(a+th)); lo = z1-v_*(1-np.abs(x)/hx); e = np.maximum(e, np.maximum(z-z0, lo-z)); return np.where(np.abs(z-lo-.035) < .03, e-.014, e)
    return f
for i in range(3): z0 = -.44-.20*i; sculpt('Fauld', lame(i, 1.03+.035*i, .57+.035*i, z0, z0-.27), (-1.25, -.85, z0-.45), (1.25, .85, z0+.03), .015, 'plate2', T_); rivets([(s_*x, -.62-.035*i, z0-.10) for s_ in (-1, 1) for x in (.35, .85)], [(0, -1, 0)]*4, .028, 'gold', T_)
mail('Skirt', lambda u, v: (lambda x, y, X, Y: ((x*(1+.12*v), y*(1+.2*v), -.95-.62*v), (x/1.0, y/.5, .1), (X-x, Y-y, 0)))(*[float(w) for w in rrect(u, 1.04, .60)], *[float(w) for w in rrect(u+.002, 1.04, .60)]), 92, 15, .034, 'mail', T_)
belt = rim(1.10, .66, -.80, .055, 'leather', T_); rbox('Belt buckle', (.17, .04, .14), 'gold', T_, (0, -.73, -.82), .03); rbox('Belt hole', (.10, .05, .08), 'dark', T_, (0, -.735, -.82), .02)
for s_ in (-1, 1):                                                  # tassets
    def tas(p, s_=s_): x, z = p[..., 0], p[..., 2]; d = box(p, (0, 0, 0), (.42, .06, .52), .05); d = su(d, ell(p, (0, .03, .05), (.40, .16, .52)), .05); d = np.maximum(d, -(z+.50-.45*np.abs(x))); return su(d, np.maximum(np.abs(d)-.022, np.maximum(np.abs(x)-.42, -(np.abs(x)-.36))), .01)
    o = sculpt('Tasset', tas, (-.5, -.25, -.65), (.5, .15, .6), .013, 'plate', T_); o.location = (s_*.54, -.78, -1.28); o.rotation_euler = (D(9), 0, D(s_*8)); rivets([(s_*.54+x, -.86, -.90) for x in (-.24, .24)], [(0, -1, 0)]*2, .034, 'gold', T_)
# ---- legs, mostly under the flowers
for s_ in (-1, 1):
    Lg = empty('Leg', (s_*.52, 0, 2), (0, s_*2, 0), G); rbox('Leg', (.47, .47, 1), 'plate2', Lg, (0, 0, -1), .10); o = sculpt('Knee', lambda p: np.maximum(su(ell(p, (0, 0, 0), (.42, .34, .36)), path(p, [((0, -.33, .3), .03), ((0, -.40, 0), .04), ((0, -.3, -.3), .03)], .03), .05), p[..., 1]-.05), (-.5, -.55, -.5), (.5, .15, .5), .016, 'plate2', Lg); o.location = (0, -.42, -.95)
# ---- arms: both hands rest on the sword
SW = V((.0, -1.28, 0)); hands = {-1: V((-.16, -1.26, 2.50)), 1: V((.16, -1.30, 2.24))}
def pauld(i):
    def f(p):
        z = p[..., 2]
        if i == 0: a = box(p, (0, 0, -.02), (.67, .66, .44), .26); a = su(a, ell(p, (0, 0, .10), (.62, .62, .46)), .10); lo = -.24-.10*np.cos(p[..., 0]*4)*0
        else: k_ = .63-.022*i; a = box(p, (0, 0, -.24-.21*i), (k_, k_, .9), .20)-(-.24-.21*i-z+.0)*.10; lo = -.24-.21*i
        e = np.maximum(a, -(a+.045)); e = np.maximum(e, lo-z); e = np.maximum(e, z-(lo+(.30 if i else 9))); return np.where(np.abs(z-lo-.035) < .032, e-.016, e)
    return f
for s_, h in hands.items():
    up_, lo_ = ik('Arm%d' % s_, (s_*1.46, -.02, 3.78), h+V((s_*.16, .20, .02)), 1.10, 1.12, (s_*.30, .1, -1), G)
    rbox('Upper', (.42, .42, .60), 'under', up_, (0, 0, -.55), .08); P_ = empty('Pauldron', (0, 0, .06), (0, s_*-8, 0), up_)
    for i in range(4): sculpt('Pauldron', pauld(i), (-.85, -.85, -1.0), (.85, .85, .75), .0165, 'plate' if i == 0 else 'plate2', P_)
    H_ = sculpt('Neck guard', lambda p: np.maximum(np.maximum(np.abs(ell(p, (0, 0, 0), (.66, .66, .60)))-.024, -p[..., 2]+.08), p[..., 0]*1.0+.18), (-.75, -.75, -.05), (.1, .75, .75), .015, 'plate2', P_); H_.scale = (s_, .95, 1); H_.location = (s_*.10, 0, .16)
    ro = rbox('Boss', (.13, .03, .13), 'gold', P_, (0, -.675, .06), .03, rot_=(0, 45, 0)); rivets([(0, -.70, .06)], [(0, -1, 0)], .07, 'gold', P_)
    ec = sculpt('Couter', lambda p: su(ell(p, (0, 0, 0), (.50, .46, .34)), np.maximum(ell(p, (.42, .02, 0), (.12, .42, .42)), -9), .06)-.012*np.cos(np.arctan2(p[..., 2], p[..., 1])*12)*(p[..., 0] > .35), (-.65, -.6, -.55), (.7, .6, .55), .015, 'plate', lo_); ec.scale = (s_, 1, 1)
    def vamb(p): z = p[..., 2]; t = np.clip((-z-.25)/.75, 0, 1); d = box(p, (0, 0, -.62), (.47, .46, .42), .15)+.07*t; d = su(d, path(p, [((0, -.44, -.25), .03), ((0, -.40, -1.0), .02)], .03), .05); band_ = np.minimum(np.abs(z+.30)-.035, np.abs(z+.96)-.03); return su(d, np.maximum(d-.026, band_), .01)
    sculpt('Vambrace', vamb, (-.6, -.65, -1.1), (.6, .6, -.15), .014, 'plate', lo_)
    HN = orient(empty('Hand', parent=G), h, (0, -.12, -1) if s_ > 0 else (0, -.12, -1), (s_*-.15, -1, 0))
    cf = sculpt('Cuff', lambda p: (lambda a: np.maximum(np.maximum(a, -(a+.04)), np.abs(p[..., 2])-.16))(box(p, (0, 0, 0), (.44, .43, 1), .16)-(p[..., 2]+.16)*.22), (-.62, -.62, -.22), (.62, .62, .22), .014, 'plate2', lo_); cf.location = (0, 0, -1.06)
    def fist(p):
        d = box(p, (0, .02, 0), (.40, .33, .30), .12)
        for i in range(4): cx = -.29+.193*i; d = su(d, path(p, [((cx, -.22, .24), .105), ((cx, -.33, .10), .108), ((cx, -.33, -.12), .100), ((cx, -.20, -.26), .09)], .03), .025)
        for zc, w in ((.13, .012), (-.03, .012), (-.18, .010)): d = np.where(p[..., 1] < -.1, d-.016*np.clip((p[..., 2]-zc)/.12, -1, 0)*0+.022*np.exp(-((p[..., 2]-zc)/w)**2), d)
        return d
    sculpt('Fist', fist, (-.55, -.55, -.45), (.55, .45, .45), .0095, 'plate2', HN); rivets([(-.29+.193*i, -.445, .055) for i in range(4)], [(0, -1, 0)]*4, .030, 'gold', HN)
# ---- greatsword
Sw = empty('Sword', (SW.x, SW.y, 2.42), (3, 0, 0), G)
def pommel(p): return su(ell(p, (0, 0, .44), (.17, .13, .17)), cap(p, (0, 0, .2), (0, 0, .34), .06, .10), .05)
sculpt('Pommel', pommel, (-.25, -.25, .1), (.25, .25, .7), .01, 'gold', Sw); tubes('Grip', [([(0, 0, .3), (0, 0, -.62)], .062)]+[([(cos(a+t*18)*.066, sin(a+t*18)*.066, .28-.88*t) for t in np.linspace(0, 1, 90)], .010) for a in (0, pi)], 'leather', Sw, 12)
def guard(p):
    x, z = np.abs(p[..., 0]), p[..., 2]; d = path(np.stack([x, p[..., 1], z], -1), [((0, 0, -.66), .10), ((.45, 0, -.64), .072), ((.82, 0, -.74), .066), ((1.0, 0, -.92), .085)], .04); d = su(d, ell(p, (0, 0, -.68), (.20, .14, .17)), .06); return d-.005*np.cos(x*60)*(x > .25)
sculpt('Guard', guard, (-1.15, -.22, -1.1), (1.15, .22, -.45), .011, 'gold', Sw); rivets([(0, -.14, -.68)], [(0, -1, 0)], .10, 'plain', Sw)
bl = []; zz = np.linspace(-.72, -3.4, 60)
for z in zz: w = .215-.045*(z+.72)/-2.7+(.05 if -.95 < z < -.82 else 0); bl += [(-w, 0, z), (-w*.72, -.034, z), (-w*.30, -.040, z), (-w*.20, -.022, z), (w*.20, -.022, z), (w*.30, -.040, z), (w*.72, -.034, z), (w, 0, z), (w*.6, .036, z), (-w*.6, .036, z)]
mesh('Blade', bl, [(i*10+j, i*10+(j+1) % 10, (i+1)*10+(j+1) % 10, (i+1)*10+j) for i in range(59) for j in range(10)], 'blade', Sw, False)
engraved('fuller', (.42, .43, .45), (.66, .42, .15), scale=2.2, deep=.008); mesh('Runes', [(-.045, -.0235, -.95), (.045, -.0235, -.95), (.045, -.0235, -2.6), (-.045, -.0235, -2.6)], [(3, 2, 1, 0)], 'fuller', Sw, False)
# ---- helm
HD = empty('Head', (0, -.05, 4.68), (13, 0, -7), G); rbox('Neck', (.42, .40, .3), 'under', HD, (0, 0, -.60), .1)
def helm(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; d = box(p, (0, 0, 0), (.63, .62, .66), .24); d = su(d, ell(p, (0, .02, .34), (.60, .62, .52)), .10); d = su(d, path(p, [((0, -.60, .62), .03), ((0, -.76, .10), .05), ((0, -.80, -.25), .05), ((0, -.58, -.70), .03)], .05), .22)
    brow = np.maximum(d-.050, np.abs(z-.235+.10*x)-.055); d = su(d, brow, .02); slot = np.maximum(np.abs(z-.115+.10*x)-.040, np.maximum(-(x-.05), x-.52)); d = np.maximum(d, -np.maximum(slot, y+.30)); inner = box(p, (0, 0, 0), (.54, .53, .58), .2); d = np.maximum(d, -inner)
    for i in range(3):
        for j in range(4): cx, cz = .17+.115*i, -.13-.125*j-.02*i; h_ = np.maximum(np.hypot(x-cx, z-cz)-.026, y); d = np.maximum(d, -h_)
    lowr = np.maximum(d-.030, np.abs(z+.60)-.045); return su(d, lowr, .01)
sculpt('Helm', helm, (-.75, -.95, -.80), (.75, .75, .95), .0105, 'plate', HD, sym=True)
cr = [(0, -.815+.02, -.25)]; tr_ = spline([(0, -.63, .66), (0, -.79, .14), (0, -.835, -.25), (0, -.62, -.68)], 40); tubes('Helm ridge', [(tr_, .030)], 'gold', HD, 10); rivets([(s_*x, -.70+.18*x*x-.03, .245-.10*x) for s_ in (-1, 1) for x in (.16, .32, .48)], [(s_*x*.6, -1, 0) for s_ in (-1, 1) for x in (.16, .32, .48)], .024, 'gold', HD); rivets([(s_*x, -.655, -.60) for s_ in (-1, 1) for x in (.14, .28, .42)], [(0, -1, 0)]*6, .024, 'gold', HD)
sculpt('Comb', lambda p: su(np.maximum(np.maximum(ell(p, (0, .05, .40), (.30, .74, .62)), np.abs(p[..., 0])-.030), -(p[..., 2]-.45)), path(p, [((0, -.58, .72), .03), ((0, -.3, .94), .035), ((0, .1, 1.02), .035), ((0, .6, .80), .03)], .03), .03), (-.12, -.8, .35), (.12, .95, 1.15), .012, 'gold', HD)
# ---- cape: hangs from the shoulders, lifts to one side
def cp(u, v):
    x = (u-.5)*2; w = 1.25+.75*v; fold = .13*(.3+v)*sin(u*31+1.2*sin(v*4))+.06*v*sin(u*67+v*5); tear = 1-.16*abs(noise.noise(V((u*9, 0, 2))))-.10*max(0, noise.noise(V((u*31, 1, 2)))); vv = v*tear; return (x*w+2.6*vv**1.5, .62+.30*vv+fold+.55*vv**2, 4.02-.10*x*x-3.6*vv+1.25*vv**2*u)
drape('Cape', cp, 260, 200, 'cape', G); tubes('Cape hem', [([cp(u, .0) for u in np.linspace(0, 1, 80)], .05)], 'gold', G)
# ---- arrows
def arrow(p, d, L=1.7):
    d = V(d).normalized(); o = empty('Arrow', p); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); tubes('Shaft', [([(0, 0, -.2), (0, 0, L)], .017)], 'wood', o, 10); rbox('Nock', (.02, .02, .03), 'leather', o, (0, 0, L+.02), .006)
    for i in range(3):
        a = 2*pi*i/3+.4; v = []; n_ = 30
        for j in range(n_+1): t = j/n_; h = .085*min(1, t*5)*(1-.35*t)+.004*sin(j*2.6); v += [(cos(a)*.016, sin(a)*.016, L-.08-.42*(1-t)), (cos(a)*(.016+h), sin(a)*(.016+h), L-.10-.42*(1-t)+.05)]
        mesh('Vane', v, [(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(n_)], 'fletch', o, False)
    tubes('Bind', [([(cos(a)*.019, sin(a)*.019, L-.55+.0016*a) for a in np.linspace(0, 60, 260)], .004)], 'leather', o, 5)
arrow((-1.55, -.35, 4.05), (-.62, -.35, .75), 1.35); arrow((-1.75, -.1, 3.70), (-.95, -.25, .42), 1.2); arrow((.55, .5, 3.9), (.45, .75, .75), 1.7); arrow((1.70, .1, 3.9), (.80, .10, .85), 1.35)
# ---- flowers that took the armour
daisy = bloom('Daisy', [(*petalmesh(17, .40, .060, .10), 'white'), (*domemesh(.13, .10), 'pollen')]); corn = bloom('Cornflower', [(*petalmesh(11, .42, .085, .55, 1.2, 2), 'blue'), (*domemesh(.10, .16), 'blue')]); wild = bloom('Wildrose', [(*petalmesh(5, .36, .19, .25, .9), 'rose'), (*domemesh(.08, .08), 'pollen')]); bud = bloom('Bud', [(*petalmesh(8, .30, .07, 1.7), 'white')])
kinds = [daisy, daisy, corn, wild, wild, bud]
def vine(P, r=.022, dens=30, seed=1, fl=4):
    g = rnd(seed); C = spline(P, 200); C = C+np.stack([.03*np.sin(np.linspace(0, 34, 200)+k_) for k_ in (0, 2, 4)], 1); X = []
    for i in range(int(dens*len(P))): j = g.randrange(4, 198); e = Euler([g.uniform(-1, 1), g.uniform(-1, 1), g.uniform(0, 6.3)]).to_matrix(); sc = g.uniform(.06, .15); X.append(np.column_stack([np.array(e)*sc, C[j]]))
    tubes('Vine', [(C, r*(1-.6*np.linspace(0, 1, 200)))], 'stem', G, 8); stamp('Vine leaves', *(lambda L_: (L_[0], L_[1]))(LEAF), np.array(X), 'vine', G)
vine([(1.0, -.80, 1.2), (.95, -.86, 2.1), (.62, -.92, 2.7), (.25, -.92, 3.25), (-.25, -.90, 3.62), (-.62, -.72, 4.02), (-.55, -.30, 4.30)], seed=1); vine([(-1.0, -.7, 1.1), (-.72, -.84, 1.9), (-.85, -.80, 2.5), (-.5, -.88, 3.0), (-.62, -.8, 3.5)], seed=2); vine([(1.7, -.5, 1.3), (2.05, -.35, 2.5), (1.75, -.72, 3.1), (1.35, -.72, 3.7), (1.75, -.45, 4.25), (1.35, .1, 4.40)], seed=3); vine([(.62, -.2, 4.1), (.70, -.35, 4.6), (.35, -.62, 5.12), (-.10, -.55, 5.42), (-.5, -.2, 5.30), (-.72, .1, 4.9)], .018, 34, seed=4)
vine([(.0, -1.42, .4), (.24, -1.36, .9), (-.05, -1.50, 1.25), (-.25, -1.36, 1.5), (.02, -1.46, 1.72)], .016, 24, 5)
Rw = G.matrix_world.copy(); bpy.context.view_layer.update(); Rw = G.matrix_world.copy()
def near(c, r): return lambda g: ((Rw@V((c[0]+g.gauss(0, r), -5, c[2]+g.gauss(0, r)))), (Rw.to_3x3()@V((g.uniform(-.05, .05), 1, g.uniform(-.1, .05)))))
for c, r, n_, z_ in (((1.42, 0, 4.12), .24, 15, .34), ((-.45, 0, 3.75), .18, 8, .30), ((.42, 0, 2.95), .22, 9, .28), ((.18, 0, 5.28), .20, 12, .30), ((-.35, 0, 5.32), .16, 6, .26), ((1.05, 0, 2.2), .22, 9, .34), ((-.9, 0, 2.1), .22, 9, .34), ((0, 0, 1.6), .16, 5, .26)):
    for p, nr, nm in surface_points(n_, near(c, r), int(c[0]*100)+n_): put(q.choice(kinds), p+nr*.05, nr+np.array([q.gauss(0, .35), -.25, q.gauss(.25, .3)]), z_*q.uniform(.75, 1.25), q.uniform(0, 6.3))
# ---- meadow
g = np.random.default_rng(3); n_ = 27000; yy = -5.8+15.4*g.random(n_)**1.5; xx = g.uniform(-1, 1, n_)*(2.6+.33*(yy+6)); keep = ~((np.abs(xx) < .9) & (np.abs(yy) < .5)); pt = np.column_stack([xx, yy, np.zeros(n_)])[keep]; grass('Grass', pt[::2], .78, .016, 'green', 1, (.18, .05)); grass('Dry grass', pt[1::3], 1.0, .010, 'dry', 2, (.25, .05))
st = []
for i in range(900):
    y = -3.1+12*q.random()**1.6; x = q.uniform(-1, 1)*(2.8+.36*(y+4)); h = q.uniform(.38, .98)*(1 if y > -1.0 else .72)
    if abs(x) < .95 and -.6 < y < .7: continue
    lean = V((q.gauss(.18, .14), q.gauss(0, .12), 0)); top = V((x, y, h))+lean; st.append(([V((x, y, 0)), V((x, y, h*.5))+lean*.3, top], .010)); put(q.choice(kinds), top, (q.gauss(.1, .3), -.45+q.gauss(0, .3), 1), q.uniform(.24, .46), q.uniform(0, 6.3))
for i in range(230):
    y = q.uniform(-5.4, -2.9); x = q.uniform(-2.1, 2.1); h = q.uniform(.30, .92); top = V((x+q.gauss(.1, .08), y, h)); st.append(([V((x, y, 0)), V((x, y, h*.5)), top], .008)); put(q.choice(kinds), top, (q.gauss(.1, .3), -.5+q.gauss(0, .3), 1), q.uniform(.18, .34), q.uniform(0, 6.3))
tubes('Stems', st, 'stem', None, 5); mesh('Earth', [(-60, -30, 0), (60, -30, 0), (60, 90, 0), (-60, 90, 0)], [(0, 1, 2, 3)], 'stem')
pt2 = np.column_stack([g.uniform(-14, 14, 9000), g.uniform(9, 36, 9000), np.zeros(9000)]); grass('Far grass', pt2, 1.5, .05, 'dry', 5)
X = [np.column_stack([np.array(Euler([q.uniform(0, 6.3) for _ in range(3)]).to_matrix())*q.uniform(.035, .075), (q.uniform(-2.4, 2.4), q.uniform(-3, 2.5), q.uniform(1.5, 6.3))]) for _ in range(46)]; stamp('Drift', *LEAF, np.array(X), 'white')
# ---- sky
k = emit('sky', (1, 1, 1), 1.); em = [n for n in k.t.nodes if n.type == 'EMISSION'][0]; sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); hz = k.ramp(sp.outputs[2], 0, 30); c = k.mix(hz, (1.15, .62, .26), (.24, .36, .52)); dx = k.math('SUBTRACT', sp.outputs[0], 9.); dz = k.math('SUBTRACT', sp.outputs[2], 13.); rr2 = k.math('SQRT', k.math('ADD', k.math('MULTIPLY', dx, dx), k.math('MULTIPLY', dz, dz))); c = k.mix(k.ramp(rr2, 26, 0), c, (2.0, 1.15, .48)); c = k.mix(k.ramp(rr2, 9, 0), c, (5.5, 3.5, 1.6)); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (.05, .05, .17); k.l(k.co, mp.inputs[0]); cl = k.ramp(k.noise(1, 8, mp.outputs[0], .6), .50, .72); c = k.mix(k.math('MULTIPLY', cl, .5), c, (1.6, 1.0, .62)); k.l(c, em.inputs[0]); mesh('Sky', [(-90, 60, -5), (90, 60, -5), (90, 60, 80), (-90, 60, 80)], [(0, 1, 2, 3)], 'sky', None, False)
stone('far', (.20, .16, .12), (.30, .23, .15), .2); hv = []
for i in range(200): x = -60+i*.6; hv += [(x, 52, -2), (x, 52, 3.0+2.6*noise.fractal(V((x*.06, 3, 0)), 1, 2, 5))]
mesh('Far hills', hv, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(199)], 'far')
world((.55, .50, .48), .55); lamp('Sun', (9, 14, 10), (0, 0, 3.2), 2.2, 5200, (1, .70, .38)); lamp('Rim', (-6, 6, 7), (0, 0, 4), 2.5, 900, (1, .78, .52)); lamp('Key', (-5, -7.5, 6.5), (0, 0, 3.4), 3.2, 900, (1, .90, .78)); lamp('Glint', (3.6, -6, 5.2), (.4, -.6, 3.8), 1.2, 210, (.75, .86, 1))
camera((.35, -15, 2.45), (.04, 0, 2.86), 75, fstop=.9, focus=(0, -.9, 3.9)); shoot()
