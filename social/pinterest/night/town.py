"""IN THIS TOWN there is a town: a kid kneels over a model of his own town, and a giant copy of him kneels over ours. True recursion by instances."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1]); q_ = os.environ.get
for f_ in ('kit.py', 'folk.py', 'gothkit.py', 'getaway_station.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(77); FS = float(q_('FS', .05)); PS = float(q_('PS', .05)); DN = float(q_('DN', .5)); K_ = .2; BASE = 3.; H0 = BASE*K_
# ---- materials
def island(name, a, b, r=.6, bumpy=.3, dirt=.6, sc=6.):
    k = pbr(name, a, r, 0, .35); g = k.n('NewGeometry'); f = k.noise(sc, 8, rough=.72); c = k.mix(k.ramp(g.outputs['Random Per Island'], 0, 1), a, b); c = k.mix(k.math('MULTIPLY', k.ramp(f, .52, .74), .5), c, tuple(x*.5 for x in a)); c = k.mix(k.math('MULTIPLY', cavity(k, .16, .40, .95), dirt), c, tuple(x*.20 for x in a)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(f, bumpy, .02), k.b.inputs['Normal']); return k
for i, (a, b) in enumerate((((.82, .20, .055), (.60, .10, .035)), ((.86, .34, .07), (.66, .19, .04)), ((.52, .075, .06), (.34, .04, .045)), ((.10, .30, .36), (.05, .17, .24)))): island('rf%d' % i, a, b, .55)
def plaster(name, c):
    k = pbr(name, c, .85, 0, .25); a = k.noise(1.6, 9, rough=.68); f = k.noise(16, 7, rough=.7); s = k.n('SeparateXYZ'); k.l(k.coord(), s.inputs[0]); cc = k.mix(k.math('MULTIPLY', k.ramp(a, .38, .70), .45), c, tuple(x*.62 for x in c)); cc = k.mix(k.math('MULTIPLY', k.ramp(k.math('ADD', s.outputs[2], k.math('MULTIPLY', a, .9)), .95, .25), .55), cc, (.23, .19, .13)); cc = k.mix(k.math('MULTIPLY', cavity(k, .28, .40, .95), .6), cc, tuple(x*.28 for x in c)); k.l(cc, k.b.inputs['Base Color']); k.l(k.bump(f, .25, .015, k.bump(a, .3, .05)), k.b.inputs['Normal'])
WL = ((.88, .74, .50), (.86, .48, .27), (.42, .62, .60), (.84, .62, .24), (.80, .40, .38), (.62, .70, .44), (.90, .84, .72), (.42, .50, .68))
for i, c in enumerate(WL): plaster('wl%d' % i, c)
def woodm(name, a, b, sc=(1, 9, 9)): k = pbr(name, a, .6, 0, .4); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = sc; k.l(k.coord(), mp.inputs[0]); wn = k.noise(2., 9, mp.outputs[0], .7); g = k.n('NewGeometry'); c = k.mix(k.ramp(wn, .3, .7), a, b); c = k.mix(k.math('MULTIPLY', k.ramp(g.outputs['Random Per Island'], 0, 1), .4), c, b); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(wn, .5, .02), k.b.inputs['Normal'])
woodm('beam', (.20, .095, .045), (.07, .030, .016), (6, 6, 6)); woodm('oak', (.36, .19, .085), (.16, .075, .032))
for i, c in enumerate(((.05, .24, .26), (.50, .05, .035), (.12, .26, .08), (.10, .15, .34))): island('sh%d' % i, c, tuple(x*.75 for x in c), .5)
island('cob', (.44, .38, .32), (.24, .215, .20), .8, .4, .8); island('wallst', (.60, .50, .37), (.38, .31, .235), .85, .5, .8); island('slab', (.58, .52, .43), (.46, .40, .33), .8); pbr('joint', (.10, .080, .062), .95); island('brick', (.46, .14, .08), (.60, .24, .14), .8)
island('navy', (.012, .045, .085), (.010, .036, .07), .5); metal('gold', (1., .62, .20), scale=2.4, r=.30); metal('irn', (.10, .10, .11), scale=3, r=.45); pbr('glassw', (.05, .10, .14), .05, 0, 1., coat=1.); emit('win', (1., .56, .18), 2.6); emit('lampg', (1., .66, .28), 7.); pbr('whitep', (.86, .82, .74), .6)
for n_, a, b in (('leafo', (.86, .24, .02), (.95, .52, .05)), ('leafg', (.09, .26, .035), (.28, .44, .07)), ('leafr', (.62, .05, .03), (.90, .22, .03)), ('flwr', (.88, .10, .18), (1., .62, .72)), ('flwy', (.98, .70, .06), (.98, .88, .45)), ('grs', (.10, .27, .03), (.32, .42, .06))): k = pbr(n_, a, .6, 0, .3, sheen=.2); g = k.n('NewGeometry'); k.l(k.mix(k.ramp(g.outputs['Random Per Island'], 0, 1), a, b), k.b.inputs['Base Color'])
for i, c in enumerate(((.88, .56, .06), (.06, .10, .26), (.80, .75, .64), (.62, .05, .045), (.06, .36, .36), (.86, .30, .05), (.36, .12, .40), (.16, .34, .10))): cloth('c%d' % i, c, tuple(x*.55 for x in c), weave=62, sheen=.15)
for i, c in enumerate(((.74, .47, .33), (.36, .19, .11), (.85, .62, .48))): skinmat('s%d' % i, c)
for i, (a, b) in enumerate((((.055, .022, .010), (.30, .13, .05)), ((.012, .010, .014), (.09, .07, .09)), ((.60, .55, .50), (.9, .88, .85)))): hairmat('h%d' % i, a, b, .4)
facemats((.10, .34, .30)); pbr('shoe', (.10, .06, .04), .5); pbr('gumsole', (.80, .74, .64), .6); pbr('cheek', (.86, .34, .26), .7); pbr('lip', (.34, .06, .05), .6); pbr('str', (.05, .035, .03), .8)
cu_ = ([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
def knit(name, c, su_=17., sv_=20., fuzz=.5):
    """stockinette: rows of V stitches, u runs round the body, v runs down"""
    k = pbr(name, c, .85, 0, .2, sheen=.12); s = k.n('SeparateXYZ'); k.l(k.coord(), s.inputs[0]); u = k.math('MULTIPLY', k.math('ADD', s.outputs[0], s.outputs[1]), su_); w = k.math('PINGPONG', u, .5); v = k.math('ADD', k.math('MULTIPLY', s.outputs[2], sv_), k.math('MULTIPLY', w, 1.5)); a = k.math('POWER', k.math('ABSOLUTE', k.math('SINE', k.math('MULTIPLY', w, 2*pi))), .6); b = k.math('POWER', k.math('ABSOLUTE', k.math('SINE', k.math('MULTIPLY', v, pi))), .6); h = k.math('MULTIPLY', a, b); f = k.noise(90, 5, rough=.8); g = k.noise(3, 7, rough=.7)
    cc = k.mix(k.ramp(h, .12, .62), tuple(x*.30 for x in c), c); cc = k.mix(k.math('MULTIPLY', k.ramp(g, .4, .7), .35), cc, tuple(min(1, x*.62) for x in c)); cc = k.mix(k.math('MULTIPLY', k.ramp(f, .55, .8), .30), cc, tuple(min(1, x*1.5+.06) for x in c)); k.l(cc, k.b.inputs['Base Color']); k.l(k.bump(f, .25, .01, k.bump(h, .9, .035)), k.b.inputs['Normal']); return k
knit('kny', (.86, .52, .05)); knit('knr', (.66, .045, .035)); knit('knw', (.82, .76, .64))
def bm(m, X, par=None): X and stamp('Bm', npa(cu_[0]), npa(cu_[1]), npa(X), m, par, False)
def bx(m, L, par=None): bm(m, [npa([[a, 0, 0, x], [0, b, 0, y], [0, 0, c, z]]) for x, y, z, a, b, c in L], par)
def gather(name, fn):
    """run fn and move everything it built into one collection, used only by instances"""
    a = set(bpy.data.objects); fn(); bpy.context.view_layer.update(); c = bpy.data.collections.new(name)
    for o in set(bpy.data.objects)-a:
        [u.objects.unlink(o) for u in list(o.users_collection)]; c.objects.link(o)
    return c
def inst(c, loc=(0, 0, 0), rz=0, s=1., name='I'): e = bpy.data.objects.new(name, None); COL.objects.link(e); e.instance_type = 'COLLECTION'; e.instance_collection = c; e.location = loc; e.rotation_euler = (0, 0, D(rz)); e.scale = (s,)*3; return e
# rounded cobble / block, used thousands of times
def pebble(n=8): a = np.linspace(0, 2*pi, n, endpoint=False)+pi/n; v = [(cos(t)*r, sin(t)*r, z) for r, z in ((1., -.5), (1., .35), (.80, .85)) for t in a]+[(0, 0, 1.)]; return npa(v), [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n) for j in range(2) for i in range(n)]+[(j*n+i, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(2) for i in range(n)]+[(2*n+i, 2*n+(i+1) % n, 3*n) for i in range(n)]
def blockm(b=.10): v = []; [v.append((x*(1-(b if d else 0)), y*(1-(b*1. if d else 0)), z)) for d, z in ((0, -1), (0, 1-b*1.5), (1, 1)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; return npa(v), [(j*4+i, j*4+(i+1) % 4, (j+1)*4+(i+1) % 4, (j+1)*4+i) for j in range(2) for i in range(4)]+[(8, 9, 10, 11)]
PV, PF_ = pebble(); BV, BF = blockm()
# ---- tall timber houses: jettied storeys, tiles, dormers, flower boxes. Gable looks to -y
def house(seed, w=1.18, d=1.25, st=3, sh=1.62, rise=2.0, wall=0, roof=0, sht=0, shop=False):
    g = rnd(seed); T, P1, W1, G1, S1, FL, FL2, BR = [], [], [], [], [], [], [], []; z = 0
    def win(x, y, z_, ww, hh, lit, side=0, box_=True):
        L = lambda a, b, c, ha, hb, hc: (x+a, y-b, z_+c, ha, hb, hc) if side == 0 else (x+side*b, y+a, z_+c, hb, ha, hc)
        (W1 if lit else G1).append(L(0, .02, 0, ww, .012, hh)); [T.append(L(sx*ww, .035, 0, .032, .03, hh+.03)) for sx in (-1, 1)]; [T.append(L(0, .035, sz*hh, ww+.05, .035, .032)) for sz in (-1, 1)]; T.append(L(0, .035, 0, .014, .018, hh)); [T.append(L(0, .035, c, ww, .018, .012)) for c in (-hh*.33, hh*.33)]
        for sx in (-1, 1): S1.append(L(sx*(ww+.155), .03, 0, .115, .016, hh+.02)); [S1.append(L(sx*(ww+.155), .05, -hh+.07+.085*i, .092, .010, .022)) for i in range(int(2*hh/.085))]
        if box_:
            T.append(L(0, .13, -hh-.11, ww+.06, .085, .06))
            for _ in range(34): e = Euler([g.uniform(0, 6) for _ in range(3)]).to_matrix(); a, b, c = g.uniform(-ww, ww), .13+g.uniform(-.09, .11), -hh-.02+g.uniform(-.07, .12); p = npa(L(a, b, c, 0, 0, 0)[:3]); (FL if g.random() < .55 else FL2).append(np.column_stack([npa(e)*.055, p]))
    for i in range(st):
        j = .09*i; w1, d1 = w+j*.55, d+j; h = sh*(1.05 if i == 0 else .96); P1.append((0, 0, z+h/2, w1-.02, d1-.02, h/2)); y0 = -d1
        [T.append((sx*w1*.985, sy*d1*.985, z+h/2, .062, .062, h/2)) for sx in (-1, 1) for sy in (-1, 1)]; T.append((0, y0, z+h-.05, w1+.05, .06, .065)); T.append((0, y0, z+.05, w1+.03, .045, .055)); [T.append((sx*w1, 0, z+h-.05, .06, d1+.03, .065)) for sx in (-1, 1)]; [T.append((sx*w1, 0, z+.05, .045, d1, .05)) for sx in (-1, 1)]
        if i:
            [T.append((x, y0-.02, z-.06, .045, .11, .055)) for x in np.linspace(-w1+.1, w1-.1, 7)]; zc = z+h*.52
            for x in (-.56*w1, .56*w1): win(x, y0, zc, .20, .34, g.random() < .7)
            T.append((0, y0, z+h/2, .045, .035, h/2)); T.append((0, y0, zc-.52, w1, .032, .035))
            for sx in (-1, 1):
                for x0 in (.30, .82): a = .62; BR.append(npa([[cos(a)*.035, 0, sin(a)*.25*sx, sx*x0*w1*1.0], [0, .030, 0, y0], [-sin(a)*.035*sx, 0, cos(a)*.25, z+.24]]))
            for sx in (-1, 1):
                for y in (-.5*d1, .5*d1): win(sx*w1, y, zc, .19, .32, g.random() < .6, sx, False)
                T.append((sx*w1, 0, z+h/2, .035, .045, h/2))
        else:
            for sx in (-1, 1): win(sx*w1, .35, z+.85, .22, .34, g.random() < .7, sx)
            xd = -.42*w1; T += [(xd+sx*.33, y0, .62, .05, .06, .64) for sx in (-1, 1)]+[(xd, y0, 1.26, .38, .06, .055)]; S1.append((xd, y0-.02, .62, .28, .03, .60)); [T.append((xd+dx, y0-.055, .62, .008, .01, .58)) for dx in (-.14, 0, .14)]; T.append((xd, y0-.16, .04, .40, .18, .06))
            if shop: W1.append((.44*w1, y0-.02, .72, .42, .012, .36)); T += [(.44*w1+dx, y0-.035, .72, .018, .02, .37) for dx in (-.42, -.14, .14, .42)]+[(.44*w1, y0-.035, .72+dz, .44, .02, .03) for dz in (-.37, .37)]+[(.44*w1, y0-.10, .30, .46, .10, .04)]
            else: win(.48*w1, y0, .80, .22, .32, True)
        z += h
    H = z; e = None; w1, d1 = w+.05*st, d+.09*(st-1); bx('wl%d' % wall, P1); mesh('Gb', [(-w1, sy*d1, H) if i == 0 else (w1, sy*d1, H) if i == 1 else (0, sy*d1, H+rise) for sy in (-1, 1) for i in range(3)], [(0, 1, 2), (3, 5, 4)], 'wl%d' % wall, None, False); win(0, -d1, H+rise*.36, .20, .30, True); a = np.arctan2(rise, w1); T.append((0, -d1, H+rise*.80, .035, .035, rise*.16)); T.append((0, -d1, H+.10, w1*.95, .035, .04)); X, Y_ = [], []
    for s in (-1, 1):
        dv = npa([s*cos(a), 0, -sin(a)]); nr = npa([s*sin(a), 0, cos(a)]); SL = np.hypot(rise, w1)+.30; R0 = npa([0, 0, H+rise+.10]); n = int(SL/.145)
        BR += [np.column_stack([dv*SL/2, npa([0, .05, 0]), nr*.055, R0+dv*SL/2+npa([0, sy*(d1+.20), 0])-nr*.02]) for sy in (-1, 1)]; X.append(np.column_stack([dv*SL/2, npa([0, d1+.2, 0]), nr*.02, R0+dv*SL/2-nr*.035]))
        for i in range(n):
            sag = .035*sin(pi*i/n)
            for j in range(int((2*d1+.44)/.125)+1): y = -d1-.22+.125*(j+.5*(i % 2)); y = min(y, d1+.22); t = .16; X.append(np.column_stack([(dv*cos(t)+nr*sin(t)*.0-nr*.10)*.098, npa([0, .058, 0]), nr*.020, R0+dv*(.05+i*.145)+nr*(.02-sag+g.uniform(0, .014))+npa([0, y+g.uniform(-.006, .006), 0])]))
        # dormer
        if st > 2 and g.random() < .8:
            p = R0+dv*SL*.50; y = g.uniform(-.2, .4); bx('wl%d' % wall, [(p[0]*1.0-s*.05, y, p[2]+.14, .34, .27, .36)]); (W1 if g.random() < .7 else G1).append((p[0]+s*.30, y, p[2]+.20, .012, .14, .18)); T += [(p[0]+s*.31, y+dy, p[2]+.20, .02, .02, .20) for dy in (-.15, 0, .15)]+[(p[0]+s*.31, y, p[2]+.20+dz, .02, .17, .02) for dz in (-.19, .19)]
            for sy in (-1, 1):
                for i in range(4): 
                    for j in range(6): X.append(npa([[.075, 0, 0, p[0]-s*.42+s*.155*j], [0, .075*.8, sy*.012, y+sy*(.05+.095*i)], [0, -.075*.55*sy, .02, p[2]+.72-.065*i]]))
    [Y_.append((0, y, H+rise+.12, .06, .07, .045)) for y in np.arange(-d1-.15, d1+.2, .16)]; bm('rf%d' % roof, X); bx('rf%d' % roof, Y_)
    cx = g.choice((-1, 1))*w1*.45; cy = d1*g.uniform(.0, .5); bx('brick', [(cx+(-.13+.13*i)+(.04 if j % 2 else -.02), cy+dy, H+rise*.35+.075*j, .060, .075, .032) for j in range(17) for i in range(3) for dy in (-.13, 0, .13)]); bx('slab', [(cx, cy, H+rise*.35+1.30, .25, .25, .035)]); tubes('Cp', [([(cx+dx, cy, H+rise*.35+1.3), (cx+dx, cy, H+rise*.35+1.52)], .055) for dx in (-.10, .10)], 'rf0', None, 12)
    bx('beam', T); bm('beam', BR); bx('win', W1); G1 and bx('glassw', G1); bx('sh%d' % sht, S1); fq = (npa([(-.5, 0, 0), (0, .8, .2), (.5, 0, 0), (0, -.8, .2)]), [(0, 1, 3), (1, 2, 3)]); FL and stamp('Fl', *fq, npa(FL), 'leafg', None, False); FL2 and stamp('Fl', *fq, npa(FL2), 'flwr' if seed % 2 else 'flwy', None, False)
    if shop:
        sx = .44*w; aw = []; [aw.append((i, [(sx-.52+.13*i, -d-.03, 1.42), (sx-.52+.13*(i+1), -d-.03, 1.42), (sx-.52+.13*(i+1), -d-.52, 1.14), (sx-.52+.13*i, -d-.52, 1.14), (sx-.52+.13*i, -d-.53, 1.02), (sx-.52+.13*(i+1), -d-.53, 1.02)])) for i in range(8)]; [mesh('Aw', [p for i, v in aw if i % 2 == c for p in v], [(6*k_+a_, 6*k_+b_, 6*k_+c_, 6*k_+d_) for k_ in range(4) for a_, b_, c_, d_ in ((0, 1, 2, 3), (3, 2, 5, 4))], m_, None, False) for c, m_ in ((0, 'c3' if seed % 2 else 'c4'), (1, 'whitep'))]
        tubes('Sg', [([(-w-.02, -d-.05, 1.95), (-w-.02, -d-.62, 1.95)], .018), ([(-w-.02, -d-.05, 1.70), (-w-.02, -d-.45, 1.94)], .012)], 'irn', None, 6); sculpt('Sgn', lambda p: np.maximum(np.hypot(p[..., 1], p[..., 2])-.20, np.abs(p[..., 0])-.025), (-.06, -.25, -.25), (.06, .25, .25), .02, 'gold').location = (-w-.02, -d-.42, 1.70)
HS = []
for i, a in enumerate((dict(wall=0, roof=0, sht=0, st=3), dict(wall=1, roof=1, sht=0, st=3, shop=True), dict(wall=2, roof=0, sht=1, st=3, rise=2.3), dict(wall=3, roof=2, sht=3, st=3, shop=True), dict(wall=4, roof=1, sht=2, st=2, shop=True), dict(wall=5, roof=0, sht=1, st=2), dict(wall=6, roof=3, sht=3, st=3, rise=2.4), dict(wall=7, roof=1, sht=1, st=2), dict(wall=3, roof=0, sht=0, st=2, shop=True), dict(wall=6, roof=2, sht=0, st=4, rise=2.2))): HS.append(gather('H%d' % i, lambda: house(10+i, **a)))
def leafball(name, mat, seed, n=2600):
    def f():
        g = np.random.default_rng(seed); tubes('Tr', [(spline([(0, 0, 0, 1), (.05, .02, .6, 1), (-.02, 0, 1.2, 1), (0, 0, 1.9, 1)], 14)[:, :3], np.linspace(.11, .04, 14))]+[([(0, 0, .8), (.45*cos(a), .45*sin(a), 1.55)], npa([.045, .015])) for a in (.2, 1.9, 3.4, 5.)], 'beam', None, 9); C2 = g.normal(size=(12, 3))*npa([.32, .32, .27]); X = []
        for c_ in C2:
            for _ in range(int(n/12*(DN+.3))): v = g.normal(size=3); v /= np.linalg.norm(v); e = Euler(g.uniform(0, 6.3, 3)).to_matrix(); X.append(np.column_stack([npa(e)*.060, c_+npa([0, 0, 1.75])+v*.40*g.uniform(.8, 1.06)]))
        stamp('Lv', npa([(-.5, 0, 0), (0, .8, .15), (.5, 0, 0), (0, -.8, .15)]), [(0, 1, 3), (1, 2, 3)], npa(X), mat, None, False)
    return gather(name, f)
TR = [leafball('To', 'leafo', 1), leafball('Tr', 'leafr', 2), leafball('Tg', 'leafg', 3)]
def lampost():
    tubes('Lp', [([(0, 0, 0), (0, 0, 2.1)], .035), ([(0, 0, 0), (0, 0, .28)], .075)]+[([(.0, 0, 2.05), (s*.16, 0, 2.18), (s*.30, 0, 2.10)], .016) for s in (-1, 1)], 'irn', None, 10); v, f = lathe([(-.13, 0), (-.11, .06), (.05, .09), (.09, .10)], 18); [stamp('Lg', npa(v), f, npa([np.column_stack([np.eye(3), (s*.30, 0, 1.98)])]), 'lampg') for s in (-1, 1)]; v, f = lathe([(.08, .13), (.13, .10), (.22, .02), (.27, 0)], 18); [stamp('Lc', npa(v), f, npa([np.column_stack([np.eye(3), (s*.30, 0, 1.98)])]), 'irn') for s in (-1, 1)]
LPC = gather('Lamp', lampost)
# ---- people
def cute(HB, look=-.045, up=0., o=.05):
    for s in (-1, 1):
        x0, z0 = s*.235, .03; n = 60; P_ = lambda a, b, dx, dz: [(x0+dx+a*cos(t), min(z0+dz+b*sin(t), z0+.125)) for t in np.linspace(0, 2*pi, n, endpoint=False)]; plate_on_face('W', P_(.130, .160, 0, 0), 'sclera', HB, d=.004); plate_on_face('I', P_(.096, .112, -s*.012, look), 'iris', HB, d=.007); plate_on_face('P', P_(.052, .062, -s*.012, look-.005), 'pupil', HB, d=.010); plate_on_face('S', P_(.024, .026, -s*.012-.035, look+.045), 'sclera', HB, d=.013); plate_on_face('L', [(x0+a, z0+b) for a, b in ((-.155, .085), (-.10, .128), (0, .145), (.10, .128), (.155, .085), (.10, .105), (0, .118), (-.10, .105))], 'lash', HB, d=.014); plate_on_face('B', [(x0+a, .285+b) for a, b in ((-.13, .0-.03*s), (0, .035), (.13, .0+.03*s), (.12, .040+.03*s), (0, .075), (-.12, .040-.03*s))], 'lash', HB, d=.012); plate_on_face('C', [(s*.43+.075*cos(a), -.17+.05*sin(a)) for a in np.linspace(0, 2*pi, 30, endpoint=False)], 'cheek', HB, d=.004)
    plate_on_face('M', [(.075*cos(a), -.31+o*sin(a)) for a in np.linspace(0, 2*pi, 40, endpoint=False)], 'lip', HB, d=.085)
def beanie(HB, mat, pom='whitep'):
    sculpt('Bn', lambda p: np.maximum(box(p, (0, .03, .36), (.68, .67, .50), .30)-.016*np.abs(np.sin(np.arctan2(p[..., 1], p[..., 0])*26)), .16-p[..., 2]), (-.85, -.85, .1), (.85, .85, 1.0), .018, mat, HB); t = np.linspace(0, 1, 600); x, y = rrect(t, .70, .69, 4.); tubes('Bc', [(np.stack([x*(1+.012*np.sin(t*2*pi*60)), y*(1+.012*np.sin(t*2*pi*60))+.03, t*0+.24], 1), .10)], mat, HB, 12)
    g = np.random.default_rng(3); v = g.normal(size=(900, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; tubes('Pm', [([npa([0, .03, 1.0]), npa([0, .03, 1.0])+a*.24*g.uniform(.8, 1.1)], npa([.012, .006])) for a in v], pom, HB, 4)
def scarf(C, mat, seed=1): sculpt('Scf', lambda p: np.abs(np.hypot(p[..., 0]*.86, p[..., 1])-.56)-.15+np.maximum(np.abs(p[..., 2]-1.06-.05*np.sin(p[..., 0]*3))-.15, 0)+folds(p, .03, seed, 3.), (-.95, -.85, .75), (.95, .85, 1.38), .022, mat, C); drape('Sct', lambda u, v: (.30+.20*(u-.5)*2*1.+.03*sin(v*9), -.66-.05*sin(v*6+u*2)-.02, 1.0-1.15*v), 14, 40, mat, C, .06); tubes('Frg', [([(.14+.36*i/15, -.71, -.13), (.14+.36*i/15+.012, -.72, -.24), (.14+.36*i/15-.01+.02*(i % 3), -.71, -.36)], npa([.017, .013, .007])) for i in range(16)], mat, C, 6)
KT = .76
def mesh_join(L, mat, par):
    v, f = [], []
    for a in L: b = len(v); v += [tuple(p) for p in a[0]]; f += [tuple(int(i)+b for i in t) for t in a[1]]
    return mesh('Hair', v, f, mat, par)
def kid():
    G = empty('Kid', (0, float(q_('KY', 2.62)), 0)); G.scale = (KT,)*3; r = lambda x, y, z: (x/KT, (y-float(q_('KY', 2.62)))/KT, z/KT)
    P = Person(G, dict(top='kny', pants='c1', hand='s0', skin='s0', boot='shoe', sole='gumsole', sleeve='kny', fore='kny'), hip=(0, .10, 1.0), chest=(float(q_('LEAN', 20)), 0, 0), hands=(r(-2.02, 1.72, H0+.24), r(2.02, 1.72, H0+.24)), poles=((-1, .5, .3), (1, .5, .3)), feet=((-.55, 1.45, .10), (.55, 1.45, .10)), knees=((-.2, -1, -.2), (.2, -1, -.2)), toes=((0, .3, -1), (0, .3, -1), (0, 1, 0), (0, 1, 0)), head=(float(q_('NOD', -4)), 0, 0), hand=('palm', 'palm'), hand_dir=(((.12, -1., -.42), (.5, .2, 1.)), ((-.12, -1., -.42), (-.5, .2, 1.))), seed=5, step=PS*.8, clamp=True)
    cute(P.HB); spiky(P.HB, 'h0', seed=4, n=6, size=.12, fringe=False); gh = rnd(8); mesh_join([shard((x, -.60, .30), (x*.25+gh.uniform(-.15, .15), -.10, -1), gh.uniform(.13, .24), .085, .035, 0, (0, -1, 0), g=(0, 0, 0)) for x in np.linspace(-.52, .52, 13)]+[shard((sx*.62, y, .26), (sx*.12, -.05, -1), gh.uniform(.30, .46), .09, .035, 0, (sx, 0, 0), g=(0, 0, 0)) for sx in (-1, 1) for y in np.linspace(-.48, .5, 9)], 'h0', P.HB); beanie(P.HB, 'knr'); scarf(empty('ScO', (0, 0, -.13), (0, 0, 0), P.C), 'knr'); [rim(1.012, .512, z_, .075, 'knw', P.C) for z_ in (.12, -.14)]; [rim(.47, .455, -.80, .06, 'knw', l) for l in P.lo]; rim(1.0, .50, -1.02, .07, 'kny', P.C)
def mini(x, y, z, rz, top_, pants, skin='s0', s=.30, seed=1, hd='spiky', **kw):
    G = empty('Mini', (x, y, z), (0, 0, rz)); G.scale = (s,)*3; P = Person(G, dict(top=top_, pants=pants, hand=skin, skin=skin, boot='shoe', sole='gumsole', sleeve=top_, fore=kw.pop('fore', skin)), hip=kw.pop('hip', (0, 0, 2.05)), seed=seed, step=PS*1.6, clamp=True, **kw); cute(P.HB, look=.03); hd == 'spiky' and spiky(P.HB, 'h%d' % (seed % 3), seed=seed, n=70); hd == 'bean' and (spiky(P.HB, 'h%d' % (seed % 3), seed=seed, n=20), beanie(P.HB, 'c%d' % ((seed+3) % 6))); seed % 2 and rim(1.012, .512, -.1, .08, 'c2', P.C); return P
# ---- the town itself
PL = 4.; AV = 2.15; R = 10.
HP = []
for i, (x, y, rz, h) in enumerate(((-3.75, -8.15, 4, 4), (3.80, -8.20, -4, 8), (-6.35, -8.3, -3, 7), (6.45, -8.25, 3, 5), (-8.75, -8.2, 5, 5), (8.80, -8.25, -5, 4),
    (-5.7, -4.75, 0, 8), (5.75, -4.8, 0, 7), (-8.45, -4.9, 4, 3), (8.5, -4.95, -4, 1), (-5.95, -1.7, 90, 1), (5.95, -1.75, -90, 3), (-5.95, .95, 90, 0), (5.95, .9, -90, 2), (-5.95, 3.6, 90, 3), (5.95, 3.55, -90, 1), (-8.75, -1.6, 90, 2), (8.75, -1.6, -90, 0), (-8.75, 1.1, 90, 6), (8.75, 1.1, -90, 9), (-8.75, 3.8, 90, 9), (8.75, 3.8, -90, 6),
    (-3.65, 6.1, 0, 2), (3.7, 6.1, 0, 0), (-6.35, 6.7, 3, 6), (6.4, 6.7, -3, 9), (-8.8, 7.0, -3, 0), (8.85, 7.0, 3, 2), (-3.8, 8.75, 0, 9), (3.8, 8.75, 0, 6), (-6.6, 9.0, 0, 1), (6.6, 9.0, 0, 0))): HP.append((x, y, rz, h))
def town():
    g = np.random.default_rng(5); bx('joint', [(0, 0, -.05, R, R, .035), (0, 0, -BASE/2-.05, R-.12, R-.12, BASE/2)])
    # cobbles: rings on the square, rows on the streets
    X = []
    for i in range(1, 60):
        r = .1335*i; n = int(2*pi*r/.142)
        for j in range(n):
            a = 2*pi*(j+.5*(i % 2))/n; x, y = r*cos(a), r*sin(a)
            if max(abs(x), abs(y)) < PL+.15 and max(abs(x), abs(y)) > 1.9: s = .066*g.uniform(.88, 1.08); X.append(npa([[cos(a)*s, -sin(a)*s*1.05, 0, x], [sin(a)*s, cos(a)*s*1.05, 0, y], [g.normal()*.004, g.normal()*.004, .035, g.uniform(-.006, .008)]]))
    for sg in (-1, 1):
        for i in range(int((R-PL)/.137)):
            for j in range(int(2*AV/.147)): X.append(npa([[.068*g.uniform(.9, 1.05), 0, 0, -AV+.147*(j+.5*(i % 2))], [0, .063*g.uniform(.9, 1.05), 0, sg*(PL+.2+.137*i)], [0, 0, .035, g.uniform(-.006, .008)]]))
    stamp('Cob', PV, PF_, npa(X), 'cob'); X = []
    for x in np.arange(-R+.2, R, .42):
        for y in np.arange(-R+.2, R, .42):
            if (abs(x) > AV+.05 or abs(y) < PL) and (abs(x) > PL+.25 or abs(y) > PL+.25): X.append(npa([[.198, 0, 0, x], [0, .198, 0, y+(.21 if int(round(x/.42)) % 2 else 0)], [0, 0, .04, .0+g.uniform(-.008, .008)]]))
    stamp('Pav', BV, BF, npa(X), 'slab'); [bx('slab', [(sx*(PL+.18), y, .035, .07, .47, .06) for y in np.arange(-PL, PL+.1, 1.)]) for sx in (-1, 1)]
    # curtain wall in real blocks, battlements, corner towers, gate towers
    X = []; hb = .30
    for k in range(int(BASE/hb)):
        z = -BASE+hb*(k+.5)
        for side in range(4):
            c, s = cos(side*pi/2), sin(side*pi/2); u = -R-.02-.35*(k % 2)
            while u < R: L = g.uniform(.44, .78); m = min(u+L/2, R); w_ = min(L/2, R-u if u+L > R else L/2); out = R+g.uniform(.0, .035)+.012*(BASE/hb-k); X.append(npa([[c*(w_-.014), 0, s, 0], [s*(w_-.014), 0, -c, 0], [0, 0, 0, z]])); M3 = np.column_stack([npa([c, s, 0])*(w_-.014), npa([0, 0, 1])*(hb/2-.013), npa([s, -c, 0])*.09, npa([c*m+s*out, s*m-c*out, z])]); X[-1] = M3; u += L
    stamp('Wal', BV, BF, npa(X), 'wallst'); X = []
    for side in range(4):
        c, s = cos(side*pi/2), sin(side*pi/2)
        for u in np.arange(-R+.2, R, .40):
            if side in (0, 2) and abs(u) < AV: continue
            up = int(round((u+R)/.40)) % 2; X.append(np.column_stack([npa([c, s, 0])*.196, npa([-s, c, 0])*.16, npa([0, 0, 1])*(.15 if up else .32), npa([c*u+s*(R-.02), s*u-c*(R-.02), .13 if up else .28])]))
    stamp('Bat', BV, BF, npa(X), 'wallst'); bx('slab', [(0, sy*(R+.06), -.16, R+.1, .14, .05) for sy in (-1, 1)]+[(sx*(R+.06), 0, -.16, .14, R+.1, .05) for sx in (-1, 1)]+[(0, sy*(R+.09), -BASE+.10, R+.16, .18, .10) for sy in (-1, 1)]+[(sx*(R+.09), 0, -BASE+.10, .18, R+.16, .10) for sx in (-1, 1)])
    def tower(x, y, r, z0, z1, rf, fl):
        X = []; n = int(2*pi*r/.34)
        for k in range(int((z1-z0)/.24)):
            for j in range(n): a = 2*pi*(j+.5*(k % 2))/n; X.append(np.column_stack([npa([-sin(a), cos(a), 0])*(pi*r/n-.01), npa([0, 0, 1])*.110, npa([cos(a), sin(a), 0])*.07, npa([x+cos(a)*(r+g.uniform(0, .02)), y+sin(a)*(r+g.uniform(0, .02)), z0+.24*(k+.5)])]))
        stamp('Tw', BV, BF, npa(X), 'wallst'); v, f = lathe([(z0, r-.03), (z1, r-.03)], 24); stamp('Twi', npa(v), f, npa([np.column_stack([np.eye(3), (x, y, 0)])]), 'joint'); X = []; HR = r*2.7; n2 = int(HR/.13)
        for k in range(n2):
            t = k/n2; r1 = (r+.22)*(1-t)+.02; m = max(5, int(2*pi*r1/.13)); [X.append(np.column_stack([npa([-sin(a), cos(a), 0])*(pi*r1/m), (npa([cos(a), sin(a), 0])*(r+.22)-npa([0, 0, HR]))/np.hypot(r+.22, HR)*.10, npa([cos(a), sin(a), .35])*.018, npa([x+cos(a)*r1, y+sin(a)*r1, z1+HR*t])])) for j in range(m) for a in (2*pi*(j+.5*(k % 2))/m,)]
        bm(rf, X); v, f = lathe([(z1-.02, r+.18), (z1+HR, .0)], 24); stamp('Twc', npa(v), f, npa([np.column_stack([np.eye(3), (x, y, 0)])]), rf); v, f = lathe([(z1-.14, r+.02), (z1-.06, r+.14), (z1, r+.16)], 30); stamp('Twr', npa(v), f, npa([np.column_stack([np.eye(3), (x, y, 0)])]), 'slab'); tubes('Fp', [([(x, y, z1+HR-.1), (x, y, z1+HR+1.0)], .018)], 'gold', None, 8); drape('Flg', lambda u, v: (x+.62*u, y+.05*sin(u*8+x), z1+HR+.95-.36*v*(1-.75*u)-.18*u*.5), 20, 7, fl, None, .008); bx('win', [(x+dx, y-r-.05, z1-.75, .07, .05, .17) for dx in (0,)]); bx('beam', [(x+dx, y-r-.06, z1-.75, .02, .05, .20) for dx in (-.09, .09)]+[(x, y-r-.06, z1-.75+dz, .11, .05, .025) for dz in (-.19, .19)])
    [tower(sx*R, sy*R, .82, -BASE, 1.2 if sy < 0 else 3.2, 'rf0', 'c3') for sx in (-1, 1) for sy in (-1, 1)]; [tower(sx*(AV+.45), -R+.60, .46, 0, 1.75, 'rf3', 'c0') for sx in (-1, 1)]; bx('navy', [(0, -R-.17, -1.62, 8.75, .06, 1.06)]); bx('gold', [(0, -R-.22, -1.62+sz*1.06, 8.80, .05, .045) for sz in (-1, 1)]+[(sx*8.75, -R-.22, -1.62, .045, .05, 1.10) for sx in (-1, 1)]); rivets([(x, -R-.17, -1.62+sz*.94) for x in np.linspace(-8.55, 8.55, 39) for sz in (-1, 1)], .035, 'gold', None) if 0 else None
    # the clock tower
    cx, cy = -8.6, 9.0; cx = 0
    # the name of the town, in raised gold on the wall
    t = text('IN THIS TOWN', float(q_('TS', 2.55)), 'gold', (0, -R-.29, -2.42), font='impact.ttf', depth=.10, spacing=1.10); t.data.bevel_depth = .025; t.data.bevel_resolution = 2; t.scale = (float(q_('TW', 1.16)), 1, 1)
    for x, y, rz, h in HP: inst(HS[h], (x, y, 0), rz+q.uniform(-1.5, 1.5), .97 if abs(y) < 5 else 1.)
    for x, y, s, k in ((-4.9, -6.5, .8, 0), (4.95, -6.45, .8, 1), (-3.3, -3.35, 1., 0), (3.35, -3.4, 1., 2), (-3.4, 3.5, 1.1, 1), (3.45, 3.45, 1.1, 0), (-7.2, -6.4, .9, 2), (7.2, -6.5, .9, 0), (-7.3, .0, .8, 0), (7.4, -.3, .8, 1), (-7.3, 5.2, .9, 0), (7.4, 5.1, .9, 2), (-2.6, 7.4, .8, 1), (2.6, 7.5, .8, 0)): inst(TR[k], (x, y, 0), q.uniform(0, 360), s)
    for x, y in ((-2.45, -9.0), (2.45, -9.0), (-2.45, -6.2), (2.45, -6.2), (-3.75, -1.6), (3.75, -1.6), (-3.75, 1.4), (3.75, 1.4), (-2.4, 4.6), (2.4, 4.6)): inst(LPC, (x, y, .03), 0, .9)
    # bunting and lantern strings over the avenue and square
    ST, F1, F2, LB = [], [], [], []
    for (a, b) in (((-2.75, -8.6, 3.3), (2.75, -8.6, 3.3)), ((-2.75, -7.2, 3.1), (2.75, -7.0, 3.1)), ((-4.7, -3.7, 3.4), (-4.7, 3.7, 4.4)), ((4.7, -3.7, 3.4), (4.7, 3.7, 4.4)), ((-2.6, 5.2, 5.75), (2.6, 5.2, 5.75)), ((-2.6, 7.6, 6.9), (2.6, 7.6, 6.9))):
        a, b = npa(a), npa(b); L = np.linalg.norm(b-a); t = np.linspace(0, 1, 40); c = a+(b-a)*t[:, None]-npa([0, 0, 1])*(t*(1-t)*4*.11*L)[:, None]; ST.append((c, .010)); d = (b-a)/L; n = int(L/.24)
        for i in range(n): p = npa([np.interp((i+.5)/n, t, c[:, j]) for j in range(3)]); (F1 if i % 2 else F2).append(np.column_stack([d*.085, npa([0, 0, -1.])*.24, np.cross(d, npa([0, 0, 1.]))*.03, p])) if i % 4 else LB.append(p-npa([0, 0, .07]))
    tubes('St', ST, 'str', None, 5); tri = (npa([(-1, 0, 0), (1, 0, 0), (0, 1, .6)]), [(0, 1, 2)]); stamp('Bu', *tri, npa(F1), 'c3', None, False); stamp('Bu', *tri, npa(F2), 'c2', None, False); sv, sf = lathe([(-cos(t_), max(0, sin(t_))) for t_ in np.linspace(0, pi, 9)], 16); stamp('Lb', npa(sv), sf, npa([np.column_stack([np.eye(3)*.062, p]) for p in LB]), 'lampg')
    # plinth steps round the model, crates, barrels, market tables
    bx('slab', [(0, 0, .02, 2.14, 2.14, .035)]) if 0 else None
    BRL = [(-3.3, -4.6), (-3.05, -4.75), (3.2, -4.7), (4.6, -2.9), (-4.65, 2.6), (4.65, 2.4)]; v, f = lathe([(0, .13), (.05, .15), (.20, .175), (.35, .15), (.40, .13), (.39, 0)], 20); stamp('Brl', npa(v), f, npa([np.column_stack([np.eye(3), (x, y, .04)]) for x, y in BRL]), 'oak'); tubes('Hp', [([(x+r_*cos(a), y+r_*sin(a), .04+z_) for a in np.linspace(0, 2*pi, 24)], .010) for x, y in BRL for r_, z_ in ((.158, .08), (.158, .32))], 'irn', None, 5)
    for x, y, rz, m_, fm in ((-3.45, -2.35, 80, 'c4', 'flwy'), (3.45, -2.4, -80, 'c5', 'leafr'), (3.5, 2.4, -100, 'c3', 'leafg')):
        e = empty('Stall', (x, y, .03), (0, 0, rz)); bx('oak', [(0, 0, .42, .55, .26, .025)]+[(sx*.5, sy*.22, .55, .022, .022, .55) for sx in (-1, 1) for sy in (-1, 1)]+[(0, -.24, .20, .52, .012, .20)], e)
        for c in range(9): mesh('Aw', [(-.60+.1333*c, -.40, 1.0), (-.60+.1333*(c+1), -.40, 1.0), (-.60+.1333*(c+1), .30, 1.22), (-.60+.1333*c, .30, 1.22), (-.60+.1333*c, -.41, .90), (-.60+.1333*(c+1), -.41, .90)], [(0, 1, 2, 3), (4, 5, 1, 0)], m_ if c % 2 else 'whitep', e, False)
        stamp('Frt', npa(sv), sf, npa([np.column_stack([np.eye(3)*.05, (-.45+.10*i+q.uniform(-.01, .01), -.17+.10*j, .48+.02*j)]) for i in range(10) for j in range(4)]), fm, e)
    for a in ((-1.55, -4.55, 160, 'c5', 'c1', 's0', dict(hands=((-1.5, -.6, 2.0), (1.45, -1.1, 4.6)), head=(-26, 0, 4), hd='bean', seed=3)), (1.5, -4.7, 200, 'c4', 'c2', 's1', dict(hands=((-1.0, -.9, 4.3), (1.1, -.9, 4.3)), head=(-26, 0, 0), seed=4)), (-1.65, -5.9, 172, 'c6', 'c1', 's2', dict(hands=((-1.6, -.4, 1.8), (1.5, -.9, 4.5)), head=(-20, 0, 6), seed=5)), (1.2, -6.4, 190, 'c7', 'c2', 's0', dict(hands=((-1.6, -.4, 1.8), (1.6, -.5, 1.9)), head=(-24, 0, 0), hd='bean', seed=6)), (-.35, -5.55, 165, 'c3', 'c1', 's1', dict(hands=((-1.4, -1.0, 2.4), (1.4, -1.0, 2.4)), seed=7)), (.35, -7.3, 185, 'c0', 'c3', 's2', dict(hands=((-1.4, -1.0, 2.8), (1.4, -.9, 1.9)), seed=8, hd='bean')), (.5, -8.4, 165, 'c2', 'c4', 's0', dict(hands=((-1.5, -.7, 4.4), (1.6, -.5, 1.9)), head=(-20, 0, 0), seed=9)), (-1.6, -7.7, 200, 'c4', 'c3', 's1', dict(hands=((-1.6, -.6, 1.9), (1.5, -1., 3.6)), head=(-20, 0, 0), hd='bean', seed=10))): mini(a[0], a[1], .05, *a[2:6], **a[6])
    inst(KID)
KID = gather('Kid', kid)
T0 = gather('Town', town)
def level(k, name):
    """similarity about the fixed point (0,0,H0/(1-K))... model origin sits at height H0 on the square"""
    s = K_**k; z = 0.; 
    if k > 0:
        for _ in range(k): z = K_*z+H0
    else:
        for _ in range(-k): z = (z-H0)/K_
    return inst(T0, (0, 0, z), 0, s, name)
[level(k, 'L%d' % k) for k in range(0, 5)]
big = level(-1, 'Outer'); big.visible_shadow = q_('BS') == '1'
sky_kid = inst(KID, (0, float(q_('KKY', 0)), (-H0/K_-H0)/K_+float(q_('KKZ', -17.2))), 0, K_**-2*float(q_('KKS', .82)), 'SkyKid'); sky_kid.visible_shadow = False
# ---- far sky: warm evening with soft cloud banks and a third, hazy face
k = pbr('sky', (0, 0, 0), 1.); s_ = k.n('SeparateXYZ'); k.l(k.coord(), s_.inputs[0]); zz = s_.outputs[2]; c = k.mix(k.ramp(zz, -20, 75), (1., .66, .34), (.22, .46, .66)); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (.010, 1, .034); k.l(k.co, mp.inputs[0]); w = k.n('TexNoise'); w.inputs['Scale'].default_value = 1.; w.inputs['Detail'].default_value = 11; w.inputs['Roughness'].default_value = .60; w.inputs['Distortion'].default_value = .5; k.l(mp.outputs[0], w.inputs['Vector']); c = k.mix(k.math('MULTIPLY', k.ramp(w.outputs[0], .46, .70), .75), c, (1., .84, .62)); k.l(c, k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = 1.05; mesh('Sky', [(-260, 170, -80), (260, 170, -80), (260, 170, 190), (-260, 170, 190)], [(0, 1, 2, 3)], 'sky', None, False)
def haze(name, y, a, col=(1., .70, .42), e=.9):
    k = pbr(name, (0, 0, 0), 1.); k.b.inputs['Specular IOR Level'].default_value = 0; s = k.n('SeparateXYZ'); k.l(k.coord(), s.inputs[0]); n = k.noise(.03, 7, rough=.6); k.l(k.math('MULTIPLY', k.math('ADD', .75, k.math('MULTIPLY', n, .5)), a), k.b.inputs['Alpha']); k.b.inputs['Emission Color'].default_value = (*col, 1); k.b.inputs['Emission Strength'].default_value = e; o = mesh(name, [(-200, y, -60), (200, y, -60), (200, y, 150), (-200, y, 150)], [(0, 1, 2, 3)], name, None, False); o.visible_shadow = False; o.visible_diffuse = False; return o
haze('hz1', 17.5, float(q_('HZ1', .045))); haze('hz2', 21., float(q_('HZ2', .05))); haze('hz3', 23., .04); haze('hz4', float(q_('H4Y', 22)), float(q_('HZ4', .11)), (.86, .74, .66), .9)
world((.62, .66, .74), .55, top=(.35, .52, .80)); d = bpy.data.lights.new('Sun', 'SUN'); d.energy = float(q_('SUN', 4.4)); d.angle = D(1.); d.color = (1., .80, .54); o = link('Sun', d); o.rotation_euler = V((float(q_('SX', .70)), float(q_('SY', .42)), -.62)).to_track_quat('-Z', 'Y').to_euler(); lamp('GF', (-9, -14, 20), (0, 13, 13), 5, 1500, (1, .86, .68)); lamp('Rim', (14, 26, 26), (0, 13, 13), 6, 5000, (1, .62, .30))
camera((float(q_('CX', 0)), float(q_('CY', -30)), float(q_('CZ', 22))), (0, 0, float(q_('AZ', 11.4))), float(q_('LENS', 27.5)), fstop=float(q_('FST', 22)), focus=(0, -2, 2)); shoot(bounces=5)
