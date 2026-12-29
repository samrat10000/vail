"""FIVE MORE MINUTES: a mountain-size mossy forest giant sleeps in a misty lake at dusk; a lantern village lives on its back. A kid in a boat rings the alarm bell."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1]); q_ = os.environ.get
for f_ in ('kit.py', 'folk.py', 'gothkit.py', 'getaway_station.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
from mathutils.bvhtree import BVHTree
q = rnd(44); g0 = np.random.default_rng(44); FS = float(q_('FS', .06)); PS = float(q_('PS', .06)); DN = float(q_('DN', .4)); FOG = (.030, .165, .185)
# ---- materials
def fogged(k, c, y0=6., y1=46., amt=.92): n = k.n('NewGeometry'); s = k.n('SeparateXYZ'); k.l(n.outputs['Position'], s.inputs[0]); t = k.math('MULTIPLY', k.ramp(s.outputs[1], y0, y1), amt); k.l(k.mix(t, c, (0, 0, 0)), k.b.inputs['Base Color']); k.l(k.mix(t, (0, 0, 0), FOG), k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = 1.
k = pbr('rock', (.1, .1, .1), .85, 0, .3); a = k.noise(.7, 9, rough=.66); f = k.noise(5, 8, rough=.72); c = k.mix(k.ramp(a, .32, .68), (.36, .335, .29), (.13, .13, .125)); c = k.mix(k.math('MULTIPLY', cavity(k, .4, .42, .95), .85), c, (.012, .014, .014)); g = k.n('NewGeometry'); sz = k.n('SeparateXYZ'); k.l(g.outputs['Normal'], sz.inputs[0]); m = k.ramp(k.math('ADD', sz.outputs[2], k.math('MULTIPLY', k.math('SUBTRACT', f, .5), 1.1)), .08, .34); c = k.mix(m, c, k.mix(k.ramp(k.noise(3, 6), .3, .7), (.075, .150, .022), (.022, .060, .012))); fogged(k, c); k.l(k.bump(f, .7, .05, k.bump(a, .6, .2)), k.b.inputs['Normal'])
def leafy(name, a, b, e=0): k = pbr(name, a, .6, 0, .3, sheen=.2); g = k.n('NewGeometry'); c = k.mix(k.ramp(g.outputs['Random Per Island'], 0, 1), a, b); fogged(k, c); return k
leafy('mossf', (.055, .135, .018), (.19, .30, .045)); leafy('fern', (.030, .115, .030), (.10, .26, .06)); leafy('vine', (.035, .10, .020), (.12, .20, .035)); leafy('pine', (.010, .050, .030), (.035, .11, .050)); leafy('tree', (.05, .15, .03), (.19, .31, .05)); leafy('blos', (.70, .20, .30), (.95, .52, .58)); leafy('reed', (.11, .15, .04), (.28, .30, .10))
pbr('bark', (.075, .045, .028), .85); k = pbr('eyelid', (.12, .13, .11), .8); metal('gold', (1., .62, .20), scale=2.4, r=.46); hide_('leath', (.10, .05, .025))
def woodm(name, a, b, sc=(1, 9, 9)): k = pbr(name, a, .6, 0, .4); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = sc; k.l(k.coord(), mp.inputs[0]); wn = k.noise(1.6, 9, mp.outputs[0], .7); k.l(k.mix(k.ramp(wn, .3, .7), a, b), k.b.inputs['Base Color']); k.l(k.bump(wn, .5, .02), k.b.inputs['Normal'])
woodm('wood', (.26, .13, .06), (.075, .032, .016)); woodm('plaster', (.62, .54, .42), (.40, .33, .25), (3, 3, 3))
for n_, c in (('rf0', (.46, .075, .045)), ('rf1', (.10, .16, .28)), ('rf2', (.42, .20, .055)), ('rf3', (.25, .055, .16))): k = pbr(n_, c, .65); g = k.n('NewGeometry'); k.l(k.mix(k.ramp(g.outputs['Random Per Island'], 0, 1), c, tuple(x*.5 for x in c)), k.b.inputs['Base Color'])
emit('win', (1., .55, .17), 3.4); emit('lant', (1., .50, .12), 9.); emit('fly', (.75, 1., .30), 30.); emit('mush', (.15, .85, 1.), 2.6); emit('mush2', (1., .35, .75), 2.2)
for i, c in enumerate(((.92, .28, .04), (.05, .07, .16), (.74, .70, .62), (.60, .04, .05), (.75, .52, .06))): cloth('c%d' % i, c, tuple(x*.55 for x in c), weave=62, sheen=.1)
skinmat('s0', (.74, .47, .33)); hairmat('h0', (.012, .010, .014), (.09, .07, .09), .4); facemats((.06, .22, .4)); pbr('shoe', (.10, .06, .04), .5); pbr('gumsole', (.05, .04, .04), .6)
cu_ = ([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
def bm(m, X, par=None): X and stamp('Bm', npa(cu_[0]), npa(cu_[1]), npa(X), m, par, False)
def bx(m, L, par=None): bm(m, [npa([[a, 0, 0, x], [0, b, 0, y], [0, 0, c, z]]) for x, y, z, a, b, c in L], par)
# ---- the giant: blocky head rests on folded arms at the shore, the back rises like a hill behind
RK = lambda p, s, amp=1.: fnoise(p, .34, s, 5)*.55*amp+np.abs(fnoise(p, 1.0, s+3, 4))*.26*amp
HDP, HR = npa([0, -.4, 4.35]), rot('X', 7)@rot('Y', -5)
def headf(p0):
    p = (p0-HDP)@HR.T.T; a = np.stack([np.abs(p[..., 0]), p[..., 1], p[..., 2]], -1); d = box(p, (0, 0, 0), (3.35, 2.75, 2.75), .85)
    d = su(d, box(p, (0, -2.75, -1.0), (1.55, .95, .95), .60), .5); d = su(d, box(p, (0, -2.65, 1.10), (3.0, .55, .42), .30), .4)       # muzzle, heavy brow
    d = sd(d, ell(a, (1.62, -2.95, .25), (.95, .42, .62)), .25); d = su(d, ell(a, (1.62, -2.62, .18), (.82, .42, .60)), .12); lid = np.abs(p[..., 2]-(.02-.24*np.cos(np.clip((a[..., 0]-1.62)/.85, -1, 1)*pi/2)))-.055; d = np.maximum(d, -np.maximum(np.maximum(lid, np.abs(a[..., 0]-1.62)-.80), p[..., 1]+2.55))      # closed lids
    d = sd(d, ell(a, (.62, -3.75, -.72), (.30, .30, .21)), .08); d = np.maximum(d, -np.maximum(np.abs(p[..., 2]+1.62-.10*np.cos(p[..., 0]*1.1))-.075, np.maximum(np.abs(p[..., 0])-1.75, p[..., 1]+2.45)))
    d = su(d, path(a, [((3.0, .2, 1.7), .75), ((4.15, .3, 2.0), .55), ((4.7, .1, 1.35), .34)], .3), .3)                                  # ears
    return d
def bodyf(p):
    a = np.stack([np.abs(p[..., 0]), p[..., 1], p[..., 2]], -1); d = ell(p, (0, 8.6, 2.2), (7.4, 7.2, 8.4)); d = su(d, box(p, (0, 4.4, 3.4), (5.2, 2.2, 3.0), 1.2), 1.4)
    d = su(d, path(a, [((5.4, 3.6, 4.0), 2.0), ((6.2, -.6, 1.55), 1.55), ((4.2, -3.1, .95), 1.30), ((1.1, -3.5, .80), 1.15)], .6), .8)       # folded arms
    for i in range(4): d = su(d, path(p, [((-2.4+.95*i, -3.9, .95), .56), ((-2.5+.95*i, -4.75, .55), .50), ((-2.5+.95*i, -4.95, -.1), .44)], .15), .12)
    return su(d, path(a, [((4.6, 6, 1.2), 2.6), ((7.6, 4, .4), 1.9)], .8), .9)
top = lambda p: np.minimum(headf(p)*.95, bodyf(p)*.9)
BD = sculpt('Body', lambda p: bodyf(p)*.9+RK(p, 3), (-10.5, -6.4, -.6), (10.5, 15, 11.4), FS*1.7, 'rock'); HO = sculpt('Head', lambda p: headf(p)*.95+RK(p, 7, .62), (-5.6, -4.8, .6), (5.6, 3.4, 8.6), FS, 'rock')
def bvh(o): return BVHTree.FromPolygons([v.co[:] for v in o.data.vertices], [p_.vertices[:] for p_ in o.data.polygons])
TB, TH = bvh(BD), bvh(HO)
def drop(x, y): h = [t.ray_cast(V((x, y, 30)), V((0, 0, -1))) for t in (TB, TH)]; h = [a for a in h if a[0] is not None]; return max(h, key=lambda a: a[0].z) if h else None
# moss tufts: millions would choke memory, so dense short blades only where the camera sees
def pts_on(o, n, seed, nz=.05):
    r = np.random.default_rng(seed); me = o.data; nv = len(me.vertices); co = np.empty(nv*3, 'f4'); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); no = np.empty(nv*3, 'f4'); me.vertices.foreach_get('normal', no); no = no.reshape(-1, 3); i = r.integers(0, nv, int(n*4)); nzv = no[i, 2]+.55*fnoise(co[i], .55, 9, 4); k_ = (nzv > nz) & (no[i, 1] < .75) & (co[i, 2] > .15); i = i[k_][:n]; return co[i]+r.normal(size=(len(i), 3))*.02, no[i]
def tufts(name, C, N, L, w, mat, seed, droop=.5):
    r = np.random.default_rng(seed); k = len(C); d = N*.75+r.normal(size=(k, 3))*.55; d[:, 2] -= droop*.35; d /= np.linalg.norm(d, axis=1)[:, None]; s = np.cross(d, r.normal(size=(k, 3))); s /= np.linalg.norm(s, axis=1)[:, None]; l = L*r.uniform(.5, 1.4, k)[:, None]; mid = C+d*l*.55; tip = C+d*l+npa([0, 0, -1.])*l*droop*.45; v = np.stack([C-s*w, C+s*w, mid-s*w*.8, mid+s*w*.8, tip], 1).reshape(-1, 3); b = np.arange(k)[:, None]*5; f = np.vstack([b+[0, 1, 3], b+[0, 3, 2], b+[2, 3, 4]]); return mesh(name, v.astype('f4'), f.astype('i4'), mat)
Cp, Np = pts_on(HO, int(230000*DN), 1, .02); face = (Cp[:, 1] < -2.3) & (np.abs(Cp[:, 0]) < 3.15) & (Cp[:, 2] > 1.4) & (Cp[:, 2] < 5.35); keep = ~face | (g0.random(len(Cp)) < .025); tufts('MsH', Cp[keep], Np[keep], .15, .016, 'mossf', 2); Cp, Np = pts_on(BD, int(420000*DN), 3, .02); tufts('MsB', Cp, Np, .20, .022, 'mossf', 4)
# hanging vines from the brow and ears, beard of roots, ferns
VN, LV = [], []
for i in range(120):
    if i < 62: x = q.uniform(-3.0, 3.0); s0 = npa([x, -3.55-.0*abs(x), 5.15+q.uniform(-.1, .25)]); L = q.uniform(.35, 1.0)*(1.7 if abs(x) > 2.5 or abs(x) < .45 else .8)
    elif i < 96: s_ = q.choice((-1, 1)); s0 = npa([s_*q.uniform(3.1, 4.9), -.6+q.uniform(-.8, .6), 5.4+q.uniform(-.3, .7)]); L = q.uniform(.8, 2.3)
    else: x = q.uniform(-1.3, 1.3); s0 = npa([x, -3.55, 2.25+q.uniform(-.1, .15)]); L = q.uniform(.4, 1.2)
    t = np.linspace(0, 1, 16); c_ = s0+np.stack([.08*np.sin(t*7+i)*t, -.10*t-.05*np.sin(t*5+i)*t, -L*t], 1); VN.append((c_, .022*(1-t*.7)))
    for j in range(int(L*16)): u = q.random(); p = npa([np.interp(u, t, c_[:, a]) for a in range(3)]); e = Euler((q.uniform(-1.2, -.3), q.uniform(-.5, .5), q.uniform(-1.2, 1.2))).to_matrix(); LV.append(np.column_stack([npa(e)*q.uniform(.07, .13), p]))
tubes('Vines', VN, 'bark', None, 5); lv, lf = LEAF; stamp('VLeaf', npa(lv), lf, npa(LV), 'vine', None, False)
FN = []
for i in range(int(520*min(1, DN+.3))):
    x, y = q.uniform(-7.5, 7.5), q.uniform(-4.4, 9); h = drop(x, y)
    if not h or h[1].z < .55 or h[0].z < .4: continue
    p = npa(h[0]); 
    for j in range(8): a = 2*pi*j/8+q.uniform(-.3, .3); L = q.uniform(.35, .65); d = npa([cos(a), sin(a), 0]); c_ = [p+d*L*t_+npa([0, 0, L*(.95*t_-1.05*t_*t_)]) for t_ in np.linspace(0, 1, 9)]; [FN.append(np.column_stack([npa([-sin(a), cos(a), 0])*s_*.14*(1-t2*.75)+d*.05, d*.045, npa([0, 0, .02]), c_[k2]])) for k2, t2 in enumerate(np.linspace(0, 1, 9)) for s_ in (-1, 1)]
stamp('Ferns', npa([(0, 0, 0), (.5, .55, .1), (1.05, .1, -.3), (.5, -.35, .1)]), [(0, 1, 2), (0, 2, 3)], npa(FN), 'fern', None, False)
MU = []; mv, mf = lathe([(-.02, 0), (0, .9), (.10, 1.), (.35, .86), (.62, .5), (.74, 0)], 20)
for i in range(90):
    x, y = q.uniform(-5, 5), q.uniform(-4.6, 3); h = drop(x, y)
    if h and h[1].z > .35 and h[0].z > .5: [MU.append((npa(h[0])+npa([q.gauss(0, .14), q.gauss(0, .14), -.02]), q.uniform(.045, .12))) for _ in range(q.randint(2, 6))]
[stamp('Mu', npa(mv), mf, npa([np.column_stack([np.eye(3)*r_, p+npa([0, 0, r_*1.6])]) for p, r_ in MU[i::2]]), m_) for i, m_ in enumerate(('mush', 'mush2'))]; tubes('MuS', [([p-npa([0, 0, .05]), p+npa([0, 0, r_*1.7])], r_*.26) for p, r_ in MU], 'plaster', None, 7)
# antlers of old trees with blossoms
AN = []; BL = []
def grow(p, d, L, r1, dep):
    pts = [npa(p)]; d = npa(d, 'f8'); n = 9
    for i in range(n): d = d+npa([q.gauss(0, .13), q.gauss(0, .13), q.gauss(.02, .08)]); d /= np.linalg.norm(d); pts.append(pts[-1]+d*L/n)
    AN.append((pts, np.linspace(r1, r1*.55, n+1)))
    if dep <= 0:
        for _ in range(46): e = Euler([q.uniform(0, 6.3) for _ in range(3)]).to_matrix(); BL.append(np.column_stack([npa(e)*q.uniform(.07, .13), pts[-1]+npa([q.gauss(0, .26) for _ in range(3)])]))
        return
    for j in range(3 if dep > 1 else 2): b = pts[-1 if j < 2 else 5]; dd = d+npa([q.gauss(0, .55), q.gauss(0, .40), q.uniform(-.1, .45)]); grow(b, dd/np.linalg.norm(dd), L*q.uniform(.62, .80), r1*.58, dep-1)
for s in (-1, 1): grow((s*1.9, -.2, 6.7), (s*.55, .0, .85), 1.9, .30, 4)
tubes('Antl', AN, 'bark', None, 10); stamp('Blos', npa([(-.5, 0, 0), (0, .8, .18), (.5, 0, 0), (0, -.8, .18)]), [(0, 1, 3), (1, 2, 3)], npa(BL), 'blos', None, False)
# ---- village on the hill back: half-timbered huts, stairs, lantern strings, tiny people
def hut(x, y, z, rz, s, rf, tall=1.):
    e = empty('Hut', (x, y, z), (0, 0, rz)); e.scale = (s,)*3; H = 1.5*tall; bx('plaster', [(0, 0, H/2-.4, .92, .82, H/2+.4)], e); W = [(sx*.94, sy*.84, H/2-.3, .07, .07, H/2+.3) for sx in (-1, 1) for sy in (-1, 1)]+[(0, -.85, z_, .95, .035, .05) for z_ in (.05, H*.5, H-.05)]+[(sx*.95, 0, z_, .035, .84, .05) for sx in (-1, 1) for z_ in (.05, H*.5, H-.05)]+[(x_, -.86, H/2, .04, .03, H/2) for x_ in (-.32, .32)]; bx('wood', W, e); mesh('Gb', [(-.95, sy*.83, H) if i == 0 else (.95, sy*.83, H) if i == 1 else (0, sy*.83, H+1.25) for sy in (-1, 1) for i in range(3)], [(0, 1, 2), (3, 5, 4)], 'plaster', e, False); X = []; a = np.arctan2(1.25, .95)
    for s_ in (-1, 1):
        d = npa([s_*cos(a), 0, -sin(a)]); nr = npa([s_*sin(a), 0, cos(a)])
        for i in range(12):
            for j in range(15): X.append(np.column_stack([d*.115, npa([0, .082, 0]), nr*.022, npa([0, -1.08+.155*(j+.5*(i % 2)), H+1.33])+d*(.08+i*.155+q.uniform(-.01, .01))+nr*(.05+.03*sin(i*.6))]))
    bm(rf, X, e); bx('wood', [(0, 0, H+1.36, .07, 1.12, .05)], e); wn = [(-.60, H*.72, .16, .20), (.60, H*.72, .16, .20), (-.60, .42, .16, .20), (.60, .42, .16, .20), (0, H+.45, .17, .20)]; bx('win', [(x_, -.865, z_, w, .012, h) for x_, z_, w, h in wn], e); bx('wood', [(x_, -.885, z_, .014, .012, h) for x_, z_, w, h in wn]+[(x_, -.885, z_, w, .012, .014) for x_, z_, w, h in wn]+[(0, -.87, .38, .20, .03, .42)], e); bx('win', [(.95, y_, z_, .02, .15, .18) for y_ in (-.4, .4) for z_ in (.45, H*.72)]+[(-.95, y_, z_, .02, .15, .18) for y_ in (-.4, .4) for z_ in (.45, H*.72)], e); bx('plaster', [(.45, .3, H+1.05, .13, .13, .5)], e); return e
HT = []
for i, (x, y, s, t_) in enumerate(((-2.9, 4.9, .62, 1.), (-1.1, 5.4, .66, 1.3), (1.2, 5.1, .64, 1.), (3.1, 4.7, .60, 1.2), (-4.4, 5.6, .55, 1.1), (4.7, 5.6, .55, 1.), (-2.2, 6.9, .66, 1.2), (.2, 7.2, .78, 1.7), (2.5, 6.9, .66, 1.1), (-3.8, 7.8, .58, 1.), (4.1, 7.9, .58, 1.3), (-1.2, 8.9, .62, 1.2), (1.6, 9.0, .62, 1.))):
    h = drop(x, y)
    if h: hut(x, y, h[0].z-.12, q.uniform(-16, 16)-x*3, s, 'rf%d' % (i % 4), t_); HT.append(npa([x, y-.6*s, h[0].z+1.9*s])); i % 2 == 0 and point('Hl', (x, y-1.3*s, h[0].z+.5), 9, (1, .55, .2), .2)
ST = []; LS = []
for a, b in ((0, 1), (1, 2), (2, 3), (0, 6), (6, 7), (7, 8), (8, 3), (4, 9), (5, 10)):
    A, B_ = HT[a], HT[b]; t = np.linspace(0, 1, 24); c_ = A+(B_-A)*t[:, None]-npa([0, 0, 1])*(t*(1-t)*4*.35)[:, None]; ST.append((c_, .010)); [LS.append(c_[k_]-npa([0, 0, .10])) for k_ in (4, 8, 12, 16, 20)]
tubes('Str', ST, 'bark', None, 5); lv_, lf_ = lathe([(-cos(t_), max(0, sin(t_))) for t_ in np.linspace(0, pi, 11)], 24); stamp('Lan', npa(lv_), lf_, npa([np.column_stack([np.diag([.055, .055, .07]), p]) for p in LS]), 'lant')
# wooden stairs from the shoulder down to the arm, watch platform on the head with a flag
SR = []
for x0, y0, x1, y1, n in ((-3.6, 4.0, -5.7, .4, 30), (-5.7, .4, -4.3, -2.6, 22)):
    for i in range(n):
        t = i/(n-1); x, y = x0+(x1-x0)*t, y0+(y1-y0)*t; h = drop(x, y)
        if h: SR.append((x, y, h[0].z+.05, .30, .075, .03)); i % 4 == 0 and SR.append((x+.30, y, h[0].z+.3, .022, .022, .3))
bx('wood', SR); h = drop(0, -.3); PZ = h[0].z; rbox('Plt', (1.1, .9, .06), 'wood', None, (0, -.3, PZ+.55), .02); bx('wood', [(sx*.95, -.3+sy*.75, PZ+.2, .05, .05, .55) for sx in (-1, 1) for sy in (-1, 1)]+[(x, -1.15, PZ+.85, .02, .02, .26) for x in np.linspace(-1.05, 1.05, 9)]+[(0, -1.15, PZ+1.1, 1.08, .025, .025)]); tubes('Flg', [([(.85, .3, PZ+.5), (.85, .3, PZ+2.7)], .03)], 'wood', None, 8); drape('Fl', lambda u, v: (.85+1.0*u, .3+.09*sin(u*7+v), PZ+2.65-.55*v*(1-.35*u)-.10*u), 24, 8, 'c3', None, .01)
def mini(x, y, z, rz, top_, pants, s=.10, seed=1, hd='h0', **kw):
    G = empty('Mini', (x, y, z), (0, 0, rz)); G.scale = (s,)*3; P = Person(G, dict(top=top_, pants=pants, hand='s0', skin='s0', boot='shoe', sole='gumsole', sleeve=top_, fore=kw.pop('fore', 's0')), hip=kw.pop('hip', (0, 0, 2.05)), seed=seed, step=kw.pop('st', .08), clamp=True, **kw); eyes(P.HB, 'iris', h=.16, tilt=0, brow_tilt=-.1); mouth(P.HB, w=.08, t=.05, bend=0); hd and spiky(P.HB, hd, seed=seed, n=90); return P
mini(-.35, -.55, PZ+.61, 10, 'c4', 'c1', .15, 2, hands=((-1.6, -.6, 3.9), (1.4, -.8, 2.6))); mini(.45, -.4, PZ+.61, -20, 'c0', 'c2', .14, 3, hands=((-1.5, -.4, 1.8), (1.5, -.9, 4.6)))
for i, (x, y) in enumerate(((-5.6, .2), (-4.6, -2.2), (-2.0, 4.0), (2.1, 4.1), (.3, 4.2))): h = drop(x, y); h and mini(x, y, h[0].z+.02, q.uniform(-60, 60), 'c%d' % (i % 5), 'c1', .13, 10+i, hands=((-1.6, -.6, 1.9), (1.6, -.6, 2.4)))
# ---- lake, reeds, lilies, shore rocks, misty pine hills and moon glow
k = pbr('water', (.004, .018, .020), .035, 0, .9); n1 = k.n('Mapping'); n1.inputs['Scale'].default_value = (.5, 2.2, 1); k.l(k.coord(), n1.inputs[0]); k.l(k.bump(k.noise(1.4, 5, n1.outputs[0], .5), .16, .06, k.bump(k.noise(9, 4, n1.outputs[0]), .05, .02)), k.b.inputs['Normal']); mesh('Lake', [(-80, -40, 0), (80, -40, 0), (80, 90, 0), (-80, 90, 0)], [(0, 1, 2, 3)], 'water', None, False)
rp = []; [rp.append(([(x, y, -.1), (x+.05, y-.02, L*.5), (x+q.uniform(-.25, .25), y-.05, L)], npa([.022, .018, .003]))) for x, y, L in [(s_*q.uniform(3.6, 8.6), q.uniform(-10.5, -5.5), q.uniform(.7, 2.1)) for _ in range(300) for s_ in (q.choice((-1, 1)),)]]; tubes('Reeds', rp, 'reed', None, 5); tubes('Cat', [([npa(a[2])-npa([0, 0, .32]), npa(a[2])-npa([0, 0, .05])], .055) for a, b in rp[::7]], 'bark', None, 8)
LP = [(q.uniform(-6, 6), q.uniform(-11.5, -5.6), q.uniform(.16, .38), q.uniform(0, 6.3)) for _ in range(70)]; LP = [a for a in LP if not (abs(a[0]-float(q_('BX', 1.1))) < 1.7 and abs(a[1]+8.2) < 1.3)]; ld = [(0, 0, 0)]+[(cos(a), sin(a), .02*sin(a*5)) for a in np.linspace(.25, 6.03, 26)]; stamp('Lily', npa(ld), [(0, i, i+1) for i in range(1, 26)], npa([[[r_*cos(a), -r_*sin(a), 0, x], [r_*sin(a), r_*cos(a), 0, y], [0, 0, 1, .02]] for x, y, r_, a in LP]), 'fern'); petal_mat('lots', (1., .78, .88), (.80, .16, .42), back=.4); emit('lotc', (1., .72, .22), 1.2); LOT = bloom('Lotus', [(v_, f_, 'lots') for n_, L_, w_, c_ in ((11, .30, .085, .35), (10, .27, .080, .85), (8, .22, .070, 1.6), (6, .15, .050, 2.6)) for v_, f_ in (petalmesh(n_, L_, w_, c_, 0., 1, .3*c_),)]+[(*domemesh(.045, .05), 'lotc')]); [put(LOT, (x, y, .05), (.05*sin(a), -.18, 1), 1.0+.25*sin(a*3), a) for x, y, r_, a in LP[::6]]
def pines(y, n, x0, h0, h1, zf, seed):
    r = rnd(seed); X = []; TR = []
    for i in range(n):
        x = r.uniform(-x0, x0); H_ = r.uniform(h0, h1); z = zf(x)
        TR.append(([(x, y, z-.5), (x, y, z+H_)], npa([.10, .008])*H_/5))
        for j in range(16):
            t = j/16; zz = z+H_*(.14+.84*t); R1 = H_*.23*(1-t)**.72+.06
            for m_ in range(9): a = 2*pi*m_/9+j*.7+r.uniform(-.2, .2); d = npa([cos(a), sin(a), -.42]); X.append(np.column_stack([npa([-sin(a), cos(a), 0])*R1*.42, d*R1, npa([0, 0, R1*.3]), npa([x, y+r.uniform(-1, 1)*0, zz])]))
    stamp('Pine', npa([(0, 0, 0), (-.5, .55, .0), (0, 1.05, -.12), (.5, .55, .0), (0, .5, .22)]), [(0, 4, 1), (1, 4, 2), (2, 4, 3), (3, 4, 0)], npa(X), 'pine', None, False); tubes('PT', TR, 'pine', None, 6)
def ridge(y, base, amp, seed, m_): xs = np.linspace(-60, 60, 400); P_ = np.stack([xs, xs*0+seed*7, xs*0], -1).astype('f4'); h = base+amp*(fnoise(P_, .07, seed, 5)+.35*np.abs(xs)/30); mesh('Ridge', [(x, y, z) for x, z in zip(xs, h)]+[(x, y-3, -2) for x in xs], [(i, i+1, 401+i, 400+i) for i in range(399)], m_); return lambda x: float(np.interp(x, xs, h))
leafy('hill', (.012, .045, .026), (.02, .06, .035)); k = pbr('mist', (0, 0, 0), 1); sx = k.n('SeparateXYZ'); k.l(k.coord(), sx.inputs[0]); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (.05, 1, .22); k.l(k.co, mp.inputs[0]); mn = k.noise(1., 9, mp.outputs[0], .62); oi = k.n('ObjectInfo'); al = k.math('MULTIPLY', k.math('MULTIPLY', k.ramp(mn, .36, .72), k.math('MULTIPLY', k.ramp(sx.outputs[2], 0, 2.2), k.ramp(sx.outputs[2], 9, 2.5))), .62); k.l(al, k.b.inputs['Alpha']); k.b.inputs['Emission Color'].default_value = (.16, .42, .42, 1); k.b.inputs['Emission Strength'].default_value = 1.; [setattr(mesh('Mist', [(-60, y_, 0), (60, y_, 0), (60, y_, 10), (-60, y_, 10)], [(0, 1, 2, 3)], 'mist', None, False), 'location', (y_*.7, 0, z_)) for y_, z_ in ((12.5, .2), (22, 3.), (34, 7.5), (45, 12.), (59, 18.))]; pines(13, 46, 24, 4., 8., ridge(14, .6, 2.6, 2, 'hill'), 1); pines(24, 60, 34, 5, 9., ridge(25, 4., 4.5, 3, 'hill'), 2); pines(36, 70, 44, 6., 10., ridge(37, 8.5, 6., 4, 'hill'), 3); pines(47, 170, 52, 3.5, 7., ridge(48, 13, 8., 5, 'hill'), 5); pines(61, 260, 62, 3., 6., ridge(62, 19, 11, 6, 'hill'), 6)
k = pbr('sky', (0, 0, 0), 1.); s_ = k.n('SeparateXYZ'); k.l(k.coord(), s_.inputs[0]); mx_ = k.math('SUBTRACT', s_.outputs[0], 9.); mz_ = k.math('SUBTRACT', s_.outputs[2], 48.); rd = k.math('SQRT', k.math('ADD', k.math('POWER', mx_, 2.), k.math('POWER', mz_, 2.))); c = k.mix(k.ramp(s_.outputs[2], 8, 46), (.040, .20, .235), (.004, .014, .050)); c = k.mix(k.math('MULTIPLY', k.ramp(rd, 34, 0), .35), c, (.42, .62, .48)); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (.02, 1, .075); k.l(k.co, mp.inputs[0]); c = k.mix(k.math('MULTIPLY', k.ramp(k.noise(1., 9, mp.outputs[0], .6), .5, .72), .55), c, (.16, .34, .34)); k.l(c, k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = 1.; mesh('Sky', [(-150, 95, -10), (150, 95, -10), (150, 95, 140), (-150, 95, 140)], [(0, 1, 2, 3)], 'sky', None, False)
emit('star', (.85, 1., .95), 5.); SZ = [(q.uniform(-60, 60), q.uniform(26, 90), .05*q.paretovariate(2.2)) for _ in range(900)]; STR = [np.column_stack([np.eye(3)*min(r_*.62, .085), (x, 93, z)]) for x, z, r_ in SZ]; GL = sorted(SZ, key=lambda a: -a[2])[:70]; stamp('Glint', npa([(cos(a)*r1, -.05, sin(a)*r1) for a, r1 in zip(np.linspace(0, 2*pi, 8, endpoint=False), (1, .045)*4)]+[(0, -.05, 0)]), [(i, (i+1) % 8, 8) for i in range(8)], npa([np.column_stack([np.eye(3)*min(1.15, r_*3.6), (x, 93, z)]) for x, z, r_ in GL]), 'star', None, False)
# ---- the boat: kid with a big brass bell, lantern on a pole
BT = empty('Boat', (float(q_('BX', 1.1)), -8.2, .0), (0, 2, 16)); hull = lambda u, v: (lambda L, w: (1.55*L, w*cos((v-.5)*pi*1.0+pi/2)*-1., .50-.52*sin(v*pi)*(1-abs(L)**3*.55)+.34*abs(L)**3))(u*2-1, .55*(1-abs(u*2-1)**2.6)**.6+.02); drape('Hull', hull, 60, 18, 'wood', BT, .05); [tubes('Rail', [([npa(hull(u, v_))+npa([0, 0, .02]) for u in np.linspace(0, 1, 50)], .042)], 'bark', BT, 8) for v_ in (0, 1)]; [tubes('Plk', [([npa(hull(u, v_))*npa([1.0, 1.03, 1]) for u in np.linspace(.02, .98, 40)], .010)], 'bark', BT, 5) for v_ in (.12, .24, .36, .64, .76, .88)]; rbox('Bnc', (.13, .46, .03), 'wood', BT, (-.55, 0, .30), .01); rbox('Bnc', (.13, .46, .03), 'wood', BT, (.62, 0, .30), .01)
K = mini(0, 0, 0, 0, 'c0', 'c1', .27, 5, st=PS*.8, fore='c0', head=(-24, 0, 0), hands=((-.9, -1.25, 4.0), (1.55, -.6, 4.1)), hip=(0, 0, 2.05)); K.r.parent = BT; K.r.location = (-.05, 0, .06); K.r.rotation_euler = (0, 0, D(158)); rim(1.03, .53, -.93, .06, 'c2', K.C); sculpt('Scf', lambda p: np.abs(np.hypot(p[..., 0]*.9, p[..., 1])-.55)-.13+np.maximum(np.abs(p[..., 2]-1.05)-.13, 0), (-.9, -.8, .8), (.9, .8, 1.3), .03, 'c3', K.C); rbox('BpK', (.62, .28, .70), 'c3', K.C, (0, .80, .05), .20)
tubes('Fr', [([(.36, 0, .3), (.36, 0, 2.42), (1.28, 0, 2.42), (1.28, 0, .45)], .045)], 'wood', BT, 8); bl, bf = lathe([(0, .30), (.02, .345), (.06, .32), (.20, .255), (.42, .215), (.52, .15), (.56, 0)], 40); mesh('Bell', bl, bf, 'gold', BT).location = (.80, 0, 1.76); point('BellL', BT.matrix_world@V((.4, -1.6, 2.3)), 30, (1, .85, .6), .25); rp_ = npa(rot('Z', 158)@npa([1.55, -.6, 4.1])*.27)+npa([-.05, 0, .06]); tubes('Rope', [([(.87, .02, 1.60), (.70, -.05, 1.35), tuple(rp_)], .016)], 'plaster', BT, 6); tubes('Clp', [([(.80, 0, 2.2), (.86, .02, 1.62)], .02)], 'gold', BT, 7); sculpt('Cl', lambda p: ell(p, (0, 0, 0), (.075,)*3), (-.1,)*3, (.1,)*3, .012, 'gold', BT).location = (.87, .02, 1.60); [tubes('Wv', [([(.80+r_*cos(a), 0, 1.92+r_*sin(a)) for a in np.linspace(s_-.5, s_+.5, 16)], .012*np.sin(np.linspace(.1, pi-.1, 16)))], 'lant', BT, 6) for r_ in (.55, .72, .89) for s_ in (0, pi)]
tubes('Lp', [([(-1.30, 0, .5), (-1.42, 0, 1.9), (-1.72, 0, 2.05)], .03)], 'wood', BT, 8); stamp('Lnt', npa(lv_), lf_, npa([np.column_stack([np.diag([.15, .15, .19]), (-1.72, 0, 1.78)])]), 'lant', BT); tubes('LnR', [([(-1.72+.155*sin(t_)*cos(a), .155*sin(t_)*sin(a), 1.78+.20*cos(t_)) for t_ in np.linspace(.25, pi-.25, 14)], .009) for a in np.linspace(0, 2*pi, 8, endpoint=False)]+[([(-1.72, 0, 1.96), (-1.72, 0, 2.06)], .014)], 'bark', BT, 6); [tubes('LnC', [([(-1.72+r_*cos(a), r_*sin(a), z_) for a in np.linspace(0, 2*pi, 30)], .014)], 'gold', BT, 6) for r_, z_ in ((.07, 1.97), (.07, 1.59), (.155, 1.78))]; point('LanB', BT.matrix_world@V((-1.72, -.35, 1.75)), 45, (1, .52, .18), .12); point('LanB2', (float(q_('BX', 1.1))-.4, -9.6, 1.9), 22, (1, .62, .3), .3)
FY_ = [npa([q.uniform(-7, 7), q.uniform(-10, 4), q.uniform(.4, 6.2)]) for _ in range(150)]; stamp('Star', npa(lv_), lf_, npa(STR), 'star'); stamp('Fly', npa(lv_), lf_, npa([np.column_stack([np.eye(3)*q.uniform(.012, .030), p]) for p in FY_]), 'fly')
emit('titl', (1., .90, .66), 1.5); text('5 MORE MINUTES', float(q_('TS', 7.4)), 'titl', (float(q_('TX', 0)), 70, float(q_('TZ', 33.4))), font='impact.ttf', depth=.1, spacing=1.06)
k = N('bub'); lw = k.n('LayerWeight'); lw.inputs[0].default_value = .35; f_ = k.ramp(lw.outputs['Facing'], .25, 1.); em = k.n('Emission'); k.l(k.mix(k.ramp(k.noise(1.4, 4), .4, .62), (.35, .95, 1.), (1., .55, .85)), em.inputs[0]); em.inputs[1].default_value = .7; tr_ = k.n('BsdfTransparent'); mx = k.n('MixShader'); k.l(k.math('ADD', k.math('MULTIPLY', f_, .72), .05), mx.inputs[0]); k.l(tr_.outputs[0], mx.inputs[1]); k.l(em.outputs[0], mx.inputs[2]); gl = k.n('BsdfGlossy'); gl.inputs['Roughness'].default_value = .04; m2 = k.n('MixShader'); m2.inputs[0].default_value = .10; k.l(mx.outputs[0], m2.inputs[1]); k.l(gl.outputs[0], m2.inputs[2]); k.l(m2.outputs[0], k.out.inputs[0]); M['bub'] = k.m
bpos = npa([.95, -5.05, 3.05]); sculpt('Bub', lambda p: su(ell(p, (0, 0, 0), (.92, .92, .86)), path(p, [((-.25, .55, .35), .22), ((-.36, 1.05, .52), .10)], .1), .22), (-1.1, -1.1, -1.1), (1.1, 1.4, 1.1), .05, 'bub').location = tuple(bpos); emit('glint', (1, 1, 1), 6.); stamp('Gli', npa(lv_), lf_, npa([np.column_stack([np.diag([.10, .03, .16]), bpos+npa([-.42, -.72, .42])]), np.column_stack([np.diag([.045, .03, .05]), bpos+npa([-.55, -.70, .12])])]), 'glint')
# ---- light: cool dusk, moon from behind, warm village glow
world((.10, .26, .30), .32); lamp('Moon', (10, 22, 26), (0, 3, 6), 5, 9500, (.62, 1., .86)); lamp('MoonL', (-15, 10, 16), (0, 1, 5), 5, 3000, (.35, .80, 1)); lamp('Key', (-9, -16, 15), (0, -1, 5), 4., 2300, (.92, 1, .82)); lamp('Face', (5, -13, 5), (0, -3, 4), 3, 900, (1, .82, .60)); point('Vil', (0, 4.6, 12), 80, (1, .55, .22), .8)
for o in bpy.data.objects:
    if o.type == 'LIGHT': o.visible_camera = False; o.visible_glossy = False
if q_('DBG'):
    camera((.8, -31., 5.2), (0, 0, 5.9), 53); bpy.context.view_layer.update(); c_ = bpy.context.scene.camera; fr = [c_.matrix_world@v_ for v_ in c_.data.view_frame(scene=bpy.context.scene)]
    for u, v_ in ((.139, .423), (.150, .423), (.165, .42)): P_ = fr[2]+(fr[1]-fr[2])*0+(fr[3]-fr[2])*0; tl, tr__, bl_ = fr[3], fr[0], fr[2]; P_ = tl+(tr__-tl)*u+(bl_-tl)*v_; o_ = c_.matrix_world.translation; h_ = bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(), o_, (P_-o_).normalized()); print('ATHIT', h_[4] and h_[4].name, h_[1])
camera((float(q_('CX', .8)), -31., float(q_('CZ', 5.2))), (0, 0, float(q_('AZ', 5.9))), float(q_('LENS', 53)), fstop=11, focus=(0, -4, 4)); shoot(bounces=6)
