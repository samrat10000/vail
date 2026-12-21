# ---- Sam's body: a boxy jacket zipped to mid chest with a V open above (photo 08), white shirt, block head with printed eyes and a neck mask,
# square arms with ribbed cuffs and block hands, loose heavy trousers, high skate shoes with two pale stripes at the ankle.
def loft_loops(cx, cy, zs, sec, caps=True):
    """rows of closed loops: sec(z) -> list of (x, y) offsets"""
    return grid([[Vector((cx+x, cy+y, z)) for x, y in sec(z)] for z in zs], True, False, caps)
def box_sec(w, d, e=6, n=48, a0=0.):
    return [(w*np.sign(cos(a))*abs(cos(a))**(2/e), d*np.sign(sin(a))*abs(sin(a))**(2/e)) for a in [a0+2*pi*i/n for i in range(n)]]
def ribbon_on(P, Nrm, w, h):
    """a flat strip along points P lying on a surface with normals Nrm: width w, raised by h"""
    V, F = [], []
    for i in range(len(P)):
        T = (P[min(i+1, len(P)-1)]-P[max(i-1, 0)]).normalized(); s = T.cross(Nrm[i]).normalized()
        V += [P[i]-s*w, P[i]-s*w*.6+Nrm[i]*h, P[i]+s*w*.6+Nrm[i]*h, P[i]+s*w]
    for i in range(len(P)-1): F += [(4*i+j, 4*i+j+1, 4*i+j+5, 4*i+j+4) for j in range(3)]
    return V, F
# ---------------------------------------------------------------- jacket
JW, JD, JE = 1.045, .545, 8                                                            # half width, half depth, squareness
ZH, ZT, ZV = 2.22, 3.975, 2.45                                                         # bottom of the shell (above the rib hem), top, bottom of the V
JO = .018                                                                              # the shell's outer face sits this far out of jy()
def gap(z): return .024 if z < ZV else .024+(.56-.024)*((z-ZV)/(ZT-ZV))   # photo 08: a deep straight V down to the print's feet     # half opening of the front: closed by the zip below ZV
def full(z): return .016*max(0, (2.75-z)/.53)                                           # the jacket blouses a little toward the hem
def jy(x, z):
    """the jacket's front surface (y) at x, z: what the letters and the zip sit on"""
    return -JD*(1+full(z))*max(0, 1-abs(x/(JW*(1+full(z))))**JE)**(1/JE)
def jacket_row(z, n=160, inset=0.):
    w, d = JW*(1+full(z))-inset, JD*(1+full(z))-inset; g = gap(z)
    sx = lambda a: w*np.sign(cos(a))*abs(cos(a))**(2/JE); sy = lambda a: d*np.sign(sin(a))*abs(sin(a))**(2/JE); lo, hi = -pi/2, 0.
    for _ in range(40): m = (lo+hi)/2; lo, hi = (m, hi) if sx(m) < g else (lo, m)
    return [Vector((sx(a), sy(a), z)) for a in np.linspace(lo, pi-lo, n)]
ZS = np.linspace(ZH, ZT, 52); R2 = [jacket_row(z) for z in ZS]
V, F = grid(R2, False, False); o = mesh('Jacket', V, F, S_['jacket'], 'Torso', sharp=40); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .035; m.offset = 0; m.use_even_offset = True
V, F = flat([(x*1.005, y*1.005) for x, y in box_sec(JW, JD, JE, 96)], [[(x, y-.12) for x, y in box_sec(.40, .40, 4, 48)]], ZT-.03, ZT+.03, lambda u, v, w: Vector((u, v, w)))
o = mesh('Jacket yoke', V, F, S_['jacket'], 'Torso', sharp=40); bevel(o, .018, 2)
# front edges: a facing that turns back along the V and down the zip, and the zip itself (open halves up the V, closed below)
for s in (-1, 1):
    P = [Vector((s*(gap(z)+.040), jy(s*(gap(z)+.040), z)-JO, z)) for z in np.linspace(ZH-.01, ZT+.005, 60)]
    V, F = ribbon_on(P, [Vector((0, -1, 0))]*len(P), .042, .010); mesh('Jacket facing', V, F, S_['seam'], 'Torso', sharp=50)
gz, gt = Geo(), Geo()
for z in np.arange(ZH+.02, ZT-.01, .026):
    for s in (-1, 1):
        x = s*(gap(z)+.006); y = jy(x, z)-JO-.006
        if z < ZV: x = s*.009
        V, F = box(Vector((x, y, z+(.0065 if s > 0 else 0))), (.024, .013, .012)); gz.add(V, F)
for s in (-1, 1):
    P = [Vector((s*(gap(z)+.016), jy(s*(gap(z)+.016), z)-JO, z)) for z in np.linspace(ZH, ZT, 50)]; V, F = ribbon_on(P, [Vector((0, -1, 0))]*len(P), .016, .003); gt.add(V, F)
gz.make('Zip teeth', S_['zip'], 'Torso', sharp=40); gt.make('Zip tape', S_['rib'], 'Torso', sharp=40)
V, F = box(Vector((.0, jy(0, ZV)-JO-.018, ZV-.04)), (.05, .018, .085)); o = mesh('Zip slider', V, F, S_['zip'], 'Torso', sharp=40); bevel(o, .006, 2)
V, F = box(Vector((.0, jy(0, ZV)-JO-.024, ZV-.13)), (.032, .008, .11)); o = mesh('Zip pull', V, F, S_['zip'], 'Torso', sharp=40); bevel(o, .004, 2)
# seams that cast a small shadow: side seams, a yoke seam across the back, darts at the shoulders
gs = Geo()
for s in (-1, 1):
    P = [Vector((s*JW*(1+full(z))+s*JO, .0, z)) for z in np.linspace(ZH, ZT-.02, 30)]; V, F = ribbon_on(P, [Vector((s, 0, 0))]*len(P), .012, .006); gs.add(V, F)
P = [Vector((x, JD+JO, 3.62+.03*sin(x*2))) for x in np.linspace(-JW+.03, JW-.03, 50)]; V, F = ribbon_on(P, [Vector((0, 1, 0))]*len(P), .012, .006); gs.add(V, F)
gs.make('Jacket seams', S_['seam'], 'Torso', sharp=50)
# ribbed hem: a knitted band, ribs as real ridges
RH = (2.04, ZH+.015)
R2 = [[Vector((p.x*1.018, p.y*1.03, z)) for p in jacket_row(z, 160)] for z in np.linspace(*RH, 10)]
V, F = grid(R2, False, False); o = mesh('Jacket hem', V, F, S_['rib'], 'Torso', sharp=40); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .05; m.offset = 0
g = Geo(); row = jacket_row(RH[0], 220)
for i in range(0, len(row), 2):
    p = row[i]; c = Vector((p.x*1.045, p.y*1.06, (RH[0]+RH[1])/2)); V, F = tube([c-Vector((0, 0, (RH[1]-RH[0])/2-.006)), c+Vector((0, 0, (RH[1]-RH[0])/2-.006))], .010, 6); g.add(V, F)
g.make('Hem ribs', S_['rib'], 'Torso', sharp=0)
# ---------------------------------------------------------------- shirt: white tee, shows in the V and below the jacket hem
def shirt_sec(z):
    f = 1+.040*max(0, min(1, (2.04-z)/.10)); return [(x*f, y*f) for x, y in box_sec(.975, .492, 7, 96)]
V, F = loft_loops(0, 0, np.linspace(1.88, 3.95, 30), shirt_sec); o = mesh('Shirt', V, F, S_['shirt'], 'Torso', sharp=40)
R2 = [[Vector((x*1.060*(1+.010*sin(7*atan2(y, x)+1)), y*1.085, z)) for x, y in box_sec(.975, .492, 7, 120)] for z in np.linspace(1.86, 1.92, 3)]
V, F = grid(R2, True, False, False); o = mesh('Shirt hem', V, F, S_['shirt'], 'Torso', sharp=0); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .02
V, F = flat(box_sec(.43, .40, 4, 64), [box_sec(.37, .34, 4, 64)], 3.90, 3.93, lambda u, v, w: Vector((u, v, w))); mesh('Shirt collar', V, F, S_['shirt'], 'Torso', sharp=30)
# ---------------------------------------------------------------- head: a soft block, warm skin
HW, HD, HZ0, HZ1 = .600, .590, 4.02, 5.19                                                  # the head block, a little larger than the stock one, as in photo 08
KX, KZ = HW/.545, (HZ1-HZ0)/1.06                                                           # face features are drawn for the stock head and scaled by these
def fz(z): return HZ0+(z-HZ0)*KZ
V, F = loft_loops(0, 0, np.linspace(HZ0, HZ1, 30), lambda z: box_sec(HW, HD, 10, 88))
o = mesh('Head', V, F, S_['skin'], 'Head', sharp=0); bevel(o, .05, 3, 30)
YF = -HD-.001                                                                                # the face plane
def on_face(poly, dy, uvc=None):
    V, F = flat(poly, [], 0, .0015, lambda u, v, w: Vector((u, YF-dy-w, v)))
    U = [((x-uvc[0])/KX, (z-uvc[1])/KX) for x, z in poly]*2 if uvc else None
    return V, F, U
ge, gl = Geo(), Geo()
EYE = dict(xi=.092*KX, xo=.418*KX, zc=fz(4.652))
for s in (-1, 1):
    xi, xo, zc = s*EYE['xi'], s*EYE['xo'], EYE['zc']; ic = (s*.245*KX, fz(4.634))
    def ztop(x): u = min(1, max(0, (x-xi)/(xo-xi))); return zc+(.068*sin(pi*u)**.55-.010*u)*KX
    def zbot(x): u = min(1, max(0, (x-xi)/(xo-xi))); return zc-(.080*sin(pi*u)**.85+.010*u)*KX
    xs = np.linspace(xi, xo, 40); alm = [(x, ztop(x)) for x in xs]+[(x, zbot(x)) for x in xs[::-1][1:-1]]
    V, F, U = on_face(alm, 0, ic); ge.add(V, F, U)
    up = [(x, ztop(x)+.007*KX) for x in xs]+[(xo+s*.050*KX, zc-.016*KX)]+[(x, ztop(x)-(.008+.024*((x-xi)/(xo-xi))**1.2)*KX) for x in xs[::-1][:-1]]
    V, F = flat(up, [], 0, .0035, lambda u, v, w: Vector((u, YF-.0015-w, v))); gl.add(V, F)              # upper lash line, heavy, thickening to a small wing outside
    lo = [(x, zbot(x)-.002) for x in xs[18:]]+[(x, zbot(x)+.006) for x in xs[18:][::-1]]
    V, F = flat(lo, [], 0, .0025, lambda u, v, w: Vector((u, YF-.0015-w, v))); gl.add(V, F)
ge.make('Eyes', S_['eye'], 'Head', sharp=40); gl.make('Lash lines', S_['lash'], 'Head', sharp=40)
gb = Geo()
for s in (-1, 1):                                                                           # short dark brows, mostly under the fringe
    P = [Vector((s*x*KX, YF-.004, fz(z))) for x, z in ((.15, 4.795), (.23, 4.808), (.31, 4.800))]; V, F = tube(P, [.006, .012, .004], 8, True, prof=[(1, .4), (0, .5), (-1, .4), (-1, -.3), (0, -.4), (1, -.3)]); gb.add(V, F)
gb.make('Brows', S_['brow'], 'Head', sharp=0)
# ---------------------------------------------------------------- neck mask: a jersey gaiter pulled up under the eyes, bunched on the shoulders
MZ0 = ZT+.046
mq = random.Random(4); MFOLD = [(mq.uniform(.25, .5), mq.uniform(35, 85), mq.choice((-3, -2, -1, 1, 2, 3)), mq.choice((1, 2, 3)), mq.choice((2, 3, 5)), mq.uniform(0, 6.3), mq.uniform(0, 6.3), mq.uniform(0, 6.3)) for _ in range(6)]
def mz_top(a):
    x = cos(a); front = max(0, -sin(a)); return fz(4.548)+.044*exp(-(x/.17)**2)*front-.03*(1-front)+.007*sin(5*a+.7)
def mask_pt(a, t):
    """a: angle round the neck (0 is +X, -pi/2 the front), t: 0 at the bottom, 1 at the top edge"""
    z = MZ0+(mz_top(a)-MZ0)*t
    W = HW+.062+.15*max(0, 1-t/.32)**1.6; Dd = HD+.058+.13*max(0, 1-t/.32)**1.6; e = 10-4*max(0, 1-t/.4)
    A = .040*(1-t)**1.3+.008; zz = t*.55
    f = sum(am*sin(fz*zz+fa*a+p1+1.6*sin(m1*a+p2))*(.55+.45*sin(m2*a+p3+zz*9)) for am, fz, fa, m1, m2, p1, p2, p3 in MFOLD)
    fold = A*max(-.30, f)
    nose = .030*exp(-((cos(a))/.18)**2)*max(0, -sin(a))*max(0, (t-.55)/.45)                  # over the nose the jersey stands forward
    c, s_ = cos(a), sin(a); x = W*np.sign(c)*abs(c)**(2/e)*(1+fold); y = Dd*np.sign(s_)*abs(s_)**(2/e)*(1+fold)-nose
    return Vector((x, y, z))
NA, NT = 128, 40
R2 = [[mask_pt(2*pi*i/NA, j/NT) for i in range(NA)] for j in range(NT+1)]
V, F = grid(R2, True, False, False); o = mesh('Mask', V, F, S_['mask'], 'Head', sharp=0); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .024; m.offset = 0; m.use_even_offset = True
P = [mask_pt(-pi/2, t) for t in np.linspace(0, 1, 40)]; Nm = [(mask_pt(-pi/2, t)-Vector((0, 0, p.z))).normalized() for t, p in zip(np.linspace(0, 1, 40), P)]
P = [p+n*.017 for p, n in zip(P, Nm)]; V, F = tube(P, .0075, 8, True, prof=[(cos(2*pi*j/8), .6*sin(2*pi*j/8)) for j in range(8)]); mesh('Mask seam', V, F, S_['maskseam'], 'Head', sharp=0)
# ---------------------------------------------------------------- arms: one skin each so joints.py can bend the elbow, ribbed cuffs, block hands
SW = .505
def sleeve_fold(z): return .010*sin(z*19)*max(0, (2.62-z)/.26)                           # cloth bunches a little above the cuff
def sleeve_y(xr, z): return -SW*(1+sleeve_fold(z))*max(0, 1-abs(xr/(SW*(1+sleeve_fold(z))))**7)**(1/7)
for nm, s in (('Arm_L', -1), ('Arm_R', 1)):
    xc = s*1.52
    def sleeve(z):
        top = max(0, (z-3.86)/.14); w = SW*(1-.10*top**2)*(1+sleeve_fold(z)); return box_sec(w, w, 7, 64)
    V, F = loft_loops(xc, 0, np.linspace(2.36, 4.0, 64), sleeve); o = mesh('Sleeve', V, F, S_['jacket'], nm, sharp=40)
    g = Geo(); P = [Vector((xc+s*SW+s*.004, 0, z)) for z in np.linspace(2.40, 3.96, 30)]; V, F = ribbon_on(P, [Vector((s, 0, 0))]*len(P), .012, .006); g.add(V, F)
    P = [Vector((xc+x, sleeve_y(x, 2.43)-.004, 2.43)) for x in np.linspace(-SW+.05, SW-.05, 20)]; V, F = ribbon_on(P, [Vector((0, -1, 0))]*len(P), .010, .005); g.add(V, F)
    g.make('Sleeve seams', S_['seam'], nm, sharp=50)
    R2 = []
    for z in np.linspace(2.16, 2.40, 14):
        R2.append([Vector((xc+x*(1+.022*np.sign(sin(atan2(y, x)*30))), y*(1+.022*np.sign(sin(atan2(y, x)*30))), z)) for x, y in box_sec(.47, .475, 6, 180)])
    V, F = grid(R2, True, False, True); mesh('Cuff', V, F, S_['rib'], nm, sharp=60)
    V, F = loft_loops(xc, 0, np.linspace(1.93, 2.18, 8), lambda z: box_sec(.42, .44, 5, 40)); o = mesh('Hand', V, F, S_['skin'], nm, sharp=0); bevel(o, .03, 2, 30)
# ---------------------------------------------------------------- trousers: loose and heavy, flaring a little to the hem, folds stacked at knee and ankle
TH = .50                                                                                     # hem height
def tleg(z, s):
    lo = min(1, max(0, (1.55-z)/1.05))**1.3; knee = exp(-((z-1.06)/.035)**2); out = []
    for x, y in box_sec(.495, .50, 6, 96):
        a = atan2(y, x); outer = max(0, x*s)/.495                                            # 1 on the outer side, 0 on the inner side
        f = (.012+.016*lo)*sin(a*5+1.3*sin(z*1.7+s)+s)+.008*sin(a*9+z*2.3+s*2)+.004*sin(a*17+z*5)
        for zk, ak in ((.56, .040), (.65, .036), (.75, .030), (.86, .022)): f += ak*exp(-((z-zk)/.040)**2)*(.6+.4*sin(a*3+zk*9))   # stacked over the shoe
        f -= .010*knee*max(0, -sin(a))
        xx = x*(1+f)+s*.045*lo*outer; yy = y*(1+f+.06*lo)
        if x*s < 0: xx = s*max(-.494, xx*s)                                                  # the inner side never crosses the middle
        out.append((xx, yy))
    return out
for nm, s in (('Leg_L', -1), ('Leg_R', 1)):
    xc = s*.505
    V, F = loft_loops(xc, 0, np.linspace(TH, 1.93, 84), lambda z: tleg(z, s)); mesh('Trouser leg', V, F, S_['jeans'], nm, sharp=40)          # the top hides under the shirt hem
    R2 = [[Vector((xc+x*1.012, y*1.012, z)) for x, y in tleg(TH+.04, s)] for z in (TH-.006, TH+.05)]; V, F = grid(R2, True, False, False)
    o = mesh('Trouser hem', V, F, S_['jeans'], nm, sharp=0); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .02
    g = Geo()                                                                                # side seam, a front pocket line, belt loops
    P = [Vector((xc+tleg(z, s)[0 if s > 0 else 48][0]+s*.004, tleg(z, s)[0 if s > 0 else 48][1], z)) for z in np.linspace(TH+.06, 1.80, 60)]; V, F = ribbon_on(P, [Vector((s, 0, 0))]*len(P), .011, .005); g.add(V, F)
    P = [Vector((xc+s*(.20+.22*t), -.512, 1.80-.34*t**1.5)) for t in np.linspace(0, 1, 16)]; V, F = ribbon_on(P, [Vector((0, -1, 0))]*len(P), .008, .0025); g.add(V, F)
    for xl in (.12*s, .40*s):
        V, F = box(Vector((xc+xl, -.512, 1.725)), (.045, .02, .13)); g.add(V, F)
    g.make('Trouser seams', S_['trousers'], nm, sharp=40)
    V, F = loft_loops(xc, 0, np.linspace(1.80, 1.93, 4), lambda z: box_sec(.497, .505, 6, 96)); mesh('Waistband', V, F, S_['jeans'], nm, sharp=40)
# ---------------------------------------------------------------- shoes: white sole, pale leather toe, black canvas, laces; black collar with two pale stripes
for nm, s in (('Leg_L', -1), ('Leg_R', 1)):
    xc = s*.505; cy = -.07
    V, F = loft_loops(xc, cy, np.linspace(0.0, .085, 5), lambda z: box_sec(.478, .56, 6, 64)); o = mesh('Shoe sole', V, F, S_['sole'], nm, sharp=40); bevel(o, .012, 2)
    g = Geo(); V, F = loft_loops(xc, cy, [.028, .038], lambda z: box_sec(.481, .563, 6, 64), False); g.add(V, F); g.make('Sole line', S_['canvas'], nm, sharp=0)
    def upper(z):
        t = (z-.08)/.26; out = []
        for x, y in box_sec(.462, .545, 6, 64):
            if y < 0: y = y*(1-.62*max(0, t-.25)**1.3)                                        # the toe slopes down toward the front
            out.append((x*(1-.04*t), y))
        return out
    V, F = loft_loops(xc, cy, np.linspace(.08, .34, 14), upper); mesh('Shoe upper', V, F, S_['canvas'], nm, sharp=40)
    TI = [i for i, (x, y) in enumerate(box_sec(.462, .545, 6, 64)) if y < -.12]
    R2 = [[Vector((xc+upper(z)[i][0]*1.012, cy+upper(z)[i][1]*1.012, z)) for i in TI] for z in np.linspace(.08, .20, 6)]
    V, F = grid(R2, False, False); o = mesh('Shoe toe', V, F, S_['toe'], nm, sharp=0); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .012
    gl_, gg = Geo(), Geo()                                                                   # laces cross the sloped top, through grommets
    for k in range(4):
        z = .20+.032*k; yv = cy+min(y for x, y in upper(z) if abs(x) < .05)
        for sx in (-1, 1): torus(gg, Vector((xc+sx*.13, yv-.004, z)), (0, -1, .5), .018, .005, 12, 6)
        P = [Vector((xc-.13, yv-.010, z)), Vector((xc, yv-.016, z+.016)), Vector((xc+.13, yv-.010, z+.032))]; V, F = tube(P, .009, 6); gl_.add(V, F)
        P = [Vector((xc+.13, yv-.010, z)), Vector((xc, yv-.020, z+.016)), Vector((xc-.13, yv-.010, z+.032))]; V, F = tube(P, .009, 6); gl_.add(V, F)
    gl_.make('Laces', S_['lace'], nm, sharp=0); gg.make('Grommets', S_['loop'], nm, sharp=0)
    V, F = loft_loops(xc, cy+.03, np.linspace(.30, .56, 10), lambda z: box_sec(.455, .47, 6, 64)); mesh('Shoe collar', V, F, S_['canvas'], nm, sharp=40)
    g = Geo()
    for zc in (.37, .45):
        V, F = loft_loops(xc, cy+.03, [zc-.020, zc+.020], lambda z: box_sec(.462, .477, 6, 64), False); g.add(V, F)
    g.make('Shoe stripes', S_['stripe'], nm, sharp=40)
