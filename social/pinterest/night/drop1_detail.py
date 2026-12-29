# detail pass for drop1.py: runs after every garment is sculpted, before the size-up and the pose
cloth('maskk', (.040, .040, .045), (.012, .012, .014), weave=70, r=.95, sheen=.25); cloth('denimb', (.028, .030, .036), (.075, .078, .088), weave=60, r=.9); pbr('thread', (.88, .85, .80), .75, 0, .3, sheen=.4); pbr('cordk', (.016, .016, .018), .8, 0, .3, sheen=.3); pbr('red', (.55, .010, .018), .7); cloth('redt', (.50, .006, .012), (.24, .002, .005), weave=120, r=.7, sheen=.3)
def ray(t, x, z, d=(0, 1, 0), lift=0., o=None):
    h = t.ray_cast(V((x, -4, z)), V(d)); return None if h[0] is None else npa(h[0])+npa(h[1])*(lift if h[1].y < 0 else -lift)
# ---- the black cloth mask over mouth and chin: ragged top edge, hair tips hang over it
def maskc(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; d = box(p, (0, -.04, .02), (.640, .550, .62), .30); top = .50+.050*np.sin(x*9+.6)+.035*np.sin(x*23+2)-.10*x*x
    d = np.maximum(d, z-top); d = d+.016*np.sin(z*17+3.2*np.abs(x)+1.5*np.sin(x*4))*sst(-z, -.42, -.10)+.0035*np.sin(x*150); return np.maximum(d, -box(p, (0, .02, .02), (.600, .540, .70), .27))
mk_ = sculpt('Maskcloth', maskc, (-.8, -.8, -.5), (.8, .4, .62), .0105, 'maskk', H_); tm = tree(mk_); it = []
for x in g.uniform(-.55, .55, 150):
    z = .50+.050*sin(x*9+.6)+.035*sin(x*23+2)-.10*x*x-.012; a = ray(tm, x, z, lift=.002)
    if a is not None: it.append(([a, a+npa([g.normal(0, .012), -.012, .030]), a+npa([g.normal(0, .035), -.022, g.uniform(.03, .085)])], [.0036, .0028, .0008]))
tubes('MaskFray', it, 'cordk', H_, 4)
# ---- tools
def patch(t, par, cx, cz, w, h, roll, mat, seed=1, th='thread', step=.055, lift=.010):
    """sewn-on scrap that follows the cloth, turned-under wavy edge, hand whip stitch"""
    r = np.random.default_rng(seed); n = 26; c, s = cos(D(roll)), sin(D(roll)); G = []; y0 = None; ph = r.uniform(0, 6, 4)
    for i in range(n+1):
        for j in range(n+1):
            u, v = 2*i/n-1, 2*j/n-1; a = u*w/2*(1+.05*sin(v*4+ph[0])); b = v*h/2*(1+.05*sin(u*4+ph[1])); X, Z = cx+a*c-b*s, cz+a*s+b*c; e = max(abs(u), abs(v)); p = ray(t, X, Z, lift=lift*(1-.7*e**14)+.004*sin(a*21+ph[2])*sin(b*17)); y0 = p if p is not None else y0; G.append(y0)
    mesh('Patch', npa(G), npa([(i*(n+1)+j, (i+1)*(n+1)+j, (i+1)*(n+1)+j+1, i*(n+1)+j+1) for i in range(n) for j in range(n)]), mat, par).modifiers.new('s', 'SOLIDIFY').thickness = .012
    it = []; per = [(u, -1, 0, -1) for u in np.arange(-.94, .95, 2*step/w)]+[(u, 1, 0, 1) for u in np.arange(-.94, .95, 2*step/w)]+[(-1, v, -1, 0) for v in np.arange(-.94, .95, 2*step/h)]+[(1, v, 1, 0) for v in np.arange(-.94, .95, 2*step/h)]
    for u, v, du, dv in per:
        A = []
        for k_ in (-.030, 0, .022): a, b = u*w/2+du*k_+dv*k_*.35, v*h/2+dv*k_+du*k_*.35; p = ray(t, cx+a*c-b*s, cz+a*s+b*c, lift=.022 if k_ == 0 else .012 if k_ < 0 else .001); A.append(p)
        if all(p is not None for p in A): it.append((A, [.0052, .0060, .0046]))
    tubes('Whip', it, th, par, 5)
def crosses(t, par, pts, s_, mat, r=.0055, lift=.016):
    it = []
    for x, z in pts:
        for q_ in (-1, 1):
            A = [ray(t, x+k_*s_, z+q_*k_*s_, lift=lift if k_ == 0 else lift-.008) for k_ in (-1, 0, 1)]
            if all(p is not None for p in A): it.append((A, [r*.8, r, r*.8]))
    tubes('Cross', it, mat, par, 5)
def rip(t, par, cx, cz, w, h, roll, seed=1, deep='seam', bars=11):
    """worn-through hole: dark inside, weft threads still holding across it, fuzzy rim"""
    r = np.random.default_rng(seed); c, s = cos(D(roll)), sin(D(roll)); at = lambda a, b, l: ray(t, cx+a*c-b*s, cz+a*s+b*c, lift=l); n = 44; ph = r.uniform(0, 6, 3); rr = lambda a: 1+.12*sin(3*a+ph[0])+.09*sin(7*a+ph[1])+.06*sin(13*a+ph[2])
    R_o = [(w/2*rr(a)*cos(a), h/2*rr(a)*sin(a)) for a in np.linspace(0, 2*pi, n, endpoint=False)]; v = [at(0, 0, .005)]+[at(a*k_, b*k_, .005) for k_ in (.5, 1.) for a, b in R_o]
    if any(p is None for p in v): print('AT rip missed', cx, cz); return
    mesh('Hole', npa(v), [(0, 1+i, 1+(i+1) % n) for i in range(n)]+[(1+i, 1+n+i, 1+n+(i+1) % n, 1+(i+1) % n) for i in range(n)], deep, par); it = []
    for b in np.linspace(-.42, .42, bars)*h:
        L_ = w/2*np.sqrt(max(0, 1-(2*b/h)**2))*1.06; sg = r.uniform(.0, .030); A = [at(a, b-sg*(1-(a/L_)**2)+r.normal(0, .003), .012+.012*(1-(a/L_)**2)) for a in np.linspace(-L_, L_, 9)]
        if r.random() < .84 and all(p is not None for p in A): it.append((A, [r.uniform(.0042, .0068)]*9))
    for i in range(int(230*(w+h))):
        a = r.uniform(0, 2*pi); k_ = rr(a); p = at(w/2*k_*cos(a), h/2*k_*sin(a), .006)
        if p is None: continue
        d = npa([cos(a)*c, -.4, sin(a)*c])*r.uniform(-.6, 1.)+r.normal(0, .5, 3)*npa([1, .4, 1]); d /= np.linalg.norm(d); l = r.uniform(.02, .065); it.append(([p, p+d*l*.5, p+d*l+npa([0, 0, -l*.35])], [.0034, .0026, .0007]))
    tubes('Weft', it, 'raw', par, 4)
def pin_(t, par, cx, cz, roll, s=.15):
    c, sn = cos(D(roll)), sin(D(roll)); at = lambda a, b, l: ray(t, cx+(a*c-b*sn)*s, cz+(a*sn+b*c)*s, lift=l)
    arm = [(1.0, .16), (.4, .17), (-.4, .17), (-.95, .14)]; coil = [(-1.1+.17*cos(a), .02+.17*sin(a)) for a in np.linspace(D(60), D(60)+4*pi-D(120), 26)]; back = [(-.95, -.12), (-.4, -.16), (.4, -.16), (1.0, -.14)]; Q = [at(a, b, .030) for a, b in arm+coil+back]
    if any(p is None for p in Q): return
    tubes('Pin', [(spline([tuple(p) for p in Q], 120), .0085)], 'silver', par, 8); C_ = [at(a, b, .032) for a, b in ((1.0, .22), (1.16, .10), (1.18, -.08), (1.0, -.20))]
    if all(p is not None for p in C_): tubes('PinCap', [(spline([tuple(p) for p in C_], 16), .020)], 'silver', par, 10)
def satin(t, par, f, bb, mat, ang=35, step=.0115, r=.0068, lift=.012):
    """satin-stitch embroidery: f(x, z) < 0 inside the shape"""
    it = []; c, s = cos(D(ang)), sin(D(ang)); x0, z0, x1, z1 = bb; cx, cz, R = (x0+x1)/2, (z0+z1)/2, max(x1-x0, z1-z0)*.75; U = np.linspace(-R, R, 240)
    for w in np.arange(-R, R, step):
        X, Z = cx+U*c-w*s, cz+U*s+w*c; ins = np.array([f(a, b) for a, b in zip(X, Z)]) < 0; e = np.flatnonzero(np.diff(np.r_[0, ins.astype(int), 0]))
        for i, j in zip(e[::2], e[1::2]):
            if j-i < 3: continue
            k_ = np.linspace(i, j-1, 5).astype(int); A = [ray(t, X[m], Z[m], lift=lift+(.010 if 0 < n < 4 else -.008)) for n, m in enumerate(k_)]
            if all(p is not None for p in A): it.append((A, [r*.8, r, r, r, r*.8]))
    tubes('Satin', it, mat, par, 5)
def braid(P, mats, par, R=.026, r=.024, pitch=.13):
    P = smooth_(np.asarray(P), 4); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; u = np.linspace(0, s[-1], int(s[-1]/.012)); P = np.stack([np.interp(u, s, P[:, i]) for i in range(3)], 1); T_ = np.gradient(P, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; A = np.cross(T_, npa([0, 1., 0])); A /= np.linalg.norm(A, axis=1)[:, None]; B = np.cross(T_, A)
    for k_, m in enumerate(mats): a = u/pitch*2*pi+k_*2*pi/len(mats); tubes('Braid', [(P+A*(R*np.cos(a))[:, None]+B*(R*np.sin(a))[:, None], r)], m, par, 9)
    return P
# ---- hoodie front
moon_ = lambda x, z: max(np.hypot(x+.03, z+.86)-.215, .175-np.hypot(x-.050, z+.825))
star = lambda x, z: (abs(x-.075)/.115)**.62+(abs(z+.825)/.150)**.62-1
satin(tb, T, moon_, (-.27, -1.10, .21, -.62), 'thread', 32, .0095, .0062); satin(tb, T, star, (-.06, -1.0, .21, -.65), 'cordk', 0, .0085, .0056, .016)
patch(tb, T, -.80, -.27, .30, .27, 9, 'denimb', 3); crosses(tb, T, [(-.80+.075*i-.01*j, -.27+.07*j+.012*i) for i in (-1, 0, 1) for j in (-1, 0, 1)], .020, 'thread')
rip(tb, T, .82, -.27, .30, .15, -14, 5); pin_(tb, T, .80, -.18, 62, .105); pin_(tb, T, .90, -.30, 78, .105); rip(tb, T, -.42, -1.10, .26, .11, 7, 8, bars=8)
patch(tb, T, .47, -.66, .36, .165, -3, 'cordk', 6, 'thread', .06); ontext('DROP 01', .088, .47, -.660, tb, T, 'mark', 'arialbd.ttf', 1., lift=.020, th=.004, roll=-3)
for s in (-1, 1):                                                              # braided cords through steel eyelets, knotted over crimped tips
    x0 = s*.44; top = ray(tb, x0, .30, lift=.012); ring(tuple(top), .062, .020, 'silver', T); zb = -.30 if s < 0 else -.12; C_ = [ray(tb, x0+s*.03*sin((.30-z)*5), z, lift=.050 if z < .27 else .0) for z in np.linspace(.30, zb, 40)]; P = braid(C_, ('cordk', 'cordk', 'cordk'), T); e = P[-1]
    ring(tuple(e+npa([0, 0, .02])), .034, .024, 'cordk', T, (0, .2, 1)); tubes('Aglet', [([e+npa([0, 0, -.02-k_]) for k_ in (0, .015, .03, .15, .17, .18)], [.030, .038, .034, .034, .038, .026])], 'silver', T, 18)
    [ring(tuple(e+npa([0, 0, -.02-k_])), .034, .006, 'cordk', T, (0, 0, 1)) for k_ in (.07, .085)]
# ---- sleeves
for a, S_ in (('Arm_L', -1), ('Arm_R', 1)):
    A_ = J[a]; t = tree([o for o in bpy.data.objects if o.parent == A_ and o.name.startswith('Sleeve')][0])
    if S_ > 0: patch(t, A_, .02, -.50, .34, .30, -6, 'denimb', 9); satin(t, A_, lambda x, z: max(np.hypot(x-.02, z+.50)-.105, .088-np.hypot(x-.065, z+.485)), (-.1, -.62, .14, -.38), 'thread', 40, lift=.026)
    else: rip(t, A_, .02, -.50, .30, .17, 10, 12); pin_(t, A_, -.02, -.50, 80, .115); crosses(t, A_, [(.40+.01*k_, -.45-.07*k_) for k_ in range(5)], .024, 'thread')
# ---- the red thread, tied round the outside of the long cuff with its tassel in front
A_ = J['Arm_R']; zt_ = -1.97; u = np.linspace(0, 2*pi, 260); hx = .752
for dz in (0, .085):
    x_, y_ = rrect(u/(2*pi), hx, hx+.01, 5.); braid(np.stack([x_, y_, zt_+dz+.012*np.sin(u*3)], 1), ('redt', 'redt', 'redt'), A_, .020, .021, .10)
[ring((.0+sx*.055, -hx-.055, zt_+.045), .058, .030, 'redt', A_, (sx*.5, -1, .25)) for sx in (-1, 1)]; it = []
for sx in (-1, 1): braid([(sx*(.02+.05*k_), -hx-.075-.02*k_, zt_+.03-.20*k_) for k_ in np.linspace(0, 1, 24)], ('redt', 'redt', 'redt'), A_, .015, .016, .08)
for _ in range(170):
    sx = g.choice((-1, 1)); p = npa([sx*.07, -hx-.095, zt_-.17]); d_ = npa([g.normal(0, .035), g.normal(-.01, .02), -g.uniform(.12, .19)]); it.append(([p, p+d_*npa([.8, .8, .5]), p+d_], [.006, .005, .002]))
tubes('Tassel2', it, 'redt', A_, 5)
# ---- hood: rings through the edge, a mended tear, a woven tab
for z in (.30, .47, .64):
    p, n_ = cast(th_, [(-.80, -3, z)], fr, .004)
    if len(p): ring(tuple(p[0]+npa([.03, -.03, -.05])), .078, .014, 'silver', H_, (.45, -1, .1)); ring(tuple(p[0]+npa([0, -.0, 0])), .030, .012, 'silver', H_, tuple(n_[0]))
ln = [(.42+.36*u, 1.62-.42*u+.02*sin(u*9)) for u in np.linspace(0, 1, 40)]; P = npa([p for p in (ray(th_, x, z, lift=.002) for x, z in ln) if p is not None]); tubes('Tear', [(P, .013)], 'seam', H_, 6); crosses(th_, H_, ln[2::5], .040, 'thread', .0070)
patch(th_, H_, -.60, 1.42, .24, .20, 28, 'denimb', 14); crosses(th_, H_, [(-.60, 1.42)], .045, 'red', .0075, .020)
# ---- pants and shoes
for i, a in enumerate(('Leg_L', 'Leg_R')):
    L_ = J[a]; t = tree([o for o in bpy.data.objects if o.parent == L_ and o.name.startswith('Pant')][0]); s = -1 if i == 0 else 1; rip(t, L_, -s*.18, -1.18, .34, .16, 5*s, 20+i, 'cordk'); patch(t, L_, s*.52, -1.30, .24, .30, 6, 'pinkin', 22+i)
    e = [o for o in bpy.data.objects if o.parent == L_ and o.name.startswith('Shoe')][0]; m = 34; pt = [];
    for u in np.linspace(0, 2*pi, m, endpoint=False): k_ = (abs(cos(u))/.690)**3.2+(abs(sin(u))/1.030)**3.2; k_ = k_**(-1/3.2); pt.append((cos(u)*k_, sin(u)*k_-.265, -2.045))
    rivets(pt, [(p[0]*2, (p[1]+.265), 0) for p in pt], .026, 'silver', e); tu = tree([o for o in bpy.data.objects if o.parent == e and o.name.startswith('ToeCap')][0])
    for dy in (.055, .095):
        P, N_ = cast(tu, [(x, -.98+.5*x*x-dy-1.2*.5, -1.70+1.2) for x in np.linspace(-.46, .46, 60)], (0, .5, -1), .006)
        if len(P) > 20: stitch(smooth_(P, 2), 'raw', e, .040, .0060)
