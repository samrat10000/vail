"""Veil's car for DROP 02 GETAWAY. Our own design, no real brand: low wide 90s street coupe, matte black, moon-crater dishes, crescent lamps.
exec this after kit.py and gothkit.py; car(parent) builds it. Front looks to -X, near side is -Y, ground is z = 0. About 19 long, 8 wide, 5.2 high."""
from mathutils.bvhtree import BVHTree
def car_mats():
    k = pbr('paint', (.0075, .0070, .0095), .24, .35, .5, coat=1.); B = k.b.inputs; B['Coat Roughness'].default_value = .025; fl = k.noise(260, 2, rough=.6); k.l(k.mix(k.math('MULTIPLY', k.ramp(fl, .60, .72), .30), (.0075, .0070, .0095), (.10, .030, .065)), B['Base Color'])      # clean deep gloss black with a fine pink flake
    pbr('tint', (.004, .004, .006), .035, 0, .9, coat=1.); pbr('gap', (.002, .002, .002), 1., 0, 0); pbr('plastic', (.018, .018, .020), .62, 0, .4); pbr('tyre', (.017, .016, .017), .78, 0, .3); pbr('decal', (.86, .84, .82), .5); pbr('pinkp', (.86, .05, .27), .34, .1, .5, coat=.5); pbr('platew', (.82, .81, .78), .42, 0, .5, coat=.3); pbr('lampin', (.10, .10, .11), .18, 1.); emit('lampw', (1., .86, .90), 24.); emit('lampr', (1., .03, .05), 12.)
    metal('chromec', (.80, .80, .82), scale=.7, r=.10, wear=.2, hammer=.04); metal('steelc', (.34, .34, .36), scale=.8, r=.32)
    if 'moon' not in M:
        k = pbr('moon', (.6, .6, .58), .93, 0, .2); a_, b_ = k.noise(1.6, 10, rough=.66), k.noise(9, 9, rough=.72); c = k.mix(k.ramp(a_, .34, .66), (.36, .355, .35), (.62, .61, .59)); c = k.mix(k.math('MULTIPLY', k.ramp(b_, .52, .70), .5), c, (.82, .81, .78)); c = k.mix(k.math('MULTIPLY', cavity(k, .12), .60), c, (.16, .158, .16)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(b_, .8, .035, k.bump(k.noise(38, 6, rough=.75), .5, .008)), k.b.inputs['Normal'])
smx = lambda a, b, k=.1: -su(-a, -b, k)
WX, WR, AR = 5.75, 1.52, 1.76                                                 # wheel position, tyre radius, arch radius
SX, SZ = [-9.5, -8.6, -6, -3.4, 0, 4.5, 7.5, 9.5], [2.42, 2.72, 3.02, 3.22, 3.30, 3.42, 3.52, 3.46]
def shoulder(x): return np.interp(x, SX, SZ)
def hw(x): return 3.52*(1-.115*np.clip((np.abs(x)-5.5)/4, 0, 1)**2)-.10*np.exp(-(x/2.6)**2)  # waisted at the doors
def cabin2(x, z):
    """side outline of the greenhouse"""
    f1 = np.hypot(2.35, 1.95); f2 = np.hypot(3.1, 1.75); fr_ = (-(x+3.55)*1.95+(z-3.15)*2.35)/f1; bk = ((x-6.15)*1.75+(z-3.35)*3.1)/f2; tp = z-(5.13-.035*(x-1.0)**2); return smx(smx(fr_, bk, .25), tp, .35)
def cabw(z): return 3.12-.40*np.clip(z-3.2, -1, 3)
def cabinf(p, o=0.): x, y, z = p[..., 0], p[..., 1], p[..., 2]; d = smx(cabin2(x, z), (np.abs(y)-cabw(z)-.10*np.cos(np.clip(x-1.2, -4, 4)*.36))*.93, .28); return np.maximum(d, 2.6-z)-o
def bodyf(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; ay = np.abs(y); s_ = shoulder(x); r = .34; w = hw(x)-.075*(1-1/(1+np.exp(-(z-2.38)/.028)))-.16*np.clip(1.5-z, 0, 1)-.10*np.clip(z-2.4, 0, 1)**1.5; crown = .13*(1-(y/3.6)**2)
    a, b = ay-w+r, np.maximum(z-s_-crown+.13, .62-z)+r; nose = np.maximum(-(x+9.42)+.10*(y/2.0)**2+.16*np.abs(z-1.9)**1.5, x-9.42+.05*(y/2.0)**2)+r
    q_ = np.stack([a, b, nose], -1); d = np.linalg.norm(np.maximum(q_, 0), axis=-1)+np.minimum(q_.max(-1), 0)-r
    for s in (-1, 1):                                                          # bolt-on flares, then the arches cut through
        R = np.hypot(x-s*WX, z-WR); fl = np.maximum(np.maximum(R-2.12, ay-3.98+.32*np.clip(R-1.80, 0, 1)), np.maximum(2.8-ay, .60-z)); hump = np.maximum(np.maximum(R-2.03, 2.05-ay), np.maximum(ay-3.62, 1.6-z)); d = su(su(d, hump, .34), fl, .10)
    for sx in (-1, 1): d = su(d, np.maximum(box(np.stack([x, ay, z], -1), (sx*0, 3.40, .74), (3.75, .34, .20), .06), 0*x-9), .05)          # side skirt
    d = su(d, box(p, (-6.0, 0, 3.10), (1.35, 1.05, .30), .14, rot('Y', 4)), .10); d = np.maximum(d, -box(p, (-7.35, 0, 3.17), (.55, .86, .13), .05))                                                # bonnet scoop
    for s in (-1, 1): R = np.hypot(x-s*WX, z-WR); d = np.maximum(d, -np.maximum(R-AR, 2.35-ay))
    d = np.maximum(d, -box(p, (-9.5, 0, 1.28), (.75, 2.35, .36), .14)); a_ = np.stack([x, ay, z], -1); d = np.maximum(d, -box(a_, (-9.4, 2.92, 1.28), (.6, .30, .30), .10))                    # intake, brake ducts
    d = np.maximum(d, -box(a_, (-9.45, 2.30, 2.12), (.62, .86, .245), .10)); d = np.maximum(d, -box(p, (9.5, 0, 2.62), (.20, 2.95, .30), .10)); return np.maximum(d, -np.maximum(cabinf(p, -.45), z-4.6))
def framef(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; d = cabinf(p); s_ = shoulder(x)+.20; side = np.maximum(np.maximum(cabin2(x, z)+.25, s_-z), .12-np.abs(x-1.95)); fb = np.maximum(np.maximum(np.abs(y)-cabw(z)+.36, s_+.02-z), z-4.80+.02*(x-1)**2*0); return np.maximum(np.maximum(d, -side), -fb)
def btree(o): m = o.data; return BVHTree.FromPolygons([v.co for v in m.vertices], [tuple(p.vertices) for p in m.polygons])
def onto(t, O, d, lift=0.):
    out = []
    for o in O:
        h = t.ray_cast(V([float(x) for x in o]), V(d))
        if h[0]: n = h[1] if h[1].dot(V(d)) < 0 else -h[1]; out.append(npa(h[0]+n*lift))
    return npa(out)
def wheel(loc, side, par, spin=0, seed=1, steer=0):
    e = empty('Wheel', loc, (0, 0, steer), par); r = np.random.default_rng(seed); W = .62
    pr = [(-W*.86, .98), (-W*.98, 1.08), (-W*1.06, 1.24), (-W*1.0, 1.42), (-W*.86, 1.505), (-W*.5, WR), (0, WR+.004), (W*.5, WR), (W*.86, 1.505), (W*1.0, 1.42), (W*1.06, 1.24), (W*.98, 1.08), (W*.86, .98)]; pr = spline([(a, b, 0) for a, b in pr], 60); n = 128; A = np.linspace(0, 2*pi, n, endpoint=False)
    lathe = lambda pr_: (npa([(b*cos(a), y, b*sin(a)) for a in A for y, b in pr_]), npa([(i*len(pr_)+j, ((i+1) % n)*len(pr_)+j, ((i+1) % n)*len(pr_)+j+1, i*len(pr_)+j+1) for i in range(n) for j in range(len(pr_)-1)]))
    v, f = lathe([(a, b) for a, b, _ in pr]); mesh('Tyre', v, f, 'tyre', e)
    bl = []                                                                    # tread blocks and sidewall lettering
    for i in range(54):
        a = 2*pi*i/54
        for k_, y in enumerate((-.44, -.15, .15, .44)): a2 = a+(.029 if k_ % 2 else -.029); c, s = cos(a2), sin(a2); bl.append(npa([[c*.030, 0, -s*.070, c*(WR+.012)], [0, .115, 0, y], [s*.030, 0, c*.070, s*(WR+.012)]]))
    cu = npa([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]); cf = npa([(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); stamp('Tread', cu, cf, npa(bl), 'tyre', e, False)
    v, f = lathe([(-W*.55, .55), (-W*.62, .90), (-W*.95, .955), (-W*1.02, .99), (-W*1.02, 1.045), (-W*.90, 1.055), (-W*.2, .99), (W*.9, .99)]); mesh('Lip', v, f, 'chromec', e)
    CR_ = []                                                                   # dish: a slab of moon with real craters
    for r_, n_ in ((.21, 3), (.14, 6), (.09, 12), (.05, 24)):
        for _ in range(n_*50):
            a, R = r.uniform(0, 2*pi), .86*np.sqrt(r.random()); x, z = R*cos(a), R*sin(a)
            if R+r_*.7 < .90 and R > .30 and all((x-b[0])**2+(z-b[1])**2 > ((r_+b[2])*1.10)**2 for b in CR_): CR_.append((x, z, r_)); n_ -= 1
            if not n_: break
    def dish(p):
        R = np.hypot(p[..., 0], p[..., 2]); d = np.maximum(R-.925, np.abs(p[..., 1]+W*.40+.10*(R/.92)**2)-.13)+fnoise(p, 3, seed, 3)*.02
        for x, z, r_ in CR_: D_ = np.sqrt((p[..., 0]-x)**2+(p[..., 1]+W*.40+.10+.02)**2+(p[..., 2]-z)**2); d = d-.13*r_*np.exp(-((D_-r_)/(.25*r_))**2); d = sd(d, D_-r_*.82, .02)
        return d
    sculpt('Dish', dish, (-.98, -.62, -.98), (.98, .12, .98), .0165, 'moon', e)
    tubes('Hub', [([(0, -W*.75, 0), (0, -W*.82, 0), (0, -W*1.02, 0), (0, -W*1.06, 0)], [.17, .20, .165, .02])], 'chromec', e, 40); rivets([(cos(a)*.26, -W*.66, sin(a)*.26) for a in np.linspace(0, 2*pi, 5, endpoint=False)], [(0, -1, 0)]*5, .042, 'chromec', e); rivets([(cos(a)*1.018, -W*1.02, sin(a)*1.018) for a in np.linspace(0, 2*pi, 30, endpoint=False)], [(0, -1, 0)]*30, .018, 'steelc', e)
    if side > 0: e.rotation_euler[2] += pi
    return e
def relax(o, n):
    """take the voxel ripple out of a panel without shrinking it"""
    m = o.modifiers.new('r', 'SMOOTH'); m.factor = .5; m.iterations = n; bpy.context.view_layer.update(); d = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = d
def car(par, plate='VEIL', step=.042):
    C = empty('Car', (0, 0, 0), (0, 0, 0), par); b = sculpt('CarBody', bodyf, (-10.0, -4.2, .3), (10.0, 4.2, 4.2), step, 'paint', C); relax(b, 14); t = btree(b); fm = sculpt('CabinFrame', framef, (-4.4, -3.5, 2.5), (7.0, 3.5, 5.4), step*.85, 'paint', C); relax(fm, 8); sculpt('Glass', lambda p: cabinf(p, -.055), (-4.4, -3.5, 2.5), (7.0, 3.5, 5.4), step, 'tint', C); tf = btree(fm)
    for i, (x, s) in enumerate(((-WX, -1), (WX, -1), (-WX, 1), (WX, 1))): wheel((x, s*3.36, WR), s, C, seed=3+i, steer=(-9 if x < 0 else 0))
    rbox('Under', (8.9, 2.9, .16), 'gap', C, (0, 0, .78), .05); tubes('Well', [([(sx*WX, sy*2.30, WR), (sx*WX, sy*2.33, WR), (sx*WX, sy*2.39, WR), (sx*WX, sy*2.40, WR)], [.01, 1.80, 1.80, .01]) for sx in (-1, 1) for sy in (-1, 1)], 'gap', C, 48)
    for s in (-1, 1):                                                          # door shut lines, handle, mirror, flare bolts
        d = (0, -s, 0); up = lambda x: float(shoulder(x))+.02; ln = [(-3.05+.10*(1-u), s*6, .98+(up(-3)-.98)*u) for u in np.linspace(0, 1, 60)]; ln2 = [(2.75+.55*u**2, s*6, .98+(up(3)-.98)*u) for u in np.linspace(0, 1, 60)]; bt = [(x, s*6, .98) for x in np.linspace(-2.95, 2.75, 80)]
        for q_ in (ln, ln2, bt): P = onto(t, q_, d, .000); tubes('Shut', [(P, .022)], 'gap', C, 6)
        P = onto(t, [(x, s*6, 2.80) for x in np.linspace(1.75, 2.45, 8)], d, .035); tubes('Handle', [(P, [.02, .045, .05, .05, .05, .05, .045, .02])], 'plastic', C, 12); sculpt('Mirror', lambda p, s=s: su(box(p, (-2.35, s*3.62, 3.78), (.20, .42, .24), .12), cap(p, (-2.25, s*3.0, 3.52), (-2.32, s*3.5, 3.70), .07), .08), (-2.8, min(s*2.8, s*4.2), 3.2), (-1.9, max(s*2.8, s*4.2), 4.2), .026, 'paint', C); rbox('MirrorGlass', (.02, .34, .17), 'chromec', C, (-2.14, s*3.64, 3.79), .01)
        for sx in (-1, 1):
            P = onto(t, [(sx*WX+1.96*cos(a), s*6, WR+1.96*sin(a)) for a in np.linspace(D(12), D(168), 13)], d, .0); rivets([tuple(p) for p in P], [d and (0, s, 0)]*len(P), .052, 'steelc', C)
        for j in range(3): rbox('Vent', (.05, .03, .17), 'gap', C, (-3.55-.20*j, s*3.50, 2.62), .015, rot_=(0, 20, 0))
    # crescent lamps in deep housings, cross-hatched intake, splitter, plate
    for s in (-1, 1):
        rbox('LampBox', (.06, .84, .24), 'lampin', C, (-8.86, s*2.30, 2.12), .02)
        for y0, R in ((s*2.68, .185), (s*1.95, .185)):
            n = 40; o_ = [(-9.10, y0+s*R*cos(a), 2.12+R*sin(a)) for a in np.linspace(D(48), D(312), n)]; i_ = [(-9.10, y0+s*(.07+R*.80*cos(a)), 2.12+R*.80*sin(a)) for a in np.linspace(D(62), D(298), n)]; mesh('Crescent', npa([p for q_ in zip(o_, i_) for p in q_]), npa([(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(n-1)]), 'lampw', C).modifiers.new('s', 'SOLIDIFY').thickness = .05; tubes('LampRing', [([(-9.07, y0+.225*cos(a), 2.12+.225*sin(a)) for a in np.linspace(0, 2*pi, 50)], .018)], 'chromec', C, 8)
    rbox('LampCover', (.012, .82, .225), 'gap', C, (-8.80, 0, 2.12), .004) if 0 else None
    tubes('Mesh', [([(-9.02, y, .95), (-9.02, y+.66*sg, 1.61)], .016) for y in np.arange(-3.0, 3.0, .15) for sg in (-1, 1) if abs(y) < 2.35 and abs(y+.66*sg) < 2.35], 'steelc', C, 6); rbox('IntakeBack', (.03, 2.35, .36), 'gap', C, (-8.86, 0, 1.28), .01); rbox('Splitter', (.62, 3.42, .045), 'plastic', C, (-9.10, 0, .585), .03); [tubes('Rod', [([(-9.60, s*1.5, .62), (-9.18, s*1.5, 1.04)], .026)], 'chromec', C, 10) for s in (-1, 1)]
    pl = empty('Plate', (-9.53, 0, 1.92), (-6, 0, -90), C); rbox('PlateB', (.80, .022, .225), 'platew', pl, r=.03); text(plate, .40, 'gap', (0, -.026, -.142), font='impact.ttf', depth=.004, parent=pl, spacing=1.15); rivets([(sx*.70, -.024, sz*.155) for sx in (-1, 1) for sz in (-1, 1)], [(0, -1, 0)]*4, .026, 'steelc', pl)
    # rear: light bar, twin pipes, tall wing
    rbox('TailBar', (.03, 2.88, .045), 'lampr', C, (9.38, 0, 2.62), .01)
    for s in (-1, 1): tubes('Pipe', [([(8.7, s*1.9, .74), (9.62, s*1.9, .78), (9.64, s*1.9, .78), (9.50, s*1.9, .78), (9.0, s*1.9, .77)], [.19, .19, .165, .16, .15])], 'chromec', C, 30)
    sec = lambda u: npa([(.78*cos(a)*(1 if cos(a) > 0 else .9), .075*sin(a)*(1.3 if cos(a) < 0 else .55)) for a in u]); U = np.linspace(0, 2*pi, 40, endpoint=False); pts = sec(U); Ys = np.linspace(-3.55, 3.55, 40); v = npa([(8.35+a+.05*(y/3.5)**2, y, 5.02+b+.16*a) for y in Ys for a, b in pts]); m = len(U); mesh('Wing', v, npa([(i*m+j, i*m+(j+1) % m, (i+1)*m+(j+1) % m, (i+1)*m+j) for i in range(len(Ys)-1) for j in range(m)]), 'paint', C)
    for s in (-1, 1): slab_ = rbox('EndPlate', (.92, .035, .36), 'pinkp', C, (8.38, s*3.58, 4.98), .02); rbox('WingLeg', (.32, .05, .80), 'plastic', C, (8.25, s*1.9, 4.22), .02, rot_=(0, 8, 0))
    # wipers, aerial, tow strap, door art
    for y0 in (-1.6, .5): P = [(-3.35, y0, 3.42), (-3.05, y0+.8, 3.66), (-2.85, y0+1.6, 3.80)]; tubes('Wiper', [(P, .028)], 'plastic', C, 8)
    tubes('Tow', [(spline([(-9.45, -2.45, .92), (-9.80, -2.45, .84), (-9.84, -2.45, .70), (-9.52, -2.45, .66)], 20), .055)], 'pinkp', C, 8)
    for s in (-1,):
        n = 90; o_ = [(-.15+.78*cos(a), 1.78+.78*sin(a)) for a in np.linspace(D(48), D(312), n)]; i_ = [(.14+.64*cos(a), 1.78+.64*sin(a)) for a in np.linspace(D(66), D(294), n)]; G = []; m = 12
        for (a, c), (x2, z2) in zip(o_, i_):
            for w in np.linspace(0, 1, m): q_ = onto(t, [(a*(1-w)+x2*w, s*6, c*(1-w)+z2*w)], (0, -s, 0), .008); G.append(q_[0] if len(q_) else G[-1])
        mesh('DoorMoon', npa(G), npa([(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(n-1) for j in range(m-1)]), 'pinkp', C)
        for z0, k_ in ((1.17, .035), (1.26, .012)): P = onto(t, [(x, s*6, z0) for x in np.linspace(-3.8, 3.8, 90)], (0, -s, 0), .004); tubes('Stripe', [(P, k_)], 'pinkp', C, 6)
    return C
