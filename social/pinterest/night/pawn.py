"""EVERY KING WAS ONCE A PAWN: a small kid with a paper crown and a wooden sword on a marble chessboard. His shadow is a giant king and the black pieces bow."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1]); q_ = os.environ.get
for f_ in ('kit.py', 'folk.py', 'gothkit.py', 'getaway_station.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
T_ = (R_/'town.py').read_text(encoding='utf8').split('\n'); exec('\n'.join(T_[23:28]+T_[102:110])); exec('\n'.join(T_[111:115]))
FL = lambda n, d: float(q_(n, d)); PS = FL('PS', .06); DN = FL('DN', .4); g = np.random.default_rng(64); gr = rnd(64); aa = np.linspace(0, 2*pi, 60)
H_ = (R_/'treehouse.py').read_text(encoding='utf8'); cutt = lambda a, b: H_[H_.index(a):H_.index(b)]
exec(cutt("def wood(name", "wood('wd', (.36")); exec(cutt("_S = npa([", "def sag(a, b, s, n=40)"))
tri = lambda f: [t for q3 in f for t in ([q3] if len(q3) == 3 else [(q3[0], q3[1], q3[2]), (q3[0], q3[2], q3[3])])]
def marble(name, a, b, vein, gold=None, sc=1., r=.10, obj=True):
    k = pbr(name, a, r, 0, .55, coat=.6); mp = k.n('Mapping'); ge = k.n('NewGeometry'); k.l(ge.outputs['Position'] if not obj else k.coord(), mp.inputs[0]); mp.inputs['Scale'].default_value = (sc,)*3; mp.inputs['Rotation'].default_value = (.3, .5, .7); n0 = k.noise(.7, 8, mp.outputs[0], .62)
    wv = k.n('VectorMath', operation='MULTIPLY_ADD'); nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 1.1; nn.inputs['Detail'].default_value = 7; k.l(mp.outputs[0], nn.inputs['Vector']); k.l(nn.outputs['Color'], wv.inputs[0]); wv.inputs[1].default_value = (1.7, 1.7, 1.7); k.l(mp.outputs[0], wv.inputs[2])
    def ve(s, w): v = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = s; k.l(wv.outputs[0], v.inputs['Vector']); return k.math('SUBTRACT', 1, k.ramp(v.outputs['Distance'], 0., w))
    v1, v2 = ve(.42, .075), ve(1.15, .035); c = k.mix(k.ramp(n0, .34, .68), a, b); c = k.mix(k.math('MULTIPLY', v1, k.ramp(n0, .30, .60)), c, vein); c = k.mix(k.math('MULTIPLY', v2, .45), c, vein)
    ri = k.n('MapRange') if False else None; k.l(c, k.b.inputs['Base Color'])
    if gold: v3 = k.math('MULTIPLY', ve(.33, .018), k.ramp(n0, .44, .54)); k.l(k.mix(v3, c, gold), k.b.inputs['Base Color']); k.l(v3, k.b.inputs['Metallic'])
    return k
marble('mbk', (.012, .012, .015), (.030, .030, .036), (.11, .11, .13), (.95, .60, .18), .9, .09); marble('mwh', (.80, .78, .75), (.66, .64, .62), (.30, .29, .30), None, .55, .16); marble('mwl', (.74, .71, .66), (.60, .575, .54), (.33, .30, .28), (.80, .52, .18), .30, .34); M['mwl'].node_tree.nodes['Mapping'].inputs['Location'].default_value = (FL('WX', 3.1), FL('WZ', 1.7), 5.); marble('flw', (.84, .82, .78), (.70, .68, .65), (.34, .33, .34), None, .5, .07, False); marble('flb', (.012, .012, .015), (.03, .03, .036), (.16, .15, .16), (.90, .56, .16), .5, .07, False); marble('mrd', (.16, .006, .010), (.26, .012, .018), (.42, .10, .08), None, .7, .62); M['mrd'].node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 0; M['mrd'].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = .2
metal('gold', (1., .66, .22), scale=1.6, r=.24, wear=.5); metal('goldd', (.72, .44, .13), scale=1.4, r=.36, wear=.6)
def turn(P, n, mat, par, name='Trn'): v, f = lathe(P, n); return mesh(name, v, f, mat, par)
ring = lambda r, z, t, par, mat='gold': tubes('Rg', [([(r*cos(a), r*sin(a), z) for a in aa], t)], mat, par, 10)
dm, df = domemesh(1, 1, 10); sp = [(x, y, z) for x, y, z in dm]+[(x, y, -z) for x, y, z in dm]; sf = [tuple(t) for t in tri(df)]+[tuple(i+len(dm) for i in t)[::-1] for t in tri(df)]
def beads(r, z, n, s, par, mat='gold'): stamp('Bd', npa(sp), sf, npa([np.column_stack([np.eye(3)*s, (r*cos(a), r*sin(a), z)]) for a in np.linspace(0, 2*pi, n, endpoint=False)]), mat, par)
def leavesr(r, z, n, L, w, par, mat='gold', up=1, lean=.5):
    """a crown of carved acanthus leaves standing round the stem"""
    us = np.linspace(0, 1, 13); vs = []; fs = []
    for i, u in enumerate(us):
        hw = w*(sin(pi*min(1, u*1.02+.06))**.6)*(1-.25*u)*(1+.16*abs(sin(u*15))); 
        for s in (-1, -.5, 0, .5, 1): vs.append((s*hw, .05*w*(1-abs(s))-.35*w*s*s*0, 0) if False else (s*hw, -(lean*u**2.4*L*.55)+(.18*w*abs(s) if abs(s) < 1 else .05*w)-(.06*w if s == 0 else 0), u*L*(1-.16*u**3)*up))
    for i in range(12):
        for j in range(4): b = i*5+j; fs.append((b, b+1, b+6, b+5))
    X = [np.column_stack([rot('Z', d*360/n+90), (r*cos(d*2*pi/n), r*sin(d*2*pi/n), z)]) for d in range(n)]; stamp('Ac', npa(vs), tri(fs), npa(X), mat, par)
def base(par, s=1.):
    turn([(0, 0), (0, 1.52), (.10, 1.58), (.30, 1.58), (.40, 1.50), (.44, 1.36), (.52, 1.34), (.60, 1.42), (.74, 1.44), (.88, 1.36), (.98, 1.18), (1.06, 1.04), (1.16, 1.02)], 90, 'mbk', par); ring(1.36, .48, .05, par); ring(1.585, .20, .045, par); beads(1.585, .20, 44, .062, par); ring(1.04, 1.10, .06, par); beads(1.42, .72, 30, .045, par); leavesr(1.02, 1.12, 14, .95, .24, par)
def stem(par, z0, z1, r0, r1, n=18):
    zz = np.linspace(z0, z1, 26); rr = r0+(r1-r0)*((zz-z0)/(z1-z0))**.55; A = np.linspace(0, 2*pi, n*8, endpoint=False); fl = 1-.075*np.abs(np.sin(A*n/2))**.7; v = [(r*q3*cos(a), r*q3*sin(a), z) for z, r in zip(zz, rr) for a, q3 in zip(A, fl)]; m = len(A); mesh('Stm', v, [(j*m+i, j*m+(i+1) % m, (j+1)*m+(i+1) % m, (j+1)*m+i) for j in range(25) for i in range(m)], 'mbk', par); tubes('Flt', [([(r*.955*cos(a), r*.955*sin(a), z) for z, r in zip(zz[2:-1], rr[2:-1])], .018) for a in np.arange(n)*2*pi/n], 'gold', par, 6)
def collar(par, z, r): turn([(z-.02, r*.80), (z, r*1.25), (z+.07, r*1.38), (z+.14, r*1.25), (z+.18, r*.95), (z+.24, r*.95), (z+.28, r*1.14), (z+.34, r*1.20), (z+.40, r*1.08), (z+.42, r*.7)], 70, 'mbk', par); ring(r*1.38, z+.07, .045, par); ring(r*1.0, z+.21, .05, par); beads(r*1.38, z+.07, 26, .055, par)
def rook(E): base(E); stem(E, 1.1, 4.3, 1.0, .72); collar(E, 4.25, .76); turn([(4.62, .70), (4.72, 1.02), (4.95, 1.16), (5.9, 1.16), (5.94, 1.22), (6.04, 1.22), (6.06, .86), (5.7, .84), (5.7, 0)], 80, 'mbk', E); leavesr(.86, 4.66, 12, .85, .26, E, lean=.35); ring(1.18, 5.92, .045, E); [mesh_box(E, a) for a in np.arange(7)*2*pi/7]; [tubes('Rw', [([(1.175*cos(a+da), 1.175*sin(a+da), z) for da, z in ((-.10, 5.15), (-.10, 5.55), (-.05, 5.70), (0, 5.75), (.05, 5.70), (.10, 5.55), (.10, 5.15), (-.10, 5.15))], .022)], 'gold', E, 7) for a in np.arange(9)*2*pi/9]
def mesh_box(E, a0):
    v = []; m = 9
    for z in (6.02, 6.50):
        for r in (.84, 1.23):
            for i in range(m): a = a0+(i/(m-1)-.5)*.56; v.append((r*cos(a), r*sin(a), z))
    I = lambda z, r, i: (z*2+r)*m+i; f = [(I(1, 0, i), I(1, 0, i+1), I(1, 1, i+1), I(1, 1, i)) for i in range(m-1)]+[(I(0, 1, i), I(0, 1, i+1), I(1, 1, i+1), I(1, 1, i)) for i in range(m-1)]+[(I(0, 0, i), I(0, 0, i+1), I(1, 0, i+1), I(1, 0, i)) for i in range(m-1)]+[(I(0, 0, i), I(0, 1, i), I(1, 1, i), I(1, 0, i)) for i in (0, m-1)]; mesh('Mer', v, f, 'mbk', E, False); tubes('MeG', [([v[I(1, 0, i)] for i in range(m)]+[v[I(1, 1, i)] for i in range(m)][::-1]+[v[I(1, 0, 0)]], .028)], 'gold', E, 7)
def bishop(E):
    base(E); stem(E, 1.1, 5.2, 1.0, .50); collar(E, 5.15, .58); sculpt('Mit', lambda p: np.maximum(su(ell(p, (0, 0, 6.25), (.74, .74, .85)), cap(p, (0, 0, 6.6), (0, 0, 7.15), .42, .10), .25), -np.maximum(np.abs((p[..., 0]*.80+(p[..., 2]-6.65)*.60))-.065, np.maximum(-(p[..., 0]*.60-(p[..., 2]-6.65)*.80)-.25, p[..., 2]*0-9))), (-.9, -.9, 5.3), (.9, .9, 7.5), PS*.6, 'mbk', E); stamp('MiB', npa(sp), sf, npa([np.column_stack([np.eye(3)*.15, (0, 0, 7.36)])]), 'gold', E); leavesr(.62, 5.52, 10, .62, .22, E, lean=.2); ring(.72, 6.0, .03, E)
def queen(E):
    base(E); stem(E, 1.1, 5.7, 1.0, .46); collar(E, 5.62, .56); turn([(6.0, .5), (6.1, .55), (6.6, .72), (7.05, .98), (7.08, 1.0), (7.02, .86), (6.8, .5), (6.8, 0)], 80, 'mbk', E); leavesr(.56, 6.04, 12, .95, .20, E, lean=.75); beads(1.0, 7.16, 12, .115, E); ring(.99, 7.06, .04, E); turn([(6.9, .55), (7.15, .52), (7.35, .34), (7.42, 0)], 50, 'mbk', E); stamp('QuB', npa(sp), sf, npa([np.column_stack([np.eye(3)*.20, (0, 0, 7.55)])]), 'gold', E)
def king(E):
    base(E); stem(E, 1.1, 6.0, 1.0, .48); collar(E, 5.95, .58); turn([(6.3, .5), (6.4, .56), (7.35, .92), (7.42, .94), (7.50, .88), (7.72, .52), (7.80, .2), (7.82, 0)], 80, 'mbk', E); leavesr(.58, 6.34, 12, 1.05, .20, E, lean=.65); ring(.95, 7.42, .05, E); beads(.95, 7.42, 24, .062, E); boards('Crs', [((0, 0, 8.25), (.095, .085, .46), None, 2), ((0, 0, 8.38), (.32, .085, .095), None, 0)], 'gold', E, .03); stamp('KiB', npa(sp), sf, npa([np.column_stack([np.eye(3)*.15, (0, 0, 7.86)])]), 'gold', E)
def horse(p):
    a = np.stack([np.abs(p[..., 0]), p[..., 1], p[..., 2]], -1); d = path(p, [((0, .30, 1.2), 1.02), ((0, .48, 2.2), .86), ((0, .35, 3.3), .66), ((0, -.02, 4.15), .55)], .3); d = su(d, box(p-npa([0, 0, 0], 'f4'), (0, .1, 1.5), (.72, .62, .6), .3), .3)
    h = (p-npa([0, -.10, 4.35], 'f4'))@rot('X', -32).astype('f4'); ha = np.stack([np.abs(h[..., 0]), h[..., 1], h[..., 2]], -1); d = su(d, box(h, (0, -.12, 0), (.44, .60, .50), .20), .22); d = su(d, box(h, (0, -1.10, -.06), (.31, .72, .30), .16), .16); d = su(d, ell(ha, (.20, -1.72, -.02), (.18, .20, .22)), .08); d = su(d, ell(ha, (.30, -.10, -.22), (.22, .52, .36)), .10)
    d = sd(d, ell(ha, (.30, -1.86, .06), (.07, .10, .08)), .03); d = sd(d, np.maximum(np.abs(h[..., 2]+.16+.05*np.sin(h[..., 1]*3))-.022, h[..., 1]+1.05), .02); d = sd(d, ell(ha, (.50, -.52, .18), (.14, .21, .15)), .05); d = su(d, ell(ha, (.40, -.52, .17), (.11, .15, .105)), .02); d = su(d, path(ha, [((.30, -.72, .36), .07), ((.44, -.52, .38), .08), ((.43, -.30, .28), .06)], .03), .04)
    return su(d, path(ha, [((.25, .34, .42), .17), ((.34, .36, .92), .15), ((.30, .22, 1.42), .02)], .05), .05)
def knight(E):
    base(E); sculpt('Hrs', horse, (-1.2, -2.6, .9), (1.2, 1.7, 6.3), PS*.75, 'mbk', E); M_ = []; gh = rnd(9)
    for i in range(46):
        t = i/45; c = npa([0, np.interp(t, [0, .25, .6, 1], [-.35, .52, 1.05, 1.32]), np.interp(t, [0, .25, .6, 1], [5.15, 4.75, 3.4, 1.9])]); nx = npa([0, np.interp(t, [0, .25, 1], [.2, .8, .9]), np.interp(t, [0, .25, 1], [1., .55, .1])])
        for s in (-1, 0, 1): x = s*.17+gh.uniform(-.04, .04); p0 = c+npa([x, 0, 0]); M_.append((spline([p0-nx*.25, p0+nx*.13+npa([s*.05, 0, 0]), p0+nx*.42+npa([s*.20, .05, -.22]), p0+nx*.36+npa([s*.30, .10, -.74-.25*gh.random()])], 14), .110*np.sin(np.linspace(.5, pi-.02, 14))+.006))
    tubes('Mne', M_, 'mbk', E, 8); tubes('MnG', [(c+npa([.0, .05, .055]), np.asarray(w)*.25) for c, w in M_[::3]], 'gold', E, 5)
    B = lambda P: [tuple(npa([0, -.10, 4.35])+rot('X', -32)@npa(p)) for p in P]; tubes('Brd', [(B([(.335*cos(a)*1.02, y, .33*sin(a)-.05) for a in aa]), .035) for y in (-1.38,)]+[(B([(.50*cos(a), -.02, .56*sin(a)-.02) for a in aa]), .04)]+[(B([(s*.345, -1.38, .02), (s*.42, -.8, .05), (s*.50, -.02, .16)]), .032) for s in (-1, 1)], 'gold', E, 8); stamp('BrB', npa(sp), sf, npa([np.column_stack([np.eye(3)*.085, B([(s*.36, -1.38, .02)])[0]]) for s in (-1, 1)]+[np.column_stack([np.eye(3)*.095, B([(s*.52, -.02, .16)])[0]]) for s in (-1, 1)]), 'gold', E); emit('eye', (1., .10, .02), 5.); stamp('Eye', npa(sp), sf, npa([np.column_stack([np.eye(3)*.075, B([(s*.485, -.55, .175)])[0]]) for s in (-1, 1)]), 'eye', E); leavesr(1.0, 1.15, 12, 1.2, .28, E, 'gold', lean=.3)
def pawnp(E, mat='mwh'): turn([(0, 0), (0, 1.1), (.08, 1.16), (.24, 1.16), (.34, 1.02), (.42, 1.02), (.55, .92), (.75, .62), (1.2, .42), (1.75, .34), (1.80, .56), (1.88, .62), (1.96, .56), (2.0, .36)]+[(2.42+.52*sin(t), max(0, .52*cos(t))) for t in np.linspace(-.9, pi/2, 22)], 70, mat, E); ring(1.03, .38, .035, E); ring(.62, 1.88, .035, E); ring(1.165, .16, .03, E)
# ---------------------------------------------------------------- the board
SQ = 2.35; TH_ = 2.9; YF = -5.6
for i in range(-5, 6):
    for j in range(8): x, y = i*SQ, YF+SQ*(j+.5); rbox('Sq', (SQ/2-.012, SQ/2-.012, .12), ('flw', 'flb')[(i+j) % 2], None, (x, y, -.12), .02)
mesh('SqG', [(-14, YF+.02, -.03), (14, YF+.02, -.03), (14, 14, -.03), (-14, 14, -.03)], [(0, 1, 2, 3)], 'goldd', None, False)
rbox('Edg', (14, .30, 1.30), 'mrd', None, (0, YF+.05, -1.62), .03); tubes('Mol', [([(-14, YF-.30, z), (14, YF-.30, z)], r) for z, r in ((-.30, .10), (-.50, .05), (-2.62, .10), (-2.40, .05))], 'gold', None, 12); rbox('EdT', (14, .34, .13), 'mwh', None, (0, YF-.02, -.15), .04); stamp('EdB', npa(sp), sf, npa([np.column_stack([np.eye(3)*.075, (x, YF-.33, -.42)]) for x in np.arange(-8, 8.01, .24)]+[np.column_stack([np.eye(3)*.075, (x, YF-.33, -2.50)]) for x in np.arange(-8, 8.01, .24)]), 'gold')
text('EVERY KING', FL('T1', .94), 'gold', (0, YF-.27, -1.36), (90, 0, 0), 'COPRGTB.TTF', .045, 'CENTER', None, 1.05); text('WAS ONCE A PAWN', FL('T2', .60), 'gold', (0, YF-.27, -2.14), (90, 0, 0), 'COPRGTB.TTF', .035, 'CENTER', None, 1.08)
# ---------------------------------------------------------------- the wall
WY = 9.2; mesh('Wal', [(-13, WY, 0), (13, WY, 0), (13, WY, 26), (-13, WY, 26)], [(0, 1, 2, 3)], 'mwl', None, False); PX = 5.55
arch = lambda r, z0, n=60: [(-r, z0)]+[(r*cos(t), 12.2+r*sin(t)) for t in np.linspace(pi, 0, n)]+[(r, z0)]
for r, y, t, m in ((PX-.35, WY-.10, .24, 'mwh'), (PX-.72, WY-.05, .06, 'gold'), (PX+.02, WY-.22, .07, 'gold')): tubes('Arc', [([(x, y, z) for x, z in arch(r, .2)], t)], m, None, 14)
a_ = arch(PX-.35, .4); L_ = np.r_[0, np.cumsum(np.hypot(*np.diff(npa(a_), axis=0).T))]; s_ = np.arange(.3, L_[-1]-.2, .42); xs, zs = np.interp(s_, L_, npa(a_)[:, 0]), np.interp(s_, L_, npa(a_)[:, 1]); pv, pf_ = petalmesh(8, .15, .055, .5); stamp('Ros', npa(pv), tri(pf_), npa([np.column_stack([rot('X', 90), (x, WY-.36, z)]) for x, z in zip(xs, zs)]), 'gold'); stamp('RoB', npa(sp), sf, npa([np.column_stack([np.eye(3)*.045, (x, WY-.40, z)]) for x, z in zip(xs, zs)]), 'gold')
for s in (-1, 1):
    for x in (7.0, 9.6):
        turn([(0, .95), (.5, .95), (.6, .80), (.75, .86), (.9, .70), (1.0, .62), (13.6, .52), (13.8, .66), (14.0, .60), (14.4, .95), (14.7, 1.05), (14.9, 1.05)], 60, 'mwh', empty('Col', (s*x, WY-.7, 0))); E = empty('Co2', (s*x, WY-.7, 0)); ring(.64, .98, .05, E); ring(.67, 13.8, .05, E); leavesr(.55, 13.85, 12, .85, .22, E, 'gold', lean=.7); tubes('CoF', [([(.60*cos(a), .60*sin(a), 1.2), (.515*cos(a), .515*sin(a), 13.4)], .045) for a in np.arange(16)*pi/8], 'mwh', E, 8)
rbox('Ent', (13, .9, .55), 'mwh', None, (0, WY-.8, 19.2), .08)
# crown emblem over the arch, laurel each side
EM = empty('Emb', (0, WY-.35, 13.2)); EM.scale = (.95,)*3; 
def crown(E, mat, s=1., y=0.): return [tubes('Crw', [([(x*s, y, z*s) for x, z in ((-.9, 0), (-1.1, 1.05), (-.55, .45), (0, 1.35), (.55, .45), (1.1, 1.05), (.9, 0), (-.9, 0))], .09*s), ([(-.9*s, y, .22*s), (.9*s, y, .22*s)], .05*s)], mat, E, 10), stamp('CrB', npa(sp), sf, npa([np.column_stack([np.eye(3)*.15*s, (x*s, y, z*s)]) for x, z in ((-1.1, 1.13), (0, 1.45), (1.1, 1.13))]), mat, E)]
crown(EM, 'gold'); LA = []
for s in (-1, 1):
    c = [(s*(1.5*cos(t)), 0, 1.5*sin(t)) for t in np.linspace(-1.35, .95, 26)]; tubes('Lau', [(c, .035)], 'gold', EM, 7)
    for i in range(1, 25): p = npa(c[i]); d = npa(c[min(25, i+1)])-npa(c[i-1]); a0 = math.atan2(d[2], d[0]); [LA.append(np.column_stack([rot('Y', -(a0+q3)*57.3+90)*.34, p+npa([0, -.03, 0])])) for q3 in (.6, -.6)]
lf = npa([(0, 0, 0), (-.22, -.05, .4), (0, -.14, .45), (.22, -.05, .4), (0, -.03, 1.)]); stamp('LaL', lf, [(0, 2, 1), (0, 3, 2), (1, 2, 4), (2, 3, 4)], npa(LA), 'gold', EM, False)
# ---------------------------------------------------------------- shadow of the king: a card that no camera or mirror sees
def outline():
    R = [(0, 0), (1.60, 0), (1.75, .10), (1.95, 2.4), (1.72, 3.85), (1.55, 4.15), (1.10, 4.28), (.62, 4.30), (.72, 4.42), (.74, 5.35), (.66, 5.52), (.92, 6.42), (.50, 5.98), (.32, 6.75), (.14, 6.05), (0, 7.0)]; return R+[(-x, z) for x, z in R[::-1][1:-1]]
CS = FL('CS', 1.56); O = [(x*CS, z*CS) for x, z in outline()]; import bmesh
def card(P, y, name): o = mesh(name, [(x, y, z) for x, z in P], [tuple(range(len(P)))], 'mbk', None, False); o.visible_camera = o.visible_glossy = o.visible_diffuse = o.visible_transmission = False; return o
CY = FL('CDY', 6.6); card(O, CY, 'KS'); sw = [(-.09, 2.35), (-.09, .05), (0, -.05), (.09, .05), (.09, 2.35), (.52, 2.38), (.52, 2.56), (.10, 2.58), (.09, 3.05), (.16, 3.15), (0, 3.32), (-.16, 3.15), (-.09, 3.05), (-.10, 2.58), (-.52, 2.56), (-.52, 2.38)]; card([((x-2.25)*CS, z*CS) for x, z in sw], CY, 'KW'); card([(x*CS, z*CS) for x, z in ((-2.4, 2.6), (-2.1, 2.55), (-1.4, 3.3), (-1.5, 4.0), (-2.0, 3.4), (-2.4, 3.05))], CY+.05, 'KA')
# ---------------------------------------------------------------- the black army, bowing
def place(fn, x, y, s, lean, rz=0): E = empty('Pc', (x, y, 0), (0, 0, 0)); E.rotation_euler = Euler((0, D(lean), 0)); T = empty('Pc2', (0, 0, 0), (0, 0, rz), E); T.scale = (s,)*3; bpy.context.view_layer.update(); fn(T)
LE = FL('LEAN', 7.)
place(knight, -4.35, -1.75, .86, LE, 44); place(knight, 4.35, -1.75, .86, -LE, -44); place(rook, -4.95, 1.75, .98, LE*.9, 10); place(rook, 4.95, 1.75, .98, -LE*.9, 0); place(bishop, -4.55, 4.35, 1.10, LE*.75, 60); place(bishop, 4.55, 4.35, 1.10, -LE*.75, -60); place(queen, -6.5, 6.4, 1.3, LE*.4); place(king, 6.5, 6.4, 1.3, -LE*.4)
# white pawns that fell on the way
for x, y, rz, s in ((-2.3, -4.35, 205, .50), (2.75, -4.7, -28, .50), (2.55, 1.6, 215, .55), (-2.7, 1.2, -35, .55)): E = empty('Fp', (x, y, .52*s*2.2), (0, 90+4.5, rz)); E.scale = (s*1.05,)*3; E.location.z = 1.1*s; bpy.context.view_layer.update(); pawnp(E)
# ---------------------------------------------------------------- the kid
skinmat('sk', (.80, .54, .39)); facemats(); hairmat('h0', (.030, .016, .010), (.20, .09, .04)); pbr('whitep', (.92, .88, .80), .9); pbr('cheek', (.95, .36, .34), .6); pbr('lip', (.12, .02, .02), .5); cloth('shr', (.50, .47, .41), (.40, .37, .32), 60, .85, .3); cloth('pch', (.10, .17, .34), (.62, .58, .48), 26, .85, .2); cloth('pnt', (.050, .055, .075), (.030, .033, .05), 60); cloth('cap', (.66, .012, .018), (.50, .008, .014), 60, .85, .5); knit('sck', (.86, .84, .78)); pbr('boot', (.60, .06, .05), .45, 0, .4); pbr('gum', (.88, .85, .78), .5); wood('wsw', (.52, .33, .17), (.38, .22, .10)); k = pbr('crd', (.72, .46, .18), .85); n1 = k.noise(5, 6); k.l(k.mix(n1, (.92, .62, .10), (.98, .74, .20)), k.b.inputs['Base Color'])
KS = FL('KS', .60); GK = empty('Kid', (FL('KX', 0), FL('KY', -1.4), 0), (0, 0, FL('KR', -6))); GK.scale = (KS,)*3; bpy.context.view_layer.update()
P = Person(GK, dict(top='shr', pants='pnt', hand='sk', skin='sk', boot='boot', sole='gum', sleeve='shr', fore='shr'), hip=(0, 0, 2.0), chest=(-4, 0, 3), hands=((-2.05, -.95, 2.95), (1.55, -.85, 2.35)), poles=((-1, .5, -.4), (1, .7, -.2)), feet=((-.66, -.05, .1), (.66, .10, .1)), head=(-5, 4, 5), seed=5, step=PS*.45, clamp=True); cute(P.HB, look=.0, o=.002); mouth(P.HB, -.30, .13, .05, 'lip', .016)
[sculpt('Shd', lambda p, sx=sx: cap(p, (sx*.70, 0, .60), (sx*1.44, 0, .66), .43)+folds(p, .02, 5, 2.), (min(sx*.3, sx*1.95), -.6, .1), (max(sx*.3, sx*1.95), .6, 1.2), PS*.45, 'shr', P.C) for sx in (-1, 1)]; rim(1.03, .53, -.90, .07, 'boot', P.C); rbox('Bkl', (.14, .04, .12), 'gold', P.C, (0, -.60, -.90), .03)
gh = rnd(8); mesh_join([shard((x, -.60, .52), (gh.uniform(-.3, .3), -.12, -1), gh.uniform(.26, .46), .10, .035, gh.uniform(-.4, .4), (1, 0, 0), g=(0, 0, 0)) for x in np.linspace(-.56, .56, 20)]+[shard((s*.60, y, .52), (s*.12, 0, -1), gh.uniform(.45, .75), .11, .04, gh.uniform(-.3, .3), (0, 1, 0), g=(0, 0, 0)) for s in (-1, 1) for y in np.linspace(-.52, .56, 14)]+[shard((x, .60, .52), (0, .1, -1), gh.uniform(.7, 1.), .11, .04, .1, (1, 0, 0), g=(0, 0, 0)) for x in np.linspace(-.6, .6, 14)], 'h0', P.HB); sculpt('Hcp', lambda p: np.maximum(box(p, (0, .02, .40), (.655, .645, .40), .24), .46-p[..., 2]), (-.8, -.8, .4), (.8, .8, .95), .02, 'h0', P.HB)
# paper crown with tape and a crayon star
n = 160; t = np.linspace(0, 1, n+1); x, y = rrect(t, .70, .69, 4.); zt = .98+.26*np.abs(((t*9+.5) % 1)*2-1); v = [(a, b, .46) for a, b in zip(x, y)]+[(a*1.05, b*1.05, z) for a, b, z in zip(x, y, zt)]; o = mesh('Pcr', v, [(i, i+1, n+2+i, n+1+i) for i in range(n)], 'crd', P.HB, False); o.location = (0, 0, .02); o.rotation_euler = (D(4), D(-5), 0); so = o.modifiers.new('S', 'SOLIDIFY'); so.thickness = .035; stp = [(.10*(1 if i % 2 == 0 else .45)*cos(pi/2+i*pi/5), .10*(1 if i % 2 == 0 else .45)*sin(pi/2+i*pi/5)) for i in range(10)]
for i, (x_, c) in enumerate(((-.38, 'cap'), (0, 'cap'), (.38, 'cap'))): e = empty('St', (x_, -.785, .70), (0, 0, 0), P.HB); mesh('Str', [(a*1.3, 0, b*1.3) for a, b in stp], [tuple(range(10))], c, e, False)

[rbox('Btn', (.045, .02, .045), 'boot', P.C, (0, -.545, z), .02) for z in (.42, .05, -.32)]; rbox('Pkt', (.24, .025, .22), 'pch', P.C, (.48, -.535, .10), .03); tubes('PkS', [([(.48+.21*x, -.565, .10+.19*z) for x, z in ((-1, 1), (-1, -1), (1, -1), (1, 1), (-1, 1))], .012)], 'whitep', P.C, 5); rbox('Kpt', (.24, .03, .22), 'pch', P.sh[1], (0, -.47, -.10), .03); tubes('PlK', [([(x, -.555, .95), (x, -.555, -.8)], .010) for x in (-.10, .10)], 'whitep', P.C, 5)
# wooden sword, point resting on the floor
hd = npa(P.ha[0].matrix_local.translation); SW = empty('Sw', tuple(hd), (FL('SWX', 3), FL('SWY', 5), 8), GK); bz = -hd[2]+.03; sculpt('SwB', lambda p: np.maximum(box(p, (0, 0, (bz-.35)/2), (.235, .06, (-.35-bz)/2), .03), (np.abs(p[..., 0])*.72-(p[..., 2]-bz)*.7)-.0), (-.35, -.12, bz-.05), (.35, .12, -.2), PS*.3, 'wsw', SW); boards('SwG', [((0, 0, -.38), (.66, .11, .10), None, 0), ((0, 0, .06), (.085, .075, .42), None, 2), ((0, 0, .52), (.13, .11, .11), None, 2)], 'wsw', SW, .03); tubes('SwR', [([(.105*cos(t), .095*sin(t), -.26+t*.0085) for t in np.linspace(0, 60, 400)], .024)], 'cap', SW, 6)
# the red blanket cape: long, spread over the squares behind him
def cape(u, v):
    a = (u-.5)*2; w = 1.02+1.55*v**.9; f = .16*sin(u*26+.6*sin(v*5))*v**.7; z = 1.02-3.05*min(1, v/.80); 
    if v > .80: q3 = (v-.80)/.20; return (a*w*(1+.10*q3), .60+1.15*.80**1.3+2.0*q3+f, z+.07+.10*abs(sin(u*26))*(1-q3))
    return (a*w, .60+1.15*v**1.3+f-.34*(abs(a)**3)*(1-v), z+.0)
drape('Cap', cape, 110, 70, 'cap', P.C, .05); tubes('CpH', [([tuple(cape(u, 1.)) for u in np.linspace(0, 1, 110)], .06)], 'gold', P.C, 7); sculpt('Knt', lambda p: su(ell(p, (0, -.62, .98), (.17, .12, .14)), su(path(p, [((-.95, -.25, 1.04), .13), ((-.45, -.56, 1.02), .11), ((0, -.62, .98), .10)], .04), path(p, [((.95, -.25, 1.04), .13), ((.45, -.56, 1.02), .11), ((0, -.62, .98), .10)], .04), .04), .05)+folds(p, .015, 3, 3.), (-1.2, -.9, .7), (1.2, .1, 1.3), PS*.35, 'cap', P.C); drape('Kn2', lambda u, v: ((u-.5)*.22*(1+.8*v)-.12-.10*v, -.70-.05*v, .92-.55*v+.02*sin(u*9)), 10, 14, 'cap', P.C, .04); drape('Kn3', lambda u, v: ((u-.5)*.22*(1+.8*v)+.12+.13*v, -.69-.05*v, .92-.46*v+.02*sin(u*9)), 10, 14, 'cap', P.C, .04)
# gold leaf falling
GL = []; 
for i in range(int(260)): x, y, z = gr.uniform(-6.5, 6.5), gr.uniform(-4.5, 7), gr.uniform(.2, 17); s = gr.uniform(.03, .085); R3 = npa(Euler((gr.uniform(0, 6), gr.uniform(0, 6), gr.uniform(0, 6))).to_matrix())*s; GL.append(np.column_stack([R3, (x, y, z)])) if not (abs(x) < 1.6 and y < -1 and z < 4) else None
stamp('Glf', npa([(-1, -.7, 0), (.6, -1, .2), (1.1, .5, 0), (-.3, 1, .25), (-1.1, .3, 0)]), [(0, 1, 3), (1, 2, 3), (0, 3, 4)], npa(GL), 'gold', None, False); stamp('Gl2', npa([(-1, -.7, 0), (.6, -1, .1), (1.1, .5, 0), (-.3, 1, .15), (-1.1, .3, 0)]), [(0, 1, 3), (1, 2, 3), (0, 3, 4)], npa([np.column_stack([npa(Euler((gr.uniform(-.2, .2), gr.uniform(-.2, .2), gr.uniform(0, 6))).to_matrix())*gr.uniform(.04, .09), (gr.uniform(-6, 6), gr.uniform(-5.4, 7), .015)]) for _ in range(150)]), 'gold', None, False)
# ---------------------------------------------------------------- light and camera
world((.10, .11, .15), FL('AMB', .16), top=(.16, .17, .22)); sp_ = spot('Spt', (0, -17, FL('SPZ', 3.2)), (0, 9, 7.2), FL('SPE', 11500), (1., .84, .62), 52, .10, .5); sp_.visible_glossy = False
lamp('Rl', (-9, 3, 13), (-3, 0, 4), 3, FL('RL', 1000), (.60, .74, 1.)); lamp('Rr', (9, 3, 13), (3, 0, 4), 3, FL('RL', 1000), (.60, .74, 1.)); lamp('Top', (0, -5, 15), (0, -1.5, 1), 2.5, FL('TOP', 260), (1., .88, .70)); lamp('Edg', (0, -15, 3), (0, -5.6, -1.4), 6, FL('EDG', 420), (1., .86, .66)); lamp('Bk', (0, 5.6, 9), (0, -1.4, 2.5), 2, FL('BK', 500), (1., .72, .42))
[setattr(bpy.data.objects[n], 'visible_glossy', False) for n in ('Bk', 'Top', 'Edg')]; lamp('TxR', (0, -20, -7.5), (0, -5.6, -1.6), 9, FL('TXR', 900), (1., .86, .62))
camera((0, -34, FL('CZ', 7.2)), (0, 0, FL('AZ', 4.55)), FL('LENS', 70), fstop=FL('FST', 1.4), focus=(0, -1.6, 3)); bpy.context.view_layer.update()
shoot(bounces=7)
