import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
exec(compile((R_/'kit.py').read_text(encoding='utf8'), 'kit.py', 'exec')); q = rnd(12); WL = 1.62      # water line height
# ---- materials
k = pbr('hide', (.05, .07, .07), .42, 0, .55, coat=.25); a, b = k.noise(1.1, 9, rough=.65), k.noise(7, 8, rough=.72); c = k.mix(k.ramp(a, .30, .70), (.020, .045, .050), (.105, .150, .135)); vo = k.n('TexVoronoi'); vo.inputs['Scale'].default_value = 9; k.l(k.coord(), vo.inputs['Vector']); c = k.mix(k.math('MULTIPLY', k.ramp(vo.outputs['Distance'], .30, .12), k.ramp(b, .42, .6)), c, (.24, .27, .20)); c = k.mix(cavity(k, .16, .35, .95), c, (.004, .010, .012)); sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); c = k.mix(k.math('MULTIPLY', k.ramp(b, .50, .64), k.ramp(sp.outputs[2], .1, 1.1)), c, (.060, .10, .040)); k.l(c, k.b.inputs['Base Color'])
ve = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); ve.inputs['Scale'].default_value = 15; k.l(k.co, ve.inputs['Vector']); k.l(k.bump(k.ramp(ve.outputs['Distance'], 0, .16), .45, .025, k.bump(b, .55, .06, k.bump(k.noise(34, 4), .25, .01))), k.b.inputs['Normal'])
k = pbr('tooth', (.70, .66, .50), .30, 0, .5, coat=.3, sub=.15); sp = k.n('NewGeometry'); c = k.mix(k.ramp(k.noise(8, 7, rough=.7), .36, .66), (.80, .77, .62), (.40, .36, .20)); k.l(k.mix(cavity(k, .07), c, (.05, .06, .03)), k.b.inputs['Base Color'])
k = pbr('coral', (.62, .20, .14), .7, 0, .3, sub=.1); c = k.mix(k.ramp(k.noise(3, 6), .35, .65), (.70, .22, .13), (.42, .10, .12)); k.l(k.mix(cavity(k, .06), c, (.08, .02, .03)), k.b.inputs['Base Color']); k.l(k.bump(k.noise(45, 4, rough=.8), .8, .015), k.b.inputs['Normal'])
k = pbr('shell', (.55, .52, .44), .7, 0, .3); c = k.mix(k.ramp(k.noise(9, 6), .35, .65), (.62, .60, .50), (.30, .33, .28)); k.l(k.mix(cavity(k, .05), c, (.03, .04, .04)), k.b.inputs['Base Color']); k.l(k.bump(k.noise(40, 4), .5, .01), k.b.inputs['Normal'])
pbr('fin', (.030, .075, .080), .35, 0, .6, coat=.3); pbr('gum', (.17, .035, .050), .3, 0, .6, coat=.6, sub=.1); pbr('black', (.002, .003, .003), .3); metal('rust', (.20, .13, .09), (.02, .012, .01), .55, 4, .4, .4, (.22, .07, .02)); emit('polyp', (.45, 1, .62), 4); emit('lampglow', (1, .55, .16), 30); pbr('line', (.8, .8, .75), .4); cloth('coat', (.85, .52, .03), (.60, .30, .02), weave=260); pbr('face', (.68, .45, .30), .5, sub=.1); cloth('jean', (.05, .10, .22), weave=260); pbr('boot', (.42, .04, .03), .3, coat=.4); pbr('fish', (.10, .16, .17), .3, .5)
k = pbr('planks', (.20, .10, .045), .6); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (4, 60, 60); k.l(k.coord(), mp.inputs[0]); k.l(k.mix(k.ramp(k.noise(1, 6, mp.outputs[0], .7), .35, .65), (.26, .13, .055), (.07, .032, .014)), k.b.inputs['Base Color'])
k = pbr('eye', (0, 0, 0), .04, 0, .7, coat=1); sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); x_, z_ = sp.outputs[0], sp.outputs[2]; rd = k.math('SQRT', k.math('ADD', k.math('POWER', x_, 2.), k.math('POWER', z_, 2.))); an = k.math('ARCTAN2', z_, x_); cb = k.n('CombineXYZ'); k.l(k.math('MULTIPLY', an, 6.), cb.inputs[0]); k.l(k.math('MULTIPLY', rd, 5.), cb.inputs[1]); fb = k.noise(2.2, 6, cb.outputs[0], .75); c = k.mix(k.ramp(rd, .05, .27), (1., .80, .30), (.95, .30, .03)); c = k.mix(k.ramp(fb, .40, .64), c, (.30, .07, .005)); c = k.mix(k.ramp(rd, .235, .285), c, (.004, .006, .004)); pu = k.math('ADD', k.math('POWER', k.math('MULTIPLY', x_, 6.2), 4.), k.math('POWER', k.math('MULTIPLY', z_, 17.), 4.)); c = k.mix(k.ramp(pu, 1.25, .8), c, (0, 0, 0)); k.l(c, k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = 1.9
# ---- the head: faces us, tilted up
HD = empty('Head', (0, 1.0, -.92), (-14, 0, 6)); EY = np.array([.86, -.92, .20])
def head(p):
    d = ell(p, (0, .55, .10), (1.62, 1.75, 1.18)); d = su(d, ell(p, (0, -.55, -.12), (1.20, .92, .70)), .35); d = su(d, box(p, (0, -1.05, -.22), (.72, .55, .36), .22), .30)
    d = su(d, path(p, [((.18, -1.25, .22), .10), ((.45, -1.12, .46), .16), ((.92, -.92, .62), .20), ((1.35, -.45, .60), .17), ((1.75, .10, .72), .10), ((2.10, .5, .98), .015)], .1), .13)
    d = su(d, path(p, [((0, -1.42, .10), .10), ((0, -1.0, .42), .16), ((0, -.3, .85), .22), ((0, .6, 1.15), .20)], .1), .16)
    for i in range(6): d = su(d, path(p, [((.0, -1.38+.20*i, .20+.13*i), .035), ((.24, -1.26+.20*i, .22+.12*i), .045), ((.42, -1.08+.2*i, .16+.11*i), .02)], .03), .05)
    d = su(d, path(p, [((.0, -1.62, -.34), .13), ((.45, -1.50, -.33), .14), ((.95, -1.10, -.28), .15), ((1.35, -.55, -.16), .16), ((1.62, .0, .06), .12)], .08), .10)
    d = su(d, path(p, [((.60, -1.08, .02), .06), ((.86, -1.06, -.09), .08), ((1.14, -.86, .02), .07), ((1.26, -.62, .18), .05)], .05), .06); d = su(d, ell(p, (1.20, -.62, .14), (.30, .36, .42)), .12); d = sd(d, ell(p, EY, (.31, .33, .275)), .05); d = sd(d, ell(p, (.20, -1.60, -.02), (.09, .12, .05)), .05)
    for i in range(5): z = .15-.16*i; d = sd(d, path(p, [((1.42, .10+.1*i, z), .02), ((1.62, .55+.1*i, z-.05), .05), ((1.55, 1.05, z-.12), .02)], .03), .05)
    d = np.maximum(d, -(p[..., 2]+.36+.16*np.clip(p[..., 0]-.6, 0, 2)*-1)); return d+fnoise(p, 2.6, 4, 4)*.055+np.abs(fnoise(p, 6.5, 9, 2))*.030
def jaw(p):
    d = path(p, [((0, -1.72, -1.02), .27), ((.52, -1.58, -1.00), .27), ((1.05, -1.12, -.90), .27), ((1.42, -.45, -.70), .28), ((1.62, .25, -.40), .30)], .12); d = su(d, ell(p, (0, -.45, -1.35), (1.25, 1.30, .55)), .25); d = su(d, ell(p, (0, .6, -1.5), (1.3, 1.6, .9)), .3)
    for i in range(5): d = su(d, path(p, [((.08+.20*i, -1.72+.10*i*i*.6, -1.22+.02*i), .07), ((.10+.24*i, -1.62+.09*i*i*.6, -1.52+.03*i), .05), ((.10+.25*i, -1.30+.08*i*i*.6, -1.78+.03*i), .02)], .04), .06)
    d = np.maximum(d, p[..., 2]+.80-.42*np.clip(p[..., 0]-.5, 0, 2)**1.3); return d+fnoise(p, 2.8, 14, 4)*.050+np.abs(fnoise(p, 7, 19, 2))*.028
sculpt('Skull', head, (-2.3, -2.1, -.6), (2.3, 2.4, 1.8), .021, 'hide', HD, sym=True); sculpt('Jaw', jaw, (-2.1, -2.2, -2.5), (2.1, 2.4, .2), .021, 'hide', HD, sym=True); sculpt('Mouth', lambda p: ell(p, (0, -.35, -.62), (1.15, 1.15, .42)), (-1.3, -1.6, -1.2), (1.3, 1., 0), .05, 'gum', HD)
for s_ in (-1, 1): e = sculpt('Eye', lambda p: ell(p, (0, 0, 0), (.30, .30, .30)), (-.35,)*3, (.35,)*3, .016, 'eye', HD); e.location = (s_*EY[0], EY[1], EY[2]); e.rotation_euler = (D(-4), 0, D(s_*20)); [p_ for p_ in ()]
tt = []; f8 = np.linspace(0, 1, 12)
def tooth(p, d, l, r, b): d = np.asarray(d, 'f4'); return ([np.asarray(p, 'f4')+d*l*t+np.asarray(b, 'f4')*l*t*t for t in f8], r*(1-f8**1.5)+.002)
up_ = spline([(0, -1.56, -.22), (.45, -1.46, -.22), (.95, -1.06, -.17), (1.32, -.52, -.06)], 200); lw = spline([(0, -1.78, -.86), (.52, -1.64, -.84), (1.05, -1.18, -.72), (1.42, -.50, -.52)], 200)
for s_ in (-1, 1):
    for i in range(12): p = up_[int(8+16.5*i)]*np.array([s_, 1, 1]); big = i in (1, 4, 7); tt.append(tooth(p, (s_*.05, -.12, -1), (.84 if big else q.uniform(.42, .62))*(1-.03*i), .058 if big else .038, (0, .18, 0)))
    for i in range(13): p = lw[int(1+15*i)]*np.array([s_, 1, 1]); big = i in (0, 3, 6, 9); tt.append(tooth(p, (s_*.10, -.16, 1), (.74 if big else q.uniform(.28, .50))*(1-.03*i), .066 if big else .042, (0, .22, 0)))
tubes('Teeth', tt, 'tooth', HD, 12)
# ---- side fins with ribs and skin
for s_ in (-1, 1):
    ribs = []; tips = []
    for i in range(9): a = D(68-19*i); R0 = V((s_*1.60, .35+.05*i, .15-.09*i)); L = 1.45*(1-.05*abs(i-3)); e_ = R0+V((s_*cos(a)*L, .55+.05*i, sin(a)*L)); m = R0*.45+e_*.55+V((0, -.18, .10)); C = spline([(*R0, .06), (*m, .040), (*e_, .003)], 24); ribs.append((C[:, :3], C[:, 3])); tips.append(C[:, :3])
    tubes('Fin ribs', ribs, 'hide', HD, 8); v = []; nn = 8
    for i in range(8):
        for u in np.linspace(0, 1, nn, endpoint=(i == 7)):
            for j in range(24): t = j/23; w = .86-.20*sin(pi*u)-.05*abs(sin(u*17+i)); C = tips[i]*(1-u)+tips[i+1]*u; k_ = t*w*23; j0 = min(22, int(k_)); v.append(C[j0]*(1-k_+j0)+C[j0+1]*(k_-j0))
    n_ = len(v)//24; mesh('Fin skin', v, [(i*24+j, i*24+j+1, (i+1)*24+j+1, (i+1)*24+j) for i in range(n_-1) for j in range(23)], 'fin', HD)
# ---- coral crown
cr, pol = [], []
def coral(p, d, l, r, depth, g):
    pts = [np.array(p, 'f4')]; d = np.array(d, 'f4')
    for i in range(7): d = d+np.array([g.gauss(0, .16), g.gauss(0, .16), g.gauss(.05, .12)]); d /= np.linalg.norm(d); pts.append(pts[-1]+d*l/7)
    cr.append((pts, np.linspace(r, r*.62, 8)))
    if depth == 0 or r < .012: pol.append(pts[-1]); return
    for _ in range(g.choice((2, 2, 3))): dd = d+np.array([g.gauss(0, .55), g.gauss(0, .55), g.gauss(.15, .25)]); coral(pts[g.choice((-1, -1, -2, -3))], dd/np.linalg.norm(dd), l*g.uniform(.56, .80), r*.66, depth-1, g)
for s_ in (-1, 1):
    for (x, y, z), dx, l, r, sd_ in (((.62, .05, 1.05), .62, .46, .110, 1), ((1.15, .2, .85), 1.1, .44, .095, 2), ((.28, .5, 1.20), .12, .40, .090, 3)): coral((s_*x, y, z), (s_*dx, -.05, 1.), l, r, 5, rnd(sd_*10+s_))
tubes('Coral', cr, 'coral', HD, 9); X = [np.column_stack([np.eye(3)*q.uniform(.010, .019), p]) for p in pol]; a_ = np.linspace(0, 2*pi, 8, endpoint=False); ov = [(cos(a)*sin(b), sin(a)*sin(b), cos(b)) for b in (.6, 1.3, 2.0, 2.7) for a in a_]; of = [(i*8+j, i*8+(j+1) % 8, (i+1)*8+(j+1) % 8, (i+1)*8+j) for i in range(3) for j in range(8)]; stamp('Polyps', ov, of, np.array(X), 'polyp', HD); print('coral', len(cr))
# ---- barnacles, scattered by rays
bv = [(cos(a)*r_*(1+.10*cos(a*6)), sin(a)*r_*(1+.10*cos(a*6)), h) for r_, h in ((1, -.1), (.78, .45), (.48, .85), (.36, .86), (.22, .35)) for a in np.linspace(0, 2*pi, 36, endpoint=False)]; bf = [(j*36+i, j*36+(i+1) % 36, (j+1)*36+(i+1) % 36, (j+1)*36+i) for j in range(4) for i in range(36)]; X = []; bpy.context.view_layer.update(); mw = HD.matrix_world.copy()
cl = [(-.55, .75), (1.20, .78), (-1.45, .45), (.35, 1.05), (-1.25, -1.15), (.75, -1.35), (1.5, -.75), (-.25, -1.55), (-.95, .95), (.10, .55), (1.65, .3)]
for cx, cz in cl:
    dg = bpy.context.evaluated_depsgraph_get()
    for _ in range(46):
        o_ = mw@V((cx+q.gauss(0, .17), -6, cz+q.gauss(0, .13))); hit, p, nr, i, ob, m = S.ray_cast(dg, o_, mw.to_3x3()@V((0, 1, 0)))
        if hit and ob.name.startswith(('Skull', 'Jaw')): z = nr.normalized(); z = -z if z.y > 0 else z; x = z.orthogonal().normalized(); y = z.cross(x); r = q.uniform(.018, .062); X.append(np.column_stack([np.array(x)*r, np.array(y)*r, np.array(z)*r*q.uniform(.7, 1.3), np.array(p)]))
stamp('Barnacles', bv, bf, np.array(X), 'shell')
# ---- old harpoons, chain, anchor
def harpoon(p, d, L): o = empty('Harpoon', p, (0, 0, 0), HD); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = V(d).to_track_quat('Z', 'Y'); tubes('Harpoon', [([(0, 0, -.2), (0, 0, L)], .022), ([(0, 0, L), (.05, 0, L+.05), (0, 0, L+.10), (-.05, 0, L+.05), (0, 0, L)], .012)], 'rust', o, 8); return o
harpoon((-1.05, -.55, .72), (-.55, -.55, .62), .85); harpoon((-1.30, -.35, .62), (-.75, -.35, .45), .65); harpoon((.60, -1.05, .45), (.22, -.62, .72), .55)
def chain(C, r, mat, parent):
    C = np.asarray(C, 'f4'); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; T, Nn, Bb = frames(C); X = []; x = 0; i = 0; f = lambda M_, x: np.array([np.interp(x, s, M_[:, j]) for j in range(3)]); lk = [((abs(cos(a))**.7*np.sign(cos(a))*1.7+tr*cos(b)*cos(a)), sin(a)*1.0+tr*cos(b)*sin(a), tr*sin(b)) for tr in (.30,) for a in np.linspace(0, 2*pi, 20, endpoint=False) for b in np.linspace(0, 2*pi, 8, endpoint=False)]; lf = [(a*8+b, ((a+1) % 20)*8+b, ((a+1) % 20)*8+(b+1) % 8, a*8+(b+1) % 8) for a in range(20) for b in range(8)]
    while x < s[-1]: t, n_, b_ = f(T, x), f(Nn, x), f(Bb, x); t /= np.linalg.norm(t); n_ = n_-t*(n_@t); n_ /= np.linalg.norm(n_); b_ = np.cross(t, n_); (n_, b_) = (b_, -n_) if i % 2 else (n_, b_); X.append(np.column_stack([t*r, n_*r, b_*r, f(C, x)])); x += r*2.55; i += 1
    return stamp('Chain', lk, lf, np.array(X), mat, parent)
chain(spline([(1.62, -.25, .15), (1.52, -.80, -.35), (1.25, -1.45, -1.05), (1.02, -1.75, -1.75), (1.05, -1.7, -2.6)], 60), .052, 'rust', HD); an = empty('Anchor', (1.05, -1.72, -2.62), (8, 14, 10), HD); tubes('Anchor', [([(0, 0, 0), (0, 0, -.95)], .05), ([(-.26, 0, -.16), (.26, 0, -.16)], .035), ([(.44*sin(a), 0, -.55-.44*cos(a)) for a in np.linspace(-1.35, 1.35, 24)], np.array([.012]+[.05]*22+[.012]))], 'rust', an, 12)
# ---- barbels below the chin, body coils in the dark
it = []
for i in range(9): x = (i-4)*.27; C = spline([(x, -1.30+.08*abs(i-4), -1.38, .06), (x*1.2+q.gauss(0, .12), -1.75, -2.1, .038), (x*1.4+q.gauss(0, .25), -1.6, -2.7, .025), (x*1.7+q.gauss(0, .35), -1.7, -3.4, .004)], 40); it.append((C[:, :3], C[:, 3]*(1+.10*np.sin(np.arange(40)*1.3))))
pass
for P_ in ([(-3.4, 4.5, -4.6, .6), (-2.8, 4.0, -2.6, .75), (-1.9, 4.2, -.9, .72), (-.4, 4.8, -.2, .75), (1.3, 5.2, -.7, .72), (2.7, 5.2, -2.2, .62), (3.4, 5, -4.4, .5)],):
    B = spline(P_, 240); tube('Coil', B[:, :3], B[:, 3], 'hide', na=60, prof=lambda t, a: 1+.05*np.cos(a*8)+.03*np.sin(t*150)); itf = []
    for i in range(6, 236, 5): p = B[i, :3]; r = B[i, 3]; itf.append(([p+np.array([0, -.1, r*.9]), p+np.array([.10, -.1, r*1.35]), p+np.array([.28, 0, r*1.75])], [.09, .05, .002]))
    tubes('Coil fins', itf, 'fin', None, 6)
# ---- boat and boy
BT = empty('Boat', (.10, .0, WL-.035), (0, 3.5, 0)); bs = .54; v = []; ns = 40; pr = 9
for i in range(ns):
    t = i/(ns-1)*2-1; w = .40*(1-abs(t)**2.6)+.015; sh = .20*t*t; 
    for j in range(pr): u = j/(pr-1)*2-1; v.append((t*1.05, w*np.sign(u)*abs(u)**.75, -.14*(1-abs(u)**2.6)*(1-abs(t)**5)+.17*abs(u)**2.6+sh*(.4+.6*abs(u))-.02))
o = mesh('Hull', np.array(v)*bs*1.15, [(i*pr+j, (i+1)*pr+j, (i+1)*pr+j+1, i*pr+j+1) for i in range(ns-1) for j in range(pr-1)], 'planks', BT); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .016
va = np.array(v).reshape(ns, pr, 3)*bs*1.15; tubes('Gunwale', [(va[:, 0], .013), (va[:, -1], .013)]+[(va[:, j]+np.array([0, np.sign(j-4)*.004, 0]), .0045) for j in (1, 2, 6, 7)], 'planks', BT, 8); [rbox('Seat', (.06, .19, .010), 'planks', BT, (x*bs, 0, .065), .004) for x in (-.55, .15, .7)]
u = .080; BY = empty('Boy', (.085, 0, .080), (0, 0, -14), BT); rbox('T', (.86*u, .5*u, .95*u), 'coat', BY, (0, 0, .95*u), .010); hd = rbox('H', (.60*u, .60*u, .56*u), 'face', BY, (0, 0, 2.45*u), .016)
for s_ in (-1, 1): rbox('Leg', (.42*u, .85*u, .42*u), 'jean', BY, (s_*.45*u, -.75*u, .30*u), .008); rbox('Boot', (.45*u, .45*u, .70*u), 'boot', BY, (s_*.45*u, -1.6*u, -.1*u), .010); rbox('Dot', (.055*u, .02*u, .10*u), 'black', BY, (s_*.22*u, -.61*u, 2.45*u), .002)
for a, x in ((-62, 1.22), (-52, -1.22)): e = empty('Sh', (x*u, 0, 1.65*u), (a, 0, x*-14), BY); rbox('Arm', (.38*u, .38*u, .92*u), 'coat', e, (0, 0, -.72*u), .010); rbox('Hnd', (.36*u, .36*u, .22*u), 'face', e, (0, 0, -1.75*u), .010)
mesh('Hat', [(cos(a)*r_*u, sin(a)*r_*u, z*u) for r_, z in ((1.22, 2.62), (1.18, 2.70), (.78, 2.95), (.72, 3.35), (.45, 3.55), (.02, 3.58)) for a in np.linspace(0, 2*pi, 28, endpoint=False)], [(j*28+i, j*28+(i+1) % 28, (j+1)*28+(i+1) % 28, (j+1)*28+i) for j in range(5) for i in range(28)], 'coat', BY)
bpy.context.view_layer.update(); hold = BY.matrix_world@V((0, -1.75*u, 1.05*u)); tip = V((-1.02, -.62, WL+.88)); C = spline([(*hold, .012), (*(hold*.55+tip*.45+V((0, 0, .13))), .006), (*tip, .0022)], 30); tubes('Rod', [(C[:, :3], C[:, 3])], 'planks', None, 8); hook = mw@V((.02, -1.70, .23)); tubes('Line', [([tip*(1-t)+hook*t+V((0, -.10*sin(pi*t), 0)) for t in np.linspace(0, 1, 40)], .0026)], 'line'); tubes('Hook', [([hook+V((.035*sin(a), 0, .035*cos(a)-.0)) for a in np.linspace(0, 4.4, 20)], .006)], 'rust'); rbox('Bobber', (.022, .022, .03), 'boot', None, tuple(tip*(1-.36)+hook*.36+V((0, -.09, 0))), .012)
po = [(-.44, 0, .10), (-.46, 0, .46), (-.42, 0, .53), (-.35, 0, .50)]; tubes('Post', [(po, .006)], 'planks', BT, 8); rbox('Lantern', (.022, .022, .030), 'lampglow', BT, (-.35, 0, .440), .006); [rbox('Cap', (.028, .028, .005), 'rust', BT, (-.35, 0, z), .002) for z in (.405, .476)]; bpy.context.view_layer.update(); lp = BT.matrix_world@V((-.30, -.08, .44)); point('Lamp', lp, 2.4, (1, .55, .2), .02)
# ---- sky behind the boat, small fish below
k = emit('sky', (1, 1, 1), 1); em = [n for n in k.t.nodes if n.type == 'EMISSION'][0]; sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); c = k.mix(k.ramp(sp.outputs[2], WL, WL+5.2), (.050, .115, .150), (.003, .009, .024)); st = k.n('TexVoronoi'); st.inputs['Scale'].default_value = 3.4; k.l(k.co, st.inputs['Vector']); sb = k.math('MULTIPLY', k.ramp(st.outputs['Distance'], .035, .008), k.ramp(k.noise(1.6, 3), .42, .62)); c = k.mix(sb, c, (2.2, 2.4, 2.6)); dx = k.math('SUBTRACT', sp.outputs[0], 2.55); dz = k.math('SUBTRACT', sp.outputs[2], WL+1.72); r1 = k.math('SQRT', k.math('ADD', k.math('MULTIPLY', dx, dx), k.math('MULTIPLY', dz, dz))); c = k.mix(k.math('MULTIPLY', k.ramp(r1, 3.0, .2), .55), c, (.30, .44, .46)); mo = k.mix(k.ramp(k.noise(2.6, 8, rough=.62), .42, .60), (2.6, 2.4, 1.9), (.95, .92, .80)); c = k.mix(k.ramp(r1, .80, .775), c, mo); k.l(c, em.inputs[0]); mesh('Sky', [(-40, 24, WL-.02), (40, 24, WL-.02), (40, 24, 30), (-40, 24, 30)], [(0, 1, 2, 3)], 'sky', None, False)
fv = [(-1, 0, 0), (-.45, .10, .24), (-.45, .10, -.24), (-.45, -.10, 0), (.5, .07, .13), (.5, .07, -.13), (.5, -.07, 0), (1.0, 0, .32), (1.0, 0, -.32), (.75, 0, 0)]; ff = [(0, 3, 1), (0, 2, 3), (1, 3, 6), (1, 6, 4), (3, 2, 5), (3, 5, 6), (4, 6, 9), (6, 5, 9), (4, 9, 7), (5, 8, 9), (0, 1, 2), (1, 4, 5), (1, 5, 2)]; X = []
for i in range(110): a = q.gauss(0, 1); t = q.uniform(-1, 1); p = (-1.25+.95*t+q.gauss(0, .12), -1.3+q.gauss(0, .35), .95-.30*t+.18*sin(t*4)+q.gauss(0, .085)); e = Euler((0, q.gauss(.25, .12), q.gauss(0, .3))).to_matrix(); X.append(np.column_stack([np.array(e)*q.uniform(.028, .045), p]))
stamp('Fish', fv, ff, np.array(X), 'fish', smooth=False)
# ---- light: moon through the surface with moving caustics, eye glow, dim fill
world((.02, .05, .06), .55); d = spot('Caustics', (1.5, -4.5, 10), (0, 0, -.6), 9000, (.62, .95, .92), 42, .02); d.data.use_nodes = True; t = d.data.node_tree; em = t.nodes['Emission']; tc = t.nodes.new('ShaderNodeTexCoord'); mp = t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (26, 26, 0); dv = t.nodes.new('ShaderNodeVectorMath'); dv.operation = 'DIVIDE'; sz = t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Normal'], sz.inputs[0]); t.links.new(tc.outputs['Normal'], dv.inputs[0]); t.links.new(sz.outputs[2], dv.inputs[1]); t.links.new(dv.outputs[0], mp.inputs[0]); ns_ = t.nodes.new('ShaderNodeTexNoise'); ns_.inputs['Scale'].default_value = .7; t.links.new(mp.outputs[0], ns_.inputs['Vector']); ad = t.nodes.new('ShaderNodeVectorMath'); ad.operation = 'ADD'; t.links.new(mp.outputs[0], ad.inputs[0]); t.links.new(ns_.outputs['Color'], ad.inputs[1]); vv = t.nodes.new('ShaderNodeTexVoronoi'); vv.feature = 'SMOOTH_F1'; vv.inputs['Smoothness'].default_value = .35; t.links.new(ad.outputs[0], vv.inputs['Vector']); pw = t.nodes.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 3.2; t.links.new(vv.outputs['Distance'], pw.inputs[0]); mu = t.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY_ADD'; mu.inputs[1].default_value = 5.2; mu.inputs[2].default_value = .22; t.links.new(pw.outputs[0], mu.inputs[0]); t.links.new(mu.outputs[0], em.inputs['Strength'])
lamp('Boy', (-1.5, -4, WL+1.6), (0, 0, WL+.2), .5, 20, (1, .85, .65)); lamp('Moon', (5, -3, 7), (0, 0, WL), 1.5, 160, (.75, .88, 1)); setattr(lamp('Front', (-3, -9, .5), (0, 0, -.9), 5, 190, (.35, .75, .78)), 'visible_glossy', False); lamp('Rim', (-3.5, 5.5, 3.5), (0, 1, 0), 3, 420, (.35, .9, .85)); lamp('Under', (0, -5, -5.5), (0, 0, -1.2), 3, 210, (.10, .45, .45))
for s_ in (-1, 1): p = mw@V((s_*EY[0], EY[1]-.55, EY[2])); point('Eye glow', p, 2.6, (1, .55, .12), .15).visible_glossy = False
camera((0, -24, WL+.03), (0, 0, WL+.03), 144, shift=(0, -(WL+.03)/6.0)); shoot(z=True)
