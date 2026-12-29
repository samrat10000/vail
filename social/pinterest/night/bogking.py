"""THE BOG KING: a mountain of a toad with a crown, and one small knight who brought him a fly"""
import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(64); npa = np.array; g = np.random.default_rng(14)
X_, Y_, Z_ = (lambda p: p[..., 0]), (lambda p: p[..., 1]), (lambda p: p[..., 2])
# ---- skin: olive back, cream belly, blotches, wet
def toadskin(name, back, blot, belly, r=.42):
    k = pbr(name, back, r, 0, .5, coat=.35, sub=.06); m = k.math; ge = k.n('NewGeometry'); sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); sn = k.n('SeparateXYZ'); k.l(ge.outputs['Normal'], sn.inputs[0]); n1, n2, n3 = k.noise(.75, 7, rough=.55), k.noise(2.6, 8, rough=.65), k.noise(11, 6, rough=.7)
    low = m('ADD', m('MULTIPLY', sp.outputs[2], -.30), m('ADD', m('MULTIPLY', sp.outputs[1], -.22), m('MULTIPLY', n2, .9))); c = k.mix(k.ramp(n1, .47, .56), back, blot); c = k.mix(m('MULTIPLY', k.ramp(n3, .52, .74), .55), c, tuple(min(1, x*2.0+.03) for x in back)); c = k.mix(k.ramp(low, -.72, -.10), c, belly); c = k.mix(m('MULTIPLY', k.ramp(n2, .58, .70), .5), c, tuple(x*.45 for x in back)); vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 6.5; k.l(k.co, vo.inputs['Vector']); ed = k.ramp(vo.outputs['Distance'], 0, .14); c = k.mix(m('MULTIPLY', m('SUBTRACT', 1, ed), .13), c, tuple(x*.25 for x in back)); c = k.mix(m('MULTIPLY', cavity(k, .28, .35, .95), .85), c, tuple(x*.12 for x in blot)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(m('ADD', m('MULTIPLY', ed, .22), m('MULTIPLY', n3, .6)), .6, .035, k.bump(n2, .35, .08)), k.b.inputs['Normal']); return k
toadskin('toad', (.115, .150, .030), (.032, .060, .022), (.66, .56, .30)); toadskin('frogp', (.52, .17, .20), (.30, .06, .11), (.80, .60, .46)); toadskin('frogb', (.07, .22, .30), (.02, .09, .15), (.62, .66, .50)); toadskin('frogy', (.55, .35, .05), (.30, .15, .02), (.80, .70, .40))
k = pbr('wart', (.22, .24, .07), .38, 0, .5, coat=.4, sub=.08); ge = k.n('NewGeometry'); k.l(k.mix(ge.outputs['Random Per Island'], (.10, .13, .030), (.36, .31, .10)), k.b.inputs['Base Color']); k.l(k.bump(k.noise(14, 4), .4, .02), k.b.inputs['Normal'])
k = pbr('eyeg', (.9, .5, .05), .10, 0, .6, coat=1.); sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); m = k.math; rr = m('SQRT', m('ADD', m('POWER', sp.outputs[0], 2.), m('POWER', m('MULTIPLY', sp.outputs[2], 1.), 2.))); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (5, .5, 5); k.l(k.coord(), mp.inputs[0]); n = k.noise(2.6, 8, mp.outputs[0], .75); c = k.mix(k.ramp(rr, .16, .78), (1., .62, .07), (.55, .10, .015)); c = k.mix(m('MULTIPLY', k.ramp(n, .48, .66), .6), c, (.10, .02, .01)); pu = m('ADD', m('POWER', m('DIVIDE', sp.outputs[0], .50), 2.), m('POWER', m('DIVIDE', sp.outputs[2], .185), 2.)); c = k.mix(k.ramp(pu, 1.35, 1.10), c, (1., .80, .30)); c = k.mix(k.ramp(pu, 1.04, .98), c, (.002, .002, .002)); k.l(c, k.b.inputs['Base Color']); k.l(c, k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = .30
metal('gold', (.95, .60, .16), scale=1.6, r=.22, wear=.4); metal('steel', (.74, .76, .80), scale=3, r=.36, wear=.5); metal('rusty', (.30, .27, .24), scale=1.6, r=.45, wear=.4, rust=(.30, .10, .03)); cloth('cape', (.62, .025, .045), (.34, .010, .022), weave=40, r=.8, sheen=.4); cloth('under', (.06, .06, .075), weave=60); pbr('leather', (.13, .06, .03), .5); pbr('pearl', (.86, .80, .76), .14, 0, .6, coat=1., sub=.2); pbr('ruby', (.62, .008, .03), .05, 0, .8, coat=1.); emit('goldfly', (1., .62, .12), 3.); emit('lampf', (1., .60, .22), 8.)
leaf_mat('moss', (.10, .17, .020), (.20, .25, .035), .3); leaf_mat('reed', (.13, .20, .045), (.28, .27, .07)); petal_mat('lotus', (.86, .22, .36), (.98, .74, .66)); pbr('stamen', (.95, .62, .08), .5); pbr('cap', (.62, .10, .06), .35, 0, .5, coat=.4); pbr('capw', (.86, .80, .68), .6, sub=.2); pbr('cattail', (.16, .07, .03), .85)
def padmat(name, a, b): k = pbr(name, a, .35, 0, .5, coat=.3); sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); an = k.math('ARCTAN2', sp.outputs[1], sp.outputs[0]); v = k.math('ABSOLUTE', k.math('SINE', k.math('MULTIPLY', an, 11))); oi = k.n('ObjectInfo'); c = k.mix(oi.outputs['Random'], a, b); c = k.mix(k.ramp(v, .16, .02), c, tuple(min(1, x*1.8+.04) for x in a)); n = k.noise(3, 6); c = k.mix(k.math('MULTIPLY', k.ramp(n, .55, .75), .6), c, (.30, .12, .03)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(k.ramp(v, .22, .0), .4, .02), k.b.inputs['Normal'])
padmat('pad', (.06, .20, .055), (.13, .28, .05))
k = pbr('water', (.020, .030, .022), .035, 0, .6); w = k.noise(.55, 4, rough=.5); k.l(k.bump(w, .10, .10), k.b.inputs['Normal'])
# ---------------------------------------------------------------- toad, one half mirrored
T = empty('King', (0, 2.2, -.25)); T.scale = (.98,)*3
def toad(p):
    n = lambda *a: npa(a, 'f4'); d = ell(p, (0, 1.9, 2.7), (4.15, 3.3, 3.5)); d = su(d, box(p, (0, 1.2, 4.2), (3.2, 2.3, 1.3), 1.0), 1.0)
    hd = su(ell(p, (0, -.7, 5.0), (3.55, 2.65, 1.70)), box(p, (0, -.6, 5.0), (2.95, 2.0, 1.10), .95), .5); d = su(d, hd, .7); d = su(d, ell(p, (0, -1.35, 2.65), (2.75, 1.80, 2.0)), .55)
    lip = [((0, -3.36, 4.42), .30), ((1.2, -3.22, 4.40), .29), ((2.35, -2.50, 4.46), .27), ((3.15, -1.30, 4.80), .22), ((3.45, -.35, 5.05), .12)]; d = su(d, path(p, [(tuple(npa(a)+n(0, .10, .26)), r) for a, r in lip], .05), .14); d = su(d, path(p, [(tuple(npa(a)+n(0, .12, -.27)), r*1.1) for a, r in lip], .05), .16); zm = np.interp(np.abs(X_(p)), [0, 1.2, 2.35, 3.15, 3.45], [4.40, 4.42, 4.52, 4.80, 5.0])-.05*np.exp(-(X_(p)/.5)**2); w_ = .065*np.clip((3.4-np.abs(X_(p)))/.8, 0, 1); d = sd(d, np.maximum(np.maximum(np.abs(Z_(p)-zm)-w_, -(d+.34)), Y_(p)+.35), .05)
    d = su(d, ell(p, (1.92, -1.35, 6.42), (1.18, 1.12, 1.05)), .35); d = sd(d, ell(p, (2.02, -2.05, 6.50), (.94, .80, .74)), .06)                                    # eye mounds and sockets
    d = sd(d, ell(p, (.42, -3.16, 5.62), (.13, .22, .09)), .08); d = su(d, ell(p, (3.3, .5, 5.5), (.75, 1.3, .62)), .3)                                                 # nostril, gland
    d = su(d, path(p, [((3.35, -.2, 3.2), 1.10), ((4.25, -1.5, 1.75), .82), ((3.15, -2.95, .62), .58)], .2), .35)
    for a, l in ((-42, 1.15), (-14, 1.45), (14, 1.45), (44, 1.15)): dx, dy = sin(D(a+12)), -cos(D(a+12)); d = su(d, path(p, [((3.12, -2.95, .55), .36), ((3.12+dx*l*.55, -2.95+dy*l*.55, .50), .22), ((3.12+dx*l, -2.95+dy*l, .28), .20), ((3.12+dx*(l+.12), -2.95+dy*(l+.12), .24), .27)], .05), .10)
    d = su(d, ell(p, (4.0, 1.6, 1.6), (1.55, 2.3, 1.65)), .35); d = su(d, path(p, [((4.6, .2, .6), .72), ((4.9, -1.2, .45), .42)], .1), .3)
    for a in (-20, 10, 40): dx, dy = sin(D(a)), -cos(D(a)); d = su(d, path(p, [((4.9, -1.1, .42), .28), ((4.9+dx*1.3, -1.1+dy*1.3, .25), .20)], .05), .1)
    for z, r in ((1.55, 2.6), (2.35, 2.95), (3.1, 2.9)): d = d+.05*np.exp(-((Z_(p)-z-.05*np.cos(X_(p)*2))/.10)**2)*np.clip(-Y_(p)-.6, 0, 1)*np.clip(2.6-X_(p), 0, 1)      # throat creases
    return d+.05*fnoise(p, 1.0, 3, 4)+.018*fnoise(p, 4.5, 8, 2)
TM = sculpt('Toad', toad, (-6.3, -5.1, -.6), (6.3, 5.6, 8.0), .058, 'toad', T, sym=True)
ed = sculpt('Ball', lambda p: ell(p, (0, 0, 0), (1, 1, 1)), (-1.1,)*3, (1.1,)*3, .03, 'eyeg', T); ed.scale = (.90, .82, .74); ed.location = (2.00, -1.66, 6.46); ed.rotation_euler = (D(4), 0, D(10)); e2 = link('Ball2', ed.data, None, T); e2.scale = ed.scale; e2.location = (-2.00, -1.66, 6.46); e2.rotation_euler = (D(4), 0, D(-10))
def lidf(p): d = np.abs(ell(p, (0, 0, 0), (1.03, .95, .87)))-.055; return np.maximum(d, .30*(1)-Z_(p)-.10*Y_(p))+.012*fnoise(p, 3, 2, 3)
for s in (-1, 1): o = sculpt('Lid', lidf, (-1.2,)*3, (1.2,)*3, .03, 'toad', T); o.location = (s*2.00, -1.66, 6.46); o.rotation_euler = (D(4), D(s*-7), D(s*10)); o.modifiers.new('s', 'SMOOTH').iterations = 2
def small(mat, loc, rz, s):                                          # his court: the same body in other skins
    e = empty('Court', loc, (0, 0, rz)); e.scale = (s,)*3; d_ = TM.data.copy(); d_.materials[0] = M[mat]; o = link('Small', d_, None, e); o.location = (0, 0, -.4)
    for sg in (-1, 1): b = link('B', ed.data, None, e); b.scale = ed.scale; b.location = (sg*2.0, -1.66, 6.06); b.rotation_euler = (D(4), 0, D(sg*10))
    return e
# warts, big on the back and glands, none round the mouth
bpy.context.view_layer.update(); pt = surface_points(15000, lambda r: ((lambda a, z: (V((13*cos(a), 2+13*sin(a), z+3)), V((-cos(a)+r.uniform(-.3, .3), -sin(a)+r.uniform(-.3, .3), -.22+r.uniform(-.25, .2))).normalized()))(r.uniform(pi*.92, 2.08*pi), r.uniform(.5, 9.5))), 5); v = [(cos(a_)*k_, sin(a_)*k_, h_) for k_, h_ in ((1, -.12), (.90, .22), (.62, .46), (.26, .56)) for a_ in np.linspace(0, 2*pi, 12, endpoint=False)]; f = [(j_*12+i_, j_*12+(i_+1) % 12, (j_+1)*12+(i_+1) % 12, (j_+1)*12+i_) for j_ in range(3) for i_ in range(12)]+[(36+a_, 37+a_, 46-a_, 47-a_) for a_ in range(5)]; X, seen, mossp = [], [], []
for p, n_, o in pt:
    p = V(p); l = p-T.location
    if not o.startswith('Toad') or p.z < .35: continue
    if n_[2] > .55 and p.z > 5.2 and abs(l.x) < 3.4 and l.y > -.6: mossp.append((npa(p), n_))
    if l.y < -1.2 and abs(l.x) < 2.6 and l.z < 4.15: 
        if q.random() < .86: continue
    if 3.9 < l.z < 5.05 and l.y < -.2: continue
    r = (.045+.13*q.random()**2.4)*(1.5 if (l.z > 5 and abs(l.x) > 2.7) or l.y > .4 else 1.)
    if any((p-s).length_squared < ((r+rr)*.95)**2 for s, rr in seen[-1500:]): continue
    seen.append((p.copy(), r)); z = V(n_).normalized(); x = z.orthogonal().normalized(); y_ = z.cross(x); X.append(np.column_stack([npa(x)*r, npa(y_)*r, npa(z)*r, npa(p-z*.015)]))
stamp('Warts', v, f, npa(X), 'wart'); print('warts', len(X), 'moss', len(mossp))
if mossp:
    for b in range(2): mp_ = npa([m_[0]+g.normal(0, .10, 3)*npa([1, 1, 0]) for m_ in mossp for _ in range(9)]); grass('Moss', mp_-npa([0, 0, .03]), .20+.14*b, .014, 'moss', 3+b, (0, 0), 3)
def shroom(p, s, m='cap', n_=(0, 0, 1)): e = empty('Shroom', tuple(p)); e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = V(n_).to_track_quat('Z', 'Y'); e.scale = (s,)*3; tubes('Stem', [(spline([(0, 0, -.1), (.05, .02, .4), (0, 0, .85)], 14), np.linspace(.17, .11, 14))], 'capw', e, 12); vv, ff = domemesh(.62, .46, 28); o = mesh('Cap', vv, [f_ for f_ in ff if len(f_) == 4], m, e); o.location = (0, 0, .70); mesh('CapTop', vv, [f_ for f_ in ff if len(f_) == 3], m, e).location = (0, 0, .70); mesh('Gill', [(cos(a)*.60, sin(a)*.60, .71) for a in np.linspace(0, 2*pi, 28, endpoint=False)], [tuple(range(27, -1, -1))], 'capw', e, False); rivets([(cos(a)*r_, sin(a)*r_, .70+.46*(1-(r_/.66)**2)**.55) for a, r_ in [(q.uniform(0, 6.3), .62*q.random()**.6*.92) for _ in range(13)]], [(0, 0, 1)]*13, .055, 'capw', e)
for m_ in q.sample(mossp, min(15, len(mossp))):
    if abs(m_[0][0]) > 1.2: shroom(m_[0], q.uniform(.22, .62), 'cap', (m_[1][0]*.5, m_[1][1]*.4-.1, 1))
# ---------------------------------------------------------------- crown, chain of office
CR = empty('Crown', (0, -.95, 6.42), (-4, 5, 0), T); CR.scale = (1.0, 1.0, 1.38); hr = 1.42; t = np.linspace(0, 1, 361)
def band(u, v_): a = 2*pi*u; r = hr*(1+.10*v_); pk = .5+.5*cos(a*7+pi); h = .55+.95*pk**2.2; return (r*cos(a), r*sin(a), h*v_)
drape('CrownBand', band, 340, 22, 'gold', CR, .09); tubes('CrownRim', [([(hr*1.02*cos(a), hr*1.02*sin(a), z) for a in t*2*pi], r_) for z, r_ in ((.0, .10), (.42, .055))], 'gold', CR, 12)
for i in range(7):
    a = 2*pi*(i+.5)/7; o = sculpt('Pearl', lambda p: ell(p, (0, 0, 0), (.19, .19, .19)), (-.25,)*3, (.25,)*3, .018, 'pearl', CR); o.location = (hr*1.11*cos(a), hr*1.11*sin(a), 1.62); a2 = 2*pi*i/7; [setattr(o2, 'location', (hr*1.05*cos(aa), hr*1.05*sin(aa), .21)) for aa, mt, s_ in ((a2, 'ruby', .15), (a, 'pearl', .09)) for o2 in (sculpt('Gem', lambda p, s_=s_: ell(p, (0, 0, 0), (s_, s_, s_)), (-.2,)*3, (.2,)*3, .015, mt, CR),)]
sculpt('Velvet', lambda p: ell(p, (0, 0, .25), (1.36, 1.36, .82))+.04*np.sin(np.arctan2(Y_(p), X_(p))*7), (-1.5, -1.5, -.2), (1.5, 1.5, 1.2), .04, 'cape', CR)
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); ch = []
for u in np.linspace(-1, 1, 31):
    x = 3.05*sin(u*1.25)/sin(1.25); z = 1.62+2.0*abs(u)**2.2; h_, p, n_, *_ = S.ray_cast(dg, V((x, -20, z)), V((0, 1, 0)))
    if h_: ch.append((npa(p), npa(n_)))
for i, (p, n_) in enumerate(ch): e = empty('Link', tuple(p+n_*.10)); e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = V(n_).to_track_quat('Z', 'X'); (tubes('LinkO', [([(.20*cos(a), .13*sin(a), 0) for a in np.linspace(0, 2*pi, 30)], .045)], 'gold', e, 10) if i % 2 else rbox('LinkB', (.17, .15, .055), 'gold', e, (0, 0, 0), .04))
p, n_ = ch[15]; e = empty('Medal', tuple(p+n_*.16+npa([0, 0, -.52]))); e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = V((n_[0], n_[1], n_[2]*.3)).to_track_quat('Z', 'Y'); sculpt('Disc', lambda p: np.minimum(np.maximum(np.hypot(X_(p), Y_(p))-.52, np.abs(Z_(p))-.06), np.hypot(np.hypot(X_(p), Y_(p))-.50, Z_(p))-.075), (-.65, -.65, -.12), (.65, .65, .12), .02, 'gold', e); o = sculpt('MR', lambda p: ell(p, (0, 0, 0), (.27, .27, .15)), (-.3,)*3, (.3,)*3, .02, 'ruby', e); o.location = (0, 0, .07); rivets([(.40*cos(a), .40*sin(a), .06) for a in np.linspace(0, 2*pi, 13)[:-1]], [(0, 0, 1)]*12, .045, 'pearl', e)
# ---------------------------------------------------------------- the knight on a lily pad, cushion held high
def lily(x, y, r, z=.02, rz=None, curl=.10):
    e = empty('Lily', (x, y, z), (0, 0, q.uniform(0, 360) if rz is None else rz)); nt = 72; rows = 9; v_ = [(0, 0, 0)]
    for j in range(1, rows+1): rr = r*j/rows; v_ += [(rr*cos(a), rr*sin(a), (curl*r*max(0, (j/rows-.80)/.20)**1.6)*(1+.4*sin(a*5+r))+.012*sin(a*9)) for a in np.linspace(.14, 2*pi-.14, nt)]
    f_ = [(0, 1+i, 2+i) for i in range(nt-1)]+[(1+(j-1)*nt+i, 1+j*nt+i, 1+j*nt+i+1, 1+(j-1)*nt+i+1) for j in range(1, rows) for i in range(nt-1)]; o = mesh('Pad', v_, f_, 'pad', e); o.modifiers.new('s', 'SOLIDIFY').thickness = .02*r; return e
KX, KY = -.25, -5.6; lily(KX, KY, 1.95, .05, 200, .13)
G = empty('Knight', (KX, KY, .02), (0, 0, 128)); G.scale = (.46,)*3
P = Person(G, dict(top='under', fore='steel', hand='steel', pants='under', boot='steel', sole='leather', skin='steel'), hip=(0, 0, 1.42), chest=(4, 0, 0), head=(-13, 0, 0), hands=((-.52, -1.72, 3.55), (.52, -1.72, 3.55)), poles=((-1., -.1, -.2), (1., -.1, -.2)), feet=((-.55, 1.45, .50), (.55, -.95, .5)), knees=((0, -.6, -1), (.1, -1, .7)), toes=((0, -1, 0), (0, -1, 0)), seed=6, clamp=True, hand=('palm', 'palm'), hand_dir=(((.1, -1., .1), (0, .1, 1.)), ((-.1, -1., .1), (0, .1, 1.))), step=.022)
hl = lambda p: np.maximum(np.maximum(box(p, (0, 0, .02), (.68, .67, .66), .24), -(Z_(p)+.60)), -np.maximum(np.abs(Z_(p)-.06)-.055, np.maximum(np.abs(X_(p))-.52, Y_(p)+.35)))+0; sculpt('Helm', hl, (-.8, -.8, -.75), (.8, .8, .8), .018, 'steel', P.HB); tubes('HelmRib', [([(0, -.70*cos(a), .02+.69*sin(a)) for a in np.linspace(-.2, pi+.1, 50)], .045)], 'gold', P.HB, 10); g_ = rnd(8); locks('Plume', [shard((g_.uniform(-.05, .05), .05+.25*g_.random(), .66), (g_.uniform(-.18, .18), .75, .9), g_.uniform(.9, 1.6), g_.uniform(.04, .09), .03, g_.uniform(-.3, .3), (1, 0, 0), g=(0, .35, -1.5)) for _ in range(70)], 'cape', P.HB)
sculpt('Cuirass', lambda p: np.maximum(box(p, (0, 0, .15), (1.08, .60, .88), .22), -box(p, (0, 0, -.9), (.9, .5, .4), .1)), (-1.2, -.75, -.9), (1.2, .75, 1.15), .022, 'steel', P.C); rbox('Belt', (1.06, .57, .10), 'leather', P.C, (0, 0, -.92), .04); rim(1.09, .61, -.70, .04, 'gold', P.C, 7.)
for i in (0, 1):
    [sculpt('Pauldron', lambda p, z_=z_: np.maximum(box(p, (0, 0, z_), (.60, .60, .30), .20), z_-.16-Z_(p)), (-.7, -.7, -.7), (.7, .7, .6), .024, 'steel', P.up[i]) for z_ in (.05, -.18)]; rim(.605, .605, -.36, .035, 'gold', P.up[i], 6.); rbox('Kneec', (.42, .22, .24), 'steel', P.sh[i], (0, -.40, .04), .14); rbox('Greave', (.52, .52, .36), 'steel', P.sh[i], (0, 0, -.52), .12); rbox('Cuisse', (.53, .53, .30), 'steel', P.th[i], (0, 0, -.50), .12)
def capef(u, v_): x = (u-.5)*2; w = .92+.55*v_; fl = .10*sin(u*17+v_*2)*v_+.05*sin(u*31)*v_; return (x*w, .62+.10*v_+1.05*v_**1.7+fl, .92-2.35*v_+.75*max(0, v_-.72)**1.2)
drape('Cape', capef, 80, 60, 'cape', P.C, .03)
bpy.context.view_layer.update(); cu = (P.ha[0].matrix_world.translation+P.ha[1].matrix_world.translation)/2; CU = empty('Cushion', tuple(cu+V((0, 0, .34))), (0, 0, 128)); CU.scale = (.55,)*3
sculpt('Pillow', lambda p: ell(p*npa([1, 1, 1/(1.0)], 'f4'), (0, 0, 0), (.001,)*3)*0+(np.maximum(np.abs(X_(p)), np.abs(Y_(p)))-.95+.12*np.cos(np.minimum(np.abs(X_(p)), np.abs(Y_(p)))*3)+(np.abs(Z_(p))/.34)**2*.55)*.42, (-1.1, -1.1, -.45), (1.1, 1.1, .45), .03, 'cape', CU); [tubes('Tassel', [([(sx*.90, sy*.90, 0), (sx*1.02, sy*1.02, -.10), (sx*1.04+d_, sy*1.04, -.48)], .03) for d_ in (-.06, 0, .06)], 'gold', CU, 6) for sx in (-1, 1) for sy in (-1, 1)]
FY = empty('Fly', (0, 0, .42), (0, 0, 60), CU); FY.scale = (1.5,)*3; k = pbr('flyb', (.95, .52, .06), .18, 1., .5); k.b.inputs['Emission Color'].default_value = (1, .5, .06, 1); k.b.inputs['Emission Strength'].default_value = .5; sculpt('FlyB', lambda p: su(su(ell(p, (0, .22, .10), (.17, .30, .15)), ell(p, (0, -.10, .13), (.16, .17, .15)), .05), ell(p, (0, -.32, .12), (.14, .11, .12)), .04), (-.3, -.5, -.1), (.3, .6, .35), .014, 'flyb', FY); [setattr(sculpt('FE', lambda p: ell(p, (0, 0, 0), (.08, .08, .10)), (-.12,)*3, (.12,)*3, .012, 'ruby', FY), 'location', (s*.11, -.36, .16)) for s in (-1, 1)]; tubes('FL', [([(s*.10, y, .05), (s*.30, y*1.4, .10), (s*.40, y*1.7, -.10)], .014) for s in (-1, 1) for y in (-.18, 0, .18)], 'flyb', FY, 6)
k = pbr('wing', (.9, .95, 1.), .05, 0, .6); k.b.inputs['Alpha'].default_value = .38; [mesh('Wing', [(s*.05, .0, .24)]+[(s*(.10+.30*sin(a)*.8+.18*(1-cos(a))/2), .0+.46*(1-cos(a))/2*1.5, .30+.16*sin(a)) for a in np.linspace(.2, pi, 14)], [tuple(range(15))], 'wing', FY, False) for s in (-1, 1)]
# ---------------------------------------------------------------- water, pads, lotus, reeds, sunken helmets
mesh('Water', [(-60, -40, 0), (60, -40, 0), (60, 60, 0), (-60, 60, 0)], [(0, 1, 2, 3)], 'water', None, False)
for x, y, r in ((-3.4, -6.6, 1.35), (-1.7, -8.6, .95), (3.9, -7.4, 1.15), (2.6, -9.2, .8), (-4.6, -4.4, .9), (-3.6, -9.6, 1.1), (4.6, -5.0, .8), (.2, -10.2, .7), (-.9, -7.2, .55), (5.2, -9.4, 1.0), (-5.4, -7.6, .8), (5.8, -2.6, .9), (-6.0, -2.4, 1.0)): lily(x, y, r)
g2 = []
for _ in range(5200):
    c_ = g.integers(0, 14); cx, cy = [(-3.4, -5.3), (3.2, -6.1), (-2.6, -7.8), (4.2, -8.7), (-5, -6), (1.2, -8.4), (-4.8, -9), (5.4, -6.4), (-1.6, -5.4), (2.2, -4.6), (0, -9.4), (3.6, -10.), (-2, -10), (6, -4)][c_]; g2.append((cx+g.normal(0, .62), cy+g.normal(0, .34), .012, g.uniform(.022, .050)))
stamp('Duckweed', [(cos(a), sin(a), 0) for a in np.linspace(0, 2*pi, 8, endpoint=False)], [(0, 1, 2, 3), (0, 3, 4, 7), (4, 5, 6, 7)], npa([np.column_stack([np.eye(3)*s_, (x, y, z)]) for x, y, z, s_ in g2]), 'moss')
LV = [bloom('Lotus', [petalmesh(9, .62, .19, .25)+('lotus',), petalmesh(9, .56, .18, .85)+('lotus',), petalmesh(7, .46, .16, 1.7)+('lotus',), petalmesh(5, .34, .13, 3.0)+('lotus',), domemesh(.12, .16)+('stamen',)])]
for x, y, s, z in ((-3.0, -6.9, 1.25, .16), (3.7, -7.7, 1.05, .14), (-4.9, -4.6, .9, .1), (4.9, -5.3, .85, .1), (2.3, -9.4, .75, .1), (-1.95, -8.8, .7, .1), (-5.6, -7.9, .8, .12)): put(LV[0], (x, y, z), (q.uniform(-.25, .25), -.35, 1), s, q.uniform(0, 6))
for s in (-1, 1):
    for i in range(20): x = s*q.uniform(4.9, 8.5); y = q.uniform(-3.5, 4.5); h = q.uniform(3.6, 7.6); l = s*q.uniform(-.5, .3); C = spline([(x, y, -.2), (x+l*.3, y, h*.5), (x+l, y, h)], 24); tubes('Stalk', [(C, .035)], 'reed', None, 6); (tubes('Cattail', [(C[17:23], [.03, .13, .15, .15, .13, .03])], 'cattail', None, 12) if i % 2 else None)
    pts = npa([(s*q.uniform(4.6, 9), q.uniform(-3.5, 5), -.1) for _ in range(330)]); grass('Reeds', pts, 5.2, .06, 'reed', 4+s, (-.05*s, 0), 9)
def helmet(x, y, z, r3, s=.42):
    e = empty('Sunk', (x, y, z), r3); e.scale = (s,)*3; sculpt('HelmS', lambda p: np.maximum(np.maximum(box(p, (0, 0, .02), (.68, .67, .66), .24), -box(p, (0, 0, -.06), (.60, .59, .60), .2)), -np.maximum(np.abs(Z_(p)-.10)-.07, np.maximum(np.abs(X_(p))-.52, Y_(p)+.35))), (-.8,)*3, (.8,)*3, .02, 'rusty', e); [rivets([(x_, -.68, z_) for x_ in (-.4, -.2, 0, .2, .4)], [(0, -1, 0)]*5, .035, 'gold', e) for z_ in (-.15,)]; return e
helmet(-2.05, -6.9, .16, (8, 20, -24), .58); helmet(2.55, -6.9, .14, (6, -22, 26), .60); helmet(.25, -8.3, .10, (-10, 14, -16), .50)
for x, y, rz, tl in ((-2.0, -6.5, 20, 9), (3.75, -6.3, -30, -13), (-4.1, -5.6, 50, 17)):
    e = empty('Sword', (x, y, -.3), (0, tl, rz)); e.scale = (.55,)*3; rbox('Bl', (.13, .03, 1.6), 'rusty', e, (0, 0, 1.0), .02, 2); rbox('Gu', (.50, .07, .08), 'rusty', e, (0, 0, 2.6), .03, 2); tubes('Gr', [([(0, 0, 2.6), (0, 0, 3.3)], .075)], 'leather', e, 10); rivets([(0, 0, 3.3)], [(0, 0, 1)], .15, 'rusty', e)
small('frogp', (-3.45, -6.75, .20), 30, .125); small('frogy', (4.05, -7.2, .20), -28, .115); small('frogb', (-3.7, -9.6, .16), 24, .11)
for x, y, z, s in ((-3.45, -6.80, 1.10, .16),): pass
for i in range(26): a = q.uniform(0, 6.3); r = q.uniform(.5, 1); rivets([(q.uniform(-5.5, 5.5), q.uniform(-7, 3), q.uniform(.8, 11.5))], [(0, -1, 0)], q.uniform(.02, .045), 'lampf', None)
# ---------------------------------------------------------------- dusk: flat glowing sky, one big pale sun, bare trees
def flat(name, pts, a, b, z0, z1, e): k = N(name); x = k.n('Emission'); sp = k.n('SeparateXYZ'); ge = k.n('NewGeometry'); k.l(ge.outputs['Position'], sp.inputs[0]); mr = k.n('MapRange'); mr.inputs[1].default_value = z0; mr.inputs[2].default_value = z1; k.l(sp.outputs[2], mr.inputs[0]); k.l(k.mix(mr.outputs[0], a, b), x.inputs[0]); x.inputs[1].default_value = e; k.l(x.outputs[0], k.out.inputs[0]); M[name] = k.m; return mesh(name, pts, [tuple(range(len(pts)))], name, None, False)
flat('Sky', [(-70, 40, -2), (70, 40, -2), (70, 40, 60), (-70, 40, 60)], (.98, .46, .30), (.42, .10, .24), 0, 24, .82); flat('Sun', [(6.9*cos(a), 34, 10.6+6.9*sin(a)) for a in np.linspace(0, 2*pi, 120, endpoint=False)], (1., .66, .42), (1., .86, .66), 4, 17, 1.35)
k = pbr('far', (.20, .055, .10), 1., 0, 0); k.b.inputs['Emission Color'].default_value = (.34, .06, .12, 1); k.b.inputs['Emission Strength'].default_value = .28; it = []
def tree(x, y, h, s, sd_):
    r = rnd(sd_)
    def br(p, d, l, rad, lv):
        C = [npa(p)]; dd = npa(d, 'f8')
        for i in range(12): dd = dd+npa([r.gauss(0, .16), 0, r.gauss(.02, .10)]); dd /= np.linalg.norm(dd); C.append(C[-1]+dd*l/12)
        it.append((npa(C), np.linspace(rad, rad*.45, 13)))
        if lv: [br(C[k_], dd*.6+npa([r.choice((-1, 1))*r.uniform(.5, 1.1), 0, r.uniform(.0, .7)]), l*r.uniform(.45, .72), rad*.55, lv-1) for k_ in (5, 8, 10, 12)]
        elif r.random() < .8: k_ = r.randint(4, 11); it.append((spline([C[k_], C[k_]+npa([.05, 0, -.7]), C[k_]+npa([.0, 0, -r.uniform(1.2, 2.8)])], 10), np.linspace(.07, .01, 10)))
    br((x, y, -.3), (s*.15, 0, 1), h, .62, 3); [it.append((spline([(x, y, 1.6), (x+dx*.6, y-.2, .7), (x+dx, y-.3, -.2)], 10), np.linspace(.38, .22, 10))) for dx in (-1.5, -.7, .8, 1.6)]
tree(-9.6, 16, 11, 1, 3); tree(10.2, 18, 12, -1, 9); tree(-13.5, 24, 13, 1, 5); tree(14.5, 25, 12, -1, 12); tubes('Trees', it, 'far', None, 8)
world((.95, .45, .42), .34); studio(.7, (1., .60, .42), (.75, .35, .50)); lamp('Key', (-9, -15, 13), (0, 0, 4), 4, 2600, (1, .86, .70)); lamp('Fill', (11, -14, 5), (0, 0, 3), 8, 650, (1, .60, .62)); lamp('RimL', (-9, 11, 13), (0, 1, 5), 4, 3600, (1, .50, .36)); lamp('RimR', (9, 11, 12), (0, 1, 5), 4, 3600, (1, .42, .42)); spot('Knight', (5, -14, 6), (KX, KY, 1.4), 1900, (1, .90, .78), 16, .5, .8); point('FlyL', tuple(cu+V((0, -.6, 1.1))), 14, (1, .62, .2), .2)
camera((0, -36, 5.6), (0, 0, 4.72), 72, fstop=16); shoot()
