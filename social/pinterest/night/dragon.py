import sys; from pathlib import Path; exec(compile((Path(sys.argv[-1])/'kit.py').read_text(encoding='utf8'), 'kit.py', 'exec'))
q = rnd(4)
# ---- materials
k = pbr('scale', (.012, .012, .014), .40, 0, .5, coat=.25); g = k.n('NewGeometry'); a = k.noise(1.2, 6); c = k.mix(k.ramp(a, .35, .65), (.006, .006, .008), (.030, .027, .026)); c = k.mix(k.math('MULTIPLY', k.edge(.012), .75), c, (.55, .36, .16)); rn = k.n('HueSaturation'); k.l(k.ramp(g.outputs['Random Per Island'], -.6, 1.), rn.inputs['Value']); k.l(c, rn.inputs['Color']); k.l(rn.outputs[0], k.b.inputs['Base Color']); k.l(k.bump(k.noise(40, 4), .25, .006), k.b.inputs['Normal'])
k = pbr('skin', (.014, .013, .014), .38, 0, .55, coat=.35); c = k.mix(cavity(k, .07), (.030, .027, .026), (.003, .002, .002)); c = k.mix(k.math('MULTIPLY', k.edge(.02), .6), c, (.42, .27, .12)); k.l(c, k.b.inputs['Base Color']); vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 13; k.l(k.coord(), vo.inputs['Vector']); k.l(k.bump(k.ramp(vo.outputs['Distance'], 0, .12), .7, .02, k.bump(k.noise(9, 7), .4, .03)), k.b.inputs['Normal'])
k = pbr('belly', (.50, .36, .20), .42, 0, .5, coat=.2); c = k.mix(k.ramp(k.noise(6, 7, rough=.7), .35, .68), (.56, .42, .25), (.22, .12, .06)); c = k.mix(cavity(k, .06), c, (.05, .02, .01)); k.l(c, k.b.inputs['Base Color'])
k = pbr('bone', (.72, .62, .46), .38, 0, .5, sub=.1); c = k.mix(k.ramp(k.noise(7, 8, rough=.7), .38, .66), (.74, .64, .48), (.36, .24, .13)); c = k.mix(cavity(k, .05), c, (.08, .04, .02)); k.l(c, k.b.inputs['Base Color'])
k = pbr('mane', (.42, .012, .010), .5, 0, .4, sheen=.2); c = k.mix(k.ramp(k.noise(3, 5), .35, .65), (.50, .016, .010), (.16, .004, .006)); k.l(c, k.b.inputs['Base Color'])
k = pbr('red', (.60, .022, .012), .62, 0, .3); c = k.mix(k.ramp(k.noise(.9, 10, rough=.66), .34, .62), (.66, .030, .014), (.40, .008, .008)); c = k.mix(k.ramp(k.noise(7, 9, rough=.75), .60, .72), c, (.78, .10, .05)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(k.noise(14, 8, rough=.7), .35, .02), k.b.inputs['Normal'])
def paper(name, c, c2):
    k = pbr(name, c, .92, 0, .15); x = k.mix(k.ramp(k.noise(.5, 9, rough=.6), .3, .75), c, c2); x = k.mix(k.math('MULTIPLY', k.ramp(k.noise(60, 4, rough=.8), .60, .74), .35), x, tuple(i*.55 for i in c)); k.l(x, k.b.inputs['Base Color']); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (30, 30, 8); mp.inputs['Rotation'].default_value = (0, .6, 0); k.l(k.coord(), mp.inputs[0]); k.l(k.bump(k.noise(1, 6, mp.outputs[0], .7), .35, .02, k.bump(k.noise(90, 3), .3, .006)), k.b.inputs['Normal'])
paper('wall', (.95, .88, .74), (.88, .78, .61)); paper('hill0', (.46, .41, .34), (.36, .31, .25)); paper('hill1', (.20, .18, .16), (.14, .12, .11)); paper('hill2', (.030, .028, .028), (.018, .016, .016))
k = pbr('eye', (0, 0, 0), .06, 0, .6, coat=1); sp = k.n('SeparateXYZ'); k.l(k.coord(), sp.inputs[0]); rd = k.math('SQRT', k.math('ADD', k.math('POWER', sp.outputs[1], 2.), k.math('POWER', sp.outputs[2], 2.))); an = k.math('ARCTAN2', sp.outputs[2], sp.outputs[1]); cb = k.n('CombineXYZ'); k.l(k.math('MULTIPLY', an, 5.), cb.inputs[0]); k.l(k.math('MULTIPLY', rd, 7.), cb.inputs[1]); fb = k.noise(2.4, 5, cb.outputs[0], .75); iris = k.mix(k.ramp(rd, .025, .098), (1., .62, .10), (.75, .04, .005)); iris = k.mix(k.ramp(fb, .42, .62), iris, (.20, .010, .002)); iris = k.mix(k.ramp(rd, .092, .108), iris, (.004, .001, .001))
sl = k.math('ADD', k.math('MULTIPLY', k.math('ABSOLUTE', sp.outputs[1]), 5.2), k.math('ABSOLUTE', sp.outputs[2])); iris = k.mix(k.ramp(sl, .098, .082), iris, (0, 0, 0)); k.l(iris, k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = 2.6; pbr('pupil', (0, 0, 0), .2); pbr('mouth', (.16, .010, .008), .3, 0, .6, coat=.5); metal('steel', (.62, .63, .66), scale=6); cloth('coat', (.06, .062, .075), weave=160); cloth('scarf', (.62, .02, .012), weave=160); pbr('straw', (.46, .32, .15), .8); pbr('skinman', (.62, .40, .27), .6)
# ---- body: tail to neck. x, y (towards camera is minus), z, radius
P = [(1.42, -.10, -2.02, .012), (1.62, -.20, -1.62, .035), (1.20, -.35, -1.25, .075), (.35, -.35, -1.36, .125), (-.55, -.30, -1.55, .175), (-1.30, -.20, -1.18, .225), (-1.38, .05, -.42, .27), (-.62, .30, .02, .305), (.42, .45, .02, .325), (1.30, .50, .42, .335), (1.62, .45, 1.30, .335), (1.12, .30, 2.12, .325), (.20, .05, 2.42, .310), (-.72, -.20, 2.16, .290), (-1.12, -.45, 1.48, .262), (-.80, -.72, .94, .235), (-.30, -.95, .92, .215)]
n = 760; B = spline(P, n); C, R = B[:, :3], np.maximum(B[:, 3], .006); T, Nn, Bb = frames(C); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; L_ = s[-1]
# spine direction: outside of each bend, smoothed, so back fins sweep outwards
K = np.gradient(T, axis=0); from numpy import convolve
W_ = np.stack([np.convolve(np.pad(K[:, i], 60, 'edge'), np.hanning(121)/60, 'valid') for i in range(3)], 1); up = -W_+np.array([0, -.0016, .0010]); up -= T*(up*T).sum(1)[:, None]; up /= np.linalg.norm(up, axis=1)[:, None]
ang = np.unwrap(np.arctan2((up*Bb).sum(1), (up*Nn).sum(1))); smooth1d = lambda a, s_: np.convolve(np.pad(a, 4*s_, 'edge'), (lambda g: g/g.sum())(np.exp(-.5*(np.arange(-4*s_, 4*s_+1)/s_)**2)), 'valid'); ang = smooth1d(ang, 34); up = Nn*np.cos(ang)[:, None]+Bb*np.sin(ang)[:, None]; side = np.cross(T, up)
tube('Core', C, R*.96, 'skin', na=36)
at = lambda x: tuple(np.array([np.interp(x, s, a[:, i]) for i in range(3)]) for a in (C, T, up, side))
rad = lambda x: float(np.interp(x, s, R))
sv = [(-.5, 0, 0), (0, 0, .13), (.5, 0, 0), (-.56, .45, .02), (0, .45, .20), (.56, .45, .02), (-.36, .80, .02), (0, .85, .17), (.36, .80, .02), (0, 1.10, .04), (-.5, 0, -.08), (.5, 0, -.08), (-.56, .45, -.05), (.56, .45, -.05), (-.36, .80, -.05), (.36, .80, -.05), (0, 1.10, -.03)]
sf = [(0, 1, 4), (0, 4, 3), (1, 2, 5), (1, 5, 4), (3, 4, 7), (3, 7, 6), (4, 5, 8), (4, 8, 7), (6, 7, 9), (7, 8, 9), (10, 0, 3), (10, 3, 12), (12, 3, 6), (12, 6, 14), (14, 6, 9), (14, 9, 16), (2, 11, 13), (2, 13, 5), (5, 13, 15), (5, 15, 8), (8, 15, 16), (8, 16, 9)]
X = []; x = .10; row = 0; NA = 17
while x < L_-.02:
    c, t, u, sd_ = at(x); r = rad(x); w = 2*pi*r/NA*.98
    for i in range(NA):
        a = (i+.5*(row % 2)-(NA-1)/2)/NA*D(272)*1.02
        if abs(a) > D(134): continue
        nrm = u*cos(a)+sd_*sin(a); tn = sd_*cos(a)-u*sin(a); tilt = D(17+q.uniform(-5, 5)); al = -t*cos(tilt)+nrm*sin(tilt); hh = nrm*cos(tilt)+t*sin(tilt); j = q.uniform(.92, 1.10); X.append(np.column_stack([tn*w*1.12*j, al*w*1.45*j, hh*w*1.1, c+nrm*r*.965]))
    x += w*.72; row += 1
stamp('Scales', sv, sf, np.array(X), 'scale'); print('scales', len(X))
# belly plates
vs, fs = [], []; x = .10
while x < L_:
    r = rad(x); w = r*.42; c, t, u, sd_ = at(x); m = 13
    for e, (dx, dr) in enumerate(((0, .93), (0, 1.075), (-.9*w, 1.00), (-1.25*w, .93))):
        for a in np.linspace(D(128), D(232), m): nr = u*cos(a)+sd_*sin(a); vs.append(c+t*(dx*(1+.35*cos((a-pi)*1.5)))+nr*r*dr)
    b = len(vs)-4*m; fs += [(b+e*m+i, b+e*m+i+1, b+(e+1)*m+i+1, b+(e+1)*m+i) for e in range(3) for i in range(m-1)]; x += w*.86
mesh('Belly', vs, fs, 'belly')
# back fins: curved red blades
it = []; x = .25
while x < L_-.05:
    c, t, u, sd_ = at(x); r = rad(x); h = r*q.uniform(.75, 1.15)*(1.25 if q.random() < .25 else 1); lean = q.uniform(-.12, .12)
    pts = [c+u*(r*.90+h*f_)-t*(h*1.1*f_**1.7)+sd_*lean*h*f_ for f_ in np.linspace(0, 1, 9)]; it.append((pts, r*.17*(1-np.linspace(0, 1, 9)**1.4)+.001)); x += r*.30
tubes('Fins', it, 'mane', na=7)
def hair(name, roots, mat, na=6): return tubes(name, roots, mat, None, na)
def lock(p, d, ln, r, curl, side_, n_=14, g=(0, 0, 0)):
    """S-shaped tuft"""
    d = np.array(d, 'f4')/np.linalg.norm(d); sd2 = np.array(side_, 'f4'); pts = [np.array(p, 'f4')]
    for i in range(n_): f_ = i/n_; dd = d+sd2*curl*sin(f_*4.2)+np.array(g)*f_; pts.append(pts[-1]+dd/np.linalg.norm(dd)*ln/n_)
    f_ = np.linspace(0, 1, n_+1); return (pts, r*(np.sin(np.clip(f_*2.2+.5, 0, pi/2))*(1-f_**1.5))+.0008)
# tail plume
c, t, u, sd_ = at(.12); hair('Plume', [lock(at(q.uniform(.02, .5))[0], -t+u*q.uniform(-.9, .9)+np.array([0, q.uniform(-.4, .4), 0]), q.uniform(.30, .62), q.uniform(.010, .022), q.uniform(-.8, .8), u) for _ in range(90)], 'mane')
# ---- head
HD = empty('Head', C[-1]+T[-1]*.10); SC = .46
fw = V((.80, -.42, -.44)).normalized(); upv = V((.40, -.18, .90)); xx = fw.cross(upv).normalized(); upv = xx.cross(fw); HD.matrix_world = Matrix.Translation(V(C[-1])+V((-.10, -.18, .10)))@Matrix((xx, fw, upv)).transposed().to_4x4()@Matrix.Scale(SC, 4)
JR = np.array(Matrix.Rotation(D(-27), 3, 'X'), 'f4'); JO = np.array([0, .05, -.22], 'f4')
def skull(p):
    d = ell(p, (0, -.10, .10), (.58, .75, .46)); d = su(d, box(p, (0, .85, .04), (.33, .72, .20), .16), .22); d = su(d, ell(p, (0, 1.50, .13), (.33, .28, .24)), .14); d = su(d, ell(p, (.20, 1.56, .24), (.15, .20, .13)), .08)
    d = su(d, path(p, [((.16, 1.20, .27), .07), ((.33, .80, .36), .11), ((.50, .42, .50), .13), ((.66, .02, .56), .10), ((.80, -.35, .66), .04)], .06), .09); d = su(d, ell(p, (.50, .10, -.06), (.24, .42, .30)), .15)
    d = su(d, path(p, [((.30, 1.55, -.10), .06), ((.36, 1.0, -.13), .075), ((.45, .45, -.16), .085), ((.52, .05, -.18), .08)], .05), .05); d = su(d, path(p, [((0, 1.35, .30), .05), ((0, .8, .34), .07), ((0, .2, .56), .10), ((0, -.4, .55), .08)], .05), .08)
    for i in range(4): d = su(d, path(p, [((.12, 1.28-.19*i, .33), .022), ((.34, 1.20-.19*i, .20), .030), ((.38, 1.13-.19*i, .02), .016)], .03), .04)
    d = sd(d, ell(p, (.47, .47, .27), (.17, .19, .13)), .05); d = sd(d, ell(p, (.21, 1.72, .27), (.055, .11, .06)), .03); d = sd(d, box(p, (0, .95, -.21), (.27, .80, .10), .05), .04)
    d = su(d, path(p, [((.33, .30, .37), .045), ((.48, .52, .41), .055), ((.40, .72, .30), .035)], .03), .03); d = su(d, path(p, [((.38, .30, .14), .04), ((.52, .48, .13), .05), ((.40, .68, .16), .03)], .03), .04)
    for a, b, l in ((-.05, -.05, .5), (-.22, .10, .55), (-.40, .25, .5), (-.28, -.16, .45)): d = su(d, path(p, [((.55, a+.05, b), .10), ((.78, a-l*.55, b+.02), .055), ((.88, a-l, b+.10), .008)], .03), .05)
    return d+fnoise(p, 7, 1)*.012
def jaw(p):
    p = (p-JO)@JR.T.T; d = box(p, (0, .82, -.16), (.25, .70, .09), .08); d = su(d, path(p, [((.48, -.05, .02), .16), ((.40, .45, -.10), .12), ((.28, 1.1, -.12), .10), ((.16, 1.48, -.08), .10)], .06), .10); d = su(d, ell(p, (0, 1.45, -.14), (.24, .20, .13)), .10); d = sd(d, box(p, (0, .85, .02), (.20, .68, .11), .06), .04)
    for i in range(3): d = su(d, path(p, [((.34, .30+.32*i, -.16), .06), ((.40, .12+.32*i, -.30), .03), ((.38, -.06+.32*i, -.42), .004)], .03), .04)
    return d+fnoise(p, 7, 2)*.010
sculpt('Skull', skull, (-1.05, -1.1, -.6), (1.05, 2.0, 1.1), .0135, 'skin', HD, sym=True); sculpt('Jaw', jaw, (-.75, -.6, -1.5), (.75, 1.7, .5), .0135, 'skin', HD, sym=True)
jp = lambda p: np.asarray(p, 'f4')@JR.T+JO                      # jaw-local point to head space
tt = []
def tooth(p, d, l, r): f_ = np.linspace(0, 1, 8); d = np.asarray(d, 'f4'); return ([np.asarray(p, 'f4')+d*l*t+np.array([0, -.22*l*t*t, 0]) for t in f_], r*(1-f_**1.6)+.002)
for sg in (-1, 1):
    for i in range(11): y = 1.60-.125*i; big = i in (1, 6); tt.append(tooth((sg*(.24+.012*i if i else .12), y+(.05 if not i else 0), -.13 if i else -.06), (sg*.08, .05, -1), .34 if big else q.uniform(.13, .19), .058 if big else .040))
    for i in range(10): y = 1.50-.13*i; big = i in (0, 4); p0 = jp((sg*(.20+.018*i), y, -.05)); d_ = np.array([sg*.10, 0, 1.])@JR.T; tt.append(tooth(p0, d_, .32 if big else q.uniform(.11, .17), .052 if big else .036))
tubes('Teeth', tt, 'bone', HD, 12)
f_ = np.linspace(0, 1, 24); tongue = [jp((.05*sin(t*7), .1+1.35*t, -.03+.13*sin(t*3.6)+.18*t**4)) for t in f_]; tubes('Tongue', [(tongue, .13*(1-f_**3)+.004)], 'mouth', HD, 14); o = sculpt('Gullet', lambda p: ell(p, (0, .35, -.26), (.30, .5, .14)), (-.5, -.4, -.6), (.5, 1., .1), .03, 'mouth', HD)
for sg in (-1, 1):
    sculpt('Eye', lambda p: ell(p, (0, 0, 0), (.115, .125, .115)), (-.2, -.2, -.2), (.2, .2, .2), .012, 'eye', HD).location = (sg*.435, .47, .265)
hn = []
for sg in (-1, 1):                                                 # antlers with ridges
    H = spline([(sg*.32, -.10, .45, .125), (sg*.52, -.55, .85, .110), (sg*.80, -1.05, 1.05, .092), (sg*.98, -1.60, 1.42, .066), (sg*.90, -2.05, 1.95, .006)], 90); hn.append((H[:, :3], H[:, 3]*(1+.07*np.sin(np.arange(90)*1.05))))
    for i0, dv, l, r in ((26, (sg*.55, .05, 1.), .62, .062), (44, (sg*.9, -.25, .35), .60, .055), (60, (sg*-.15, -.15, 1.), .55, .045)):
        p0 = H[i0, :3]; dv = np.array(dv)/np.linalg.norm(dv); t = np.linspace(0, 1, 20)[:, None]; hn.append((p0+dv*l*t+np.array([0, -.28*l, .18*l])*t**2, r*(1-t[:, 0]**1.5)+.004))
tubes('Antlers', hn, 'bone', HD, 18)
mn = []                                                            # mane, brows, beard
for i in range(430):
    a = q.uniform(-2.5, 2.5); y = q.uniform(-.75, -.15); rr_ = .52; p = (rr_*sin(a), y, .10+.42*cos(a)); d = (sin(a)*.75, -1.15, cos(a)*.65+.15); mn.append(lock(p, d, q.uniform(.8, 1.9)*(1.15 if cos(a) > 0 else .85), q.uniform(.022, .048), q.uniform(-.9, .9), (cos(a), .2, -sin(a)), 18))
for sg in (-1, 1):
    for i in range(26): t = q.random(); mn.append(lock((sg*(.36+.32*t), .72-.75*t, .46+.10*t), (sg*.8, -.75, .7+q.uniform(-.2, .3)), q.uniform(.35, .75), .026, q.uniform(-.7, .7), (0, .3, 1), 12))
for i in range(48): p = jp((q.uniform(-.16, .16), q.uniform(.95, 1.5), -.24)); mn.append(lock(p, (q.uniform(-.2, .2), -.65, -1.), q.uniform(.4, .85), .024, q.uniform(-.7, .7), (0, 1, 0), 14))
hair('Mane', mn, 'mane', 7).parent = HD
wh = []
for sg in (-1, 1): W2 = spline([(sg*.30, 1.52, .10, .040), (sg*.75, 1.75, .02, .034), (sg*1.15, 1.45, .35, .028), (sg*1.45, .75, .25, .022), (sg*1.95, .45, -.30, .016), (sg*2.35, .85, -.70, .010), (sg*2.75, .70, -.55, .002)], 90); wh.append((W2[:, :3], W2[:, 3]))
tubes('Whiskers', wh, 'mane', HD, 10)
# ---- legs
def leg(name, x, away, reach, r=.13, open_=1.):
    """shoulder on the body, elbow, wrist, four clawed toes"""
    c, t, u, sd_ = at(x); a, e, w_ = [np.asarray(v_, 'f4') for v_ in (c+np.asarray(away)*rad(x)*.55, reach[0], reach[1])]; Q = spline([(*a, r*1.45), (*(a*.55+e*.45), r*1.25), (*e, r*.80), (*(e*.5+w_*.5), r*.82), (*w_, r*.55)], 60); c2, r2 = Q[:, :3], Q[:, 3]; tube(name, c2, r2*.96, 'skin', na=20); T2, N2, B2 = frames(c2); X = []; i = 0.; row = 0
    ss = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c2, axis=0), axis=1))]; x_ = .02
    while x_ < ss[-1]-.01:
        r_ = np.interp(x_, ss, r2); f = lambda M_: np.array([np.interp(x_, ss, M_[:, j]) for j in range(3)]); cc, tt_, nn, bb = f(c2), f(T2), f(N2), f(B2); w = 2*pi*r_/13
        for j in range(13): an = (j+.5*(row % 2))/13*2*pi; nr = nn*cos(an)+bb*sin(an); tn = bb*cos(an)-nn*sin(an); ti = D(16); X.append(np.column_stack([tn*w*1.1, (tt_*cos(ti)+nr*sin(ti))*w*1.4, (nr*cos(ti)-tt_*sin(ti))*w*1.1, cc+nr*r_*.96]))
        x_ += w*.74; row += 1
    stamp(name+' scales', sv, sf, np.array(X), 'scale'); d = w_-e; d /= np.linalg.norm(d); sx = np.cross(d, [0, -1, 0]); sx /= np.linalg.norm(sx); fr = np.cross(sx, d); toes, claws = [], []
    for i, an in enumerate((-58, -20, 18, 150)):
        dv = d*cos(D(an))*(.9 if i < 3 else .8)+sx*sin(D(an))*open_+fr*.35; dv /= np.linalg.norm(dv); L = r*(1.75 if i < 3 else 1.2); p = [w_, w_+dv*L*.5+fr*L*.25, w_+dv*L*.9+fr*L*.18, w_+dv*L*1.18-fr*L*.05]; Z = spline([(*p[0], r*.5), (*p[1], r*.34), (*p[2], r*.30), (*p[3], r*.22)], 26); toes.append((Z[:, :3], Z[:, 3]*(1+.10*np.sin(np.arange(26)*1.1))))
        Z = spline([(*(p[3]-dv*L*.10), r*.22), (*(p[3]+dv*L*.35+fr*L*.02), r*.15), (*(p[3]+dv*L*.62-fr*L*.30), .002)], 16); claws.append((Z[:, :3], Z[:, 3]))
    tubes(name+' toes', toes, 'skin', None, 14); tubes(name+' claws', claws, 'bone', None, 12); hair(name+' tuft', [lock(e+np.array([q.gauss(0, .02) for _ in range(3)]), -d+sx*q.uniform(-.7, .7)+(e-a)*2, q.uniform(.18, .42), .014, q.uniform(-.8, .8), sx) for _ in range(34)], 'mane')
leg('Leg A', L_*.815, (-.6, -.5, -.6), ((-1.62, -.75, 1.62), (-1.72, -1.0, 1.10)), .125); leg('Leg B', L_*.775, (.2, -.8, -.6), ((.30, -.62, 1.78), (.62, -.95, 1.42)), .125)
leg('Leg C', L_*.42, (-.4, -.6, -.5), ((-1.02, -.55, -.62), (-.66, -.85, -.88)), .115); leg('Leg D', L_*.50, (.2, -.6, -.7), ((.55, -.30, -.52), (.95, -.60, -.66)), .115)
# ---- moon, wall, hills
f_ = np.linspace(0, 2*pi, 240, endpoint=False); rm = 1.55+.004*np.sin(f_*37)+.004*np.sin(f_*61+1); mv = [(0, 0, 0)]+[(r_*cos(a), 0, r_*sin(a)) for a, r_ in zip(f_, rm)]+[(r_*cos(a), .05, r_*sin(a)) for a, r_ in zip(f_, rm)]
o = mesh('Moon', mv, [(0, i+1, (i+1) % 240+1) for i in range(240)]+[(i+1, i+241, (i+1) % 240+241, (i+1) % 240+1) for i in range(240)], 'red', None, False); o.location = (.20, 1.02, 1.16)
mesh('Wall', [(-9, 1.75, -9), (9, 1.75, -9), (9, 1.75, 9), (-9, 1.75, 9)], [(0, 1, 2, 3)], 'wall', None, False)
def hills(y, base, amp, seed, mat, peaks):
    xs = np.linspace(-3.2, 3.2, 900); h = np.full(900, base, 'f8')
    for c_, w, a in peaks: h = np.maximum(h, base+a*np.clip(1-np.abs(xs-c_)/w, 0, 1)**1.25)
    for o_ in range(6): h += amp*.5**o_*np.interp(xs, np.linspace(-3.2, 3.2, 12*2**o_), np.random.default_rng(seed+o_).uniform(-1, 1, 12*2**o_))
    n_ = len(xs); v = [(x_, y, z_) for x_, z_ in zip(xs, h)]+[(x_, y, -5) for x_ in xs]+[(x_, y+.03, z_) for x_, z_ in zip(xs, h)]; f = [(i, i+1, n_+i+1, n_+i) for i in range(n_-1)]+[(2*n_+i, 2*n_+i+1, i+1, i) for i in range(n_-1)]; mesh('Hills', v, f, mat, None, False)
hills(1.45, -2.35, .10, 3, 'hill0', [(-1.3, 1.0, .95), (.7, .9, .60), (1.9, .8, 1.0), (-.3, .5, .35)]); hills(.95, -2.62, .09, 9, 'hill1', [(-1.9, .9, .85), (1.35, .8, .55), (.2, .5, .25)]); hills(-.05, -2.86, .05, 15, 'hill2', [(-2.0, .8, .45), (1.9, .7, .40)])
stone('crag', (.075, .070, .068), (.17, .16, .15), 5., bump=.9)
def crag(p): d = box(p, (0, 0, -.95), (.34, .30, .90), .10); d = su(d, box(p, (-.30, .05, -1.05), (.26, .26, .62), .08), .10); d = su(d, box(p, (.32, .02, -1.12), (.24, .24, .58), .08), .10); n1 = fnoise(p*np.array([1, 1, .35], 'f4'), 4.2, 3, 3); n2 = fnoise(p*np.array([.5, .5, 2.2], 'f4'), 7, 8, 3); return d+n1*.12+np.abs(n2)*.07-.02+np.abs(fnoise(p, 16, 5, 2))*.025
o = sculpt('Crag', crag, (-.95, -.75, -1.6), (.95, .75, .25), .0085, 'crag', smooth=False); o.location = (.32, -.75, -2.33)
# ---- the swordsman: blocks, coat, hat, scarf, sword
G_ = empty('Man', (.32, -.78, -2.345), (0, 0, 14)); u_ = .076
rbox('T', (1*u_, .5*u_, 1*u_), 'coat', G_, (0, 0, 3.05*u_), .012); rbox('H', (.58*u_, .58*u_, .56*u_), 'skinman', G_, (0, 0, 4.62*u_), .015)
for sg in (-1, 1): rbox('L', (.47*u_, .47*u_, 1.02*u_), 'coat', G_, (sg*.56*u_, sg*.25*u_, 1.02*u_), .010, rot_=(sg*-7, 0, 0))
rbox('A', (.46*u_, .46*u_, 1*u_), 'coat', G_, (-1.52*u_, .1*u_, 3.05*u_), .010, rot_=(0, 10, 0)); rbox('A', (.46*u_, .46*u_, 1*u_), 'coat', G_, (1.75*u_, -.15*u_, 2.95*u_), .010, rot_=(12, -22, 0)); rbox('Belt', (1.05*u_, .56*u_, .14*u_), 'scarf', G_, (0, 0, 2.2*u_), .004)
mesh('Hat', [(0, 0, 1.02*u_)]+[(1.55*u_*cos(a), 1.55*u_*sin(a), .18*u_) for a in np.linspace(0, 2*pi, 40, endpoint=False)], [(0, i+1, (i+1) % 40+1) for i in range(40)], 'straw', G_).location = (0, 0, 4.85*u_)
vv = []; ns, nw = 40, 7
for i in range(ns):
    t = i/(ns-1)
    for j in range(nw): w = (j/(nw-1)-.5)*u_*(1.2+.5*t); vv.append((-.5*u_-7.0*u_*t, .55*u_+.7*u_*sin(t*7+j*.25)*t, 4.0*u_+w+1.9*u_*t+.55*u_*sin(t*8.5)*t))
mesh('Scarf', vv, [(i*nw+j, i*nw+j+1, (i+1)*nw+j+1, (i+1)*nw+j) for i in range(ns-1) for j in range(nw-1)], 'scarf', G_); rbox('Wrap', (.86*u_, .72*u_, .24*u_), 'scarf', G_, (0, 0, 4.05*u_), .012)
sw = empty('Sword', (2.2*u_, -.3*u_, 1.95*u_), (0, 128, 0), G_); mesh('Blade', [(x_*u_, y_*u_, z_*u_) for x_, y_, z_ in ((-.10, 0, .3), (.10, .05, .3), (.10, -.05, .3), (-.02, 0, 4.7), (.12, .04, 4.3), (.12, -.04, 4.3))], [(0, 1, 4, 3), (2, 0, 3, 5), (1, 2, 5, 4), (3, 4, 5)], 'steel', sw, False); rbox('Grip', (.10*u_, .10*u_, .55*u_), 'scarf', sw, (0, 0, -.35*u_), .003); rbox('Guard', (.28*u_, .22*u_, .05*u_), 'steel', sw, (0, 0, .24*u_), .003)
# falling petals and leaves
pv = [(0, 0, 0), (-.5, .4, .12), (0, .5, 0), (.5, .4, .12), (0, 1.1, .1)]; pf = [(0, 2, 1), (0, 3, 2), (1, 2, 4), (2, 3, 4)]; X = []
for _ in range(80): e = Euler([q.uniform(0, 6.3) for _ in range(3)]).to_matrix(); z = q.uniform(-2.7, 2.9); sc = q.uniform(.035, .085); X.append(np.column_stack([np.array(e)*sc, (q.uniform(-1.95, 1.95), q.uniform(-1.3, .7), z)]))
stamp('Petals', pv, pf, np.array(X), 'red', smooth=False)
emit('seal', (.42, .010, .008), 1); M['cream'] = M['wall']
o = rbox('Seal', (.125, .012, .125), 'red', None, (-1.80, 1.70, 2.86), .02); text('\u9f8d', .20, 'wall', (-1.80, 1.68, 2.785), font='STKAITI.TTF', depth=.002)
# ---- light and lens
world((.75, .72, .68), .22); lamp('Key', (-5, -7, 6.5), (0, 0, .6), 2.2, 1250, (1, .93, .82)); lamp('Fill', (6, -8, 0), (0, 0, 0), 5, 160, (.80, .88, 1)); lamp('Kick', (3.5, -1.5, 5), (0, -.3, 1), 1.0, 160, (1, .85, .7)); lamp('Face', (1.6, -4.6, 2.2), (.1, -1, .6), .5, 60, (1, .95, .9)); lamp('Man light', (-1.2, -3.4, -.6), (.3, -.8, -2.2), .4, 16, (1, .93, .85))
camera((.07, -26, .03), (.07, 0, .03), 138); shoot()
