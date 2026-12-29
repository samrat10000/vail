"""THE HUNT, option pictures: Veil (untouched model) flies at the camera through a canyon, a mountain-sized flyer behind him.
options.sh NAME SCALE SAMPLES, NAME = wyrm | ray | roc | maw. CPU only. Reuses the poster kit in social/pinterest/night."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1]); SOC = R_.parent; q_ = os.environ.get; KIND = q_('KIND', 'wyrm')
FIG = SOC/'figure/scene.py'; _av = list(sys.argv); sys.argv[-1] = '38'; sys.path.insert(0, str(FIG.parent)); F = dict(__name__='fig', __file__=str(FIG)); exec(compile(FIG.read_text(encoding='utf8').split('\nbpy.context.preferences.edit.keyframe')[0], 'figure', 'exec'), F); F['statue_materials'](); sys.argv = _av
_k = (R_/'kit.py').read_text(encoding='utf8').replace('bpy.ops.wm.read_factory_settings(use_empty=True); S = ', 'S = '); exec(compile(_k, 'kit', 'exec'))
FL = lambda n, d: float(q_(n, d)); npa = np.array; q = rnd(4)
def smooth(x, a, b): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
# ---------------------------------------------------------------- Veil: half upright, chest open to us, one fist ahead
F['SHOTS'][38] = dict(name='hunt', cam=dict(pos=(0, 25, 4), pitch=0, yaw=0, roll=0, fov=17), yaw=0, z=.66, wind=1.6, core=1.0, pose=dict(L=(FL('LA', 172), FL('LB', -16)), R=(FL('RA', -34), FL('RB', 34)), legs=(9, 12), head=FL('HD', -20), lean=0, twist=(0, 0, FL('TW', -14))), res=(1080, 1920), T=17.6, moon=(24, 28, 5), power=(), rise=0)
cfg = dict(F['SHOTS'][38], n=38, s=0, T=17.6); VV = F['Veil'](cfg); VV.update(cfg); VV.flutter(cfg); VV.power(cfg); J = VV.J
J['Leg_L'].rotation_quaternion = Euler((D(FL('LL', 26)), D(8), 0)).to_quaternion(); J['Leg_R'].rotation_quaternion = Euler((D(FL('LR', 6)), D(-9), 0)).to_quaternion()
VV.rig.rotation_euler = (D(FL('VPX', 27)), D(FL('VPY', -14)), D(FL('VYAW', 10))); VV.rig.location = (FL('VX', .3), 0, FL('VZ', -10.6)); bpy.context.view_layer.update()
VEIL = [o for o in bpy.data.objects if o.type == 'MESH' and not o.hide_render]; bb = npa([o.matrix_world@V(c) for o in VEIL for c in o.bound_box]); print('AT veil box', bb.min(0).round(2), bb.max(0).round(2))
OLD, OLDM = set(bpy.data.objects), set(M)
# ---------------------------------------------------------------- monsters, built small in their own space and scaled up
def grab(file, a, b): t = (R_/file).read_text(encoding='utf8'); return t[t.index(a):t.index(b)]
def wyrm():
    G = globals(); t = grab('dragon.py', '# ---- materials', '# ---- moon, wall'); L = t.split('\n')
    i = next(i for i, l in enumerate(L) if l.startswith('P = [(1.42')); L[i] = 'P = [(-.4, 9.0, 3.6, .02), (.9, 8.0, 3.5, .10), (2.1, 6.9, 2.6, .20), (1.7, 5.7, 1.2, .30), (-.2, 4.9, .7, .36), (-1.9, 4.0, 1.5, .40), (-1.6, 2.9, 2.6, .42), (.3, 2.2, 2.5, .40), (1.35, 1.5, 1.6, .37), (.75, .7, .85, .33), (.12, .10, .62, .28), (0, -.35, .52, .25)]'
    i = next(i for i, l in enumerate(L) if l.startswith("fw = V((")); L[i] = "HD.matrix_world = Matrix.Translation(V((0, -.62, .42)))@Euler((D(FL('HX', -30)), D(FL('HY', 7)), D(180+FL('HZ', 24)))).to_matrix().to_4x4()@Matrix.Scale(.62, 4)"
    L = [l for l in L if not l.startswith("leg('Leg")]; t = '\n'.join(L).replace("(.42, .012, .010)", "(.05, .09, .14)").replace("(.50, .016, .010), (.16, .004, .006)", "(.10, .16, .22), (.02, .035, .06)").replace("(1., .62, .10), (.75, .04, .005)", "(.75, .95, 1.), (.05, .35, 1.)")
    exec(compile(t, 'wyrm', 'exec'), G); return 16.0, (1, 48, FL('MZ', 13)), (0, 0, 0)
def maw():
    G = globals(); t = grab('leviathan.py', '# ---- materials', '# ---- coral crown'); exec(compile(t, 'maw', 'exec'), G); HD.location = (0, 0, 0); HD.rotation_euler = (D(FL('HX', 10)), D(6), D(FL('HZ', -10)))
    for o_ in bpy.data.objects:
        if o_.name.startswith('Eye') and o_.parent == HD: o_.rotation_euler = (o_.rotation_euler[0], D(90+(14 if o_.location.x < 0 else -14)), o_.rotation_euler[2])
    def body(p):
        t = np.clip(p[..., 1]/9, 0, 1); cx, cz = 1.5*np.sin(t*4.2)*t, .1+1.7*t*t; r = 1.45*(1-t**1.6)+.12
        d = np.sqrt((p[..., 0]-cx)**2+((p[..., 2]-cz)/.80)**2)-r; d = np.maximum(d, .5-p[..., 1]); return d+fnoise(p, 1.6, 4, 4)*.10+np.abs(fnoise(p, 5., 9, 2))*.05
    sculpt('Body', body, (-3.4, .3, -2.), (3.6, 9.2, 3.6), .055, 'hide', HD)
    it = []
    for i in range(26): t = .08+.034*i; y = 9*t; it.append(([(1.5*sin(t*4.2)*t, y+.5*f_*(1.2-t), .1+1.7*t*t+(1.45*(1-t**1.6)+.12)*.78+1.15*(1-t)*f_) for f_ in np.linspace(0, 1, 9)], .15*(1-t)*(1-np.linspace(0, 1, 9)**1.5)+.004))
    tubes('Spines', it, 'tooth', HD, 8)
    for s_ in (-1, 1): 
        for j in range(3): hn = spline([(s_*(.55+.35*j), .15+.2*j, 1.0-.12*j, .17-.03*j), (s_*(.85+.5*j), .6, 1.75-.1*j, .12-.02*j), (s_*(1.0+.65*j), 1.5, 2.15-.25*j, .012)], 40); tube('Horn', hn[:, :3], hn[:, 3]*(1+.07*np.sin(np.arange(40)*1.3)), 'tooth', HD, 16)
    return 10.5, (0, 50, FL('MZ', 17)), (0, 0, 0)
def ray():
    k = pbr('hide', (.02, .03, .05), .36, 0, .6, coat=.4); a, b = k.noise(1.3, 9, rough=.66), k.noise(8, 8, rough=.72); ge = k.n('NewGeometry'); sp = k.n('SeparateXYZ'); k.l(ge.outputs['Normal'], sp.inputs[0]); up_ = k.ramp(k.math('ADD', sp.outputs[2], k.math('MULTIPLY', k.math('SUBTRACT', a, .5), .7)), -.32, .10)
    c = k.mix(k.ramp(a, .34, .68), (.16, .20, .25), (.40, .45, .50)); c = k.mix(k.math('MULTIPLY', k.ramp(b, .52, .62), .6), c, (.05, .07, .10)); c = k.mix(up_, c, k.mix(k.ramp(b, .4, .62), (.008, .012, .020), (.035, .05, .07))); c = k.mix(cavity(k, .10, .35, .95), c, (.003, .005, .010)); k.l(c, k.b.inputs['Base Color'])
    ve = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); ve.inputs['Scale'].default_value = 11; k.l(k.coord(), ve.inputs['Vector']); k.l(k.bump(k.ramp(ve.outputs['Distance'], 0, .14), .30, .018, k.bump(b, .55, .04, k.bump(k.noise(40, 4), .25, .008))), k.b.inputs['Normal'])
    emit('spot', (.10, .75, 1.), 9.); emit('throat', (.10, .55, 1.), 3.2); pbr('rake', (.55, .60, .62), .4, 0, .5, coat=.3); emit('reye', (.55, .95, 1.), 12.); pbr('gum', (.05, .03, .06), .3, 0, .6, coat=.6)
    HD = empty('Head', (0, 0, 0), (FL('HX', -7), FL('HY', 10), FL('HZ', 6)))
    lift = lambda ax: .42*np.minimum(ax, 3)**1.55*.62-.20*np.maximum(ax-1.9, 0)**1.6
    def body(p):
        x = np.abs(p[..., 0]); y, z = p[..., 1], p[..., 2]; le = -1.05+.62*x**1.25*.9; te = 1.35-.38*np.sin(np.clip(x/2.7, 0, 1)*pi)-.10*x+.25*smooth(x, 2.0, 2.8); c_ = np.maximum(te-le, .04); u = np.clip((y-le)/c_, 0, 1); th = (.44*np.exp(-(x/.85)**2)+.11*(1-x/3.05)+.012)*(np.sqrt(np.clip(u, 0, 1))*(1-u)*2.2+.03)
        zc = lift(x)+.09*np.sin(y*3.2+x*2)*smooth(x, .8, 2.6); d = np.abs(z-zc)-th; d = np.maximum(d, np.maximum(le-y, y-te)*.6); d = np.maximum(d, (x-3.0)*.7)
        d = su(d, ell(p, (0, .05, .05), (.62, 1.15, .40)), .25); m = p.copy(); m[..., 0] = x; d = su(d, ell(m, (.62, -.92, .02), (.20, .24, .17)), .12); d = su(d, path(m, [((.60, -.98, .0), .17), ((.70, -1.35, -.10), .12), ((.62, -1.72, -.34), .075), ((.44, -1.92, -.58), .02)], .06), .12)
        d = sd(d, ell(p, (0, -1.18, -.02), (.50, .62, .20)), .06)
        for i in range(5): d = sd(d, box(m, (.40, -.35+.17*i, -.42), (.17, .022, .14), .02, rot('Z', 14)), .02)
        return d+fnoise(p, 3.2, 4, 3)*.018
    sculpt('Ray', body, (-3.1, -2.05, -1.0), (3.1, 1.7, 2.3), .021, 'hide', HD); sculpt('Throat', lambda p: ell(p, (0, -.66, -.02), (.42, .16, .15)), (-.5, -.9, -.3), (.5, -.4, .3), .02, 'throat', HD)
    rk = []
    for i in range(23): x = -.44+.04*i; h = .185*np.sqrt(max(0, 1-(x/.50)**2)); rk.append(([(x, -1.02, -.02+h), (x, -.96, -.02), (x, -1.02, -.02-h)], [.013, .009, .013]))
    tubes('Rakers', rk, 'rake', HD, 6); tl = spline([(0, 1.1, .1, .16), (.2, 2.4, .35, .08), (-.5, 4.2, .9, .045), (.5, 6.3, 1.7, .012)], 90); tube('Tail', tl[:, :3], tl[:, 3], 'hide', HD, 16)
    for s_ in (-1, 1):
        for i, (dx, dy, dz, r) in enumerate(((.70, -1.0, .13, .050), (.79, -.84, .15, .036), (.84, -.68, .17, .026))): o = sculpt('REye', lambda p: ell(p, (0, 0, 0), (r, r, r)), (-r*1.2,)*3, (r*1.2,)*3, r/7, 'reye', HD); o.location = (s_*dx, dy-.02, dz)
    a_ = np.linspace(0, 2*pi, 8, endpoint=False); ov = [(cos(a)*sin(b), sin(a)*sin(b), cos(b)) for b in (.6, 1.3, 2.0, 2.7) for a in a_]; of = npa([(i*8+j, i*8+(j+1) % 8, (i+1)*8+(j+1) % 8, (i+1)*8+j) for i in range(3) for j in range(8)]); X = []; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); ro = bpy.data.objects['Ray'].evaluated_get(dg)
    for s_ in (-1, 1):                                             # rows of lights under the wings
        for r in range(4):
            for i in range(30):
                x = .55+.078*i; y = -.62+.62*x**1.25*.9+.16+.27*r+.02*sin(i*.9+r); ok, p, n_, _ = ro.ray_cast(V((s_*x, y, -2)), V((0, 0, 1)))
                if ok: s = q.uniform(.008, .017)*(1.5 if (i+r) % 5 == 0 else 1); X.append(np.column_stack([np.eye(3)*s, npa(p)]))
    stamp('Lights', ov, of, npa(X), 'spot', HD); return 12.0, (0, 50, FL('MZ', 17)), (0, 0, 0)
def roc():
    k = pbr('bone', (.62, .55, .42), .5, 0, .45, coat=.1); a, b = k.noise(1.6, 9, rough=.68), k.noise(9, 8, rough=.74); c = k.mix(k.ramp(a, .36, .66), (.70, .62, .48), (.36, .27, .17)); c = k.mix(k.math('MULTIPLY', k.ramp(b, .56, .66), .7), c, (.12, .08, .05)); c = k.mix(cavity(k, .12, .35, .95), c, (.03, .015, .008)); k.l(c, k.b.inputs['Base Color'])
    vo = k.n('TexVoronoi', feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value = 2.6; nn = k.n('VectorMath', operation='ADD'); nt = k.n('TexNoise'); nt.inputs['Scale'].default_value = 3; k.l(k.coord(), nt.inputs['Vector']); k.l(k.co, nn.inputs[0]); k.l(nt.outputs['Color'], nn.inputs[1]); k.l(nn.outputs[0], vo.inputs['Vector']); k.l(k.bump(k.ramp(vo.outputs['Distance'], 0, .02), .7, .03, k.bump(b, .5, .04)), k.b.inputs['Normal'])
    k = pbr('feather', (.012, .011, .013), .42, 0, .5, coat=.2); g_ = k.n('NewGeometry'); c = k.mix(k.math('MULTIPLY', k.ramp(g_.outputs['Random Per Island'], .1, 1.), 1.), (.008, .008, .011), (.060, .046, .042)); k.l(k.mix(k.math('MULTIPLY', k.edge(.012), .5), c, (.25, .16, .10)), k.b.inputs['Base Color']); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (30, 30, 30); k.l(k.coord(), mp.inputs[0]); k.l(k.bump(k.noise(1, 5, mp.outputs[0], .7), .4, .01), k.b.inputs['Normal'])
    emit('beye', (1., .30, .04), 7.); pbr('gum', (.05, .012, .01), .4, 0, .5, coat=.5); pbr('maw_', (.010, .003, .002), 1., 0, 0)
    emit('beye', (1., .22, .02), 9.)
    HD = empty('Bird', (0, 0, 0), (FL('HX', 6), FL('HY', 6), 0)); SK = empty('SkullE', (0, -1.25, .28), (FL('SX', 22), 0, FL('SZ', 20)), HD); SK.scale = (FL('SS', 1.45),)*3
    def skull(p):
        m = p.copy(); m[..., 0] = np.abs(p[..., 0]); d = ell(m, (0, .25, .12), (.40, .52, .36)); d = su(d, ell(m, (0, -.25, .06), (.27, .42, .24)), .12); bk = path(m, [((0, -.45, .10), .21), ((0, -.95, .11), .165), ((0, -1.32, .02), .115), ((0, -1.50, -.20), .055), ((0, -1.50, -.40), .008)], .06); d = su(d, bk, .08)
        d = su(d, path(m, [((.10, -.62, .24), .05), ((.26, -.22, .30), .085), ((.42, .10, .26), .08), ((.52, .45, .30), .05), ((.60, .85, .44), .006)], .05), .06); d = su(d, path(m, [((.20, -.55, -.06), .05), ((.34, -.05, -.10), .06), ((.40, .30, -.06), .07)], .04), .05)
        for i in range(4): d = su(d, path(m, [((.10*i*.5, .30+.12*i, .42), .07), ((.10+.17*i, .72+.05*i, .78-.10*i), .045), ((.16+.24*i, 1.25, 1.02-.18*i), .004)], .04), .05)
        d = sd(d, ell(m, (.33, -.03, .10), (.15, .17, .13)), .04); d = sd(d, ell(m, (.13, -.86, .16), (.05, .13, .045)), .03); d = np.maximum(d, -(m[..., 2]+.13+.10*np.clip(-m[..., 1]-1.1, 0, 1)*3)) if False else d; d = sd(d, box(m, (0, -.55, -.22), (.17, .75, .12), .05), .05); return d+fnoise(p, 5, 4, 4)*.020+np.abs(fnoise(p, 13, 9, 2))*.010
    def jaw(p): m = p.copy(); m[..., 0] = np.abs(p[..., 0]); d = path(m, [((.34, .22, -.16), .08), ((.25, -.35, -.42), .075), ((.10, -.95, -.66), .07), ((0, -1.22, -.72), .05)], .05); d = su(d, box(m, (0, -.75, -.60), (.09, .42, .035), .03, rot('X', 24)), .06); return d+fnoise(p, 5, 14, 3)*.015
    sculpt('Skull', skull, (-1.05, -1.65, -.6), (1.05, 1.4, 1.2), .0125, 'bone', SK); sculpt('Jaw', jaw, (-.5, -1.4, -.9), (.5, .4, .1), .0125, 'bone', SK); sculpt('Gullet', lambda p: ell(p, (0, .34, -.20), (.27, .16, .24)), (-.3, .1, -.5), (.3, .6, .1), .02, 'maw_', SK)
    for s_ in (-1, 1):
        o = sculpt('Socket', lambda p: ell(p, (0, 0, 0), (.125, .150, .112)), (-.18,)*3, (.18,)*3, .012, 'maw_', SK); o.location = (s_*.315, -.02, .10)
        o = sculpt('BEye', lambda p: ell(p, (0, 0, 0), (.030, .030, .030)), (-.05,)*3, (.05,)*3, .005, 'beye', SK); o.location = (s_*.405, -.135, .115)
    fv = [(-.5, 0, 0), (0, 0, .05), (.5, 0, 0), (-.62, .5, .03), (0, .5, .10), (.62, .5, .03), (-.45, .85, .02), (0, .88, .07), (.45, .85, .02), (0, 1.0, .0)]; ff = npa([(0, 1, 4), (0, 4, 3), (1, 2, 5), (1, 5, 4), (3, 4, 7), (3, 7, 6), (4, 5, 8), (4, 8, 7), (6, 7, 9), (7, 8, 9)]); X = []
    def fea(p, d, up, ln, w): d = npa(d)/np.linalg.norm(d); x = np.cross(d, up); x = x/np.linalg.norm(x); n_ = np.cross(x, d); X.append(np.column_stack([x*w, d*ln, n_*w, p]))
    f12 = np.linspace(0, 1, 60)
    for s_ in (-1, 1):                                             # arm bones and four rows of feathers
        B_ = spline([(s_*.45, .1, .0), (s_*1.15, .25, .62), (s_*1.95, -.15, .80), (s_*2.55, .05, .62)], 60); tube('ArmB', B_, .16*(1-.75*f12)+.02, 'feather', HD, 14)
        for row, (n_, ln, w, back) in enumerate(((22, 2.2, .17, .02), (30, 1.25, .13, .0), (38, .72, .10, -.03), (46, .40, .075, -.06))):
            for i in range(n_):
                t = (i+.5)/n_; p = B_[min(59, int(t*59))]; fan = -1.35+1.62*t**1.2; dr = npa((s_*sin(max(0, .15+1.15*t**1.6)), .32+.10*row, -cos(.15+1.15*t**1.6)*.95)); L_ = ln*(.62+.55*t)*q.uniform(.92, 1.08); fea(p+npa((0, back-.02*row, .02*row)), dr+npa([q.gauss(0, .03) for _ in range(3)]), (0, -1, .15), L_, w*q.uniform(.9, 1.1))
    for _ in range(900):                                           # ruff and breast
        a = q.uniform(0, 2*pi); y = q.uniform(-.75, 1.5); r = .34+.36*smooth(y, -.8, .6)-.25*smooth(y, .8, 1.6); p = npa((r*cos(a), y, r*.85*sin(a)+.02)); fea(p, (cos(a)*.42, .9, sin(a)*.42-.12), (cos(a), -.4, sin(a)), q.uniform(.24, .46), q.uniform(.06, .10))
    sculpt('Trunk', lambda p: ell(p, (0, .35, .02), (.60, 1.25, .52)), (-.8, -1., -.7), (.8, 1.8, .7), .04, 'feather', HD)
    for i in range(13): a = (i-6)*.13; fea(npa((.05*(i-6), 1.35, .0)), (sin(a), 1., -.10), (0, -.2, 1), 1.7, .16)
    stamp('Feathers', fv, ff, npa(X), 'feather', HD)
    for s_ in (-1, 1):                                             # talons reaching down
        c0 = npa((s_*.36, -.25, -.45)); w_ = npa((s_*.50, -.95, -1.02)); C = spline([(*c0, .15), (*(c0*.5+w_*.5+npa((0, .22, -.05))), .10), (*w_, .085)], 30); tube('Shin', C[:, :3], C[:, 3], 'bone', HD, 14); it = []
        for an in (-42, 0, 42, 180): e = npa((sin(D(an)), -cos(D(an)), 0)); Z = spline([(*w_, .075), (*(w_+e*.24+npa((0, 0, .05))), .058), (*(w_+e*.42+npa((0, 0, -.10))), .040), (*(w_+e*.40+npa((0, 0, -.34))), .003)], 26); it.append((Z[:, :3], Z[:, 3]))
        tubes('Talon', it, 'bone', HD, 12)
    return 12.0, (0, 52, FL('MZ', 19)), (0, 0, 0)
SC, LOC, ROT = dict(wyrm=wyrm, maw=maw, ray=ray, roc=roc)[KIND](); SC *= FL('MS', 1); LOC = (FL('MX', LOC[0]), FL('MY', LOC[1]), LOC[2])
MO = empty('Monster', LOC, ROT); MO.scale = (SC,)*3
for o in set(bpy.data.objects)-OLD-{MO}:
    if o.parent is None: o.parent = MO
for n_ in set(M)-OLDM:
    for x in M[n_].node_tree.nodes:                                # bump, soot and wear are in world units: grow them with the body
        if x.type in ('BUMP', 'AMBIENT_OCCLUSION'): x.inputs['Distance'].default_value *= SC
        if x.type == 'BEVEL': x.inputs['Radius'].default_value *= SC
bpy.context.view_layer.update()
# ---------------------------------------------------------------- canyon
TH = dict(wyrm=((.055, .062, .072), (.13, .145, .16), None), ray=((.012, .013, .018), (.045, .05, .062), None), roc=((.30, .105, .045), (.46, .20, .095), None), maw=((.13, .23, .28), (.40, .56, .62), (.80, .88, .92)))[KIND]
stone('rock', TH[0], TH[1], .16, TH[2], bump=.9, lo=.15); 
for x in M['rock'].node_tree.nodes:
    if x.type == 'BUMP': x.inputs['Distance'].default_value = min(x.inputs['Distance'].default_value, 2.2)
def wall(s_):
    ny, nz = 620, 420; y = np.linspace(-14, 210, ny)**1.0; z = np.linspace(-46, 78, nz); Y, Z = np.meshgrid(y, z, indexing='ij'); P0 = np.stack([np.full_like(Y, s_*20.), Y, Z], -1).astype('f4')
    w = FL('CW', 25)+7*np.sin(Y*.045+(0 if s_ < 0 else 1.7))+.10*np.maximum(Z, 0)-.0*Z; nn = fnoise(P0*npa([1, 1, .28], 'f4'), .055, 3+s_, 5); st = fnoise(P0*npa([.25, .25, 1.6], 'f4'), .10, 9, 3); rg = 1-np.abs(fnoise(P0*npa([1, 1, .22], 'f4'), .11, 21+s_, 4)); w = w-nn*9-rg*4.5+np.round(st*5)/5*2.6-np.abs(fnoise(P0, .5, 5, 3))*1.3
    top = 46+16*fnoise(P0*npa([0, 1, 0], 'f4'), .05, 31+s_, 3); w = w+np.maximum(Z-top, 0)*2.4; X_ = s_*(lambda a: 9.5+np.log1p(np.exp((a-9.5)*.6))/.6+rg*1.6+nn*1.2)(w); v = np.stack([X_, Y, Z], -1).reshape(-1, 3); i, j = np.meshgrid(np.arange(ny-1), np.arange(nz-1), indexing='ij'); f = np.stack([i*nz+j, (i+1)*nz+j, (i+1)*nz+j+1, i*nz+j+1], -1).reshape(-1, 4); mesh('Wall', v, f if s_ < 0 else f[:, ::-1], 'rock')
wall(-1); wall(1)
k = pbr('river', tuple(x*.35 for x in TH[0]), .10, 0, .6); k.l(k.bump(k.noise(.35, 6), .5, .6), k.b.inputs['Normal']); mesh('River', [(-300, -20, -40), (300, -20, -40), (300, 900, -40), (-300, 900, -40)], [(0, 1, 2, 3)], 'river', None, False)
def chunk(p, r, sd_): h = rnd(sd_); f = lambda p_: (lambda d: d+fnoise(p_, 1.6, sd_, 3)*.16)(box(p_, (0, 0, 0), (.62, .5, .55), .05, rot('Z', h.uniform(0, 90))@rot('X', h.uniform(0, 90)))); o = sculpt('Chunk', f, (-1.1,)*3, (1.1,)*3, .05, 'rock', smooth=False); o.location = p; o.scale = (r,)*3; o.rotation_euler = [h.uniform(0, 6) for _ in range(3)]
h = rnd(int(FL('CSEED', 5)))
for i in range(int(FL('NC', 34))):                                 # what it tears off the walls
    s_ = h.choice((-1, 1)); y = h.uniform(14, 62); chunk((s_*h.uniform(.45, .95)*(7+y*.26), y, h.uniform(-14, 26)), h.uniform(.4, 1.0)*(1+y*.03), 100+i % 9)
# ---------------------------------------------------------------- light
def sun(n, d, e, c, a=3): l = bpy.data.lights.new(n, 'SUN'); l.energy = e; l.color = c; l.angle = D(a); o = link(n, l); o.rotation_euler = V(d).to_track_quat('-Z', 'Y').to_euler(); return o
LT = dict(wyrm=dict(sky=(.20, .27, .36), top=(.42, .52, .66), e=.55, back=(3.6, (.72, .86, 1.)), side=(1.5, (.62, .74, .95)), key=(620, (.86, .93, 1.)), rim=(1500, (.55, .78, 1.))),
          ray=dict(sky=(.03, .045, .10), top=(.10, .10, .26), e=.75, back=(2.2, (.45, .42, 1.)), side=(1.1, (.25, .55, 1.)), key=(520, (.75, .85, 1.)), rim=(1700, (.35, .65, 1.))),
          roc=dict(sky=(.30, .13, .07), top=(.52, .28, .17), e=.55, back=(4.6, (1., .52, .22)), side=(1.7, (1., .62, .38)), key=(560, (1., .86, .72)), rim=(1700, (1., .55, .22))),
          maw=dict(sky=(.30, .46, .50), top=(.62, .76, .80), e=.55, back=(3.4, (.80, 1., .96)), side=(1.4, (.75, .95, 1.)), key=(520, (.90, .97, 1.)), rim=(1500, (.70, 1., .95))))[KIND]
world(LT['sky'], LT['e']*FL('WE', 1), LT['top']); sun('Back', (.25, -.75, -.62), LT['back'][0]*FL('BK', 1), LT['back'][1], 6); sun('Side', (-.80, .62, -.22), LT['side'][0]*FL('SD', 2.4), LT['side'][1], 12)
ML = {'wyrm': (.80, .92, 1.), 'ray': (.62, .80, 1.), 'roc': (1., .82, .62), 'maw': (.92, 1., 1.)}[KIND]; mp_ = npa(LOC)+npa((0, -4, 2)); lamp('MKey', mp_+npa((FL('MKX', 17), -26, 20)), mp_, 7., 52000*FL('MK', dict(wyrm=.85, ray=.9, roc=.50, maw=.42)[KIND]), ML); lamp('MFill', mp_+npa((-13, -24, -16)), mp_, 9., 11000*FL('MF', 1), LT['rim'][1])
VC = npa((FL('VX', .3)-.8, 0, FL('VZ', -10.6)+2.)); _l = lamp; lamp = lambda n, l, a, *k: _l(n, npa(l)+VC-npa((0, 0, 2.)), a, *k); lamp('Key', (5.5, -9.5, 7.5), VC, 3.0, LT['key'][0]*FL('KEY', 1.5), LT['key'][1]); lamp('RimL', (-6, 6.5, 6), VC, 2., LT['rim'][0]*FL('RIM', 1.8), LT['rim'][1]); lamp('RimR', (6.5, 6, 1), VC, 2., LT['rim'][0]*.8*FL('RIM', 1.8), LT['rim'][1]); lamp('Low', (-3, -8, -6), VC, 4., 130*FL('LOW', 1), LT['rim'][1])
c = camera((FL('CX', 1.2), FL('CY', -15.5), FL('CZ', -9.5)), (FL('AX', .2), 20, FL('AZ', 4.5)), 30, FL('ROLL', -5), None); c.data.sensor_height = 36; c.data.lens = FL('LENS', 28)
S.view_layers[0].use_pass_z = True
_s = shoot
def go():
    r = S.render; src_ = _k[_k.index('def shoot('):_k.index('# ------------------------------------------------------------ bodies')].replace('1440, 2160', '1080, 1920').replace('r.threads = 13', "r.threads = int(FL('TH', 11))"); exec(src_, globals()); shoot(bounces=4, z=True)
go()
