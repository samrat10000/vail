"""HOLD FAST: a small wooden ship climbs into the barrel of a giant breaking wave, the captain on the bow points his cutlass at it. Low storm sun behind, warm lanterns. CPU only."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1]); q_ = os.environ.get
for f_ in ('kit.py', 'folk.py', 'gothkit.py', 'getaway_station.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(5); g = np.random.default_rng(5); FL = lambda n, d: float(q_(n, d)); PS = FL('PS', .05); WD = FL('WD', .5); DN = FL('DN', .4); silver()
CAM = npa([FL('CX', .2), FL('CY', -15.), FL('CZ', 3.1)])
# ---------------------------------------------------------------- the ship, bow to local -Y
SH = empty('Ship', (FL('SX', 1.7), FL('SY', 1.6), FL('SZ', .75)), (FL('PITCH', -15), FL('ROLL', 9), FL('YAW', -37)))
def pw(x, p): return np.maximum(x, 0)**p
def Wd(s): s = np.asarray(s, 'f8'); return .05+2.2*pw(1-pw(1-np.minimum(s/.46, 1), 2.1), .62)*(1-.20*pw((s-.7)/.3, 2))
def Zr(s): s = np.asarray(s, 'f8'); return 2.35+1.55*pw((.36-s)/.36, 1.5)+1.95*pw((s-.55)/.45, 1.4)
def hull(s, t, sg=1, off=0.):
    s, t = np.asarray(s, 'f8'), np.asarray(t, 'f8'); w = Wd(s)*pw(np.sin(np.clip(t, 0, 1.2)*pi/2), .62)*(1-.10*pw((t-.6)/.4, 2))+off; y = -6.2+12.2*s-1.15*t*pw(1-s, 5)-off*.6*pw(1-s/.2, 1); return np.stack(np.broadcast_arrays(sg*w, y, -1.2+(Zr(s)+1.2)*t), -1)
def hn(s, t, sg=1): a = hull(s+.004, t, sg)-hull(s-.004, t, sg); b = hull(s, t+.004, sg)-hull(s, t-.004, sg); n = np.cross(a, b); n = n/np.linalg.norm(n); return n*np.sign(n[0]*sg or 1)
def wood_(name, a, b, dark, r=.5, coat=.35, axis=(9, .8, 9), sc=3.):
    """plank wood: long grain, one tone per plank, dark seams, wet coat"""
    k = pbr(name, a, r, 0, .5, coat=coat); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = axis; k.l(k.coord(), mp.inputs[0]); n = k.n('TexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = 9; n.inputs['Roughness'].default_value = .65; n.inputs['Distortion'].default_value = .8; k.l(mp.outputs[0], n.inputs['Vector']); gi = k.n('NewGeometry')
    c = k.mix(gi.outputs['Random Per Island'], a, b); c = k.mix(k.ramp(n.outputs[0], .48, .72), c, dark); c = k.mix(k.math('MULTIPLY', cavity(k, .10), .85), c, tuple(x*.18 for x in dark)); c = k.mix(k.math('MULTIPLY', k.edge(.012), .30), c, tuple(min(1, x*1.7+.05) for x in a)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(n.outputs[0], .45, .02, k.bump(k.noise(5, 4), .2, .05)), k.b.inputs['Normal']); return k
wood_('oak', (.34, .165, .062), (.22, .095, .035), (.075, .030, .012)); wood_('oakd', (.12, .055, .024), (.075, .034, .016), (.022, .010, .006)); wood_('redp', (.46, .028, .018), (.36, .020, .014), (.17, .010, .008), .38, .5); wood_('navy', (.018, .055, .085), (.012, .040, .065), (.005, .014, .022), .38, .5); wood_('deckw', (.46, .30, .15), (.36, .22, .10), (.16, .085, .035), .55, .3); wood_('spar', (.38, .19, .075), (.30, .14, .05), (.12, .05, .02), .45, .4, (9, 9, .8))
metal('gold', (1., .60, .19), (.05, .018, .004), .24, 2.2, .6, .12); metal('iron', (.16, .16, .17), scale=3., r=.38); metal('brass', (.85, .52, .18), (.03, .015, .005), .26, 2.5); emit('lampg', (1., .50, .14), 16.); emit('winl', (1., .48, .13), 5.); cloth('ropem', (.50, .36, .19), (.26, .17, .08), weave=160, r=.8); cloth('ropeb', (.045, .035, .028), weave=160, r=.7)
NST = 15; pv, pf, pm = {}, {}, {}
for sg in (-1, 1):
    for j in range(NST):
        t0, t1 = j/NST, (j+1)/NST; cuts = np.sort(np.r_[0, np.linspace(.22, .82, 3)+g.uniform(-.09, .09, 3), 1]); key = 'redp' if j in (10, 11) else 'navy' if j >= 12 else 'oakd' if j in (9, ) else 'oak'
        for a, b in zip(cuts, cuts[1:]):
            n = max(6, int((b-a)*70)); s = np.linspace(a+.0012, b-.0012, n); L = pv.setdefault(key, []); F_ = pf.setdefault(key, []); o = pm.get(key, 0)
            rows = [hull(s, np.full(n, t0), sg, -.03), hull(s, np.full(n, t0), sg, .055), hull(s, np.full(n, (t0+t1)/2), sg, .045), hull(s, np.full(n, t1-.004), sg, .022), hull(s, np.full(n, t1-.004), sg, -.03)]; L.append(np.vstack(rows))
            for r_ in range(4): F_ += [(o+r_*n+i, o+r_*n+i+1, o+(r_+1)*n+i+1, o+(r_+1)*n+i) for i in range(n-1)]
            pm[key] = o+5*n
for key in pv: mesh('Strake_'+key, np.vstack(pv[key]), np.array(pf[key]), key, SH)
nl = [(hull(s, (j+f)/NST, sg, .058), hn(s, (j+f)/NST, sg)) for sg in (-1, 1) for j in range(4, NST) for s in np.linspace(.03, .97, 30) for f in (.25, .72)]; rivets([a for a, _ in nl], [b for _, b in nl], .020, 'iron', SH)
ss = np.linspace(0, 1, 160)
for t, r_, m_ in ((1.0, .085, 'gold'), (.995, .05, 'oakd'), (.80, .055, 'gold'), (.665, .050, 'gold'), (.60, .075, 'oakd')): tubes('Wale', [(hull(ss, np.full(160, t), sg, .06), r_) for sg in (-1, 1)], m_, SH, 10)
tubes('Bead', [(hull(ss, np.full(160, .90), sg, .055), .020) for sg in (-1, 1)], 'gold', SH, 8)
rivets([hull(s, .73, sg, .075) for sg in (-1, 1) for s in np.linspace(.02, .98, 46)], [hn(s, .73, sg) for sg in (-1, 1) for s in np.linspace(.02, .98, 46)], .046, 'gold', SH)             # gold studs on the red band
tubes('Scroll', [([hull(s0+.012*r_*cos(a)*1.0, .90+.030*r_*sin(a)*(1 if i % 2 else -1), sg, .07) for a, r_ in zip(np.linspace(0, 3.4*pi, 44), np.linspace(1.5, .15, 44))], np.linspace(.024, .012, 44)) for sg in (-1, 1) for i, s0 in enumerate(np.linspace(.05, .95, 30))], 'gold', SH, 7)
stem = spline([(0, -5.5, -1.6, .20), (0, -6.25, -.6, .20), (0, -6.75, .8, .19), (0, -7.25, 2.2, .18), (0, -7.55, 3.5, .16)], 40); tubes('Stem', [(stem[:, :3], stem[:, 3])], 'oakd', SH, 14); tubes('StemG', [(stem[:, :3]+npa([0, -.17, .03]), .055)], 'gold', SH, 10)
# gun ports: glow inside, red lid lifted, brass muzzle
for sg in (-1, 1):
    for s in (.27, .40, .53, .66):
        c, n = hull(s, .665, sg, .04), hn(s, .665, sg); c[2] -= .42; e = empty('Port', tuple(c), (0, 0, 0), SH); e.rotation_euler = V((n[0], n[1], 0)).to_track_quat('-Y', 'Z').to_euler(); rbox('Glow', (.23, .02, .21), 'winl', e, (0, -.03, 0), .01); [rbox('Fr', h_, 'gold', e, l_, .02) for h_, l_ in (((.29, .07, .035), (0, -.06, .235)), ((.29, .07, .035), (0, -.06, -.235)), ((.035, .07, .25), (-.26, -.06, 0)), ((.035, .07, .25), (.26, -.06, 0)))]; rbox('Lid', (.25, .025, .22), 'redp', e, (0, -.24, .43), .02, rot_=(-62, 0, 0)); tubes('Gun', [([(0, .1, 0), (0, -.50, .01)], .105), ([(0, -.42, .01), (0, -.54, .01)], .135), ([(0, -.20, .005), (0, -.25, .005)], .125)], 'brass', e, 18); tubes('Bore', [([(0, -.545, .01), (0, -.550, .01)], .075)], 'pupil', e, 14) if 'pupil' in M else None
# decks, bulkheads with lit doors and windows
def deck(s0, s1, z, name):
    n = 16; ys_ = []
    for i in range(-n, n):
        x0 = i*2.3/n; x1 = x0+2.3/n-.012; sv = np.linspace(s0, s1, 60); ok = Wd(sv)*.94 > max(abs(x0), abs(x1)); 
        if ok.sum() < 3: continue
        sv = sv[ok]; y0, y1 = -6.2+12.2*sv[0], -6.2+12.2*sv[-1]; b = len(ys_)*8; ys_.append([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), (x0, y0, z-.08), (x1, y0, z-.08), (x1, y1, z-.08), (x0, y1, z-.08)])
    F_ = [tuple(b*8+i for i in f) for b in range(len(ys_)) for f in ((0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0))]; mesh(name, [p for a in ys_ for p in a], F_, 'deckw', SH, False)
deck(.0, .27, 2.75, 'Fore'); deck(.25, .68, 1.55, 'Waist'); deck(.66, 1., 3.05, 'Quarter')
def bulk(y, z0, z1, w, face):
    for i in range(-8, 8): rbox('BP', (w/16-.006, .05, (z1-z0)/2), 'oak', SH, ((i+.5)*w/8, y, (z0+z1)/2), .012)
    rbox('BR', (w, .09, .06), 'gold', SH, (0, y+face*.04, z1+.02), .03); rbox('Dr', (.30, .06, .52), 'redp', SH, (0, y+face*.05, z0+.54), .03); rbox('DrW', (.17, .065, .16), 'winl', SH, (0, y+face*.06, z0+.74), .02)
    for x in (-.95, .95): rbox('Win', (.26, .06, .22), 'winl', SH, (x, y+face*.04, z0+.75), .02); [rbox('Mu', h_, 'gold', SH, (x+l_[0], y+face*.08, z0+.75+l_[1]), .012) for h_, l_ in (((.29, .05, .03), (0, .23)), ((.29, .05, .03), (0, -.23)), ((.03, .05, .25), (-.27, 0)), ((.03, .05, .25), (.27, 0)), ((.018, .04, .22), (0, 0)), ((.26, .04, .018), (0, 0)))]
bulk(1.95, 1.55, 3.05, 2.0, -1); bulk(-2.95, 1.55, 2.75, 1.95, 1)
bp = lathe([(0, .055), (.05, .062), (.10, .030), (.22, .062), (.34, .026), (.42, .05), (.46, .05)], 12); XB = [np.column_stack([np.eye(3), (*hull(s, 1., sg, .02)[:2], hull(s, 1., sg)[2]+.03)]) for sg in (-1, 1) for s in np.linspace(.03, .985, 58)]; stamp('Balus', npa(bp[0]), bp[1], npa(XB), 'gold', SH); tubes('Rail', [(hull(ss, np.ones(160), sg, .02)+npa([0, 0, .52]), .075) for sg in (-1, 1)], 'oak', SH, 12)
dm = lathe([(-1, 0), (-.7, .7), (0, 1), (.7, .7), (1, 0)], 16); [stamp('Knob', npa(dm[0]), dm[1], npa([np.column_stack([np.eye(3)*r_, hull(s_, t_, sg, o_)+npa([0, 0, z_])]) for sg in (-1, 1) for s_ in (0, 1)]), m_, SH) for t_, r_, z_, o_, m_ in ((1., .115, .52, .02, 'gold'), (1., .13, 0, .06, 'gold'), (.80, .075, 0, .06, 'gold'), (.665, .07, 0, .06, 'gold'))]
# bow platform, bowsprit, figurehead with a lantern
rbox('Prow', (.62, .62, .07), 'deckw', SH, (0, -6.35, 4.10), .04); rbox('ProwG', (.66, .66, .035), 'gold', SH, (0, -6.35, 4.01), .03); tubes('Knee', [([(sx*.45, -5.95, 4.0), (sx*.16, -6.5, 2.8)], .07) for sx in (-1, 1)], 'oakd', SH, 9)
tubes('StemB', [([a+npa([0, .06, 0]), b+npa([0, .06, 0])], .235) for a, b in ((stem[i, :3], stem[i+2, :3]) for i in (10, 18, 26, 34))], 'gold', SH, 14)
BS0, BS1 = npa([0, -5.6, 3.55]), npa([0, -10.7, 5.05]); BSf = lambda t: BS0+(BS1-BS0)*t; tubes('Sprit', [([BSf(0), BSf(.5), BSf(1)], (.17, .14, .085))], 'spar', SH, 18); tubes('SpritB', [([BSf(t), BSf(t+.016)], .175-.07*t) for t in (.16, .36, .56, .76, .95)], 'gold', SH, 18); tubes('SpritR', [([BSf(t0+.0014*i)+npa([.165*cos(i*.3), 0, .165*sin(i*.3)]) for i in range(0, 86)], .022) for t0 in (.22, .62)], 'ropem', SH, 6)
FH = empty('Figure', (0, -7.75, 2.35), (24, 0, 0), SH)
def hoodf(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; o_ = ell(p, (0, .06, .60), (.40, .44, .47)); pk = path(p, [((0, .02, .92), .20), ((0, -.20, 1.10), .10), ((0, -.40, 1.13), .035)], .1); d = su(o_, pk, .16); ck = box(p, (0, .16, -.18), (.40+.10*np.clip(.2-z, 0, 1).max(), .30, .56), .20); d = su(d, ck, .14); a = np.arctan2(y-.16, x); d = d+.030*np.sin(a*13+z*2.2)*np.clip(.28-z, 0, .6)/.6
    w = .235*np.sqrt(np.clip(1-((z-.52)/.36)**2, 0, 1))*(1-.30*np.clip((z-.52)/.36, 0, 1)); hole = np.maximum(np.maximum(np.abs(x)-w, np.abs(z-.52)-.36), y+.10); d = np.maximum(d, -hole); lip = np.maximum(np.abs(np.abs(x)-w-.02)-.028, np.maximum(np.abs(z-.52)-.33, np.abs(y+.36)-.07)); return su(d, lip, .05)
sculpt('Hood', hoodf, (-.8, -.7, -.95), (.8, .9, 1.35), PS*.45, 'gold', FH); sculpt('Clasp', lambda p: ell(p, (0, -.26, .10), (.10, .05, .10)), (-.2, -.4, -.1), (.2, -.1, .3), .015, 'redp', FH); pbr('void', (.004, .004, .005), .9, 0, .1); sculpt('FFace', lambda p: ell(p, (0, .10, .54), (.27, .26, .33)), (-.4, -.3, .1), (.4, .5, 1.), PS*.5, 'void', FH); emit('eyeg', (1., .62, .2), 9.); [mesh('FE', [(sx*(.045), -.205, .555), (sx*.155, -.185, .605), (sx*.165, -.182, .575), (sx*.10, -.200, .525)], [(0, 1, 2, 3)], 'eyeg', FH, False) for sx in (-1, 1)]
sculpt('FArm', lambda p: np.minimum(path(p, [((-.40, .05, .12), .15), ((-.48, -.40, .04), .15), ((-.30, -.80, .20), .19)]), path(p, [((.40, .05, .12), .15), ((.48, -.40, .04), .15), ((.22, -.80, .18), .19)])), (-.8, -1.1, -.3), (.8, .4, .5), PS*.6, 'gold', FH); [sculpt('FHand', lambda p: su(ell(p, (0, 0, 0), (.10, .10, .11)), ell(p, (0, -.09, -.04), (.09, .09, .08)), .04), (-.2, -.25, -.2), (.2, .2, .2), .012, 'gold', FH).__setattr__('location', l_) for l_ in ((-.17, -.96, .24), (.08, -.96, .22))]
for sg in (-1, 1):                                                                        # wings swept back along the bow
    for i in range(9): a = D(8+i*9); L_ = 1.75-.10*i; p = [npa([sg*(.36+.22*t), .30+L_*t*cos(a)*.95, .22-.10*i*.35+L_*t*sin(a)*.62]) for t in np.linspace(0, 1, 10)]; tubes('Fea', [(p, .085*np.sin(np.linspace(.5, pi-.02, 10))+.004)], 'gold', FH, 8)
def lantern(parent, loc, s=1., power=60, name='Lan'):
    e = empty(name, loc, (0, 0, 0), parent); e.scale = (s,)*3; v, f = lathe([(-.26, .0), (-.26, .16), (-.21, .18), (-.20, .13), (.18, .13), (.19, .19), (.25, .15), (.34, .04), (.36, 0)], 8); 
    vv, ff = lathe([(-.19, .115), (.17, .115)], 8); mesh('Gl', vv, ff, 'lampg', e, False); vb, fb = lathe([(-.26, .0), (-.26, .16), (-.21, .18), (-.20, .12)], 8); mesh('Lb', vb, fb, 'gold', e, False); vt, ft = lathe([(.17, .12), (.18, .20), (.25, .15), (.34, .05), (.37, 0)], 8); mesh('Lt', vt, ft, 'gold', e, False); tubes('Lc', [([(cos(a)*.14, sin(a)*.14, -.21), (cos(a)*.14, sin(a)*.14, .19)], .017) for a in np.linspace(0, 2*pi, 6, endpoint=False)]+[([(.09*cos(a), 0, .42+.09*sin(a)) for a in np.linspace(0, 2*pi, 16)], .016)], 'gold', e, 6); d = point('LP', (0, 0, 0), power, (1., .50, .16), .10); d.parent = e; return e
lantern(FH, (-.04, -.98, -.18), 1.15, 90); lantern(SH, (0, 6.6, 6.25), 1.7, 160); lantern(SH, (-1.35, -2.8, 3.55), .9, 60); lantern(SH, (1.35, -2.8, 3.55), .9, 60)
# masts, yards, sails, rigging
MA = ((-2.75, 11.0, .18), (1.35, 11.4, .19), (4.7, 9.0, .15)); RG, RB = [], []
def canvas(name, c, d):
    k = pbr(name, c, .85, 0, .2, sheen=.25); n = k.noise(1.1, 9, rough=.68); f = k.noise(16, 6, rough=.75); uv = k.n('UVMap'); s = k.n('SeparateXYZ'); k.l(uv.outputs[0], s.inputs[0]); cc = k.mix(k.ramp(n, .36, .68), c, d); sm = k.math('PINGPONG', k.math('MULTIPLY', s.outputs[0], 8.), .5); se = k.math('SUBTRACT', 1, k.ramp(sm, .010, .035)); wt = k.ramp(k.math('ADD', k.math('MULTIPLY', s.outputs[1], -1), k.math('MULTIPLY', n, .5)), -.55, -.25); cc = k.mix(k.math('MULTIPLY', k.math('SUBTRACT', 1, wt), .55), cc, tuple(x*.45 for x in d)); cc = k.mix(k.math('MULTIPLY', se, .65), cc, tuple(x*.35 for x in d)); k.l(cc, k.b.inputs['Base Color']); w1 = k.n('TexWave', wave_type='BANDS', bands_direction='X'); w1.inputs['Scale'].default_value = 40; k.l(k.co, w1.inputs['Vector']); k.l(k.bump(se, .5, .03, k.bump(f, .3, .015, k.bump(n, .5, .10))), k.b.inputs['Normal']); tr = k.n('BsdfTranslucent'); k.l(cc, tr.inputs[0]); mx = k.n('MixShader'); mx.inputs[0].default_value = .42; k.l(k.b.outputs[0], mx.inputs[1]); k.l(tr.outputs[0], mx.inputs[2]); k.l(mx.outputs[0], k.out.inputs[0])
canvas('sail', (.80, .70, .52), (.50, .38, .24)); canvas('sailr', (.52, .035, .022), (.24, .014, .012)); pbr('emb', (.44, .020, .014), .8); pbr('embk', (.02, .012, .010), .8)
def grid(name, f, nu, nv, mat, parent, thick=.02, holes=None, mask=None):
    U_, V_ = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv)); P = f(U_.ravel(), V_.ravel()); F_ = np.array([(j*nu+i, j*nu+i+1, (j+1)*nu+i+1, (j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)]); cu, cv = (U_[:-1, :-1]+.5/nu).ravel(), (V_[:-1, :-1]+.5/nv).ravel()
    if mask is not None: F_ = F_[mask(cu, cv)]
    m = bpy.data.meshes.new(name); m.from_pydata(P.tolist(), [], F_.tolist()); uvl = m.uv_layers.new(name='UVMap'); vi = np.empty(len(m.loops), 'i4'); m.loops.foreach_get('vertex_index', vi); uvl.data.foreach_set('uv', np.stack([U_.ravel()[vi], V_.ravel()[vi]], 1).astype('f4').ravel()); m.polygons.foreach_set('use_smooth', [True]*len(m.polygons)); o = link(name, m, mat, parent)
    if thick: o.modifiers.new('s', 'SOLIDIFY').thickness = thick
    return o
def square(y, z0, h, w0, w1, bil, seed, mat='sail', emblem=False):
    """square sail: v runs down. wind comes from the stern so it bellies to the bow"""
    h_ = np.random.default_rng(seed); ph = h_.uniform(0, 6, 4)
    def f(u, v, o=0.):
        w = w0+(w1-w0)*v; x = (u-.5)*w*(1-.05*np.sin(pi*v)); b = bil*np.sin(pi*np.clip(u, .0, 1))**.75*np.sin(pi*(.10+.80*v))**.9; rf = .055*np.sin(u*8*pi+ph[0])*v*(1-v)*2+.05*np.sin(u*21+v*9+ph[1])*(.3+v)*.6; sc_ = .055*np.abs(np.sin(u*6*pi))*(1-v)**4; edge_ = .26*np.sin(pi*u)*v**3; P3 = np.stack([u*3, v*3, u*0+seed], -1).astype('f4'); return np.stack([x, y-.20-b-rf-.09*fnoise(P3, 2., seed, 3)-o, z0-h*v-sc_+edge_], -1)
    tr = [(h_.uniform(.08, .92), h_.uniform(.03, .10), h_.uniform(.010, .028)) for _ in range(5)]; hs = [(h_.uniform(.12, .88), h_.uniform(.25, .8), h_.uniform(.010, .028)) for _ in range(5)]
    def mask(u, v):
        n = fnoise(np.stack([u*9, v*9, u*0+seed], -1).astype('f4'), 2., 3, 3); k_ = v < 1-.030*(1+n)-0
        for a, d, r in tr: k_ &= ~((np.abs(u-a-.02*n) < r*(1-(1-v)/d)) & (v > 1-d))
        for a, b, r in hs: k_ &= np.hypot(u-a, (v-b)*h/w0) > r*(.7+.8*n)
        return k_
    N_ = int(260*min(1, DN+.45)); grid('Sail', f, N_, N_, mat, SH, .02, mask=mask)
    if emblem:                                                                    # a blocky open hand with an eye in the palm
        def hand(u, v):
            x, z = (u-.5)*w0*1.15, -(v-.52)*h; c = np.stack([x, x*0, z], -1).astype('f4'); s_ = emblem; c = c/s_; d = box(c, (0, 0, -.30), (.50, 1, .42), .16)
            for i, (a, l) in enumerate(((-.375, .42), (-.125, .60), (.125, .56), (.375, .38))): d = np.minimum(d, box(c, (a, 0, .05+l/2), (.105, 1, l/2+.12), .09))
            d = np.minimum(d, path(c*npa([1, 0, 1], 'f4'), [((.42, 0, -.42), .15), ((.80, 0, -.02), .12)])); ey = np.maximum(np.hypot(c[..., 0], c[..., 2]+.30+.22)-.40, np.hypot(c[..., 0], c[..., 2]+.30-.22)-.40); ir = np.hypot(c[..., 0], c[..., 2]+.30)-.10; d = np.maximum(d, -ey); d = np.minimum(d, ir); wr = fnoise(np.stack([u*40, v*40, u*0], -1).astype('f4'), 1.5, 2, 3); return (d < 0) & (wr < .62) & mask(u, v)
        grid('Emb', lambda u, v: f(u, v, .040), 520, 520, 'emb', SH, 0, mask=hand); grid('EmbB', lambda u, v: f(u, v, -.040), 520, 520, 'emb', SH, 0, mask=hand)
    yd = lambda z, w: ([(x*w/2, y-.16, z) for x in (-1.10, -.5, 0, .5, 1.10)], (.045, .085, .10, .085, .045)); tubes('Yard', [yd(z0+.08, w0)], 'spar', SH, 12); tubes('Rob', [([(x, y-.16+.12*cos(a), z0+.07+.12*sin(a)) for a in np.linspace(0, 2*pi, 14)], .022) for x in np.linspace(-w0*.49, w0*.49, 15)], 'ropem', SH, 6)
    for vv in (.22, .36): RG.extend([([f(u, vv, .02), f(u, vv+.028, .045), f(u+.004, vv+.085, .03)], .014) for u in np.linspace(.05, .95, 19)])
    tubes('Bolt', [(np.stack([f(np.array(u0), np.array(v), .0) for v in np.linspace(0, .97, 40)]), .026) for u0 in (.0, 1.)], 'ropem', SH, 6)
    for sx in (-1, 1): RB.append(([f(np.array(.5+sx*.5), np.array(.97)), (sx*1.9, y+1.6, 2.7)], .018)); RB.append(([(sx*w0*.55, y-.16, z0+.08), (0, y+2.4, z0-.6)], .016)); RB.append(([(sx*w0*.5, y-.16, z0+.08), (0, y, z0+1.1)], .016))
for i, (y, h, r) in enumerate(MA):
    tubes('Mast', [([(0, y, 1.0), (0, y+.05, h*.5), (0, y+.15, h)], (r*1.1, r*.9, r*.38))], 'spar', SH, 20); tubes('MB', [([(0, y+.15*(z/h)**2, z), (0, y+.15*(z/h)**2, z+.07)], r*(1.12-.55*z/h)+.02) for z in np.linspace(2.2, h*.95, 8)], 'iron', SH, 20); tubes('Ball', [([(0, y+.15, h), (0, y+.15, h+.14)], (.09, .02))], 'gold', SH, 12)
    v, f = lathe([(0, .34), (.05, .40), (.40, .50), (.45, .50), (.45, .44), (.08, .34), (.06, 0)], 20); o = mesh('Top', v, f, 'oak', SH, False); o.location = (0, y+.05, h*.61); tubes('TopR', [([(.50*cos(a), y+.05+.50*sin(a), h*.61+.44) for a in np.linspace(0, 2*pi, 30)], .035)], 'gold', SH, 8)
    for sx in (-1, 1):                                                            # shrouds with ratlines
        s0 = (y+6.2)/12.2; top = npa([sx*.18, y+.05, h*.61]); ft = [hull(s0+ds, 1., sx, .22)+npa([0, 0, -.25]) for ds in np.linspace(-.035, .085, 6)]; RB += [([p, top], .022) for p in ft]; RB += [([p*(1-t)+top*t-npa([0, 0, .012]) for p in ft], .013) for t in np.linspace(.05, .93, 30)]; RB += [([ft[0]*(.0)+top, (0, y+.13, h*.93)], .016)]; rivets(ft, [(sx, 0, .2)]*6, .075, 'iron', SH); rbox('Chan', (.13, .85, .04), 'oakd', SH, tuple((ft[0]+ft[-1])/2+npa([-sx*.08, 0, -.06])), .02)
square(MA[0][0], 7.1, 2.9, 3.7, 4.2, 1.05, 3); square(MA[0][0], 10.35, 3.0, 3.1, 3.9, .95, 4, emblem=1.42); square(MA[1][0], 7.6, 3.6, 4.3, 5.0, 1.15, 5, emblem=0); square(MA[1][0], 10.7, 2.75, 3.2, 4.1, .95, 6, 'sailr'); square(MA[2][0], 8.4, 2.4, 2.4, 3.1, .7, 8, 'sailr')
tipz = lambda i, t=1: npa([0, MA[i][0]+.15, MA[i][1]*t]); stays = [(tipz(0, .60), tipz(1, .95)), (tipz(1, .62), tipz(2, .95)), (npa([0, 6.6, 5.2]), tipz(2, .97))]; RB += [([a*(1-t)+b*t-npa([0, 0, .10*4*t*(1-t)]) for t in np.linspace(0, 1, 16)], .026) for a, b in stays]
def tri(a, b, c, bel, mat, seed): a, b, c = map(npa, (a, b, c)); nn = np.cross(b-a, c-a); nn = nn/np.linalg.norm(nn); grid('Jib', lambda u, v: a[None]*(1-v)[:, None]+(b[None]*(1-u)[:, None]+c[None]*u[:, None])*v[:, None]+nn[None]*(bel*np.sin(pi*u)*np.sin(pi*v*.92)*v+.03*np.sin(u*14+v*9))[:, None], 70, 70, mat, SH, .018); RB.append(([c, (nn[0]*.3+1.3, -3.6, 3.2)], .018))
tubes('RigB', RB, 'ropeb', SH, 6); tubes('RigG', RG, 'ropem', SH, 6)
FLG = tipz(1, 1.0); drape('Flag', lambda u, v: tuple(FLG+npa([.10+2.1*u, .15*sin(u*9)*u, .0-.62*v*(1-.45*u)+.16*sin(u*8+.6)*u])), 60, 16, 'sailr', SH, .012); drape('Pen', lambda u, v: tuple(tipz(0, 1.)+npa([.08+1.6*u, .14*sin(u*10+1)*u, -.30*v*(1-.85*u)+.14*sin(u*9)*u])), 50, 8, 'sail', SH, .012)
# deck clutter
def barrel(x, y, z, s=1., rot_=(0, 0, 0)): e = empty('Brl', (x, y, z), rot_, SH); e.scale = (s,)*3; [mesh('Stave', *lathe([(-.42, .27), (-.2, .335), (0, .35), (.2, .335), (.42, .27), (.42, 0)], 18), 'oak', e)]; tubes('Hoop', [([(r_*cos(a), r_*sin(a), z_) for a in np.linspace(0, 2*pi, 30)], .024) for z_, r_ in ((-.36, .30), (-.14, .35), (.14, .35), (.36, .30))], 'iron', e, 7)
for a in ((-1.25, -.5, 2.0), (-1.3, .3, 2.0), (1.3, .7, 2.0), (-1.2, 1.2, 2.0), (1.45, 3.1, 3.45, .9), (-1.5, 3.4, 3.45, .9)): barrel(*a)
tubes('Coil', [([(1.15+r_*cos(a), -.9+r_*sin(a), 1.60+.055*i) for a in np.linspace(0, 2*pi, 30)], .035) for i in range(4) for r_ in (.22, .30, .38)], 'ropem', SH, 6)
WHL = empty('Wheel', (0, 3.4, 3.75), (0, 0, 0), SH); tubes('Whl', [([(.42*cos(a), 0, .42*sin(a)) for a in np.linspace(0, 2*pi, 40)], .045)], 'oak', WHL, 9); tubes('Spk', [([(0, 0, 0), (.62*cos(a), 0, .62*sin(a))], .028) for a in np.linspace(0, 2*pi, 8, endpoint=False)], 'gold', WHL, 8); rbox('WhS', (.12, .12, .42), 'oakd', SH, (0, 3.55, 3.4), .03)
# stern cabin: carved gallery you catch past the sails
rbox('Tran', (1.65, .16, 1.05), 'oak', SH, (0, 5.95, 4.0), .06); tubes('TranG', [([(x, 6.0+.05, 5.05+.45*cos(x/1.7*pi/2)) for x in np.linspace(-1.75, 1.75, 40)], .10)], 'gold', SH, 10)
# ---------------------------------------------------------------- people
skinmat('skin1', (.86, .60, .44)); skinmat('skin2', (.42, .23, .13)); skinmat('skin3', (.70, .45, .30)); facemats((.05, .42, .40)); hairmat('hairk', (.030, .016, .012), (.20, .09, .05)); hairmat('hairo', (.40, .12, .03), (.70, .28, .08)); hairmat('hairb', (.55, .38, .16), (.85, .66, .34))
cloth('coat', (.48, .022, .020), (.24, .010, .012), 60, .7, .45, .35); cloth('vest', (.80, .72, .56), (.52, .42, .28), 60); cloth('trou', (.045, .050, .065), (.02, .022, .030), 60); cloth('blk', (.020, .018, .020), (.010, .009, .010), 60, .75); hide_('bootc', (.075, .036, .018)); pbr('solec', (.02, .012, .010), .7); hide_('beltc', (.12, .05, .02)); cloth('strip', (.74, .70, .60), (.45, .40, .32), 60); cloth('blu', (.06, .22, .32), (.03, .11, .17), 60); cloth('yelc', (.80, .46, .07), (.48, .24, .03), 60); metal('steel', (.62, .66, .70), scale=2.5, r=.18, wear=.8, hammer=.06); pbr('feath', (.92, .90, .84), .7, 0, .2, sheen=.4); pbr('pearl', (.9, .86, .8), .2, coat=.6)
CS = FL('CS', .58); G = empty('Captain', (0, -6.35, 4.17), (12, -6, FL('CR', 4)), SH); G.scale = (CS,)*3
P = Person(G, dict(top='coat', pants='trou', hand='skin1', skin='skin1', boot='bootc', sole='solec', sleeve='coat', fore='coat'), hip=(0, .10, 1.92), chest=(-4, 0, -8), hands=((-2.15, -.75, 5.95), (2.15, -.55, 3.7)), poles=((-1, .5, -.6), (1, .7, -.6)), feet=((-.62, -.55, .42), (.60, .55, .0)), head=(-6, 0, 20), seed=3, step=PS*.45, hand_dir=(((-.55, -.50, .30), (-.42, -.20, 1.)), None), clamp=True)
HB = P.HB; eyes(HB, 'iris', tilt=.28); spiky(HB, 'hairk', seed=6, n=150, wind=(.85, 0, -.1), up=.5)
plate_on_face('Patch', [(-.235+.155*cos(a), .0+.165*sin(a)) for a in np.linspace(0, 2*pi, 30, endpoint=False)], 'blk', HB, d=.022); tubes('PatchS', [([(-.62, -.55, .16), (-.38, -.625, .09), (0, -.625, .25), (.40, -.62, .38), (.62, -.50, .46)], .022)], 'blk', HB, 6)
gr = np.linspace(0, 1, 20); plate_on_face('Grin', [(-.17+.36*t, -.27-.05*sin(pi*t)+.04*t) for t in gr]+[(.19-.36*t, -.23-.17*sin(pi*t)+.0*t) for t in gr], 'pupil', HB, d=.083); plate_on_face('Teeth', [(-.13+.29*t, -.272-.045*sin(pi*t)+.03*t) for t in gr]+[(.16-.29*t, -.262-.10*sin(pi*t)) for t in gr], 'sclera', HB, d=.088); tubes('Scar', [([(.16, -.615, -.10), (.27, -.615, -.24)], .010)]+[([(.17+.04*i, -.615, -.17-.03*i+.03), (.21+.04*i, -.615, -.15-.03*i-.02)], .007) for i in range(3)], 'coat', HB, 5); tubes('Ear', [([(.64, -.05+.075*cos(a), -.20+.075*sin(a)) for a in np.linspace(0, 2*pi, 20)], .018)], 'gold', HB, 7)
# tricorn
HT = empty('Hat', (0, .02, .52), (-8, 6, 0), HB)
def brim(u, v): a = 2*pi*u; r = .56+.58*v; up = v**1.6*(.40+.20*np.cos(3*(a+pi/2)+pi)); rr_ = r*(1-.17*v*(1-np.cos(3*(a+pi/2)))/2); return (rr_*cos(a), rr_*sin(a), .02+up)
drape('Brim', brim, 120, 16, 'blk', HT, .05); sculpt('Crown', lambda p: box(p, (0, 0, .24), (.52, .50, .32), .20)+folds(p, .02, 3), (-.7, -.7, -.2), (.7, .7, .7), .024, 'blk', HT); tubes('BrimG', [([npa(brim(u, 1.0)) for u in np.linspace(0, 1, 140)], .040)], 'gold', HT, 8); tubes('Band', [([(.535*np.sign(cos(a))*abs(cos(a))**.4, .515*np.sign(sin(a))*abs(sin(a))**.4, .16) for a in np.linspace(0, 2*pi, 80)], .045)], 'coat', HT, 8)
fe = [npa(spline([(.35, .1, .35), (.62, .25, .80), (1.10, .30, 1.0), (1.65, .30, .85), (1.95, .30, .50)], 40))]; tubes('Quill', [(fe[0], np.linspace(.022, .006, 40))], 'feath', HT, 6); FT = []
for i in range(3, 40):
    for sd_ in (-1, 1):
        for j in range(5): w_ = .40*sin(pi*(i/40)**.7)+.05; t_ = fe[0][min(39, i+1)]-fe[0][i-1]; t_ /= np.linalg.norm(t_); n_ = np.cross(t_, npa([0, 1, 0])); FT.append(shard(fe[0][i], t_*.8+n_*sd_*.9+npa([0, g.normal()*.25, 0]), w_*g.uniform(.7, 1.05), .018, .004, g.uniform(-.2, .2), t_, n=7, g=(0, 0, -.5)))
locks('Plume', FT, 'feath', HT); sculpt('Badge', lambda p: box(p, (0, 0, 0), (.11, .03, .13), .03), (-.2, -.1, -.2), (.2, .1, .2), .012, 'gold', HT).location = (0, -.56, .22)
# coat: open front with gold edges, cuffs, epaulettes, tails blown to the right
C_ = P.C; sculpt('Vest', lambda p: box(p, (0, -.42, -.05), (.40, .125, .96), .06)+folds(p, .015, 9), (-.6, -.7, -1.2), (.6, -.1, 1.1), PS*.5, 'vest', C_); tubes('Lapel', [(spline([(s*.42, -.555, 1.0), (s*.40, -.565, .2), (s*.46, -.56, -1.0)], 30), .045) for s in (-1, 1)], 'gold', C_, 8); rivets([(s*.60, -.525, z) for s in (-1, 1) for z in np.linspace(.75, -.75, 6)], [(0, -1, 0)]*12, .062, 'gold', C_); rivets([(0, -.55, z) for z in np.linspace(.55, -.55, 6)], [(0, -1, 0)]*6, .040, 'gold', C_)
sculpt('Belt', lambda p: np.maximum(box(p, (0, 0, -.80), (1.08, .585, .15), .05), -box(p, (0, 0, -.80), (.9, .4, 1.), .05)), (-1.2, -.7, -1.05), (1.2, .7, -.55), PS*.5, 'beltc', C_); tubes('Buckle', [([(x*.22, -.62, -.80+z*.17) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], .040)], 'gold', C_, 8); sculpt('Sash', lambda p: np.maximum(np.abs(np.abs(p[..., 0]*.70+p[..., 2]*.72)-.0)-.13, box(p, (0, 0, 0), (1.04, .57, 1.02), .15))+0*p[..., 0], (-1.2, -.7, -1.1), (1.2, .7, 1.1), PS*.5, 'beltc', C_)
drape('Crav', lambda u, v: ((u-.5)*(.30+.22*v), -.60-.05*sin(u*20)*v-.03, .92-.55*v+.05*sin(u*9)), 24, 14, 'feath', C_, .03)
for s, l in ((-1, P.lo[0]), (1, P.lo[1])): sculpt('Cuff', lambda p: np.maximum(box(p, (0, 0, -.62), (.56, .56, .24), .10), -box(p, (0, 0, -.8), (.40, .40, .4), .08)), (-.7, -.7, -1.), (.7, .7, -.3), PS*.5, 'coat', l); [rim(.555, .555, z, .038, 'gold', l) for z in (-.40, -.84)]; rivets([(x, y_, -.62) for x, y_ in ((-.57, 0), (.57, 0), (0, -.57), (0, .57))], [(-1, 0, 0), (1, 0, 0), (0, -1, 0), (0, 1, 0)], .05, 'gold', l)
for sx in (-1, 1): e = empty('EpE', (sx*1.30, 0, 1.02), (0, sx*16, 0), C_); sculpt('Epau', lambda p: su(box(p, (0, 0, .05), (.50, .44, .075), .06), ell(p, (0, 0, .10), (.36, .32, .10)), .05), (-.7, -.7, -.2), (.7, .7, .4), PS*.5, 'gold', e); tubes('Fringe', [([(.50*np.sign(cos(a))*abs(cos(a))**.5, .45*np.sign(sin(a))*abs(sin(a))**.5, .03), (.56*np.sign(cos(a))*abs(cos(a))**.5, .52*np.sign(sin(a))*abs(sin(a))**.5, -.26)], .028) for a in np.linspace(0, 2*pi, 46, endpoint=False)], 'gold', e, 6)
def tail(a0, a1, L_, sw, name='Skirt'):
    def f(u, v): a = a0+(a1-a0)*u; x, y = rrect(np.array(a/(2*pi)), 1.06, .60); return (float(x)*(1+.35*v)+sw*v**1.3, float(y)*(1+.65*v)+.18*sin(u*9+v*4)*v, -.72-L_*v*(1-.22*v*(sw > .5))+.22*sin(u*7+v*5)*v+.35*v*v*max(0, float(x)))
    drape(name, f, 40, 40, 'coat', C_, .055); tubes('SkG', [([f(u, 1.) for u in np.linspace(0, 1, 60)], .040), ([f(0, v) for v in np.linspace(0, 1, 40)], .040), ([f(1, v) for v in np.linspace(0, 1, 40)], .040)], 'gold', C_, 7)
tail(D(-60), D(75), 1.75, 1.25); tail(D(80), D(178), 1.7, .75); tail(D(182), D(236), 1.5, .45)
# cutlass in the raised hand
CU = empty('Cut', (0, -.10, .0), (90, 0, 0), P.ha[0]); CV = empty('CutR', (0, 0, 0), (0, 0, FL('CB', 90)), CU); CU = CV; pbr('steelb', (.80, .84, .86), .28, .55, .6, coat=.4); bl = spline([(0, 0, .35, .20), (.0, 0, 1.1, .23), (.12, 0, 2.0, .29), (.42, 0, 2.75, .27), (.86, 0, 3.35, .02)], 60); v = []; 
for x, y, z, w in bl: v += [(x-w, 0, z), (x-w*.2, -.035, z), (x+w, -.03, z), (x+w, .03, z), (x-w*.2, .035, z)]
mesh('Blade', v, [(i*5+j, i*5+(j+1) % 5, (i+1)*5+(j+1) % 5, (i+1)*5+j) for i in range(59) for j in range(5)], 'steelb', CU, False); tubes('Full', [(np.stack([bl[4:46, 0]-bl[4:46, 3]*.45, bl[4:46, 1]*0+sy*.036, bl[4:46, 2]], 1), .018) for sy in (-1, 1)], 'gold', CU, 6); tubes('Grip', [([(0, 0, -.42), (0, 0, .32)], .09)], 'beltc', CU, 12); tubes('Guard', [([(-.05, 0, .34), (-.34, 0, .20), (-.36, 0, -.18), (-.06, 0, -.44)], (.05, .085, .075, .045)), ([(-.26, 0, .34), (.26, 0, .34)], .055), ([(0, 0, -.52), (0, 0, -.42)], (.07, .11))], 'gold', CU, 12)
bpy.context.view_layer.update(); h1 = npa(SH.matrix_world.inverted()@P.ha[1].matrix_world.translation); st = BSf(.70)*.5+tipz(0, .66)*.5; tubes('HoldR', [(spline([(1.0, -5.55, 3.55), tuple(h1), tuple(tipz(0, .60))], 40), .034)], 'ropem', SH, 9)
# the red thread knotted round the wrist
tubes('Thread', [([(.47*np.sign(cos(a))*abs(cos(a))**.35, .47*np.sign(sin(a))*abs(sin(a))**.35, -.93+.02*sin(a*3)) for a in np.linspace(0, 2*pi, 60)], .030)], 'emb', P.lo[0], 6)
def sailor(loc, rot_, cl, hands, feet=((-.55, -.3, 0), (.55, .3, 0)), chest=(0, 0, 0), head=(0, 0, 0), seed=1, s=.42, hat=None, hair='hairo', skin='skin3', wide=True):
    G_ = empty('Crew', loc, rot_, SH); G_.scale = (s,)*3; P_ = Person(G_, dict(top=cl[0], pants=cl[1], hand=skin, skin=skin, boot='bootc', sole='solec', sleeve=cl[0], fore=skin), hip=(0, .1, 1.95), chest=chest, hands=hands, feet=feet, head=head, seed=seed, step=PS*.75, clamp=True); eyes(P_.HB, 'iris', h=.17 if wide else .15, tilt=-.10); mouth(P_.HB, w=.07, t=.05, bend=0.); spiky(P_.HB, hair, seed=seed, n=120, wind=(.8, 0, 0), up=.6)
    if hat: sculpt('Band', lambda p: np.maximum(box(p, (0, .03, .30), (.665, .64, .20), .20), -.17-p[..., 2]*0+(.12-p[..., 2])), (-.8, -.8, 0), (.8, .8, .7), .03, hat, P_.HB); [drape('Knot', lambda u, v: (.60+.75*v, .15+.1*sin(v*6+i), .20+.12*(u-.5)*(1+v)+.12*sin(v*7+i)-.15*i*v), 6, 20, hat, P_.HB, .03) for i in range(2)]
    [rim(1.012, .515, z_, .06, 'beltc', P_.C) for z_ in (-.86, -.78)]; return P_
sailor((-1.0, -3.3, 2.75), (0, 0, -10), ('strip', 'blu'), ((-1.9, -1.1, 3.4), (-1.0, -1.7, 3.0)), chest=(-8, 0, 20), head=(-10, 0, 25), seed=11, hat='coat', skin='skin2', hair='hairk')
sailor((0, 3.95, 3.05), (0, 0, 0), ('blu', 'trou'), ((-.75, -1.45, 2.4), (.75, -1.45, 2.7)), chest=(6, 0, 0), head=(-18, 0, 12), seed=12, hat='yelc')
sailor((1.05, -.2, 1.55), (0, 0, 60), ('yelc', 'trou'), ((-1.3, -1.2, 3.2), (.9, -1.5, 3.2)), head=(-14, 0, -30), seed=13, hair='hairb')
# ---------------------------------------------------------------- water: one sheet from open sea to the falling lip, extruded into the distance
CP = npa([(230, .3), (120, .3), (60, .3), (34, .35), (20, .5), (12, .6), (7, .35), (3, .0), (-.8, -.25), (-4., .35), (-6.6, 2.3), (-8.3, 5.4), (-8.9, 9.0), (-8.0, 12.3), (-5.6, 14.6), (-2.4, 15.4), (.6, 14.7), (2.7, 12.9), (3.7, 10.9)])
def rs(P_, w, n):
    Q_ = spline([(x, z, 0) for x, z in P_], 4000)[:, :2]; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q_, axis=0), axis=1))]; d = np.r_[0, np.cumsum(np.diff(s)*w((Q_[1:, 0]+Q_[:-1, 0])/2))]; t = np.linspace(0, d[-1], n); i = np.interp(t, d, np.arange(4000)); return np.stack([np.interp(i, np.arange(4000), Q_[:, j]) for j in range(2)], 1), np.interp(i, np.arange(4000), s)
NU, NV = int(1500*WD), int(1300*WD); CR, SL = rs(CP, lambda x: 1/np.maximum(1, (x-6)/3)**1.4, NU); SL = SL[-1]-SL                       # SL = distance from the lip along the sheet
yv = CAM[1]-1+(np.linspace(0, 1, NV)**2.4*245+np.linspace(0, 1, NV)*20); K = np.interp(yv, [-16, 2, 16, 40, 80, 140, 270], [1.10, 1.0, .86, .60, .34, .10, .01]); SHX = np.interp(yv, [-16, 2, 40, 120, 270], [-.6, 0., .6, -6, -18])
XX = (CR[None, :, 0]+3.)*np.where(CR[None, :, 0] > 3, 1, 1)*1.; Z0 = CR[None, :, 1]*K[:, None]; curl = np.clip((SL[None]-0)/1., 0, 1)
X0 = np.where(CR[None, :, 0] > -.8, CR[None, :, 0], -.8+(CR[None, :, 0]+.8)*K[:, None]**.8)+SHX[:, None]; Y0 = np.repeat(yv[:, None], NU, 1); PW = np.stack([X0, Y0, Z0], -1)
du = np.gradient(PW, axis=1); dv = np.gradient(PW, axis=0); NN = np.cross(dv, du); NN /= np.linalg.norm(NN, axis=-1)[..., None]+1e-9; NN *= np.sign(NN[NV//3, NU//3, 2])
wall = np.clip((28-SL[None])/9, 0, 1)*np.ones((NV, 1)); Q3 = np.stack([X0, Y0, 0*X0], -1).astype('f4'); W3 = np.stack([Y0*1., SL[None]*.16*np.ones((NV, 1)), 0*X0+3], -1).astype('f4')
far = np.clip(1-(yv-30)/200, .15, 1)[:, None]; sea = .95*fnoise(Q3*npa([1, .6, 1], 'f4'), .16, 3, 2)+.50*(1-np.abs(fnoise(Q3*npa([1, .75, 1], 'f4'), .42, 5, 2))*2.2)+.16*(1-np.abs(fnoise(Q3, 1.3, 7, 3))*2.2)+.045*(1-np.abs(fnoise(Q3, 4., 9, 3))*2.)
wl = .55*fnoise(W3, .34, 11, 2)+.20*(1-np.abs(fnoise(W3, 1.1, 13, 3))*2.2)+.055*(1-np.abs(fnoise(W3, 3.4, 15, 3))*2); disp = (sea*(1-wall)*1.0+wl*wall)*(.35+.65*far); lipw = np.clip(1-SL[None]/2.6, 0, 1); disp = disp+lipw*.16*(1-np.abs(fnoise(np.stack([Y0, SL[None]*np.ones((NV, 1)), 0*X0], -1).astype('f4'), 4.2, 51, 3))*2.4)+lipw**2*.95*fnoise(np.stack([Y0*1.4, SL[None]*.8*np.ones((NV, 1)), 0*X0], -1).astype('f4'), 1., 21, 4)
lf = 1.1*np.maximum(fnoise(np.stack([Y0*.9, 0*X0, 0*X0], -1).astype('f4'), 1., 41, 5), -.3)+.35*np.abs(fnoise(np.stack([Y0*5, 0*X0, 0*X0], -1).astype('f4'), 1., 43, 3)); T_ = du/(np.linalg.norm(du, axis=-1)[..., None]+1e-9); PW = PW+T_*(lf*lipw**1.5*1.3)[..., None]
loc = np.array(SH.matrix_world.inverted(), 'f8'); PW = PW+NN*disp[..., None]; PL = PW@loc[:3, :3].T+loc[:3, 3]; sl = np.clip((PL[..., 1]+6.2)/12.2, 0, 1); near = np.hypot(np.maximum(np.abs(PL[..., 0])-Wd(sl)*.93, 0), np.maximum(np.abs(PL[..., 1])-6.2, 0)*.9); bw = np.where(PW[..., 2] < 5, np.exp(-near/.85), 0)*(1-wall)*np.clip((Y0+8.8)/2.6, .12, 1)
steep = np.clip(sea*1.1-.55, 0, 1)*(1-wall); foam = np.clip(np.maximum.reduce([bw*1.25, steep*.9, np.clip(1-SL[None]/3.6, 0, 1)**.7*1.15*np.ones((NV, 1)), wall*.30+wall*np.clip(fnoise(W3, .55, 31, 4), 0, 1)*.75]), 0, 1.3)
gm = np.clip((13.5-SL[None])/13.5, 0, 1)*np.ones((NV, 1)); m = bpy.data.meshes.new('Water'); n = NU*NV; m.vertices.add(n); m.vertices.foreach_set('co', PW.astype('f4').ravel()); i_, j_ = np.meshgrid(np.arange(NV-1), np.arange(NU-1), indexing='ij'); F_ = np.stack([i_*NU+j_, i_*NU+j_+1, (i_+1)*NU+j_+1, (i_+1)*NU+j_], -1).reshape(-1, 4).astype('i4'); m.loops.add(F_.size); m.loops.foreach_set('vertex_index', F_.ravel()); m.polygons.add(len(F_)); m.polygons.foreach_set('loop_start', np.arange(0, F_.size, 4, dtype='i4')); m.update(calc_edges=True); m.polygons.foreach_set('use_smooth', [True]*len(F_))
for nm, a in (('foam', foam), ('thin', gm), ('wall', wall), ('along', np.repeat(SL[None], NV, 0))): at = m.attributes.new(nm, 'FLOAT', 'POINT'); at.data.foreach_set('value', np.asarray(a, 'f4').ravel())
k = pbr('water', (.004, .035, .050), .05, 0, .5); m_ = k.math; A_ = lambda s: (lambda n: n.outputs['Fac'])(k.n('Attribute', attribute_name=s)); fo, th, wa, al = A_('foam'), A_('thin'), A_('wall'), A_('along')
ge = k.n('NewGeometry'); sp = k.n('SeparateXYZ'); k.l(ge.outputs['Position'], sp.inputs[0]); cb = k.n('CombineXYZ'); k.l(sp.outputs[1], cb.inputs[0]); k.l(m_('MULTIPLY', al, .20), cb.inputs[1]); vm = k.n('Mix'); vm.data_type = 'VECTOR'; k.l(wa, vm.inputs[0]); k.l(ge.outputs['Position'], vm.inputs[4]); k.l(cb.outputs[0], vm.inputs[5]); P0 = vm.outputs[1]
def nz(s, d, r, v=P0, dist=0.): n = k.n('TexNoise'); n.inputs['Scale'].default_value = s; n.inputs['Detail'].default_value = d; n.inputs['Roughness'].default_value = r; n.inputs['Distortion'].default_value = dist; k.l(v, n.inputs['Vector']); return n
wn = nz(1.2, 5, .6); wv = k.n('VectorMath', operation='ADD'); k.l(P0, wv.inputs[0]); k.l(wn.outputs['Color'], wv.inputs[1])
def cells(s, a, b): vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = s; k.l(wv.outputs[0], vo.inputs['Vector']); return k.math('SUBTRACT', 1, k.ramp(vo.outputs['Distance'], a, b))
big, sml = cells(.85, .02, .16), cells(2.6, .02, .14); br = nz(6., 12, .72).outputs[0]; pat = m_('MAXIMUM', m_('MULTIPLY', big, .85), m_('MULTIPLY', sml, .62)); fm = m_('ADD', m_('ADD', m_('MULTIPLY', fo, 1.05), m_('MULTIPLY', pat, .55)), m_('MULTIPLY', m_('SUBTRACT', br, .5), 1.15)); fm = k.ramp(fm, .74, 1.02)
c = k.mix(th, (.003, .030, .042), (.015, .30, .27)); n1 = nz(.5, 8, .6).outputs[0]; c = k.mix(m_('MULTIPLY', k.ramp(n1, .42, .70), .5), c, (.008, .11, .125)); c = k.mix(fm, c, (.80, .88, .86)); k.l(c, k.b.inputs['Base Color']); k.l(m_('ADD', .045, m_('MULTIPLY', fm, .6)), k.b.inputs['Roughness'])
gl = k.mix(th, (.0, .008, .010), (.03, .52, .40)); k.l(gl, k.b.inputs['Emission Color']); k.l(m_('MULTIPLY', m_('MULTIPLY', m_('SUBTRACT', 1, m_('MULTIPLY', fm, .7)), m_('ADD', .35, m_('MULTIPLY', n1, 1.3))), FL('GLOW', .55)), k.b.inputs['Emission Strength'])
k.l(k.bump(fm, .6, .05, k.bump(nz(9, 8, .62).outputs[0], .30, .03, k.bump(nz(2.2, 8, .6).outputs[0], .55, .14))), k.b.inputs['Normal']); link('Water', m, 'water')
# drops: lip rain, bow splash, spindrift, wave crests
pbr('drop', (.70, .84, .84), .12, 0, .8, coat=.5); k = M['drop'].node_tree.nodes; dv_, df_ = lathe([(-1, 0), (-.72, .62), (0, 1), (.72, .62), (1, 0)], 8); dr = []
def put_d(p, r, v=None):
    dc = np.linalg.norm(p-CAM); r = min(r, .0016*dc)*FL('DS', 1.)*(.20+.95*g.random()**2.6)      # wide size spread: mostly fine mist, few big drops
    if dc < 5: return
    if v is None: dr.append(np.column_stack([np.eye(3)*r, p]))
    else: z = V(tuple(v)).normalized(); x = z.orthogonal().normalized(); y_ = z.cross(x); e_ = g.uniform(1.0, 1.5); dr.append(np.column_stack([npa(x)*r*.92, npa(y_)*r*.92, npa(z)*r*e_, p]))
lip = PW[:, -1]; near_i = np.where(yv < 60)[0]
for _ in range(int(60000*DN)):
    i = near_i[int(g.random()**1.3*len(near_i))]; j = NU-1-int(abs(g.normal())*NU*.012); p = PW[i, max(0, j)]+g.normal(size=3)*.10; t = abs(g.normal())*.55; v0 = npa([2.6+g.normal()*1.1, g.normal()*.8, .4+g.normal()*1.1]); q3 = p+v0*t+npa([0, 0, -4.9])*t*t; put_d(q3, .010+.055*g.random()**5*(1 if g.random() < .5 else .5), v0+npa([0, 0, -9.8])*t)
MW = npa(SH.matrix_world); wp = lambda a: MW[:3, :3]@npa(a)+MW[:3, 3]; zb = lambda x, y: PW[..., 2].ravel()[np.argmin((PW[..., 0].ravel()-x)**2+(PW[..., 1].ravel()-y)**2+np.where(wall.ravel() > .5, 99, 0))]
JX = [(-1, s, zb(*(lambda a: (a[0], a[1]))(wp(hull(s, .45, -1, .1))))) for s in np.linspace(.0, .55, 12)]+[(1, s, zb(*(lambda a: (a[0], a[1]))(wp(hull(s, .45, 1, .1))))) for s in np.linspace(0, .4, 9)]
for sg, s, z in JX:
    b = wp(hull(s, .5, sg, .15)); b[2] = z; o_ = MW[:3, :3]@npa([sg*1., -.25, 0]); o_[2] = 0; o_ /= np.linalg.norm(o_); F1 = (1-s*1.3)
    for _ in range(int(60*(.4+DN)*(.5+F1))):
        v0 = o_*g.uniform(.9, 3.3)+npa([0, 0, g.uniform(1.6, 6.4)*(.45+.65*F1)])+g.normal(size=3)*.55; T_ = max(.05, v0[2])/4.9*g.uniform(.55, 1.05); j0 = b+g.normal(size=3)*npa([.16, .16, .08]); jit = g.uniform(.02, .09)
        for t in np.sort(g.uniform(.0, T_, int(34*(.5+DN)))): p = j0+v0*t+npa([0, 0, -4.9])*t*t+g.normal(size=3)*jit*(.4+2*t); put_d(p, (.040*(1-.55*t/T_))*g.random()**2.2+.007, v0+npa([0, 0, -9.8])*t); [put_d(p+g.normal(size=3)*(.03+.10*t), .009, v0) for _k in range(int(FL('MIST', 3)))]
for _ in range(int(9000*DN)): y = g.uniform(-11, 26); x = g.uniform(-8, 9)*(1+(y+11)/40); put_d(npa([x, y, abs(g.normal())*3.2+.3+(6*g.random() if g.random() < .3 else 0)]), .006+.022*g.random()**4, npa([1.6, 0, -1.]))
ci = np.argwhere((steep > .42) & (Y0 < 24) & (np.abs(X0) < 16)); 
for i, j in ci[g.integers(0, len(ci), int(15000*DN))] if len(ci) else []: put_d(PW[i, j]+npa([abs(g.normal())*.35, g.normal()*.1, abs(g.normal())*.22]), .007+.03*g.random()**4, npa([2, 0, .5]))
stamp('Drops', npa(dv_), [t for f in df_ for t in ([f] if len(f) == 3 else [(f[0], f[1], f[2]), (f[0], f[2], f[3])])], npa(dr), 'drop'); print('drops', len(dr))
# rain
rain = []
for _ in range(int(1500*(DN+.2))): d = g.uniform(2.5, 34); x = CAM[0]+g.uniform(-.55, .55)*d; z = CAM[2]+g.uniform(-.5, 1.15)*d*.62; p = npa([x, CAM[1]+d, z]); L_ = g.uniform(.2, .55); rain.append(([p, p+npa([.30, 0, -1.])*L_], FL('RW', .00042)*d**.8))
pbr('rainm', (.42, .56, .58), .2, 0, .6); tubes('Rain', rain, 'rainm', None, 3)
# floating bits: a barrel, broken planks, gulls fighting the wind
for x, y, s in ((3.3, -8.6, .8), ): e = empty('FB', (x, y, zb(x, y)+.12), (70, 20, 30)); e.scale = (s,)*3; mesh('Stave', *lathe([(-.42, .27), (-.2, .335), (0, .35), (.2, .335), (.42, .27), (.42, 0)], 18), 'oak', e); tubes('Hoop', [([(r_*cos(a), r_*sin(a), z_) for a in np.linspace(0, 2*pi, 30)], .024) for z_, r_ in ((-.36, .30), (-.14, .35), (.14, .35), (.36, .30))], 'iron', e, 7)
pbr('white', (.88, .90, .90), .6)
for x, y, z, s, r_ in ((4.4, 2, 9.4, .42, 18), (5.6, 8, 11.6, .40, -16), (3.4, 12, 6.4, .34, 12), (7.4, 14, 8.6, .40, -8), (-3.4, 7, 9.6, .36, 14)):
    e = empty('Gull', (x, y, z), (14, r_, -60+q.uniform(-20, 20))); e.scale = (s,)*3; [mesh('GW', [(0, .16, 0), (0, -.20, 0), (sg*.62, -.18, .30), (sg*1.4, .10, .08), (sg*.62, .20, .28)], [(0, 1, 2, 4), (4, 2, 3)], 'white', e, False).modifiers.new('s', 'SOLIDIFY') for sg in (-1, 1)]; sculpt('GB', lambda p: ell(p, (0, 0, 0), (.13, .42, .13)), (-.2, -.5, -.2), (.2, .5, .2), .03, 'white', e)
# ---------------------------------------------------------------- storm sky with one torn golden gap
SUN = npa([FL('UX', .34), 1., FL('UZ', .16)]); SUN /= np.linalg.norm(SUN); k = pbr('sky', (0, 0, 0), 1., 0, 0); ge = k.n('NewGeometry'); vs = k.n('VectorMath', operation='SUBTRACT'); k.l(ge.outputs['Position'], vs.inputs[0]); vs.inputs[1].default_value = tuple(CAM); vn = k.n('VectorMath', operation='NORMALIZE'); k.l(vs.outputs[0], vn.inputs[0]); dt = k.n('VectorMath', operation='DOT_PRODUCT'); k.l(vn.outputs[0], dt.inputs[0]); dt.inputs[1].default_value = tuple(SUN); an = k.math('ARCCOSINE', k.math('MINIMUM', dt.outputs['Value'], .999999)); sz = k.n('SeparateXYZ'); k.l(vn.outputs[0], sz.inputs[0]); el = sz.outputs[2]; ex = lambda s_: k.math('EXPONENT', k.math('MULTIPLY', an, -s_))
mq = k.n('Mapping'); mq.inputs['Scale'].default_value = (1., 1., 2.6); mq.inputs['Rotation'].default_value = (0, -.25, 0); k.l(vn.outputs[0], mq.inputs[0])
def sn(s, d, r, w=0.): n = k.n('TexNoise'); n.inputs['Scale'].default_value = s; n.inputs['Detail'].default_value = d; n.inputs['Roughness'].default_value = r; n.inputs['Distortion'].default_value = w; k.l(mq.outputs[0], n.inputs['Vector']); return n.outputs[0]
a1, a2 = sn(3.2, 14, .60, .5), sn(8.5, 12, .62, .3); de = k.math('ADD', a1, k.math('MULTIPLY', k.math('SUBTRACT', a2, .5), .35)); c = k.mix(k.ramp(de, .34, .66), (.012, .040, .052), (.10, .185, .195)); hole = k.math('SUBTRACT', k.math('MULTIPLY', ex(FL('GS', 4.6)), 1.25), k.math('MULTIPLY', k.math('SUBTRACT', de, .42), 1.9)); gp = k.ramp(hole, .10, .62); edge_ = k.math('MULTIPLY', gp, k.math('SUBTRACT', 1, gp)); hot = k.mix(k.ramp(ex(5.), .2, .8), (1.0, .44, .13), (1., .78, .42)); c = k.mix(gp, c, hot); c = k.mix(k.math('MULTIPLY', edge_, 1.6), c, (1., .56, .22)); c = k.mix(k.math('MULTIPLY', ex(3.4), .30), c, (.95, .50, .22)); k.l(c, k.b.inputs['Emission Color']); k.l(k.math('ADD', .9, k.math('MULTIPLY', gp, FL('GAP', 1.1))), k.b.inputs['Emission Strength'])
o = mesh('Sky', [(-420, 262, -60), (420, 262, -60), (420, 262, 520), (-420, 262, 520)], [(0, 1, 2, 3)], 'sky', None, False); o.visible_shadow = False
emit('bolt', (.80, .95, 1.), 14.); tubes('Bolt', bolt((62, 240, 150), (34, 240, 6), 8, .55, .16, 2, .10), 'bolt', None, 6)
def haze(y, a, c, e, z1): n = 'hz%d' % y; k = pbr(n, (0, 0, 0), 1., 0, 0); s = k.n('SeparateXYZ'); k.l(k.coord(), s.inputs[0]); k.l(k.math('MULTIPLY', a, k.math('SUBTRACT', 1, k.ramp(s.outputs[2], 0., z1))), k.b.inputs['Alpha']); k.b.inputs['Emission Color'].default_value = (*c, 1); k.b.inputs['Emission Strength'].default_value = e; o = mesh('Hz', [(-260, y, -12), (260, y, -12), (260, y, 60), (-260, y, 60)], [(0, 1, 2, 3)], n, None, False); o.visible_shadow = False; o.visible_diffuse = False; o.visible_glossy = False
haze(24, .08, (.42, .50, .42), .55, 16); haze(60, .16, (.75, .52, .30), .60, 24); haze(120, .26, (.95, .56, .26), .75, 30)
# ---------------------------------------------------------------- title, light, camera
C0 = camera(tuple(CAM), (FL('AX', .15), 2, FL('AZ', 6.0)), FL('LENS', 27)); TF = q_('FONT', 'ROCKEB.TTF'); pbr('ttl', (.93, .88, .76), .6); k = N('ttl'); x = k.n('Emission'); n = k.noise(26, 9, rough=.72); n2 = k.noise(5, 6); k.l(k.mix(k.math('MULTIPLY', k.ramp(n, .56, .66), .75), (.95, .88, .72), (.20, .28, .28)), x.inputs[0]); x.inputs[1].default_value = .95; k.l(x.outputs[0], k.out.inputs[0]); M['ttl'] = k.m
if FL('TITLE', 1):
    T0 = text('HOLD FAST', FL('TS', .158), 'ttl', (0, FL('TY', -.60), -1.2), (0, 0, 0), TF, parent=C0, spacing=1.02); T1 = text('NO WAVE IS TALLER THAN NERVE', .038, 'ttl', (0, FL('TY', -.60)-.085, -1.2), (0, 0, 0), 'ROCKB.TTF', parent=C0, spacing=1.35)
    for o in (T0, T1): o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
world((.10, .17, .19), FL('AMB', 1.0), top=(.16, .27, .30)); studio(FL('STU', .7), (1., .66, .34), (.35, .62, .68)); d = bpy.data.lights.new('Sun', 'SUN'); d.energy = FL('SUNE', 6.); d.angle = D(1.5); d.color = (1., .60, .28); o = link('SunL', d); o.rotation_euler = V((-.62, -.70, -.42)).to_track_quat('-Z', 'Y').to_euler(); lamp('Key', (-3, -15, 9), (-.5, -2, 5), 5, FL('KEY', 1500), (.78, .92, 1.)); lamp('CapW', (3.5, -10, 4.5), (-1.5, -4.5, 6), 2.5, FL('CAPW', 260), (1., .74, .46)); lamp('WaveL', (3, 6, 3), (-7, 14, 9), 8, FL('WL', 2600), (.45, 1., .85)); shoot(bounces=6)
