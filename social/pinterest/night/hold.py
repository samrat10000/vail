"""PLEASE HOLD: a giant kid reaches out of the clouds and picks up a house like a toy. The neighbours watch."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1]); q_ = os.environ.get
for f_ in ('kit.py', 'folk.py', 'gothkit.py', 'getaway_station.py', 'flora.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(33); station_mats(); PS = float(q_('PS', .06)); FS = float(q_('FS', .06)); SKY = (.36, .62, .92)
# ---- materials
def paintb(name, c, r=.5):
    k = pbr(name, c, r, 0, .4); g = k.n('NewGeometry'); f = k.noise(9, 7, rough=.72); cc = k.mix(k.ramp(g.outputs['Random Per Island'], 0, 1), c, tuple(x*.84 for x in c)); cc = k.mix(k.math('MULTIPLY', k.ramp(f, .58, .70), .5), cc, tuple(x*.55 for x in c)); cc = k.mix(k.math('MULTIPLY', cavity(k, .10, .42, .95), .55), cc, tuple(x*.30 for x in c)); k.l(cc, k.b.inputs['Base Color']); k.l(k.bump(f, .15, .01), k.b.inputs['Normal'])
for n_, c in (('teal', (.06, .42, .42)), ('butter', (.88, .62, .20)), ('rosep', (.78, .30, .30)), ('whitep', (.84, .82, .77)), ('navy', (.05, .09, .22)), ('sh_a', (.23, .10, .08)), ('sh_b', (.12, .14, .20)), ('sh_c', (.17, .20, .14)), ('doorr', (.66, .05, .04)), ('doorb', (.05, .20, .50)), ('slab', (.52, .50, .46)), ('redp', (.70, .03, .025))): paintb(n_, c)
stone('brickm', (.34, .11, .075), (.52, .22, .15), 4., bump=.5); stone('soil', (.085, .045, .024), (.26, .15, .085), 2.2, bump=1.); stone('asph', (.055, .055, .060), (.10, .10, .105), 9., bump=.5); pbr('line', (.88, .72, .22), .7); metal('chr', (.72, .73, .75), scale=2, r=.25); pbr('rootm', (.32, .19, .10), .8); pbr('copper', (.72, .30, .14), .3, .9)
k = pbr('glassw', (.05, .09, .14), .04, 0, 1., coat=1.); k = pbr('grassm', (.12, .30, .035), .6, 0, .3); g_ = k.n('NewGeometry'); k.l(k.mix(k.ramp(g_.outputs['Random Per Island'], 0, 1), (.08, .24, .025), (.26, .46, .07)), k.b.inputs['Base Color']); k = pbr('leafm', (.10, .30, .05), .5, 0, .4); g_ = k.n('NewGeometry'); k.l(k.mix(k.ramp(g_.outputs['Random Per Island'], 0, 1), (.05, .20, .03), (.24, .46, .08)), k.b.inputs['Base Color']); pbr('lawn', (.07, .17, .025), .9); woodm_ = pbr('bark', (.17, .10, .06), .85); emit('litw', (1., .72, .36), 1.8)
def hazed(k, col, amt): k.l(k.mix(amt, col, (0, 0, 0)), k.b.inputs['Base Color']); k.b.inputs['Emission Color'].default_value = (*SKY, 1); k.b.inputs['Emission Strength'].default_value = amt*.85
k = pbr('gskin', (.80, .50, .35), .55, 0, .35, sub=.0); n = k.noise(.45, 6); c = k.mix(k.ramp(n, .3, .7), (.84, .54, .39), (.70, .37, .25)); c = k.mix(k.math('MULTIPLY', cavity(k, .5, .4, .95), .6), c, (.42, .15, .09)); k.l(c, k.b.inputs['Base Color']); vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 5.; k.l(k.coord(), vo.inputs['Vector']); k.l(k.bump(k.ramp(vo.outputs['Distance'], 0, .10), .22, .03, k.bump(k.noise(14, 5), .25, .03)), k.b.inputs['Normal'])
def clo(name, c): k = cloth(name, c, tuple(x*.7 for x in c), weave=6., dirt=.3, sheen=.4); return k
clo('gsleeve', (.86, .10, .055)); clo('gcuff', (.80, .08, .045))
for nm, c in (('fskin', (.80, .50, .36)), ('fhair', (.20, .085, .035)), ('fwhite', (.86, .87, .88)), ('firis', (.10, .32, .22)), ('fdark', (.03, .025, .03)), ('fbrow', (.16, .07, .03)), ('fmouth', (.45, .10, .09)), ('fhood', (.80, .10, .06)), ('fcheek', (.86, .36, .30))): k = pbr(nm, c, .7, 0, .2); hazed(k, c, float(q_('HZ', .24)))
for i, c in enumerate(((.92, .24, .03), (.06, .09, .20), (.78, .76, .70), (.05, .16, .55), (.60, .04, .06), (.75, .52, .06), (.36, .10, .52), (.06, .40, .30))): cloth('c%d' % i, c, tuple(x*.55 for x in c), weave=62, sheen=.1)
for i, c in enumerate(((.72, .46, .32), (.36, .19, .11), (.85, .62, .48))): skinmat('s%d' % i, c)
for i, (a, b) in enumerate((((.012, .010, .014), (.09, .07, .09)), ((.60, .55, .50), (.9, .88, .85)), ((.40, .14, .03), (.7, .3, .1)))): hairmat('h%d' % i, a, b, .4)
facemats((.06, .22, .4)); pbr('shoe', (.86, .84, .80), .4, coat=.2); pbr('gumsole', (.12, .10, .10), .6); k = pbr('waterj', (.75, .90, 1.), .04, 0, .8); k.b.inputs['Alpha'].default_value = .55
cu_ = ([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
def bx(m, L, par=None): L and stamp('Bx', npa(cu_[0]), npa(cu_[1]), npa([[[a, 0, 0, x], [0, b, 0, y], [0, 0, c, z]] for x, y, z, a, b, c in L]), m, par, False)
def bm(m, X, par=None): X and stamp('Bm', npa(cu_[0]), npa(cu_[1]), npa(X), m, par, False)
# ---- a house: gable towards us, real boards, shingles, windows with frames, porch
def house(e, wall, trim, roof, door, hw=2.0, hd=2.3, H=2.5, rise=1.75, lit=(), seed=1, found=True, chim=1, st2=True):
    g = rnd(seed); bx('whitep' if wall != 'whitep' else 'slab', [(0, 0, H/2, hw-.06, hd-.06, H/2)], e); mesh('Gab', [(s*(hw-.06) if j < 2 else 0, y, H if j < 2 else H+rise*(1-.06/hw)) for y in (-hd+.06, hd-.06) for j, s in enumerate((-1, 1, 0))], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], wall, e, False)
    L = []; dz = .145; n = int((H+rise)/dz)
    for i in range(n):
        z = (i+.5)*dz; w = hw if z < H else hw*(1-(z-H)/rise)
        if w < .08: continue
        for s in (-1, 1): L.append(npa([[w, 0, 0, 0], [0, .022*cos(.12), -.016, s*(hd-.01)], [0, .02, dz*.54, z]]))
        if z < H: [L.append(npa([[.022, 0, 0, s*(hw-.01)], [0, hd, 0, 0], [0, 0, dz*.54, z]])) for s in (-1, 1)]
    bm(wall, L, e); bx(trim, [(sx*hw, sy*hd, H/2, .075, .075, H/2) for sx in (-1, 1) for sy in (-1, 1)], e)
    a = np.arctan2(rise, hw); ov = .32; SL = np.hypot(hw, rise)+ov; S1, S2, S3 = [], [], []
    for s in (-1, 1):
        d = npa([s*cos(a), 0, -sin(a)]); nr = npa([s*sin(a), 0, cos(a)]); y_ = npa([0, 1., 0]); nrow = int(SL/.21); R0 = npa([0, 0, H+rise+.10])
        for r_ in range(nrow):
            for c_ in range(int((2*hd+.7)/.27)+1):
                y = -hd-.35+.27*(c_+.5*(r_ % 2)); y = min(max(y, -hd-.30), hd+.30); p = R0+d*(.12+r_*.21)+nr*(.035+g.uniform(0, .012))+y_*y; t = .07; d2 = d*cos(t)-nr*sin(t)*-0+nr*.0; (S1 if g.random() < .7 else S2).append(np.column_stack([d*.15+nr*-.012, y_*.128, nr*.020, p]))
        S3.append(np.column_stack([d*SL/2, y_*(hd+.34), nr*.05, R0+d*SL/2-nr*.03])); [S3.append(np.column_stack([d*SL/2, y_*.05, nr*.10, R0+d*SL/2+y_*sy*(hd+.36)-nr*.03])) for sy in (-1, 1)]
    bm(roof, S1, e); bm({'sh_a': 'sh_a2', 'sh_b': 'sh_b2', 'sh_c': 'sh_c2'}[roof], S2, e); bm(trim, S3, e); tubes('Gut', [([(s*(hw+ov*cos(a)+.02), y, H-ov*sin(a)+.06) for y in (-hd-.35, hd+.35)], .065) for s in (-1, 1)]+[([(s*(hw+ov*cos(a)), -hd-.28, H-ov*sin(a)), (s*(hw+.06), -hd-.10, H-.45), (s*(hw+.06), -hd-.10, .05)], .045) for s in (-1, 1)], trim, e, 8); rbox('Rdg', (.09, hd+.36, .05), roof, e, (0, 0, H+rise+.16), .03)
    def win(x, z, w, h, y, li, side=0):
        W = empty('W', (x, y, z), (0, 0, side*90), e); rbox('Wf', (w+.09, .06, h+.09), trim, W, (0, 0, 0), .02); bx('litw' if li else 'glassw', [(0, -.05, 0, w, .02, h)], W); bx(trim, [(0, -.075, 0, .022, .02, h), (0, -.075, 0, w, .02, .022)], W); rbox('Sill', (w+.17, .12, .04), trim, W, (0, -.06, -h-.11), .015); bx('shutx' if 'shutx' in M else door, [(s*(w+.23), -.03, 0, .12, .025, h+.05) for s in (-1, 1)], W); [bx(trim, [(s*(w+.23), -.058, -h+.09+.115*i, .095, .010, .018) for i in range(int(2*h/.115))], W) for s in (-1, 1)]
        if li: drape('Cu', lambda u, v: (-w+2*w*u, -.072+.01*sin(u*40), h-.45*h*v-.10*h*abs(cos(u*pi*2))), 40, 6, 'redp', W, .004)
        return W
    fy = -hd-.03; win(-1.12*hw/2, 1.35, .34, .44, fy, 0 in lit); win(1.12*hw/2, 1.35, .34, .44, fy, 1 in lit); st2 and win(0, H+.55, .30, .36, fy, 2 in lit)
    rbox('Df', (.42, .06, .86), trim, e, (0, fy, .86), .02); rbox('Dr', (.34, .05, .79), door, e, (0, fy-.04, .80), .02); bx(trim, [(sx*.15, fy-.095, z, .11, .008, h) for sx in (-1, 1) for z, h in ((.42, .22), (1.05, .26))], e); sculpt('Kn', lambda p: ell(p, (0, 0, 0), (.04,)*3), (-.06,)*3, (.06,)*3, .010, 'chr', e).location = (.26, fy-.13, .78)
    rbox('Po', (.95, .55, .09), 'slab', e, (0, fy-.55, .05), .03); [rbox('Ps', (.62, .14, .05+.0*i), 'slab', e, (0, fy-1.18, -.02), .02) for i in (0,)]; [rbox('Pp', (.055, .055, .92), trim, e, (s*.80, fy-.98, .98), .02) for s in (-1, 1)]; v = [(s*1.08, y, z) for y in (fy-1.18, fy) for s, z in ((-1, 1.92), (1, 1.92), (0, 2.42))]; v = [(-1.08, fy-1.2, 1.92), (1.08, fy-1.2, 1.92), (0, fy-1.2, 2.42), (-1.08, fy, 1.92), (1.08, fy, 1.92), (0, fy, 2.42)]; mesh('Pr', v, [(0, 1, 2), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)], trim, e, False); P1 = []
    for s in (-1, 1):
        a2 = np.arctan2(.5, 1.08); d = npa([s*cos(a2), 0, -sin(a2)]); nr = npa([s*sin(a2), 0, cos(a2)])
        for r_ in range(6):
            for c_ in range(6): P1.append(np.column_stack([d*.13, npa([0, .118, 0]), nr*.02, npa([0, fy-1.18+.24*(c_+.5*(r_ % 2)), 2.46])+d*(.10+.20*r_)+nr*.03]))
    bm(roof, P1, e); bx('butter' if 0 else 'whitep', [(0, fy-1.0, 0, 0, 0, 0)], e) if 0 else None
    if chim: bx('brickm', [(chim*hw*.52+ (.13*(-1)**j)*.0+(-.17+.17*i)+(.08 if j % 2 else 0), hd*.2+dy, H+rise*.35+.105*j, .078, .10, .045) for j in range(17) for i in range(3) for dy in (-.18, .0, .18)], e); rbox('Cc', (.36, .36, .05), 'slab', e, (chim*hw*.52+.02, hd*.2, H+rise*.35+1.80), .02); tubes('Cp', [([(chim*hw*.52+.02, hd*.2, H+rise*.35+1.8), (chim*hw*.52+.02, hd*.2, H+rise*.35+2.05)], .12)], 'sh_a', e, 14)
    if found: bx('slab', [(0, 0, -.12, hw+.04, hd+.04, .14)], e)
for a, c in (('sh_a2', (.34, .16, .12)), ('sh_b2', (.20, .23, .31)), ('sh_c2', (.26, .30, .20))): paintb(a, c)
# ---- the lifted house, tilted, with a torn clod of earth, roots, pipes
HX, HZ = float(q_('HX', 1.0)), 7.6; HS = 1.22; HO = empty('Lifted', (HX, 0, HZ), (7, -9, -13)); HO.scale = (HS,)*3; house(HO, 'butter', 'whitep', 'sh_b', 'doorr', lit=(1, 2), seed=4, chim=-1)
def clod(p): r_ = np.sqrt((p[..., 0]/2.35)**2+(p[..., 1]/2.75)**2); d = np.maximum(r_-1+.45*np.clip(-p[..., 2]/2.1, 0, 1)**1.3, np.maximum(p[..., 2], -p[..., 2]-1.9+1.2*r_)); return d*.9+fnoise(p, 1.1, 3, 5)*.30+np.abs(fnoise(p, 3.4, 5, 3))*.10
sculpt('Clod', lambda p: np.maximum(clod(p), p[..., 2]+.02), (-2.9, -3.3, -2.9), (2.9, 3.3, .15), .05, 'soil', HO); gp = [(x, y, -.03) for x, y in [(q.uniform(-2.6, 2.6), q.uniform(-3.1, 3.0)) for _ in range(9000)] if (x/2.25)**2+(y/2.65)**2 < 1.0 and not (abs(x) < 2.05 and y > -2.35) and not (abs(x) < .95 and y > -3.3 and y < -2.2)]
def blades(pts, h, w, mat, par=None, seed=1):
    g = np.random.default_rng(seed); X = []; bl = npa([(-.5, 0, 0), (.5, 0, 0), (-.36, .10, .5), (.36, .10, .5), (0, .34, 1.)]); bf = [(0, 1, 3, 2), (2, 3, 4)]
    for x, y, z in pts: a = g.uniform(0, 6.3); s_ = g.uniform(.6, 1.25); X.append(npa([[cos(a)*w, -sin(a)*h*s_*.8, 0, x], [sin(a)*w, cos(a)*h*s_*.8, 0, y], [0, 0, h*s_, z]]))
    a_, b_ = [bf[0]], [bf[1]]; return stamp('Grass', bl, [(0, 1, 3), (0, 3, 2), (2, 3, 4)], npa(X), mat, par, False)
blades(gp, .17, .028, 'grassm', HO, 2); RT = []
for i in range(80): a = q.uniform(0, 2*pi); r0 = q.uniform(.5, 1.95); p = npa([r0*cos(a), r0*1.1*sin(a), -1.0-.5*(1-r0/2)]); c_ = [p]; d = npa([cos(a)*.35, sin(a)*.35, -1.]); L = q.uniform(.5, 2.0); n = 14
    # wandering root
for i in range(80):
    a = q.uniform(0, 2*pi); r0 = q.uniform(.4, 1.95); p = npa([r0*cos(a), r0*1.1*sin(a), -.9-.55*(1-r0/2)]); d = npa([cos(a)*.35, sin(a)*.35, -1.]); L = q.uniform(.6, 2.1); c_ = [p]
    for j in range(14): d = d+npa([q.gauss(0, .22), q.gauss(0, .22), -.05]); c_.append(c_[-1]+d/np.linalg.norm(d)*L/14)
    RT.append((c_, q.uniform(.020, .055)*(1-np.linspace(0, 1, 15)**1.4)+.004))
tubes('Roots', RT, 'rootm', HO, 7); tubes('Pipes', [(spline([(-.9, -1.1, -1.0, .1), (-.95, -1.2, -2.2, .1), (-.6, -1.3, -2.75, .1)], 30)[:, :3], .085), (spline([(.6, -1.3, -1.0, .1), (.7, -1.4, -2.0, .1), (1.15, -1.45, -2.25, .1)], 30)[:, :3], .065)], 'copper', HO, 14); tubes('PipeW', [(spline([(.1, -1.5, -1.1, .1), (.0, -1.7, -2.4, .1), (.35, -1.7, -3.3, .1), (.1, -1.7, -4.0, .1)], 60)[:, :3], .028)], 'rubber', HO, 7)
bpy.context.view_layer.update(); wm = HO.matrix_world; o0 = sculpt('Rk', lambda p: ell(p, (0, 0, 0), (.8, .7, .6))+fnoise(p, 2, 3, 4)*.35, (-1.2,)*3, (1.2,)*3, .12, 'soil'); vr, fr_ = npa([v.co[:] for v in o0.data.vertices]), npa([p_.vertices[:] for p_ in o0.data.polygons]); bpy.data.objects.remove(o0); X = []
for i in range(420): t = q.random()**1.4; p = npa([HX+q.gauss(0, 1.15), q.gauss(-.2, 1.2), HZ-2.2-t*5.6]); s_ = .02+.20*q.random()**3.5; e = Euler([q.uniform(0, 6) for _ in range(3)]).to_matrix(); X.append(np.column_stack([npa(e)*s_, p]))
stamp('Fall', vr, fr_, npa(X), 'soil'); pw = npa(wm@V((-.6, -1.3, -2.75))); WJ = []
for i in range(130): v0 = npa([q.gauss(.12, .16), q.gauss(-.1, .12), q.gauss(-.9, .2)]); t = np.linspace(0, 1, 12)*q.uniform(.5, 1.5); c_ = pw+v0*t[:, None]*1.2+npa([0, 0, -2.0])*t[:, None]**2; WJ.append((c_, np.linspace(.035, .010, 12)*q.uniform(.4, 1.2)))
tubes('Water', WJ, 'waterj', None, 6)
# ---- the giant hand: blocky palm above the roof, four fingers in front, thumb on the side, cuff and sleeve
HN = empty('Hand', (HX+.55, .1, HZ+6.55), (0, 9, 0)); GH = float(q_('GH', 1.0)); HN.scale = (GH,)*3
def hand(p):
    d = box(p, (0, .15, 1.15), (2.55, 1.75, 1.45), .75)
    for i in range(4): x = -1.88+1.25*i; L = (.15, -.10, -.05, .25)[i]; d = su(d, path(p, [((x, -1.15, 1.35), .74), ((x, -2.55, .85), .70), ((x*1.01, -3.15, -.55), .64), ((x*1.0, -2.95, -1.85+L), .58)], .10), .16)
    d = su(d, path(p, [((2.0, .7, .8), .95), ((3.15, -.2, .25), .82), ((3.25, -1.2, -.95), .72), ((2.75, -1.9, -1.95), .64)], .12), .35); d = su(d, box(p, (.1, .35, 2.7), (1.65, 1.25, .9), .55), .5)
    for i in range(4): x = -1.88+1.25*i; d = d-.05*np.exp(-(((p[..., 0]-x)/.5)**2+((p[..., 1]+2.75)/.35)**2+((p[..., 2]-.55)/.30)**2)); d = d+.05*np.exp(-((p[..., 2]+.55)/.07)**2)*(p[..., 1] < -2.4)*np.exp(-((p[..., 0]-x)/.5)**2)+.035*np.exp(-((p[..., 2]+.75)/.06)**2)*(p[..., 1] < -2.4)
    return d+fnoise(p, .8, 4, 3)*.05
sculpt('HandG', hand, (-3.4, -4.4, -3.2), (4.9, 2.6, 4.2), FS*.95, 'gskin', HN); k = pbr('nail', (.88, .62, .52), .25, 0, .5, coat=.5)
for i in range(4): x = -1.88+1.25*i; L = (.15, -.10, -.05, .25)[i]; sculpt('Nail', lambda p: np.maximum(box(p, (0, 0, 0), (.36, .14, .44), .13), -9), (-.5, -.3, -.6), (.5, .3, .6), .022, 'nail', HN).__setattr__('location', (x, -3.47, -1.72+L))
ak = [(.1, .4, 3.1), (.9, .9, 6.0), (2.2, 1.8, 11.5)]
def sleeve(p): t = np.clip((p[..., 2]-3.6)/9, 0, 1); cx, cy = .25+2.6*t, .45+1.6*t; d = box(np.stack([p[..., 0]-cx, p[..., 1]-cy, p[..., 2]-9], -1), (0, 0, 0), (2.35, 2.05, 5.2), .95); return d+folds(p*npa([.45, .45, .45], 'f4'), .22, 5, 1.6, .5)
sculpt('Sleeve', sleeve, (-3.4, -3.2, 3.6), (6.6, 5.6, 13.5), FS*1.6, 'gsleeve', HN); v = []; nu = 420
cuff = lambda u, v: (lambda x, y: (float(x)+.25, float(y)+.42, 2.95+1.45*v))(*rrect(u, 2.15+.10*sin(u*2*pi*56)*.6+.22*sin(v*pi), 1.80+.06*sin(u*2*pi*56)+.22*sin(v*pi), 5.)); drape('Cuff', cuff, 900, 14, 'gcuff', HN, .06)
# ---- the face behind the clouds
FC = empty('Face', (float(q_('FX', -6.3)), 21., float(q_('FZ', 21.4))), (10, 6, 24)); FC.scale = (float(q_('FS2', 6.7)),)*3; sculpt('GSk', lambda p: su(box(p, (0, 0, 0), (.60, .59, .60), .20), ell(p, (0, -.58, -.13), (.09, .10, .08)), .05), (-.75, -.85, -.75), (.75, .75, .75), .014, 'fskin', FC)
def lookeye(s):
    x0, z0 = s*.235, .03; n = 60; P_ = lambda a, b, dx, dz: [(x0+dx+a*cos(t), z0+dz+b*sin(t)) for t in np.linspace(0, 2*pi, n, endpoint=False)]; plate_on_face('W', P_(.135, .165, 0, 0), 'fwhite', FC, d=.004); plate_on_face('I', P_(.098, .115, .030, -.045), 'firis', FC, d=.007); plate_on_face('P', P_(.052, .062, .034, -.052), 'fdark', FC, d=.010); plate_on_face('S', P_(.024, .026, .002, .0), 'fwhite', FC, d=.013); plate_on_face('L', [(x0+a, z0+b) for a, b in ((-.155, .115), (-.10, .165), (0, .185), (.10, .165), (.155, .115), (.10, .140), (0, .158), (-.10, .140))], 'fdark', FC, d=.014); plate_on_face('B', [(x0+a, .30+b) for a, b in ((-.13, -.02+.02*s), (0, .035), (.13, -.02-.02*s), (.12, .025-.02*s), (0, .080), (-.12, .025+.02*s))], 'fbrow', FC, d=.012)
[lookeye(s) for s in (-1, 1)]; plate_on_face('M', [(-.15, -.29), (0, -.315), (.17, -.28), (.10, -.385), (0, -.41), (-.09, -.385)], 'fmouth', FC, d=.02); [plate_on_face('C', [(s*.42+.075*cos(a), -.17+.05*sin(a)) for a in np.linspace(0, 2*pi, 30, endpoint=False)], 'fcheek', FC, d=.004) for s in (-1, 1)]; [plate_on_face('Fk', [(x+.010*cos(a), z+.010*sin(a)) for a in np.linspace(0, 2*pi, 10, endpoint=False)], 'fbrow' if 0 else 'fcheek', FC, d=.006) for x, z in ((-.33, -.10), (-.27, -.14), (-.38, -.05), (.33, -.10), (.28, -.15), (.39, -.06))]; spiky(FC, 'fhair', seed=6, n=170)
# ---- clouds: piled puffs with small detail, in front of and around the giant
k = pbr('cloudm', (.90, .92, .95), .95, 0, .1, sub=.0); c = k.mix(cavity(k, 1.2, .3, .95), (.94, .95, .97), (.62, .72, .86)); k.l(c, k.b.inputs['Base Color']); k.b.inputs['Emission Color'].default_value = (.70, .82, 1., 1); k.b.inputs['Emission Strength'].default_value = .16
def cloud(x, y, z, sx, sz, seed):
    g = rnd(seed); B_ = [(g.uniform(-1, 1), g.uniform(-.4, .4), g.random()**1.3) for _ in range(26)]; o = None
    def f(p):
        d = None
        for a, b, c_ in B_: r_ = (.42-.16*abs(a))*(1-.35*c_)*g0; c2 = ((a*sx*.85), b*sx*.5, c_*sz*(1-abs(a)*.75)); e = np.sqrt((p[..., 0]-c2[0])**2+(p[..., 1]-c2[1])**2+((p[..., 2]-c2[2]))**2)-r_*min(sx, sz*1.6); d = e if d is None else su(d, e, .35)
        d = np.maximum(d, -p[..., 2]-.35*sz*.5); return d-np.abs(fnoise(p, .75, seed, 4))*.62-np.abs(fnoise(p, 2.4, seed+3, 3))*.20
    g0 = 1.0; o = sculpt('Cloud', f, (-sx*1.45, -sx*1.2, -sz*.7), (sx*1.45, sx*1.2, sz*1.8), max(.10, FS*1.9), 'cloudm'); o.location = (x, y, z); return o
[cloud(*a) for a in ((-7.9, 12, 14.2, 4.4, 2.2, 1), (6.8, 13, 13.6, 4.6, 2.2, 2), (-2.0, 16, 13.2, 3.2, 1.5, 3), (8.4, 9, 19.6, 3.8, 2.0, 4), (-9.2, 28, 27.5, 5., 2.6, 5), (4.2, 8.5, 21.8, 2.7, 1.5, 6), (13, 40, 11.5, 7, 3, 7), (-15, 44, 11, 8, 3, 8))]
# ---- the street: pit, neighbours, lawns, fence, pavement, road
PIT = (HX-.1, 0.); NX, NY = 520, 420; xs, ys = np.linspace(-14, 14, NX), np.linspace(-5.4, 12, NY); XX, YY = np.meshgrid(xs, ys); PP = np.stack([XX, YY, XX*0], -1).astype('f4'); dr = np.sqrt(((XX-PIT[0])/2.75)**2+((YY-PIT[1])/3.05)**2)+fnoise(PP, 1.2, 4, 4)*.16; zz = fnoise(PP, .35, 8, 3)*.10-2.3*np.clip((1.02-dr)/.30, 0, 1)**.8*(1+.25*fnoise(PP, 1.6, 6, 4))+.30*np.exp(-((dr-1.10)/.10)**2)*(1+fnoise(PP, 2.4, 2, 4)); idx = np.arange(NX*NY).reshape(NY, NX); mk = dr[:-1, :-1] < 1.24; fa = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1); vv = np.stack([XX, YY, zz], -1).reshape(-1, 3); mesh('Lawn', vv, fa[~mk], 'lawn'); mesh('PitM', vv, fa[mk], 'soil'); ri = [(PIT[0]+2.95*cos(a)*q.uniform(.95, 1.25), PIT[1]+3.25*sin(a)*q.uniform(.95, 1.25), .12) for a in np.linspace(0, 6.3, 130)]; stamp('Rubble', vr, fr_, npa([np.column_stack([npa(Euler([q.uniform(0, 6) for _ in range(3)]).to_matrix())*(.04+.22*q.random()**3), p]) for p in ri]), 'soil')
gp = []; g_h = lambda x, y: float(zz[min(NY-1, max(0, int((y+5.4)/17.4*(NY-1)))), min(NX-1, max(0, int((x+14)/28*(NX-1))))]); g_d = lambda x, y: float(dr[min(NY-1, max(0, int((y+5.4)/17.4*(NY-1)))), min(NX-1, max(0, int((x+14)/28*(NX-1))))])
for _ in range(int(q_('GN', 60000))):
    x, y = q.uniform(-10.5, 10.5), -5.3+11.5*q.random()**1.6
    if g_d(x, y) > 1.22 and not (abs(abs(x-(5.95 if x > 0 else -.25))-(.0 if x > 0 else 5.65)) < .55 and y < -2.) : gp.append((x, y, g_h(x, y)))
blades(gp, .19, .030, 'grassm', None, 5)
for x, w_, t_, r_, d_, rz, sd_, li in ((-5.95, 'teal', 'whitep', 'sh_a', 'doorb' if 0 else 'butter', 6, 7, (0,)), (6.15, 'rosep', 'whitep', 'sh_c', 'navy', -7, 9, (1,))): house(empty('Hs', (x, 1.0, .10), (0, 0, rz)), w_, t_, r_, d_, lit=li, seed=sd_, chim=1 if x < 0 else -1)
[rbox('Path', (.42, .30, .05), 'slab', None, (x+q.uniform(-.02, .02), -2.75-.66*i, .06), .03) for x in (-5.8, 6.0) for i in range(5)]
def tree(x, y, h, s_, seed):
    g = np.random.default_rng(seed); tubes('Tr', [(spline([(x, y, 0, .24), (x+.1, y, h*.4, .18), (x-.05, y, h*.75, .13), (x, y, h, .06)], 30)[:, :3], np.linspace(.24, .07, 30))]+[([(x, y, h*.5), (x+s_*.4*cos(a), y+s_*.4*sin(a), h*.85)], npa([.10, .04])) for a in (.3, 2.1, 4.2)], 'bark', None, 12); C2 = g.normal(size=(13, 3))*npa([.48, .48, .36])*s_; X = []
    for c_ in C2:
        for _ in range(520): d = g.normal(size=3); d /= np.linalg.norm(d); p = npa([x, y, h])+c_+d*s_*.42*g.uniform(.82, 1.05); e = Euler(g.uniform(0, 6.3, 3)).to_matrix(); X.append(np.column_stack([npa(e)*.115, p]))
    stamp('Lv', npa([(-.5, 0, 0), (0, .8, .15), (.5, 0, 0), (0, -.8, .15)]), [(0, 1, 3), (1, 2, 3)], npa(X), 'leafm', None, False)
tree(-9.0, -1.2, 4.2, 1.9, 1); tree(9.1, -1.6, 3.7, 1.7, 2); tree(-3.6, 6.5, 4.4, 2., 3); tree(3.4, 7.2, 4.8, 2.1, 4); tree(10.5, 7, 5, 2.3, 5); tree(-11, 6, 5, 2.3, 6)
for i in range(9): house(empty('Far', (-26+6.4*i, 17+(i % 2)*1.5, .0), (0, 0, q.uniform(-5, 5))), ('teal', 'butter', 'rosep', 'whitep')[i % 4], 'whitep', ('sh_a', 'sh_b', 'sh_c')[i % 3], ('doorr', 'navy')[i % 2], seed=20+i, chim=(-1)**i)
mesh('FarG', [(-60, 11.9, .0), (60, 11.9, .0), (60, 80, .0), (-60, 80, .0)], [(0, 1, 2, 3)], 'lawn', None, False)
PF = []; [PF.append((x, -4.95, .42, .062, .022, .42)) for x in np.arange(-10, 10.1, .215) if abs(abs(x-.1)-5.9) > .55 and not (-2.2 < x < 2.4)]; bx('whitep', PF); stamp('PfT', npa([(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0), (0, -1, 1), (0, 1, 1)]), [(0, 1, 4), (2, 3, 5), (0, 4, 5, 3), (1, 2, 5, 4)] if 0 else [(0, 1, 4), (2, 3, 5), (0, 4, 5), (0, 5, 3), (1, 2, 5), (1, 5, 4)], npa([[[.062, 0, 0, x], [0, .022, 0, y], [0, 0, .09, .84]] for x, y, *_ in PF]), 'whitep', None, False); bx('whitep', [(x0, -4.91, z, w_, .02, .04) for x0, w_ in ((-8.3, 1.75), (-3.75, 1.5), (4.0, 1.5), (8.4, 1.7)) for z in (.28, .62)])
[rbox('Brk', (.062, .022, .5), 'whitep', None, (x, -5.0+dy, .10+dz), .01, rot_=(80, rz, rz)) for x, dy, dz, rz in ((-1.6, -.3, 0, 20), (-.9, .2, .05, -35), (1.3, -.2, .02, 60), (1.9, .3, .08, -10), (.3, -.5, 0, 85))]
for i in range(16): rbox('Pv', (.86, .78, .07), 'slab', None, (-13.2+1.76*i, -6.15, -.02+q.uniform(-.008, .008)), .025)
rbox('Kerb', (16, .10, .13), 'slab', None, (0, -7.04, -.10), .03); mesh('Road', [(-20, -20, -.20), (20, -20, -.20), (20, -7.1, -.20), (-20, -7.1, -.20)], [(0, 1, 2, 3)], 'asph', None, False); t1 = text('PLEASE HOLD', float(q_('TS', 2.02)), 'line', (0, float(q_('TYY', -11.1)), -.19), (0, 0, 0), font='impact.ttf', depth=.004, spacing=1.06); t1.scale = (1, 1.42, 1)
def pole(x, y): tubes('Po', [([(x, y, 0), (x, y, 7.4)], .11)], 'bark', None, 12); rbox('Xa', (.95, .06, .07), 'bark', None, (x, y, 6.7), .02); [sculpt('In', lambda p: ell(p, (0, 0, 0), (.06, .06, .10)), (-.1,)*3, (.1, .1, .14), .02, 'whitep').__setattr__('location', (x+d, y, 6.86)) for d in (-.8, 0, .8)]
pole(-8.0, 3.6); pole(8.4, 3.9)
MB = empty('Mail', (2.75, -5.35, 0), (0, 12, 0)); rbox('Mp', (.05, .05, .5), 'whitep', MB, (0, 0, .5), .015); sculpt('Mb', lambda p: np.maximum(np.hypot(p[..., 0], np.maximum(p[..., 2]-.05, 0))-.17, np.maximum(np.abs(p[..., 1])-.27, -p[..., 2]-.12)), (-.25, -.35, -.2), (.25, .35, .3), .014, 'navy', MB).location = (0, 0, 1.12); rbox('Mf', (.01, .03, .12), 'redp', MB, (.19, -.08, 1.25), .004)
HY = empty('Hyd', (-3.2, -6.1, .05)); sculpt('Hy', lambda p: su(su(np.maximum(np.hypot(p[..., 0], p[..., 1])-.17, np.abs(p[..., 2]-.32)-.30), ell(p, (0, 0, .62), (.20, .20, .17)), .03), np.minimum(np.maximum(np.hypot(p[..., 1], p[..., 2]-.42)-.085, np.abs(p[..., 0])-.28), np.maximum(np.hypot(p[..., 0], p[..., 1])-.23, np.abs(p[..., 2]-.04)-.04)), .02), (-.35, -.35, -.05), (.35, .35, .9), .014, 'redp', HY)
# ---- people looking up
def mini(x, y, z, rz, top, pants, skin, hair, s=.27, hd='spiky', seed=1, **kw):
    G = empty('Mini', (x, y, z), (0, 0, rz)); G.scale = (s,)*3; P = Person(G, dict(top=top, pants=pants, hand=skin, skin=skin, boot='shoe', sole='gumsole', sleeve=kw.pop('sleeve', top), fore=kw.pop('fore', skin)), hip=(0, 0, 2.05), seed=seed, step=PS, clamp=True, **kw); eyes(P.HB, 'iris', h=.16, tilt=.0, brow_tilt=-.1); mouth(P.HB, w=.07, t=.06, bend=0); C = P.C; w2 = 'c2' if top != 'c2' else 'c4'; hd == 'spiky' and spiky(P.HB, hair, seed=seed, n=120); hd == 'cap' and (sculpt('Cap', lambda p: np.maximum(box(p, (0, .02, .30), (.66, .66, .42), .24), .12-p[..., 2]), (-.8, -.8, 0), (.8, .8, .9), .03, hair, P.HB), rbox('Brim', (.44, .30, .035), hair, P.HB, (0, .86, .20), .03)); [rim(1.012, .512, z_, .07, w2, C) for z_ in ((.38, .02, -.34) if seed % 2 else (.3,))]; rbox('Bpk', (.62, .28, .70), w2, C, (0, .80, .05), .20) if seed % 3 == 0 else None; return P
mini(-.55, -6.3, .06, 168, 'c0', 'c1', 's0', 'h0', s=.36, seed=3, hands=((-1.5, -.6, 2.0), (1.45, -1.1, 4.6)), head=(-30, 0, 4)); mini(1.35, -6.45, .06, 196, 'c7', 'c2', 's1', 'c5', s=.33, hd='cap', seed=5, hands=((-1.0, -.9, 4.4), (1.1, -.9, 4.4)), head=(-30, 0, 0)); mini(-5.2, -5.9, .06, 205, 'c6', 'c3', 's2', 'h1', s=.37, seed=4, hands=((-1.7, -.2, 1.7), (1.5, -1.2, 3.0)), head=(-26, 0, 0)); mini(5.6, -4.3, .10, 150, 'c3', 'c1', 's0', 'h2', s=.36, seed=7, hands=((-1.3, -1.0, 3.2), (1.5, -.9, 4.4)), head=(-26, 0, 0))
RW = HO.matrix_world@V((1.12, -2.55, 1.30)); rs = empty('Res', None or (1.12, -2.30, .50), (0, 0, 0), HO); rs.scale = (.20,)*3; rp = Person(rs, dict(top='c4', pants='c1', hand='s2', skin='s2', boot='shoe', sole='gumsole', sleeve='c4', fore='s2'), hip=(0, 0, 2.05), chest=(16, 0, 0), hands=((-1.2, -1.6, 3.0), (1.7, -1.4, 5.0)), seed=8, step=PS, clamp=True); eyes(rp.HB, 'iris', h=.17, tilt=0, brow_tilt=-.2); mouth(rp.HB, w=.09, t=.08, bend=0); spiky(rp.HB, 'h1', seed=8, n=100); [setattr(c_, 'hide_render', True) for g_ in rp.th+rp.sh+rp.ft for c_ in g_.children]
# ---- light: noon sun with a clear blue sky
world(SKY, .42, top=(.10, .28, .72)); k = pbr('skyp', (0, 0, 0), 1.); s_ = k.n('SeparateXYZ'); k.l(k.coord(), s_.inputs[0]); c = k.mix(k.ramp(s_.outputs[2], 0, 75), (.62, .82, 1.), (.09, .30, .80)); k.l(c, k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = .95; mesh('SkyP', [(-200, 120, -30), (200, 120, -30), (200, 120, 160), (-200, 120, 160)], [(0, 1, 2, 3)], 'skyp', None, False)
d = bpy.data.lights.new('Sun', 'SUN'); d.energy = 4.6; d.angle = D(1.2); d.color = (1, .93, .80); o = link('Sun', d); o.rotation_euler = V((.55, .62, -1.)).to_track_quat('-Z', 'Y').to_euler(); lamp('Under', (3, -12, 2), (0, 0, 9), 5, 900, (.85, .92, 1)); lamp('FaceL', (-14, 2, 24), (-5.6, 21, 21), 6, 5000, (1, .95, .86))
camera((float(q_('CX', -.6)), -30., float(q_('CZ', 3.1))), (0, 0, float(q_('AZ', 8.6))), float(q_('LENS', 47)), fstop=16, focus=(0, -3, 6)); shoot(bounces=5)
