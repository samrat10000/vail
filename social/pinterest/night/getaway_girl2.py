"""Veil's girlfriend, version 2 (Sam's three Roblox references, 26 Dec 2026): slim doll body, narrow shoulders, thin arms, soft sleepy eyes, long flowing hair, clean wide legs.
A grown woman, fully dressed, in our own outfit. exec after kit.py, folk.py, gothkit.py, getaway_car.py and knit(). Standing height about 7.4."""
HAIRS = dict(black=((.006, .005, .008), (.050, .040, .062)), pink=((.50, .155, .235), (.86, .47, .55)), silver=((.27, .265, .285), (.70, .69, .73)))
def onto2(t, x, z, lift=0.):
    h = t.ray_cast(V((x, -4, z)), V((0, 1, 0))); return npa((x, -.4, z)) if h[0] is None else npa(h[0])+npa(h[1])*(lift if h[1].y < 0 else -lift)
def girl2_mats(hair='black'):
    k = pbr('gskin', (.90, .755, .70), .46, 0, .35, sub=.16); k.b.inputs['Subsurface Radius'].default_value = (.12, .05, .03); k.b.inputs['Subsurface Scale'].default_value = .10; tc = k.n('TexCoord'); sp = k.n('SeparateXYZ'); k.l(tc.outputs['Object'], sp.inputs[0]); ax = k.math('ABSOLUTE', sp.outputs[0]); dx = k.math('DIVIDE', k.math('SUBTRACT', ax, .36), .17); dz = k.math('DIVIDE', k.math('ADD', sp.outputs[2], .375), .085); r2 = k.math('ADD', k.math('MULTIPLY', dx, dx), k.math('MULTIPLY', dz, dz)); bl = k.math('MULTIPLY', k.math('SUBTRACT', 1, k.ramp(r2, .0, 1.5)), .55); M['gface'] = None
    k.l(k.mix(bl, (.90, .755, .70), (.86, .28, .33)), k.b.inputs['Base Color']); M['gface'] = k.m; pbr('gskin', (.90, .755, .70), .46, 0, .35, sub=.16)
    a, b = HAIRS[hair]; pbr('ghair', tuple(.8*x+.2*y for x, y in zip(a, b)), .5); k = pbr('gsheet', a, .36, 0, .45, coat=.06); A = {}
    for nm in ('hs', 'hk', 'hl'): n_ = k.n('Attribute'); n_.attribute_name = nm; A[nm] = n_.outputs['Fac']
    cv = k.n('CombineXYZ'); k.l(k.math('ADD', k.math('MULTIPLY', A['hs'], 34), k.math('MULTIPLY', A['hk'], 37)), cv.inputs[0]); k.l(k.math('MULTIPLY', A['hl'], .9), cv.inputs[1]); st = k.noise(1, 4, cv.outputs[0], .62); c = k.mix(k.ramp(k.math('ADD', k.math('MULTIPLY', st, .80), k.math('MULTIPLY', A['hk'], .20)), .30, .74), a, b); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(st, .10, .008), k.b.inputs['Normal'])
    k = pbr('giris', (.10, .02, .05), .35, 0, .3, coat=.15); tc = k.n('TexCoord'); sp = k.n('SeparateXYZ'); k.l(tc.outputs['Object'], sp.inputs[0]); k.l(k.mix(k.ramp(sp.outputs[2], -.375, -.17), (.235, .070, .095), (.012, .005, .008)), k.b.inputs['Base Color'])
    pbr('gwhite', (.88, .86, .87), .35, coat=.5); pbr('gpup', (.006, .003, .005), .4, coat=.1); emit('gspark', (1., .94, .96), 1.0); pbr('glash', (.010, .006, .009), .6); pbr('glid', (.60, .33, .32), .55); pbr('glip', (.72, .17, .22), .28, coat=.45); pbr('glipd', (.28, .04, .06), .5)
    cloth('gknit', (.011, .010, .013), (.005, .005, .006), weave=52, r=.82, dirt=.3, sheen=.22); cloth('gwool', (.018, .017, .021), (.006, .006, .008), weave=60, r=.95, sheen=.6); cloth('gskirt', (.022, .021, .025), (.007, .007, .009), weave=95, r=.72, sheen=.2); cloth('gpants', (.70, .68, .68), (.52, .49, .50), weave=100, r=.85, dirt=.25, sheen=.25); hide_('gleather', (.014, .013, .015)); pbr('gink', (.012, .010, .013), .7); satin_ = pbr('gribbon', (.86, .10, .30), .34, 0, .5, sheen=.5); cloth('gred', (.50, .006, .012), (.24, .002, .005), weave=120, r=.7); pbr('gnail', (.86, .10, .30), .12, coat=1.)
def sheet(P_, w, side, curl=.35, tip=.5, n=44, m=9, key=0.):
    """wide smooth hair lock: curved across like the head, long soft point. Returns verts, faces, streak coordinate, random key"""
    c = spline(P_, n); n = len(c); c = np.stack([np.convolve(np.pad(c[:, i], 5, 'reflect', reflect_type='odd'), np.hanning(13)[1:-1]/np.hanning(13).sum(), 'valid') for i in range(3)], 1); T = np.gradient(c, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; s_ = npa(side, 'f4'); S = s_-T*(T@s_)[:, None]; S /= np.linalg.norm(S, axis=1)[:, None]+1e-9; N = -np.cross(S, T); f_ = np.linspace(0, 1, n); W = w*(.55+.45*np.clip(f_/.25, 0, 1))*(1-np.clip((f_-(1-tip))/tip, 0, 1)**1.7)+.0006; a = np.linspace(-1, 1, m)
    v = (c[:, None]+S[:, None]*(W[:, None]*a)[..., None]-N[:, None]*(curl*W[:, None]*a**2)[..., None]).reshape(-1, 3); u = (a[None]*w*np.ones((n, 1))).ravel(); return v, [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(n-1) for j in range(m-1)], u, np.full(len(v), key), np.repeat(f_, m)
def sheets(name, L, mat, par):
    o = locks(name, [(l[0], l[1]) for l in L], mat, par)
    for i, nm in ((2, 'hs'), (3, 'hk'), (4, 'hl')): o.data.attributes.new(nm, 'FLOAT', 'POINT').data.foreach_set('value', np.concatenate([l[i] for l in L]).astype('f4'))
    return o
def bow2(p, s, mat, par, rx=0, tail=.9):
    """soft ribbon bow: two puffed loops, a knot and two tails"""
    e = empty('Bow', p, (rx, 0, 0), par); e.scale = (s, s, s)
    def f(P):
        a = np.stack([np.abs(P[..., 0]), P[..., 1], P[..., 2]], -1); x = a[..., 0]; h = .10+.34*np.clip(x/.9, 0, 1)**.8; z = a[..., 2]-.10*x; d = np.maximum(np.sqrt((z/h)**2+((a[..., 1])/(.10+.12*np.clip(x, 0, 1)))**2)-1, 0*x-1)*.16; d = np.maximum(d, x-.95+.25*z*z); d = d+.020*np.sin(np.arctan2(z, x+.05)*14)*np.clip(1.1-x, 0, 1); d = np.maximum(d, -box(a, (1.0, 0, .10), (.42, .055, .26), .05)); return np.minimum(d, box(P, (0, -.03, 0), (.13, .15, .16), .07))
    sculpt('Loops', f, (-1.1, -.35, -.6), (1.1, .35, .7), .022, mat, e)
    for sg in (-1, 1): R = spline([(0, -.02, -.05), (sg*.18, -.08, -.40), (sg*.26, -.02, -.80), (sg*.40, -.07, -1.05-tail*.3)], 24); v = np.vstack([np.stack([R[:, 0]-(.06+.10*np.linspace(0, 1, 24)), R[:, 1], R[:, 2]], 1), np.stack([R[:, 0]+(.06+.10*np.linspace(0, 1, 24)), R[:, 1]-.03, R[:, 2]+.05*np.linspace(0, 1, 24)], 1)]); mesh('Tail', v, npa([(i, i+1, 24+i+1, 24+i) for i in range(23)]), mat, e).modifiers.new('s', 'SOLIDIFY').thickness = .02
    return e
def head2(par, seed=5, wind=.35, beret=True, glasses=True):
    """face, hair, beret. Origin is the middle of the head, looks to -Y"""
    q = rnd(seed); H = par; D_ = np.radians
    def skull(p):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]; t = np.clip((-z-.16)/.54, 0, 1); k_ = 1-.50*t**1.55; a = np.stack([x/k_, (y+.10*t)/(1-.20*t), z*(1+.0*t)], -1); d = box(a, (0, 0, 0), (.70, .62, .68), .46)*.80; return su(d, ell(p, (0, -.600, -.385), (.030, .040, .026)), .05)
    sk = sculpt('Skull', skull, (-.85, -.85, -.8), (.85, .8, .8), .0125, 'gface', H); t = tree2(sk)
    def plate(pts, mat, lift, name='P'):
        pts = npa(pts); c = pts.mean(0); n = len(pts); K = (.25, .5, .75, 1.); v = [onto2(t, *c, lift)]+[onto2(t, *(c+(p-c)*k_), lift) for k_ in K for p in pts]; f = [(0, 1+i, 1+(i+1) % n) for i in range(n)]+[(1+j*n+i, 1+(j+1)*n+i, 1+(j+1)*n+(i+1) % n, 1+j*n+(i+1) % n) for j in range(3) for i in range(n)]; return mesh(name, npa(v), f, mat, H)
    def line(pts, rad, mat, lift=.004): P = npa([onto2(t, x, z, lift) for x, z in spline([(a, 0, b) for a, b in pts], 40)[:, [0, 2]]]); return tubes('L', [(P, np.interp(np.linspace(0, 1, 40), np.linspace(0, 1, len(rad)), rad))], mat, H, 8)
    for s in (-1, 1):                                                          # large eyes, heavy lids, long outer lashes
        cx, cz, ew = s*.305, -.235, .205; lid = lambda u: .022+.018*(1-u*u)-.034*u; low = lambda u: -.128*max(0, 1-abs(u)**2.6)**.62+.012*u; U = np.linspace(-1, 1, 30); X = lambda u: cx+s*ew*u
        plate([(X(u), cz+lid(u)) for u in U]+[(X(u), cz+min(low(u), lid(u)-.002)) for u in U[::-1]], 'gwhite', .004, 'Sclera')
        ir = []
        for a in np.linspace(0, 2*pi, 60, endpoint=False): x, z = .138*cos(a)*s, .158*sin(a)-.012; u = np.clip(s*x/ew, -1, 1); ir.append((cx+x-s*.006, cz+max(min(z, lid(u)), low(u)+.004)))
        plate(ir, 'giris', .0075, 'Iris'); plate([(cx-s*.006+.060*cos(a), cz+min(-.020+.070*sin(a), .030)) for a in np.linspace(0, 2*pi, 28, endpoint=False)], 'gpup', .0095, 'Pupil')
        plate([(cx-.058+.021*cos(a), cz-.012+.021*sin(a)) for a in np.linspace(0, 2*pi, 20, endpoint=False)], 'gspark', .0125, 'Spark'); plate([(cx+.056+.011*cos(a), cz-.080+.012*sin(a)) for a in np.linspace(0, 2*pi, 16, endpoint=False)], 'gspark', .0125, 'Spark'); plate([(cx+.012+.009*cos(a), cz-.100+.009*sin(a)) for a in np.linspace(0, 2*pi, 12, endpoint=False)], 'gspark', .0125, 'Spark')
        line([(X(-1.02), cz+lid(-1)-.012), (X(-.6), cz+lid(-.6)+.006), (X(0), cz+lid(0)+.010), (X(.6), cz+lid(.6)+.006), (X(1.0), cz+lid(1)-.008), (X(1.36), cz+lid(1)+.034)], (.005, .017, .024, .030, .026, .002), 'glash', .010)
        for u, l in ((.50, .060), (.78, .072), (1.02, .070)): line([(X(u), cz+lid(u)+.008), (X(u)+s*l*.75, cz+lid(u)+l*.80)], (.013, .001), 'glash', .012)
        line([(X(-.75), cz+lid(-.7)+.044), (X(0), cz+lid(0)+.058), (X(.85), cz+lid(.8)+.050)], (.002, .0075, .002), 'glid'); line([(X(.25), cz+low(.25)-.004), (X(.7), cz+low(.7)-.002), (X(1.0), cz+lid(1)-.022)], (.001, .0065, .005), 'glash', .006)
    line([(-.066, -.500), (-.026, -.488), (0, -.494), (.026, -.488), (.066, -.500)], (.003, .013, .0105, .013, .003), 'glip', .003); line([(-.050, -.512), (0, -.525), (.050, -.512)], (.003, .018, .003), 'glip', .002); line([(-.072, -.500), (0, -.507), (.072, -.500)], (.002, .0045, .002), 'glipd', .013); plate([(.135+.009*cos(a), -.505+.009*sin(a)) for a in np.linspace(0, 2*pi, 10, endpoint=False)], 'glash', .003, 'Mole')
    if glasses:                                                                # thin silver frames, slid down the nose, eyes look over them
        for s in (-1, 1):
            R = [(s*(.268+.205*cos(a)), -.755+.42*(.268+.205*cos(a))**2, -.355+(.100*sin(a) if sin(a) < 0 else .068*sin(a))+.055*max(0, cos(a))**2) for a in np.linspace(0, 2*pi, 80)]; tubes('Frame', [(spline(R, 100), .0088)], 'silver', H, 8); tubes('Temple', [(spline([(s*.470, -.660, -.300), (s*.62, -.50, -.22), (s*.70, -.15, -.12)], 24), .008)], 'silver', H, 8)
        tubes('Bridge', [(spline([(-.066, -.752, -.335), (0, -.775, -.315), (.066, -.752, -.335)], 14), .0085)], 'silver', H, 8)
    # ---- hair: every lock starts on the cap itself, big soft clumps with finer strands on top
    cap_ = lambda p: np.maximum(box(p, (0, .04, .02), (.735, .690, .715), .50), np.maximum(.30-p[..., 2]-np.clip(p[..., 1]+.50, 0, 1)*3.0, -.30-p[..., 2])); sculpt('Cap', cap_, (-.9, -.85, -.8), (.9, .9, .85), .014, 'ghair', H)
    full = sculpt('CapF', lambda p: box(p, (0, .04, .02), (.735, .690, .715), .50), (-.9, -.85, -.85), (.9, .9, .85), .03, 'ghair', H); tc = tree2(full); full.hide_render = True
    def at(th, ph, o=.02):
        d = npa([sin(th)*sin(ph), -cos(th)*sin(ph), cos(ph)]); c = npa([0, .04, .02]); h = tc.ray_cast(V(tuple(c+d*2)), V(tuple(-d))); return tuple(npa(h[0])+d*o)
    L = []
    def add(P, w, th, **kw): L.append(sheet(P, w, (cos(th), sin(th), 0), key=q.random(), **kw))
    for w0, n, o, tp in ((.150, 14, .012, .42), (.085, 20, .024, .5), (.030, 16, .034, .6)):     # parted fringe: sweeps away from an off-centre part, short in the middle, long at the temples
        for i in range(n):
            u = -1+2*(i+.5)/n+q.uniform(-.03, .03); g_ = u-.18; sg = 1 if g_ > 0 else -1; ag = abs(g_); th = D_(54)*u; tip = -.045-.20*ag**1.5+q.uniform(-.025, .025); sw = sg*(.10+.16*min(ag, .6)); root = D_(10)
            e = at(th+sw*.3, D_(72), o+.012); e2 = at(th+sw*.8, D_(90), o+.016); add([at(root+(th-root)*.35, D_(15), o), at(root+(th-root)*.80, D_(42), o+.010), e, e2, (e2[0]+sw*.42, e2[1]+.012, tip)], w0*q.uniform(.8, 1.1), th, tip=tp)
    for s in (-1, 1):
        for w0, n, o in ((.130, 5, .02), (.070, 7, .034), (.022, 5, .045)):      # face-framing locks: curve in along the cheek
            for i in range(n): r = (i+.5)/n; th = s*D_(50+22*r); c = at(th, D_(86), o+.01); z1 = -.66-.50*r-q.uniform(0, .10); k_ = q.uniform(-.02, .02); add([at(th*.6, D_(16), -.03), at(th, D_(52), o+.01), c, (c[0]*1.06, c[1]-.02, -.25), (c[0]*1.03+k_, c[1]-.05, -.50), (c[0]*.90+k_, c[1]-.07, z1+.10), (c[0]*.78+k_, c[1]-.05, z1)], w0*q.uniform(.85, 1.1), th, tip=.55)
        for w0, n, o in ((.240, 22, .02), (.130, 26, .045), (.050, 18, .065), (.014, 22, .08)):   # lengths: neighbours share the same wave, so they read as one flowing sheet
            for i in range(n):
                r = (i+q.random())/n; fr_ = r < .24; th = s*D_(64+14*r/.24) if fr_ else s*D_(80+100*(r-.24)/.76); a_ = r; ln = (2.95+.55*a_)+q.uniform(-.22, .16); c = at(th, D_(88), o); wv = 2.5+.9*a_+q.uniform(-.12, .12); am = .20; j_ = q.uniform(-.04, .04); sp_ = .55+.80*a_
                if fr_: xb, yb = s*(.56+.10*r/.24)+j_, -.50+.10*r/.24
                else: xb, yb = sin(th)*.90+j_, .40-.28*cos(th)
                P = [at(th*.7, D_(14), -.03), at(th, D_(48), min(o, .03)), c, (c[0]*1.08, c[1]*1.04, -.30), (c[0]*.6+xb*.5, c[1]*.55+yb*.45, -.74), (xb, yb, -1.15)]
                for t_ in (.18, .36, .54, .72, .88, 1.): P.append((xb+s*sp_*t_**1.6+wind*t_**1.7-s*am*(sin(wv+t_*6.2)-sin(wv))*(.35+.65*t_), yb+(.16*t_*t_ if not fr_ else -.05*t_)+am*.45*cos(wv+t_*5)*t_, -1.15-(ln-1.15)*(t_-.16*max(0, t_-.75))))
                add(P, w0*q.uniform(.8, 1.1), th, tip=.62, curl=.25)
        for i in range(5): th = s*D_(q.uniform(60, 130)); c = at(th, D_(84), .07); sg = q.uniform(.9, 1.25); add([at(th, D_(24), -.03), c, (c[0]*1.18, c[1]*1.08, -.30), (c[0]*1.12+wind*.2, c[1]*1.05, -.80), (c[0]*1.42*sg+wind*.6, c[1]*1.1, -1.35), (c[0]*1.30*sg+wind*1.3, c[1]*1.1, -1.85)], .016, th, tip=.7)
    sheets('Hair', L, 'gsheet', H)
    if beret:
        b = empty('Beret', (.08, .08, .405), (-19, 12, 0), H); b.scale = (.965, .965, .97); sculpt('BeretM', lambda p: su(ell(p, (.07, .04, .20), (1.10, 1.06, .33))+.018*np.sin(np.arctan2(p[..., 1], p[..., 0])*9+2*p[..., 0])*np.clip(np.hypot(p[..., 0], p[..., 1])-.4, 0, 1), np.maximum(np.abs(np.hypot(p[..., 0]/1.02, p[..., 1])-.815)-.040, np.abs(p[..., 2]+.045)-.095), .09)+fnoise(p, 2.2, 3, 3)*.03, (-1.4, -1.35, -.3), (1.5, 1.4, .8), .0165, 'gwool', b); tubes('Stem', [([(.07, .04, .50), (.08, .04, .62), (.12, .03, .68)], [.045, .035, .028])], 'gwool', b, 10)
        m = empty('Pin', (-.42, -.95, .13), (0, 0, -24), b); a = np.linspace(D(40), D(320), 50); tubes('Moon', [([(.13*cos(x), 0, .13*sin(x)) for x in a], .004+.034*np.sin(np.linspace(0, pi, 50)))], 'silver', m, 12); u = np.linspace(0, 1, 60)[:, None]; [chain(npa([.10, -.01, .02])+npa([.66, .02, .02])*u+npa([0, 0, -sg])*4*u*(1-u)+npa([0, -.06, 0])*np.sin(u*pi), .024, 'silver', m) for sg in (.16, .30)]
    return sk
def tree2(o): m = o.data; return BVHTree.FromPolygons([v.co for v in m.vertices], [tuple(p.vertices) for p in m.polygons])
def shoe2(par, p, yaw):
    """square-toe strap platform: black upper, black welt, moon-rock sole with craters on the sides only"""
    e = empty('Shoe', p, (0, 0, yaw), par); cr = []; g = np.random.default_rng(int(abs(p[0])*100)+3)
    sculpt('ShoeU', lambda P: np.maximum(su(box(P, (0, .10, .50), (.43, .42, .26), .14), box(P, (0, -.42, .40), (.43, .42, .20), .17), .14), .30-P[..., 2]), (-.55, -1., .27), (.55, .65, .9), .0125, 'gleather', e)
    sculpt('Welt', lambda P: box(P, (0, -.16, .325), (.500, .710, .040), .030), (-.6, -1., .25), (.6, .65, .4), .010, 'gleather', e)
    for r_, n_ in ((.062, 9), (.038, 20), (.020, 34)):
        for _ in range(n_*30):
            a = g.uniform(0, 2*pi); k_ = 1/((abs(cos(a))/.485)**9+(abs(sin(a))/.695)**9)**(1/9); x, y, z = cos(a)*k_, sin(a)*k_-.16, g.uniform(.03+r_, .27-r_)
            if all((x-b[0])**2+(y-b[1])**2+(z-b[2])**2 > ((r_+b[3])*1.15)**2 for b in cr): cr.append((x, y, z, r_)); n_ -= 1
            if not n_: break
    def sole(P):
        d = box(P, (0, -.16, .15), (.480, .690, .150), .045)
        for x, y, z, r_ in cr: d = sd(d, np.sqrt((P[..., 0]-x)**2+(P[..., 1]-y)**2+(P[..., 2]-z)**2)-r_*.72, .012)
        return d
    sculpt('ShoeS', sole, (-.6, -1., -.03), (.6, .65, .33), .0105, 'moon', e)
    for y_, h_ in ((-.40, .625), (-.62, .600)): tubes('Strap', [(spline([(-.455, y_+.04, .40), (-.43, y_+.01, h_-.08), (-.25, y_, h_), (0, y_-.01, h_+.012), (.25, y_, h_), (.43, y_+.01, h_-.08), (.455, y_+.04, .40)], 50), .030)], 'gleather', e, 10); ring((0, y_-.02, h_+.035), .060, .013, 'silver', e, (0, -.45, 1)); [ring((sx*.30, y_, h_+.018), .016, .009, 'silver', e, (0, -.3, 1)) for sx in (-1, 1)]
    return e
def hand2(par, p, down, front, s):
    e = orient(empty('Hand', parent=par), p, down, front); m = empty('HM', parent=e); m.scale = (-.40*s, .40, .40)
    def f(P):
        d = box(P, (0, 0, .10), (.30, .17, .34), .14)
        for x, sp_, l in ((-.21, -.07, .52), (-.07, -.02, .62), (.07, .03, .58), (.20, .09, .44)): d = su(d, path(P, [((x, 0, -.14), .082), ((x+sp_*.6, -.05, -.20-l*.55), .070), ((x+sp_, -.13, -.20-l), .050)], .03), .045)
        return su(d, path(P, [((-.26, -.05, .20), .10), ((-.42, -.15, -.02), .080), ((-.45, -.23, -.26), .055)], .03), .06)
    sculpt('HandM', f, (-.65, -.5, -1.0), (.5, .4, .55), .018, 'gskin', m)
    for x, sp_, l in ((-.21, -.07, .52), (-.07, -.02, .62), (.07, .03, .58), (.20, .09, .44)): b = npa([x+sp_, -.125, -.20-l]); sculpt('Nail', lambda P: ell(P, tuple(b+npa([0, .028, -.030])), (.036, .034, .082)), b-.14, b+.14, .008, 'gnail', m)
    return e
def limb(p, a, b, wa, wb, ta, tb, ext=.12, r=.10):
    """tapered soft box from a to b: half width along X, half thickness across"""
    a, b = npa(a, 'f4'), npa(b, 'f4'); ax = b-a; L = np.linalg.norm(ax); ax = ax/L; s_ = npa([1, 0, 0], 'f4'); s_ = s_-ax*(s_@ax); s_ /= np.linalg.norm(s_); n_ = np.cross(ax, s_); q_ = p-a; t = q_@ax; u = np.clip(t/L, 0, 1); A = np.stack([np.abs(q_@s_)-(wa+(wb-wa)*u)+r, np.abs(q_@n_)-(ta+(tb-ta)*u)+r, np.abs(t-L/2)-L/2-ext+r], -1); return np.linalg.norm(np.maximum(A, 0), axis=-1)+np.minimum(A.max(-1), 0)-r
def legs_sit(G):
    """seated: thighs flat on the bonnet, shins hanging, one foot kicked out. Seat plane is z = 3.38"""
    for s, h, k_, f in ((-1, (-.30, .10, 3.66), (-.41, -1.48, 3.26), (-.50, -1.74, 1.60)), (1, (.30, .10, 3.66), (.43, -1.52, 3.38), (.66, -2.16, 1.78))):
        def leg(p): return su(limb(p, h, k_, .29, .35, .28, .33, .16), limb(p, k_, f, .35, .52, .33, .46, .02), .12)+folds(p, .034, 31+s, 1.7, .5*s)*(.6+1.3*np.exp(-((p[..., 1]+1.4)/.4)**2))+folds(p, .012, 51+s, 4.2, -.4)+.012*np.exp(-(((p-npa(f, 'f4'))@npa((npa(f)-npa(k_))/np.linalg.norm(npa(f)-npa(k_)), 'f4')+.17)/.014)**2)
        lo, hi = np.min([h, k_, f], 0)-.75, np.max([h, k_, f], 0)+.65; o = sculpt('Leg', leg, lo, hi, .0165, 'gpants', G); t = tree2(o); d = npa(f)-npa(k_); d /= np.linalg.norm(d); e = shoe2(G, tuple(npa(f)+d*.46+npa([0, -.02, 0])), 7*s); e.rotation_euler[0] = D(-4 if s < 0 else -15)
        at_ = lambda u, dx: onto2(t, k_[0]*(1-u)+f[0]*u+dx, k_[2]*(1-u)+f[2]*u, .006); hw_ = lambda u: .35+.17*u
        for w_ in (.72, .80): stitch(npa([at_(u, s*w_*hw_(u)) for u in np.linspace(.06, .97, 70)]), 'gink', G, .042, .0055)          # twin side seam
        for u_ in (.885, .905): stitch(npa([at_(u_, x*hw_(u_)*.93) for x in np.linspace(-1, 1, 50)]), 'gink', G, .042, .0050)               # hem
        if s < 0:                                                              # stitched knee patch with a pink cross, and a ribbon tie
            c_ = [(a*.19, .30+b*.085) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]; pts = [(x0+(x1-x0)*w, y0+(y1-y0)*w) for (x0, y0), (x1, y1) in zip(c_, c_[1:]) for w in np.linspace(0, 1, 16)]; stitch(npa([at_(u, x) for x, u in pts]), 'gribbon', G, .05, .008); [stitch(npa([at_(.30+sg*b*.045, b*.10) for b in np.linspace(-1, 1, 14)]), 'gribbon', G, .055, .012) for sg in (-1, 1)]
        if s > 0:
            for j, u in enumerate((.10, .30, .51, .72, .91)):
                kk = (-.75, -.35, 0, .35, .75)[j]; R = .135; c = npa(k_)*(1-u)+npa(f)*u; G_ = []; m, n = 10, 40
                for a in np.linspace(-pi/2, pi/2, n):
                    x1, x2 = (R*cos(a), R*cos(a)*(-1 if kk == 0 else 2*abs(kk)-1)); x1, x2 = (x1, x2) if kk >= 0 else (-x1, -x2)
                    for w in np.linspace(0, 1, m): G_.append(onto2(t, c[0]+x1*(1-w)+x2*w, c[2]+R*sin(a), .006))
                mesh('Phase', npa(G_), npa([(a*m+b, a*m+b+1, (a+1)*m+b+1, (a+1)*m+b) for a in range(n-1) for b in range(m-1)]), 'gink', G)
def girl2_stand(G, hair_seed=5, wind=.35, sit=False, **kw):
    """standing, weight on one leg, one hand on the hip"""
    q = rnd(3); LG = ((-.29, .02, 3.74), (.29, .02, 3.74)); FT = ((-.47, .06, 0.), (.62, -.20, 0.))
    if sit: legs_sit(G)
    for i, s in enumerate(() if sit else (-1, 1)):                             # clean blocky wide trousers with a pressed knee line
        h, f = LG[i], FT[i]
        def leg(p):
            t_ = np.clip((3.80-p[..., 2])/3.5, 0, 1); cx = h[0]+(f[0]-h[0])*t_; cy = h[1]+(f[1]-h[1])*t_+.02; wx = .275+.125*sst2(t_, .02, .38)+.135*sst2(t_, .50, 1.); wy = .31+.09*sst2(t_, .02, .38)+.03*t_+.10*sst2(t_, .6, 1.); x, y, z = p[..., 0]-cx, p[..., 1]-cy, p[..., 2]; r = .10; a, b = np.abs(x)-wx+r, np.abs(y)-wy+r; d = np.hypot(np.maximum(a, 0), np.maximum(b, 0))+np.minimum(np.maximum(a, b), 0)-r; d = d+.016*np.exp(-((z-2.02-.05*x)/.020)**2)+folds(p, .017, 31+i, 1.5, .5*s)*(.3+.9*np.exp(-((z-2.05)/.35)**2)+.9*np.exp(-((z-.45)/.35)**2)); return np.maximum(np.maximum(d, z-3.85), .46+.03*np.cos(x*5)-z)
        o = sculpt('Leg', leg, (min(h[0], f[0])-.75, -.9, .15), (max(h[0], f[0])+.75, .75, 3.52), .0165, 'gpants', G); shoe2(G, (f[0], f[1]-.02, 0), 8*s); t = tree2(o)
        if s > 0:                                                              # brushed moon phases down one leg
            for j, z0 in enumerate((2.72, 2.30, 1.78, 1.32, .88)):
                k_ = (-.75, -.35, 0, .35, .75)[j]; R = .135; cx = h[0]+(f[0]-h[0])*(3.8-z0)/3.5+.02; G_ = []; m, n = 10, 40
                for a in np.linspace(-pi/2, pi/2, n):
                    x1, x2 = (R*cos(a), R*cos(a)*(-1 if k_ == 0 else 2*abs(k_)-1)); x1, x2 = (x1, x2) if k_ >= 0 else (-x1, -x2)
                    for u in np.linspace(0, 1, m): G_.append(onto2(t, cx+x1*(1-u)+x2*u+.002*sin(a*9), z0+R*sin(a), .006))
                mesh('Phase', npa(G_), npa([(a*m+b, a*m+b+1, (a+1)*m+b+1, (a+1)*m+b) for a in range(n-1) for b in range(m-1)]), 'gink', G)
            for j, z0 in enumerate((2.50, 2.04, 1.55, 1.10)): cx = h[0]+(f[0]-h[0])*(3.8-z0)/3.5+.02; tubes('Tick', [([onto2(t, cx+.012*sin(j*3), z0+dz, .005) for dz in (.045, 0, -.045)], [.004, .013, .003])], 'gink', G, 6)
    W_ = lambda z: np.interp(z, [3.5, 3.85, 4.15, 4.45, 4.85, 5.15, 5.30, 5.42], [.60, .54, .365, .405, .515, .565, .47, .20]); D__ = lambda z: np.interp(z, [3.5, 3.85, 4.15, 4.6, 5.0, 5.42], [.42, .37, .30, .345, .325, .20])
    def torso(p): x, y, z = p[..., 0], p[..., 1], p[..., 2]; r = (np.abs(x/W_(z))**2.8+np.abs((y-.02)/D__(z))**2.8)**(1/2.8); d = (r-1)*np.minimum(W_(z), D__(z))*.9; d = np.maximum(d, np.maximum(z-5.40, 3.6-z)); d = su(d, cap(p, (0, .03, 5.3), (0, .01, 5.56), .205), .07); return d+folds(p, .013, 4, 2.6, .4)
    edge = lambda x: 5.09+.05*np.abs(x)/.6; sh_ = lambda p: np.minimum(path(p, [((-.50, .03, 5.14), .185), ((-.59, .053, 5.05), .172)], .05), path(p, [((.50, .03, 5.14), .185), ((.575, .041, 5.05), .172)], .05)); sculpt('Skin', lambda p: su(np.maximum(torso(p)+.022, 4.7-p[..., 2]), sh_(p), .13), (-1.05, -.6, 4.5), (1.05, .6, 5.85), .0125, 'gskin', G); sculpt('Top', lambda p: np.maximum(torso(p), p[..., 2]-edge(p[..., 0])), (-.9, -.6, 3.5), (.9, .6, 5.3), .0125, 'gknit', G); tubes('Neck', [([(0, .02, 5.4), (0, .02, 5.95)], .160)], 'gskin', G, 28)
    body_ = lambda p: su(torso(p), sh_(p), .13); sculpt('Cuff', lambda p: np.maximum(np.abs(body_(p)-.012)-.030, np.abs(p[..., 2]-edge(p[..., 0])+.045)-.085)+.006*np.cos(np.arctan2(p[..., 1]*1.6, p[..., 0])*60), (-1.05, -.6, 4.85), (1.05, .65, 5.35), .0115, 'gknit', G)
    x_ = np.linspace(0, 2*pi, 60); tubes('Choker', [([(.185*cos(a), .02+.185*sin(a), 5.66+dz) for a in x_], .024) for dz in (-.02, 0, .02)], 'gleather', G, 8); a_ = np.linspace(D(40), D(320), 40); tubes('CMoon', [([(.062*cos(b), -.195, 5.575+.062*sin(b)) for b in a_], .004+.016*np.sin(np.linspace(0, pi, 40)))], 'silver', G, 10)
    AR = (((-.545, .03, 5.13), (-1.06, .16, 4.46), (-.66, -.16, 3.98), (.75, -.30, -.55), (-.35, -1, .1)), ((.545, .03, 5.13), (.84, .10, 4.34), (1.12, -.12, 3.60), (.32, -.14, -1), (-.2, -1, 0)))
    if sit: AR = (((-.545, .03, 5.13), (-1.10, -.12, 4.52), (-1.78, -.52, 4.74), (-1, -.42, .16), (.1, -.5, -1)), ((.545, .03, 5.13), (1.04, .34, 4.44), (1.16, .30, 3.72), (.35, -.62, -.42), (.2, -.4, -1)))
    for i, (a, b, c, dn, fr_) in enumerate(AR):
        s = -1 if i == 0 else 1; d_ = (npa(c)-npa(b)); d_ /= np.linalg.norm(d_); c2 = npa(c)-d_*.02
        def arm(p): d = path(p, [(a, .185), (tuple((npa(a)+npa(b))/2), .165), (b, .145), (tuple((npa(b)+npa(c))/2), .150), (tuple(c2), .225)], .05); d = np.maximum(d, (p-c2.astype('f4'))@d_.astype('f4')); return d+folds(p, .020, 14+i, 3.0, .6*s)
        u_ = (npa(b)-npa(a)); u_ /= np.linalg.norm(u_); u4 = u_.astype('f4'); a4 = npa(a, 'f4'); skin_ = lambda p: path(p, [(a, .172), (tuple((npa(a)+npa(b))/2), .140)], .05)
        lo, hi = np.min([a, b, c], 0)-.32, np.max([a, b, c], 0)+.32; sculpt('Arm', lambda p: np.maximum(arm(p)-.016*np.exp(-(((p-a4)@u4-.30)/.30)**2)-.018*np.exp(-(((p-a4)@u4-.335)/.035)**2), .29-(p-a4)@u4), lo, hi, .0125, 'gknit', G); sculpt('ArmSkin', skin_, lo, hi, .0125, 'gskin', G); hand2(G, tuple(npa(c)+d_*.05+npa(dn)/np.linalg.norm(dn)*.10), dn, fr_, s); r1 = V(tuple(d_)).orthogonal().normalized(); r2 = V(tuple(d_)).cross(r1)
        if i == (0 if sit else 1): tubes('Thread', [([tuple(V(tuple(c2-d_*(.07+.035*k_)))+(r1*cos(x)+r2*sin(x))*(.236+.004*sin(3*x+k_*2))+V(tuple(d_))*(.012*sin(2*x+k_*1.7))) for x in np.linspace(0, 2*pi, 80)], .0085) for k_ in (0, .55, 1.0, 1.7, 2.1)], 'gred', G, 8); K_ = npa(c2)-d_*.10+npa([.04, -.245, 0]); tubes('Ends', [(spline([K_, K_+npa([sx*.05, -.03, .05]), K_+npa([sx*.11, -.02, .02]), K_+npa([sx*.05, -.02, -.02]), K_], 24), .0085) for sx in (-1, 1)]+[(spline([K_, K_+npa([sx*.03, -.03, -.10]), K_+npa([sx*.08, -.01, -.24]), K_+npa([sx*.05+.05, -.02, -.40])], 24), .0085) for sx in (-1, 1)], 'gred', G, 8)
    # ---- pleated skirt over the trousers, belt, collar bow, chains
    n = 32; m = 14; v = []; A = np.linspace(0, 2*pi, n*8, endpoint=False)
    for j in range(m):
        t_ = j/(m-1); z = 4.02-.80*t_; rx, ry = .475+.45*t_**.9, .345+.45*t_**.9
        for a in A: pl_ = ((a*n/(2*pi)) % 1); sw = (pl_ if pl_ < .8 else (1-pl_)*4); r = 1+(.030+.115*t_)*(sw-.45)+.03*t_*sin(a*3+1); v.append((rx*r*cos(a), .02+ry*r*sin(a), z+.03*t_*sin(a*4)) if not sit else (rx*r*cos(a)*(1+.10*t_), .02+ry*r*sin(a)-.27*t_*max(0, -sin(a))**.6, max(3.45+.03*(sw-.45), 4.02-.80*t_*(1-.96*max(0, -sin(a))**.45)+.05*t_*(sw-.45)-.20*t_*max(0, -sin(a)))))
    N_ = len(A); sk = mesh('Skirt', npa(v), npa([(j*N_+i, j*N_+(i+1) % N_, (j+1)*N_+(i+1) % N_, (j+1)*N_+i) for j in range(m-1) for i in range(N_)]), 'gskirt', G); sk.modifiers.new('s', 'SOLIDIFY').thickness = .016; e_ = npa(v)[-N_*2:-N_]*npa([1.012, 1.012, 1]); stitch(np.vstack([e_, e_[:1]]), 'gribbon', G, .05, .0065)
    bb = empty('BeltE', (0, .02, 4.03), (0, 0, 0), G); belt(bb, 0, .500, .372, .085, 'gleather', buckle=.12, studs=2); u = np.linspace(0, 1, 60)[:, None]; [chain(npa([-.44, -.46, 4.00])+npa([.62, -.03, 0])*u+npa([0, 0, -sg])*4*u*(1-u)+npa([0, -.24, 0])*np.sin(u*pi), .026, 'silver', G) for sg in (.30, .48)]
    bow2((0, -.375, 5.03), .19, 'gribbon', G, 0); [chain(npa([-.17, -.20, 5.47])+npa([.34, 0, 0])*u+npa([0, 0, -sg])*4*u*(1-u)+npa([0, -.16, 0])*np.sin(u*pi)**.7, .015, 'silver', G) for sg in (.20, .30)]
    H = empty('HeadE', (.02, -.01, 6.30), (4, 11, -9), G); H.scale = (.82, .83, .87); head2(H, hair_seed, wind, **kw); bpy.context.view_layer.update(); off = lambda z: (.0 if sit else .17)*np.exp(-((z-3.75)/.85)**2)-.05*np.exp(-((z-5.2)/.6)**2)
    for o in G.children:
        if o.type == 'MESH': v = np.empty(len(o.data.vertices)*3, 'f4'); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); v[:, 0] += off(v[:, 2]); o.data.vertices.foreach_set('co', v.ravel()); o.data.update()
        else: o.matrix_local = Matrix.Translation((float(off(o.location.z)), 0, 0))@o.matrix_local
    return H
def sst2(x, a, b): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
