"""STILL IN HERE: a marble bust splits open along gold seams and the kid inside punches his way out"""
import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
import bmesh; q = rnd(5); npa = np.array; g = np.random.default_rng(31); K = 2.35
X_, Y_, Z_ = (lambda p: p[..., 0]), (lambda p: p[..., 1]), (lambda p: p[..., 2])
def marble(name, a, b, vein, r=.22, sc=1.):
    k = pbr(name, a, r, 0, .5, coat=.25, sub=.12); m = k.math; w = k.n('VectorMath', operation='ADD'); nn = k.n('TexNoise'); nn.inputs['Scale'].default_value = 1.1*sc; nn.inputs['Detail'].default_value = 6; k.l(k.coord(), nn.inputs['Vector']); sc_ = k.n('VectorMath', operation='SCALE'); sc_.inputs['Scale'].default_value = 1.5; k.l(nn.outputs['Color'], sc_.inputs[0]); k.l(k.coord(), w.inputs[0]); k.l(sc_.outputs[0], w.inputs[1]); v = w.outputs[0]
    n1 = k.noise(.8*sc, 9, v, .6); n2 = k.noise(1.9*sc, 9, v, .6); c = k.mix(k.ramp(n1, .35, .65), a, b); v1 = k.ramp(m('ABSOLUTE', m('SUBTRACT', n1, .5)), .022, .0); v2 = k.ramp(m('ABSOLUTE', m('SUBTRACT', n2, .52)), .012, .0); c = k.mix(m('MULTIPLY', v1, .75), c, vein); c = k.mix(m('MULTIPLY', v2, .4), c, vein); c = k.mix(m('MULTIPLY', cavity(k, .10, .35, .95), .6), c, tuple(x*.25 for x in b)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(k.noise(40, 4), .10, .006), k.b.inputs['Normal']); return k
marble('marble', (.86, .84, .81), (.70, .69, .69), (.24, .25, .28)); marble('blackm', (.014, .014, .016), (.030, .029, .032), (.42, .32, .16), .12, .55); metal('gold', (1., .66, .20), scale=2, r=.20, wear=.3); k = pbr('seam', (1., .62, .14), .25, 1., .5); k.b.inputs['Emission Color'].default_value = (1., .52, .10, 1); k.b.inputs['Emission Strength'].default_value = .7
cloth('jacket', (.78, .84, .03), (.46, .52, .012), weave=52, r=.7, sheen=.3); cloth('tee', (.03, .03, .04), weave=60); cloth('tee2', (.90, .10, .22), (.55, .04, .12), weave=60); cloth('rib', (.05, .05, .06), weave=26); skinmat('skin', (.62, .36, .23)); hairmat('hair', (.012, .30, .36), (.10, .78, .80), .3); facemats((.03, .55, .30)); pbr('white', (.88, .87, .84), .5); pbr('pink', (.95, .10, .34), .5); pbr('blk', (.02, .02, .025), .35, coat=.4); metal('steel', (.7, .72, .76), scale=3, r=.2)
# ---------------------------------------------------------------- the kid
G = empty('Kid', (0, 0, -2*K)); G.scale = (K,)*3
P = Person(G, dict(top='jacket', hand='skin', pants='tee', boot='blk', sole='blk', skin='skin'), hip=(0, 0, 2), chest=(0, 0, 0), head=(0, 0, 0), hands=((-1.5, 0, 2.65), (1.72, -.62, 5.52)), poles=((-.3, .2, 0), (1.4, .3, -.4)), seed=5, clamp=True, hand=('fist', 'fist'), hand_dir=(None, ((-.12, -.05, 1.), (-.25, -1., 0))), step=.013, boots=False)
for o in [*P.th, *P.sh, *P.ft, P.lo[0], P.up[0], P.ha[0]]:
    for c in o.children: c.hide_render = True
eyes(P.HB, 'iris', tilt=.18, z=.0, h=.150, w=.120, brow='hair', brow_tilt=.55); spiky(P.HB, 'hair', seed=11, up=.9, size=.95, back=.6, wind=(.35, 0, .05), n=230)
for o in list(P.HB.children):                         # the statue half keeps its marble curls: drop modern hair on that side
    if o.name.startswith(('Hair', 'Scalp')):
        bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); n_ = 102 if o.name.startswith('Hair') else 1; kill = [v for i in range(0, len(bm.verts), n_) if bm.verts[i].co.x < .02 for v in bm.verts[i:i+n_]]; bmesh.ops.delete(bm, geom=kill, context='VERTS'); bm.to_mesh(o.data); bm.free()
def grin(p): return np.maximum(np.maximum(np.hypot((X_(p)-.05)/.30, (Z_(p)+.26)/.17)-1, Z_(p)+.265-.10*X_(p))*.15, np.abs(Y_(p)+.60)-.03)
xs = np.linspace(-.20, .28, 30); up_ = [(x, -.262+.13*(x-.02)) for x in xs]; dn_ = [(x, -.262+.13*(x-.02)-.150*math.sqrt(max(0, 1-((x-.04)/.245)**2))) for x in xs[::-1]]; plate_on_face('Mouth', up_+dn_, 'lash', P.HB, d=.083); plate_on_face('Teeth', [(x, z-.008) for x, z in up_[2:-2]]+[(x, -.262+.13*(x-.02)-.052) for x in xs[2:-2][::-1]], 'white', P.HB, d=.086); rbox('Plaster', (.10, .008, .032), 'pink', P.HB, (.40, -.602, -.16), .008, rot_=(0, -20, 0))
C_ = P.C; mesh('Tee', [(-.42, -.556, 1.0), (.42, -.556, 1.0), (.30, -.560, -1.0), (-.30, -.560, -1.0)], [(0, 3, 2, 1)], 'tee2', C_, False)
for s in (-1, 1): drape('Lapel', lambda u, v: (s*(.30+.13*v+.20*u), -.555-.045*sin(u*pi), -1.0+2.02*v), 8, 40, 'rib', C_, .03); tubes('Zip', [([(s*(.30+.13*v), -.60, -1.0+2.0*v) for v in np.linspace(0, 1, 60)], .016+.006*np.sign(np.sin(np.linspace(0, 190, 60))))], 'steel', C_, 6); tubes('Collar', [(spline([(s*.42, -.55, .96), (s*.62, -.20, 1.12), (s*.50, .45, 1.12), (0, .58, 1.12)], 40), .10)], 'rib', C_, 14)
mesh('Bolt', [(x*.9, -.566, z*.9-.10) for x, z in ((.05, .42), (-.17, -.02), (-.02, -.02), (-.09, -.40), (.17, .10), (.01, .10), (.14, .42))], [tuple(range(7))], 'white', C_, False); rim(.475, .475, -.62, .05, 'rib', P.lo[1], 5.); rim(.475, .475, -.72, .05, 'rib', P.lo[1], 5.); tubes('Watch', [([(x, y, -.87) for x, y in zip(*rrect(np.linspace(0, 1, 80), .425, .425, 6.))], .055)], 'blk', P.lo[1], 10); rbox('Face', (.16, .05, .14), 'pink', P.lo[1], (0, -.45, -.87), .04); [tubes('Stripe', [([(x, y, z) for x, y in zip(*rrect(np.linspace(0, 1, 90), .515, .515, 6.))], .026)], 'white', P.up[1], 8) for z in (-.52, -.64)]
# ---------------------------------------------------------------- marble skin as one distance function, in the kid's units
HC = npa([0, 0, 4.64], 'f4'); FACE = [npa([-.36, -.66, 4.72], 'f4'), npa([-.62, -.40, 4.55], 'f4'), npa([-.30, -.66, 4.28], 'f4'), npa([.45, -.66, 4.72], 'f4')]
def statue(p):
    x, y, z = X_(p), Y_(p), Z_(p); d = box(p, (0, 0, 3.0), (1.09, .59, 1.06), .17); s_ = (x*.80+(z-3.0)*.62); bd = np.clip(1-np.abs(s_+.12)/.62, 0, 1)**.5
    pe = su(ell(p, (-.48, -.40, 3.52), (.50, .34, .34)), ell(p, (.48, -.40, 3.52), (.50, .34, .34)), .04); d = su(d, pe, .06)
    for i in range(3):
        for sg in (-1, 1): d = su(d, ell(p, (sg*.22, -.52, 3.02-.30*i), (.21, .13, .15)), .05)
    fold = .13*bd*(np.clip(-y+.3, 0, 1)**.3)*(1+.42*np.sin(s_*24+1.8*np.sin(z*2.2+x))+.15*np.sin(s_*51+z*4)); d = d-fold
    d = su(d, cap(p, (0, .02, 3.95), (0, .02, 4.2), .40), .10); q_ = p-HC; hd = box(q_, (0, 0, 0), (.665, .655, .665), .20); hd = su(hd, ell(q_, (0, -.55, -.37), (.32, .18, .21)), .12)
    a = np.stack([np.abs(X_(q_)), Y_(q_), Z_(q_)], -1); hd = np.minimum(hd, path(a, [((.09, -.665, .165), .034), ((.25, -.675, .215), .044), ((.42, -.655, .270), .034)], .02))
    hd = sd(hd, ell(a, (.240, -.69, .0), (.170, .085, .185)), .02); hd = np.minimum(hd, ell(a, (.240, -.635, .0), (.128, .075, .145))); hd = np.minimum(hd, path(a, [((.095, -.655, .045), .012), ((.150, -.668, .125), .018), ((.240, -.672, .155), .020), ((.330, -.668, .125), .018), ((.390, -.655, .045), .012)], .01))
    hd = su(hd, path(q_, [((0, -.66, .20), .055), ((0, -.76, -.10), .085), ((0, -.79, -.145), .095)], .04), .06); hd = su(hd, ell(a, (.075, -.70, -.16), (.05, .06, .045)), .03); hd = su(hd, ell(q_, (0, -.70, -.315), (.17, .055, .036)), .02); hd = su(hd, ell(q_, (0, -.70, -.385), (.14, .055, .042)), .02); hd = sd(hd, ell(q_, (0, -.765, -.347), (.19, .05, .010)), .01)
    ear = su(ell(a, (.70, .02, .0), (.055, .10, .15)), ell(a, (.70, .0, -.10), (.045, .07, .08)), .04); ear = sd(ear, ell(a, (.765, .0, .02), (.04, .055, .085)), .03); hd = su(hd, ear, .03); d = np.minimum(d, hd)
    ar = box(p, (-1.50, 0, 3.12), (.55, .55, .82), .20); ar = su(ar, ell(p, (-1.60, -.12, 3.62), (.52, .55, .42)), .12); ar = su(ar, ell(p, (-1.52, -.36, 3.0), (.36, .30, .44)), .10); ar = np.maximum(ar, 2.62+.20*x*.4+.10*fnoise(p, 2.6, 5, 3)-z+.10); d = su(d, ar, .03)
    return d
seamf = lambda p: np.maximum(np.maximum(statue(p)+.045, -(statue(p)+.095)), X_(p)-np.where(Z_(p) > 3.95, -.10, .08)-.06*np.sin(Z_(p)*5)); o = sculpt('Seams', seamf, (-2.3, -1.05, 1.9), (.55, .8, 5.5), .022, 'seam', G)
# split points: dense near the break, loose and flying to the kid's side
pts = []
def surf(n, lo, hi):
    out = []
    while len(out) < n:
        c = g.uniform(lo, hi, (4000, 3)).astype('f4'); d = statue(c); out += list(c[np.abs(d+.05) < .05])
    return out[:n]
pts += FACE; cand = surf(2600, (-2.15, -1.0, 1.95), (1.25, .72, 5.35)); rc = lambda c: .30+.30*np.clip((-c[0]-.15)/1.2, 0, 1)+.12*np.clip(c[1], 0, .5)
for c in cand:
    if c[1] > .35 and c[0] > .2: continue
    if c[2] > 4.1 and c[1] < -.45 and c[0] < .1: continue
    if all(np.linalg.norm(c-p_) > rc(c) for p_ in pts): pts.append(c)
pts = npa(pts, 'f4'); print('pieces', len(pts)); br = lambda z: np.where(z > 3.95, -.10+.05*np.sin(z*9), -.02+.18*np.sin(z*3.1+.6)+.08*np.sin(z*7.3)); XF = []
for i, c in enumerate(pts):
    ex = c[0]-br(c[2]); near = np.argsort(np.linalg.norm(pts-c, axis=1))[1:22]; R = .74
    def piece(p):
        s_ = statue(p); d = np.maximum(s_, -(s_+.115)); w = .035*fnoise(p, 3.2, 7, 3)
        for j in near: n_ = pts[j]-c; L_ = np.linalg.norm(n_); 
        for j in near: n_ = pts[j]-c; L_ = np.linalg.norm(n_); d = np.maximum(d, (p-(c+pts[j])/2)@(n_/L_)+.0075+(w if i < j else -w))
        return d
    Mx = Matrix.Identity(4)
    if ex > 0:                                             # pieces past the break leave, faster the further over they sit
        t = min(1, ex/1.05); k_ = np.random.default_rng(i); out = V((.50+k_.uniform(-.2, .9), -.55+k_.uniform(-.7, .3), k_.uniform(-.55, .75))); out.normalize(); dist = .42+1.35*t**1.15*k_.uniform(.6, 1.25)
        if t > .45: out = (out+V((.9, 0, .25))).normalized()
        ax = V(k_.normal(size=3)).normalized(); Mx = Matrix.Translation(V(c)+out*dist)@Matrix.Rotation(k_.uniform(.2, 1.)*(.25+1.6*t), 4, ax)@Matrix.Translation(-V(c))
        if 3.75 < c[2] and t > .25 and abs(c[1]) < .2: Mx = Matrix.Translation(V((.25, .2, .25)))@Mx
    if ex > 0 and np.random.default_rng(900+i).random() < (.50 if (c[2] > 3.95 and c[1] < -.2) else .30): XF.append(None); continue
    if ex > 0 and c[2] > 3.95: Mx = Matrix.Translation(V((.62, -.1, .22)))@Mx
    o = sculpt('Piece', piece, c-R, c+R, .0145, 'marble', G); o.matrix_local = Mx; XF.append(Mx)
# carved curls, each fixed to the piece beneath it
def curl(sz, tw, sd_):
    r = rnd(sd_); C = [(sz*(1-.80*t)*cos(tw*t*8.2), sz*(1-.80*t)*sin(tw*t*8.2), .10*sz+.85*sz*t) for t in np.linspace(0, 1, 46)]; return C, .30*sz*np.sin(np.linspace(.45, 2.75, 46))**.6
cu = []; cpt = []
for _ in range(6000):
    a = g.uniform(0, 2*pi); e = g.uniform(0, 1.5); c = HC+npa([.70*np.clip(1.25*sin(a)*sin(e), -1, 1), -.69*np.clip(1.25*cos(a)*sin(e), -1, 1), .10+.60*np.clip(1.3*cos(e), 0, 1)], 'f4')
    if c[1] < -.45 and c[2]-HC[2] < .44: continue
    if c[2]-HC[2] < .05 or c[1] > .5: continue
    if all(np.linalg.norm(c-p_) > .155 for p_ in cpt): cpt.append(c)
print('curls', len(cpt)); byp = {}
for j, c in enumerate(cpt):
    i = int(np.argmin(np.linalg.norm(pts-c, axis=1))); ex = pts[i][0]-br(pts[i][2]); n_ = V(c-HC-npa([0, 0, .1], 'f4')).normalized(); n_ = V((n_.x**3, n_.y**3, n_.z**3)).normalized(); Q_ = n_.to_track_quat('Z', 'Y').to_matrix(); 
    if XF[i] is None: continue
    C, r = curl(q.uniform(.115, .155), q.choice((-1, 1)), j); Cw = [tuple(XF[i]@(V(c)+Q_@V(p))) for p in C]; cu.append((Cw, r))
tubes('Curls', cu, 'marble', G, 12)
# gold laurel, still whole
LW = []; Lv = [(0, 0, 0), (-.30, .30, .05), (0, .32, .10), (.30, .30, .05), (-.26, .72, .03), (0, .74, .07), (.26, .72, .03), (0, 1.15, -.05)]; Lf = [(0, 3, 2, 1), (1, 2, 5, 4), (2, 3, 6, 5), (4, 5, 6, 7)]
for a in np.linspace(-.42*pi, 1.42*pi, 54):
    for s_ in (-1, 1):
        if abs(a-.5*pi) > .47*pi*2: continue
        ph = -a; x_, y_ = [float(v) for v in rrect(np.array([(ph % (2*pi))/(2*pi)]), .80, .80, 5.)] if False else (0, 0)
W_ = np.linspace(0, 1, 47)[:-1]; wx, wy = rrect(W_, .80, .79, 5.)
for i, t in enumerate(W_):
    p0 = npa([wx[i], wy[i], 0]); j = (i+1) % 46; tan = npa([wx[j]-wx[i-1], wy[j]-wy[i-1], 0]); tan /= np.linalg.norm(tan); sgn = 1 if (wx[i] < 0) else -1; dirn = tan*(sgn if wy[i] < 0 or True else 1); dirn = dirn*(-1 if tan[0]*sgn*1 > 0 and False else 1); out = npa([p0[0], p0[1], 0]); out /= np.linalg.norm(out)
    d0 = tan if (tan@npa([-np.sign(wx[i]+1e-6)*1., -0.6, 0])) > 0 else -tan
    for s_ in (-1, 1):
        y_ = d0*.86+npa([0, 0, s_*.50])+out*.20; y_ /= np.linalg.norm(y_); z_ = out-y_*(out@y_); z_ /= np.linalg.norm(z_); x_ = np.cross(y_, z_); sz = .27; LW.append(np.column_stack([x_*sz*.62, y_*sz, z_*sz, p0+HC+npa([0, 0, .33])]))
o = stamp('Laurel', Lv, Lf, npa(LW), 'gold', G); m_ = o.modifiers.new('s', 'SOLIDIFY'); m_.thickness = .012; o.modifiers.new('u', 'SUBSURF').levels = 2; o.modifiers['u'].render_levels = 2; tubes('LStem', [([(x, y, HC[2]+.33) for x, y in zip(*rrect(np.linspace(0, 1, 120), .80, .79, 5.))], .020)], 'gold', G, 8)
# chips and grit in the air
ic = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]; X = []
for _ in range(620): t = g.random()**.8; p = npa([.15+2.0*t+g.normal(0, .18), -.45+g.normal(0, .55), 3.2+g.uniform(-1.1, 2.7)+.3*t]); s_ = .010+.055*g.random()**5; X.append(np.column_stack([npa(Euler(g.uniform(0, 6, 3)).to_matrix())@np.diag([s_, s_*.6, s_*1.3]), p]))
stamp('Chips', cube_ := [(-1, -1, -1), (1, -1, -.7), (1, 1, -1), (-1, 1, -.8), (-.8, -1, 1), (1, -.8, .7), (.8, 1, 1), (-1, .7, .9)], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], npa(X), 'marble', G, False)
X = []
for _ in range(150): p = npa([g.uniform(-.1, 2.3), g.normal(-.5, .5), 3.2+g.uniform(-1.1, 2.7)]); s_ = g.uniform(.006, .016); X.append(np.column_stack([npa(Euler(g.uniform(0, 6, 3)).to_matrix())*s_, p]))
stamp('GoldDust', cube_, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], npa(X), 'seam', G, False)
# ---------------------------------------------------------------- plinth with cut gold letters
for (hx, hy, hz, z, r) in ((3.05, 1.75, .13, -.10, .05), (2.80, 1.55, .12, -.34, .06), (2.95, 1.66, .06, -.50, .03), (2.62, 1.45, 1.35, -1.85, .03), (2.90, 1.62, .08, -3.22, .04), (3.15, 1.80, .30, -3.58, .05)): rbox('Plinth', (hx, hy, hz), 'blackm', None, (0, .1, z), r)
text('STILL IN HERE', .72, 'gold', (0, -1.385, -1.80), font='georgiab.ttf', depth=.03, spacing=1.06); tubes('Line', [([(x0, -1.37, z) for x0 in np.linspace(-2.2, 2.2, 6)], .018) for z in (-.86, -2.62)], 'gold', None, 8); text('BREAK THE MARBLE', .24, 'gold', (0, -1.385, -2.28), font='georgia.ttf', depth=.02, spacing=1.5)
for _ in range(60): x = g.uniform(-.5, 3.0); s_ = .03+.13*g.random()**3; rbox('Fallen', (s_, s_*.8, s_*.5), 'marble', None, (min(x, 2.9), -.9+g.uniform(-.65, .5), .03+s_*.4), s_*.15, 2, rot_=(g.uniform(-25, 25), g.uniform(-25, 25), g.uniform(0, 180)))
k = pbr('back', (.020, .020, .024), .8, 0, .2); k.l(k.mix(k.ramp(k.noise(.35, 7, rough=.65), .3, .7), (.012, .012, .015), (.034, .033, .038)), k.b.inputs['Base Color']); mesh('Wall', [(-40, 7, -20), (40, 7, -20), (40, 7, 30), (-40, 7, 30)], [(0, 1, 2, 3)], 'back', None, False); mesh('Floor', [(-40, -30, -3.88), (40, -30, -3.88), (40, 7, -3.88), (-40, 7, -3.88)], [(0, 1, 2, 3)], 'blackm', None, False)
world((.5, .55, .7), .045); studio(.55, (1., .90, .78), (.6, .75, 1.)); lamp('Key', (-9, -10, 12), (-.5, 0, 4), 2.2, 1750, (1, .95, .89)); lamp('KidKey', (8, -13, 7), (1.2, 0, 4.5), 3.2, 1150, (1, .90, .76)); lamp('RimL', (-8, 5, 7), (0, 0, 4), 2.5, 1100, (.62, .76, 1)); lamp('RimR', (8, 5, 9), (0, 0, 5), 2.5, 2200, (1, .74, .42)); lamp('Low', (0, -11, -2), (0, 0, -2), 4, 170, (1, .88, .7)); lamp('Halo', (0, 3.5, 14), (0, 7, 4), 5, 420, (.70, .78, 1)); point('Heat', (.45, -1.2, 4.2), 26, (1, .62, .22), .3)
camera((.62, -38, 4.6), (.62, 0, 3.55), 80.5, fstop=16); shoot()
