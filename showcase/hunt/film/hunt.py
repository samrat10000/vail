"""THE HUNT, shot frames. shot.sh N SCALE SAMPLES. Veil's chest and the dragon's head are placed in world units; Veil is 5.6 tall. The chase runs towards -Y. River z = -45. CPU only."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1]); SOC = R_.parent; q_ = os.environ.get; N_ = int(q_('SHOT', 1))
FIG = SOC/'figure/scene.py'; _av = list(sys.argv); sys.argv[-1] = '38'; sys.path.insert(0, str(FIG.parent)); F = dict(__name__='fig', __file__=str(FIG)); exec(compile(FIG.read_text(encoding='utf8').split('\nbpy.context.preferences.edit.keyframe')[0], 'figure', 'exec'), F); F['statue_materials'](); sys.argv = _av
_k = (R_/'kit.py').read_text(encoding='utf8').replace('bpy.ops.wm.read_factory_settings(use_empty=True); S = ', 'S = '); exec(compile(_k, 'kit', 'exec'))
FL = lambda n, d: float(q_(n, d)); npa = lambda *a: np.array(*a, dtype='f8'); q = rnd(4); unit = lambda v: npa(v)/np.linalg.norm(v)
def smooth(x, a, b): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
Y_ = 180                                                            # yaw that turns Veil towards the dragon
# v = chest, rot = (lean towards the nose, roll, yaw), L/R = arm (pitch, spread), legs = (left, right) swing. h = head, f = where it looks, ds = size, jaw = opening, body = from the neck backwards
SHOTS = {
 1: dict(v=(0, 0, 0), rot=(50, -10, 8), L=(-46, 34), R=(-40, 38), legs=(24, 6), head=-34, cam=(1.0, -8.4, 2.2), at=(.9, 10, 6.2), lens=25, roll=-7, h=(1, 62, 21), f=(-.04, -1, -.24), ds=25, jaw=6, mk=.24, mf=.30, eye=26, body=((3, 90, 30), (14, 125, 34), (2, 165, 26), (-12, 220, 30), (0, 290, 34))),
 2: dict(v=(-2.5, -5, 11), rot=(56, -12, 10), L=(176, -14), R=(-42, 36), legs=(26, 4), head=-30, cam=(2.5, -14, 27), at=(-.6, 13, -22), lens=22, roll=9, h=(-2, 27, -25), f=(.06, -.62, .78), ds=20, jaw=40, mk=.9, eye=16, body=((-3, 38, -40), (4, 58, -36), (17, 84, -30), (6, 118, -30), (-16, 150, -30), (-4, 200, -28), (12, 260, -26))),
 3: dict(v=(12.5, 0, -1), rot=(40, 30, -6), L=(150, 18), R=(-48, 36), legs=(28, 2), head=-24, cam=(4.5, -13, -6.5), at=(14.5, 14, 4), lens=21, roll=24, h=(6, 38, 13), f=(.16, -1, -.20), ds=20, jaw=32, mk=.95, eye=16, body=((2, 62, 17), (-10, 92, 14), (0, 130, 4), (14, 180, 10), (0, 250, 10)), claw=1),
 4: dict(v=(1.5, -2, -10), rot=(30, 14, 172), L=(150, 16), R=(-30, 36), legs=(26, 4), head=-22, h=(0, 33, -1), f=(0, -1, .02), ds=22, jaw=40, mouth=1, lens=19, roll=6, mk=0, eye=6, body=((0, 60, 2), (10, 95, 8), (0, 140, 6), (0, 200, 6))),
 5: dict(v=(-2.2, -1, -39), rot=(52, -14, 9), L=(174, -14), R=(-44, 40), legs=(26, 4), head=-32, cam=(2.6, -13.5, -42.4), at=(.4, 14, -29), lens=24, roll=-9, h=(5, 46, -19), f=(.05, -1, -.14), ds=20, jaw=44, mk=.95, eye=18, skim=1, body=((8, 74, -14), (20, 108, -14), (6, 150, -22), (-10, 210, -22), (0, 280, -20))),
 6: dict(v=(0, 0, 0), rot=(4, 0, Y_), L=(8, 26), R=(4, 28), legs=(7, 3), head=-14, cam=(0, -17, -4), at=(0, 24, 15), lens=25, roll=0, h=(0, 44, 23), f=(0, -1, -.36), ds=29, jaw=13, mk=.80, eye=22, body=((0, 78, 40), (-26, 98, 62), (-10, 124, 92), (30, 134, 82), (36, 156, 46), (0, 196, 36))),
 7: dict(v=(0, 0, 0), rot=(2, 0, Y_), L=(34, 20), R=(6, 20), legs=(6, 4), head=-14, macro=1, lens=62, roll=-10, h=(-15, 40, 6), f=(-.1, -1, -.12), ds=24, jaw=16, mk=.55, eye=20, body=((-14, 72, 14), (10, 110, 20), (0, 160, 20), (0, 220, 20))),
 8: dict(v=(-5.2, -1, -1.5), rot=(-22, 10, Y_-14), L=(98, 20), R=(80, 30), legs=(-26, 22), head=-6, cam=(-7.5, -10.5, -7.0), at=(3.0, 15, 6.5), lens=23, roll=-16, h=(15, 38, 13), f=(-.18, -1, -.16), ds=21, jaw=13, mk=1., eye=18, chain='catch', body=((19, 68, 22), (34, 90, 40), (20, 118, 60), (-14, 140, 52), (-20, 190, 30))),
 9: dict(v=(-4.5, -3, 9), rot=(-30, -16, Y_+20), L=(150, 16), R=(128, 20), legs=(-34, 24), head=8, cam=(4, -15, -9), at=(1.5, 14, 36), lens=22, roll=12, h=(9, 26, 51), f=(-.30, -.60, -.75), ds=17, jaw=38, mk=1.3, eye=16, body=((13, 38, 68), (2, 58, 84), (-22, 62, 76), (-30, 74, 52), (-8, 92, 42), (20, 110, 60), (30, 140, 90)), chain='pull', claw=2),
 10: dict(v=(-6, -14, 1), rot=(66, 8, 20), L=(170, 6), R=(-50, 40), legs=(30, 0), head=-30, cam=(5, -42, -39.5), at=(-.5, 10, -19), lens=25, roll=-6, h=(4, 12, -31), f=(-.12, -.80, -.42), ds=20, jaw=20, mk=1.2, eye=8, body=((4, 34, -20), (10, 50, 4), (-4, 74, 26), (-24, 100, 16), (-10, 140, -10), (10, 190, -20)), splash=1, chain='pull'),
 11: dict(v=(0, 0, -20), rot=(0, 0, 14), L=(-6, 14), R=(8, 18), legs=(7, 9), head=-4, cam=(5.5, -36, -36), at=(-.6, 4, -26.5), lens=27, roll=-4, h=(0, 9, -39), f=(-.10, -1, .05), ds=19, jaw=6, mk=.75, eye=9, body=((4, 36, -37), (22, 58, -38), (14, 90, -38), (-14, 120, -38), (0, 170, -38)), stand=1, chain='stand', town=1),
}
# 12 and 13: the cover, he drags the chained dragon towards us
SHOTS[12] = dict(v=(0, 0, -3.4), rot=(16, 0, 6), L=(-46, 40), R=(-46, 40), legs=(24, -22), head=-8, cam=(.8, -10.2, -5.2), at=(0, 12, 2.2), lens=25, roll=-3, h=(1.0, 30, 6.5), f=(-.06, -1, -.22), ds=21, jaw=7, mk=1., eye=18, chain='catch', sg=.25, csz=.62, body=((3, 58, 16), (20, 84, 32), (10, 112, 54), (-16, 134, 50), (-24, 180, 30)))
SHOTS[13] = dict(SHOTS[12], v=(-1.6, 0, -3.6), rot=(10, 0, 150), L=(112, 16), R=(84, 26), legs=(-24, 26), head=-14, h=(5, 32, 7.5), f=(-.20, -1, -.24), roll=-8, jaw=9)
SHOTS[2].update(v=(-2.2, -5.5, 12.2), vk=2.1)
SHOTS[4].update(v=(1.2, 5, -9.0), vk=4.)
SHOTS[7].update(h=(-15, 40, .5))
SHOTS[8].update(v=(-5.4, .5, -.6), h=(16.5, 41, 14), rot=(-22, 10, Y_-22), vk=1.7)
SHOTS[10].update(v=(-5.2, -10, -4), vk=1.4)
SHOTS[11].update(lens=33, at=(-.8, 4, -27.5), vk=1.7)
SH = dict(SHOTS[N_], **__import__('json').loads(os.environ.get('OV', '{}')))
def screenplace():                                                      # cover: Veil by his place in the picture (right, up, distance) and turned against the lens
    import numpy as _n; from mathutils import Matrix as _M, Vector as _V, Euler as _E; from math import radians as _r
    _u = lambda x: x/_n.linalg.norm(x); _p, _a = _n.array(SH['cam'], float), _n.array(SH['at'], float); _d = _u(_a-_p); _s = _u(_n.cross(_d, (0, 0, 1))); _w = _n.cross(_s, _d); _c, _k = _n.cos(_r(SH['roll'])), _n.sin(_r(SH['roll'])); _s, _w = _s*_c+_w*_k, _w*_c-_s*_k
    _v = _p+_d*SH['scr'][2]+_s*SH['scr'][0]+_w*SH['scr'][1]; _f = _u(_p-_v); _x = _u(_n.cross(-_f, _w)); _z = _n.cross(-_f, _x)*-1; _z = _n.cross(_x, -_f)
    _R = _M((_V(_x), _V(-_f), _V(_z))).transposed()@_E([_r(t) for t in SH['rot']]).to_matrix(); SH['rot'] = tuple(float(_n.degrees(t)) for t in _R.to_euler()); SH['v'] = tuple(float(t) for t in _v)
if 'scr' in SH: screenplace()
# ---------------------------------------------------------------- Veil
F['SHOTS'][38] = dict(name='hunt', cam=dict(pos=(0, 25, 4), pitch=0, yaw=0, roll=0, fov=17), yaw=0, z=.66, wind=.3 if N_ in (6, 7, 11) else 1.7, core=1.0, pose=dict(L=SH['L'], R=SH['R'], legs=(9, 12), head=SH['head'], lean=0, twist=(0, 0, SH.get('tw', 0))), res=(1080, 1920), T=17.6, moon=(24, 28, 5), power=(), rise=0)
cfg = dict(F['SHOTS'][38], n=38, s=0, T=17.6); VV = F['Veil'](cfg); VV.update(cfg); VV.flutter(cfg); VV.power(cfg); J = VV.J
J['Leg_L'].rotation_quaternion = Euler((D(SH['legs'][0]), D(8), 0)).to_quaternion(); J['Leg_R'].rotation_quaternion = Euler((D(SH['legs'][1]), D(-9), 0)).to_quaternion()
RV = Euler([D(a) for a in SH['rot']]).to_matrix(); VV.rig.rotation_euler = RV.to_euler()
def putveil(p): VV.rig.location = V(p)-RV@V((0, 0, 2.9)); bpy.context.view_layer.update()
putveil(SH['v']); VEIL = [o for o in bpy.data.objects if o.type == 'MESH' and not o.hide_render]
def wrist(n):
    o = [c for c in J[n].children_recursive if c.type == 'MESH' and not c.hide_render]; p = [o_.matrix_world@V(c) for o_ in o for c in o_.bound_box]; ax = (J[n].matrix_world.to_3x3()@V((0, 0, -1))).normalized(); o0 = J[n].matrix_world.translation; k = max((x-o0).dot(ax) for x in p); c = sum((x for x in p), V())/len(p); c = c-ax*(c-o0).dot(ax); return np.array(c+ax*k), np.array(ax)
OLD, OLDM = set(bpy.data.objects), set(M)
# ---------------------------------------------------------------- the dragon
DS = SH['ds']; hp, fw_ = npa(SH['h']), unit(SH['f']); up0 = npa((0, 0, 1)) if abs(fw_[2]) < .95 else npa((0, 1, 0)); rt = unit(np.cross(fw_, up0)); upv_ = np.cross(rt, fw_)
nk = hp-fw_*.30*DS+upv_*.10*DS; Bd = [npa(p) for p in SH['body']]; pts = ([nk+fw_*.16*DS-upv_*.03*DS, nk]+Bd)[::-1]; LN = np.r_[0, np.cumsum([np.linalg.norm(b-a) for a, b in zip(pts, pts[1:])])]; LN = (LN[-1]-LN)/DS
rd_ = lambda l: float(np.interp(l, [0, .5, 1.6, 3.5, 6.5, 10, 14], [.24, .27, .38, .42, .36, .22, .05]))
if N_ == 9: LN = np.where(LN > 4, 4+(LN-4)*10/(LN.max()-4), LN)
PB = [tuple(np.round(p/DS, 4))+(rd_(l),) for p, l in zip(pts, LN)]
def wetm():
    k = pbr('mouth', (.20, .012, .010), .34, 0, .5, coat=.06, sub=.05); k.b.inputs['Roughness'].default_value = .62; k.b.inputs['Specular IOR Level'].default_value = .18; c = k.mix(k.ramp(k.noise(5, 7, rough=.7), .35, .66), (.26, .018, .014), (.07, .004, .006)); k.l(c, k.b.inputs['Base Color']); vo = k.n('TexVoronoi'); vo.inputs['Scale'].default_value = 34; k.l(k.coord(), vo.inputs['Vector']); k.l(k.bump(vo.outputs['Distance'], .5, .004, k.bump(k.noise(24, 6), .5, .006)), k.b.inputs['Normal'])
def dragon():
    G = globals(); t = (R_/'dragon.py').read_text(encoding='utf8'); t = t[t.index('# ---- materials'):t.index('# ---- moon, wall')]; L = t.split('\n')
    def line(a, b): i = next(i for i, l in enumerate(L) if l.startswith(a)); L[i] = b
    line('P = [(1.42', 'P = %r' % (PB,)); hx = -rt if False else rt
    G['HM_'] = Matrix.Translation(V(hp/DS))@Matrix((V(rt), V(fw_), V(upv_))).transposed().to_4x4()@Matrix.Scale(.62, 4); line("fw = V((", 'HD.matrix_world = HM_')
    L[:] = [l for l in L if not l.startswith("leg('Leg")]; t = '\n'.join(L)
    for a, b in (("(.42, .012, .010)", "(.05, .09, .14)"), ("(.50, .016, .010), (.16, .004, .006)", "(.080, .108, .138), (.012, .019, .030)"), ("(1., .62, .10), (.75, .04, .005)", "(.75, .96, 1.), (.06, .42, .95)"), ("D(-27)", "D(%f)" % -SH['jaw']), ("(.20, .010, .002)", "(.01, .10, .55)"), ("(.004, .001, .001)", "(.001, .004, .010)"), ("default_value = 2.6; pbr('pupil'", "default_value = %f; pbr('pupil'" % SH['eye']), ("(.115, .125, .115)), (-.2, -.2, -.2), (.2, .2, .2)", "(.150, .150, .145)), (-.2, -.2, -.2), (.2, .2, .2)"), ("pbr('mouth', (.16, .010, .008), .3, 0, .6, coat=.5)", "wetm()"), ("f_ = np.linspace(0, 1, 24); tongue", "f_ = np.linspace(0, 1, 90); tongue"), ("'mouth', HD, 14)", "'mouth', HD, 44)"), ("(tongue, .13*(1-f_**3)+.004)", "(tongue, .105*(1-f_**3)+.004)"), ("(sg*.435, .47, .265)", "(sg*.445, .50, .285)"),
                 ("(sg*.75, 1.75, .02, .034), (sg*1.15, 1.45, .35, .028), (sg*1.45, .75, .25, .022), (sg*1.95, .45, -.30, .016), (sg*2.35, .85, -.70, .010), (sg*2.75, .70, -.55, .002)", "(sg*.62, 1.62, -.16, .026), (sg*1.05, 1.15, -.42, .021), (sg*1.40, .35, -.40, .017), (sg*1.85, -.55, .05, .013), (sg*2.45, -1.40, -.05, .008), (sg*2.90, -2.4, .45, .002)")):
        assert a in t, a; t = t.replace(a, b)
    exec(compile(t, 'dragon', 'exec'), G)
    for o_ in bpy.data.objects:
        if o_.name.startswith('Eye'): sg = 1 if o_.location.x > 0 else -1; o_.rotation_euler = (0, 0, sg*D(58))
    if SH.get('claw'):                                              # two forelegs reaching
        T3 = lambda v: npa(v)/DS
        for sg in (-1, 1):
            x = L_-(1.55 if SH['claw'] == 1 else 1.9); c, t_, u, sd_ = G['at'](x); b = c-u*.1; o_ = sd_*sg; e = b+o_*.75+t_*.10-u*.25; w_ = b+o_*(.95 if SH['claw'] == 1 else .7)+t_*.75-u*(.25 if SH['claw'] == 1 else .6); leg('Leg%d' % sg, x, tuple(o_*.8-u*.3), (tuple(e), tuple(w_)), .17)
dragon(); MO = empty('Monster'); MO.scale = (DS,)*3
for o in set(bpy.data.objects)-OLD-{MO}:
    if o.parent is None: o.parent = MO
DRAG = [o for o in set(bpy.data.objects)-OLD if o.type == 'MESH']
for n_ in set(M)-OLDM:
    for x in M[n_].node_tree.nodes:
        if x.type in ('BUMP', 'AMBIENT_OCCLUSION'): x.inputs['Distance'].default_value *= DS
        if x.type == 'BEVEL': x.inputs['Radius'].default_value *= DS
bpy.context.view_layer.update(); HW = MO.matrix_world@HD.matrix_local if HD.parent == MO else HD.matrix_world; hl = lambda p: np.array(HW@V(p))   # head space to world
# ---------------------------------------------------------------- canyon, river
stone('rock', (.050, .057, .067), (.125, .140, .156), .16, None, bump=.9, lo=.15); stone('wet', (.022, .026, .032), (.055, .063, .072), .5, None, r=.25, bump=.8)
for x in M['rock'].node_tree.nodes:
    if x.type == 'BUMP': x.inputs['Distance'].default_value = min(x.inputs['Distance'].default_value, 1.8)
xc = lambda y: (0 if N_ == 4 else 9)*np.sin(np.maximum(y-30, 0)*.018)*np.clip((y-30)/80, 0, 1)
def wall(s_):
    ny, nz = 760, 460; u = np.linspace(-1, 1, ny); y = 20+75*u+300*np.sign(u)*np.abs(u)**3.2; y = np.where(u < 0, 20+75*u-170*np.abs(u)**3, y); z = np.linspace(-54, 92, nz); Y, Z = np.meshgrid(y, z, indexing='ij'); P0 = np.stack([np.full_like(Y, s_*20.), Y, Z], -1).astype('f4')
    w = FL('CW', 31)+6*np.sin(Y*.045+(0 if s_ < 0 else 1.7))+.10*np.maximum(Z, 0); nn = fnoise(P0*np.array([1, 1, .28], 'f4'), .055, 3+s_, 5); st = fnoise(P0*np.array([.25, .25, 1.6], 'f4'), .10, 9, 3); rg = 1-np.abs(fnoise(P0*np.array([1, 1, .22], 'f4'), .11, 21+s_, 4)); w = w-nn*10-rg*5+np.round(st*5)/5*2.8-np.abs(fnoise(P0, .5, 5, 3))*1.4-np.abs(fnoise(P0, 1.7, 8, 2))*.35
    top = 58+18*fnoise(P0*np.array([0, 1, 0], 'f4'), .05, 31+s_, 3); w = w+np.maximum(Z-top, 0)*2.6-np.clip(-36-Z, 0, 12)*.8; w = 9.5+np.log1p(np.exp(np.clip((w-9.5)*.6, -40, 40)))/.6+rg*1.6+nn*1.2; v = np.stack([s_*w+xc(Y), Y, Z], -1).reshape(-1, 3)
    i, j = np.meshgrid(np.arange(ny-1), np.arange(nz-1), indexing='ij'); f = np.stack([i*nz+j, (i+1)*nz+j, (i+1)*nz+j+1, i*nz+j+1], -1).reshape(-1, 4); return mesh('Wall', v, f if s_ < 0 else f[:, ::-1], 'rock')
wall(-1); wall(1)
k = pbr('river', (.012, .020, .028), .17, 0, .6); k.l(k.bump(k.noise(.55, 8, rough=.68), 1., 1.6), k.b.inputs['Normal']); k.l(k.mix(k.ramp(k.noise(.32, 9, rough=.72), .53, .66), (.010, .020, .030), (.30, .38, .44)), k.b.inputs['Base Color']); k.l(k.ramp(k.noise(.32, 9, rough=.72), .50, .62), k.b.inputs['Roughness'])
def river():
    n = 700; x = np.linspace(-60, 60, n); u = np.linspace(-1, 1, n); y = 15+60*u+260*np.where(u > 0, u**3, .1*u**3 if N_ == 5 else .65*u**3); X, Y = np.meshgrid(x, y, indexing='ij'); P0 = np.stack([X, Y*.6, 0*X], -1).astype('f4'); z = -45+fnoise(P0, .13, 3, 4)*1.3+np.abs(fnoise(P0, .45, 7, 3))*.55
    if SH.get('skim'): d = np.abs(X-.02*(Y)); g_ = np.clip((Y+1)/9, 0, 1)*np.exp(-np.maximum(Y, 0)/60); w0 = 1.2+.20*np.maximum(Y, 0); z = z-g_*1.6*np.exp(-(d/(w0*.8))**2)+g_*3.0*np.exp(-((d-w0-1)/(1.0+.04*np.maximum(Y, 0)))**2)*(1+.5*fnoise(P0, .6, 11, 3))
    if SH.get('splash') or SH.get('stand'): r_ = np.hypot(X-hp[0], (Y-hp[1])*.7); a_ = 5. if SH.get('splash') else 1.0; z = z+a_*np.exp(-((r_-(17 if SH.get('splash') else 15))/4)**2)*(1+.6*fnoise(P0, .3, 12, 3))
    i, j = np.meshgrid(np.arange(n-1), np.arange(n-1), indexing='ij'); mesh('River', np.stack([X, Y, z], -1).reshape(-1, 3), np.stack([i*n+j, (i+1)*n+j, (i+1)*n+j+1, i*n+j+1], -1).reshape(-1, 4), 'river')
river(); g = np.random.default_rng(6)
# water in the air: sheets that break into drops
k = pbr('drop', (.42, .52, .60), .08, 0, .8, coat=.5); k.b.inputs['Transmission Weight'].default_value = .35; k.b.inputs['Emission Color'].default_value = (.35, .55, .8, 1); k.b.inputs['Emission Strength'].default_value = .03
ico = [(0, 0, 1), (.894, 0, .447), (.276, .851, .447), (-.724, .526, .447), (-.724, -.526, .447), (.276, -.851, .447), (.724, .526, -.447), (-.276, .851, -.447), (-.894, 0, -.447), (-.276, -.851, -.447), (.724, -.526, -.447), (0, 0, -1)]; icf = np.array([(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 1), (1, 6, 2), (2, 7, 3), (3, 8, 4), (4, 9, 5), (5, 10, 1), (2, 6, 7), (3, 7, 8), (4, 8, 9), (5, 9, 10), (1, 10, 6), (6, 11, 7), (7, 11, 8), (8, 11, 9), (9, 11, 10), (10, 11, 6)])
def drops(P, r, vel, mat='drop', stretch=2.5):
    P = np.asarray(P); vel = np.asarray(vel); vn = vel/(np.linalg.norm(vel, axis=1)[:, None]+1e-6); a = np.cross(vn, np.array([.3, .5, .8])); a /= np.linalg.norm(a, axis=1)[:, None]+1e-6; b = np.cross(vn, a); r = np.asarray(r)[:, None]; X = np.stack([a*r, b*r, vn*r*stretch, P], -1); return stamp('Drops', ico, icf, X, mat)
if SH.get('skim'):
    n = 52000; y = g.exponential(26, n)-1; side = g.choice((-1, 1), n); w0 = 1.2+.20*np.maximum(y, 0)+1; u = g.random(n)**1.7; cl = .6+.8*np.abs(np.sin(y*1.1+side)+.6*np.sin(y*2.7+1)); hh = (2.4+.17*np.maximum(y, 0))*cl; P = np.stack([side*(w0+u*hh*.55+g.normal(size=n)*.22*(1+u*2)), y+g.normal(size=n)*.3, -44.2+u*hh*(1.15-.35*u)+g.normal(size=n)*.2], 1); drops(P, g.gamma(2, .5, n)*.022*(1+.035*np.maximum(y, 0)), np.stack([side*.5, .8+0*y, .9-u*1.3], 1))
if SH.get('splash'):
    n = 60000; a = g.random(n)*2*pi; ray_ = .55+.45*np.abs(np.sin(a*5+1)+.7*np.sin(a*11+2)+.5*np.sin(a*23))/1.6; u = g.random(n)**1.25; H_ = 30*ray_*(1-.72*np.exp(-((a-1.5*pi)/.75)**2)); r = 11+u*13*(1+.3*g.normal(size=n)*.6)+g.normal(size=n)*.6; P = np.stack([hp[0]+r*np.cos(a), hp[1]-2+r*np.sin(a)*1.15, -45+u*H_*(1.5-.5*u)+g.normal(size=n)*.5], 1); drops(P, g.gamma(1.1, .6, n)*.060*(1.3-.5*u), np.stack([np.cos(a)*.6, np.sin(a)*.6, 1.6-1.5*u], 1))
    n = 9000; d = unit((0, -.5, .8)); P = np.stack([g.normal(size=n)*20, g.normal(size=n)*22-6, -42+g.gamma(1.5, 9, n)], 1); drops(P, g.gamma(1.6, .5, n)*.05, g.normal(size=(n, 3))*.3+np.array([0, 0, -1]))
if SH.get('stand'):
    n = 9000; P = np.stack([g.uniform(-30, 30, n), g.uniform(-18, 60, n), -45+g.gamma(1.2, 2.0, n)], 1); drops(P, g.gamma(2, .5, n)*.03, g.normal(size=(n, 3))*.3+np.array([0, 0, -1]))
# rocks torn off the walls
def chunk(p, r, sd_): h = rnd(sd_); f = lambda p_: box(p_, (0, 0, 0), (.62, .5, .55), .05, rot('Z', h.uniform(0, 90))@rot('X', h.uniform(0, 90)))+fnoise(p_, 1.6, sd_, 3)*.16; o = sculpt('Chunk', f, (-1.1,)*3, (1.1,)*3, .05, 'rock', smooth=False); o.location = p; o.scale = (r,)*3; o.rotation_euler = [h.uniform(0, 6) for _ in range(3)]
h = rnd(5+N_); nc = {1: 14, 2: 26, 3: 46, 4: 16, 5: 14, 8: 26, 9: SH.get("nc", 34), 10: 30}.get(N_, 0); i = 0; cam0 = npa(SH.get('cam', (0, 0, 0)))
while i < nc:
    s_ = h.choice((-1, 1)) if N_ != 3 else h.choice((1, 1, 1, -1)); p = npa((s_*h.uniform(9, 23), h.uniform(4, 66), h.uniform(-18, 34)+(hp[2]*.6 if N_ in (5, 9, 10) else 0))); i += 1
    if np.linalg.norm(p-npa(SH['v'])) > 6 and np.linalg.norm(p-cam0) > 11: chunk(tuple(p), h.uniform(.35, 1.1)*(1+p[1]*.022), 100+i % 9)
# ---------------------------------------------------------------- the chain: forged iron, lit from inside
k = metal('iron', (.30, .33, .38), (.010, .012, .016), .30, 3., .6, .3); k.b.inputs['Emission Color'].default_value = (.16, .50, 1., 1); k.l(k.math('MULTIPLY', k.math('SUBTRACT', 1, k.ramp(k.noise(2.6, 6, rough=.66, dist=0) if False else k.noise(2.6, 6, rough=.66), .40, .47)), FL('CE', 5.)), k.b.inputs['Emission Strength'])
def chain(P, sz=.55, tw=0, r=.20):
    """sz = half length of a link"""
    C = spline([tuple(p)+(0,) for p in P], 4000)[:, :3]; L = np.linalg.norm(np.diff(C, axis=0), axis=1).sum(); n = max(2, int(L/(sz*1.42))); C = spline([tuple(c)+(0,) for c in C[::40]]+[tuple(C[-1])+(0,)], n)[:, :3]; T_, N1, B1 = frames(C); na, nb = 28, 9; v = []
    for a in np.linspace(0, 2*pi, na, endpoint=False):
        c_ = np.array([np.sign(cos(a))*abs(cos(a))**.8*.62, np.sign(sin(a))*abs(sin(a))**.8]); t = np.array([-sin(a)*.62, cos(a)]); t /= np.linalg.norm(t); m = np.array([t[1], -t[0]])
        for b in np.linspace(0, 2*pi, nb, endpoint=False): p = c_+m*r*cos(b); v.append((p[0], r*sin(b), p[1]))
    fc = np.array([(i*nb+j, ((i+1) % na)*nb+j, ((i+1) % na)*nb+(j+1) % nb, i*nb+(j+1) % nb) for i in range(na) for j in range(nb)]); X = []
    for i in range(n): w = D(45+90*(i % 2)+tw*i+4*sin(i*1.7)); a = N1[i]*cos(w)+B1[i]*sin(w); b = np.cross(T_[i], a); X.append(np.column_stack([a*sz, b*sz, T_[i]*sz, C[i]]))
    return stamp('Chain', v, fc, np.array(X), 'iron')
def snout(turns=2.6, y0=.75, y1=1.25, rx=.50, rz=.47, sz=.9):
    """loops round the closed snout, in head space"""
    t = np.linspace(0, turns*2*pi, 90); return [hl((rx*sin(a), y0+(y1-y0)*a/t[-1], -.02+rz*cos(a)-(.16 if cos(a) < 0 else 0))) for a in t]
if N_ == 7: pass
elif SH.get('chain') in ('catch', 'pull'):
    wl, al = wrist('Arm_R'); wr, ar = wrist('Arm_L'); lp = snout(3.2 if SH['chain'] == 'catch' else 2.4); chain(lp, .042*DS); e0, e1 = lp[0], lp[-1]; sg = SH.get('sg', 1. if SH['chain'] == 'catch' else .2)
    for w_, e, k_ in ((wl-al*.25, e0, 1), (wr-ar*.25, e1, -1)): d = e-w_; m1, m2 = w_+d*.33+npa((k_*1.6, 0, -1.6*sg)), w_+d*.7+npa((k_*1.2, 0, -1.2*sg)); chain([w_, m1, m2, e], SH.get('csz', .55))
    ho = [hl((.42*sin(a)+.55, -.10+.12*cos(a), .85+.30*cos(a))) for a in np.linspace(0, 4*pi, 50)]
# ---------------------------------------------------------------- camera
if SH.get('mouth'): cam_, at_ = hl((.04, FL('MY', .42), FL('MZ', -.25))), hl((-.02, 3., FL('MA', -.98))); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.name.startswith('Gullet')]
elif SH.get('macro'):
    wl, al = wrist('Arm_R'); cam_ = wl+npa((FL('QX', .9), FL('QY', -8.2), FL('QZ', .3))); at_ = wl+npa((FL('PX', -.55), 0, FL('PZ', -.1)))
    p0 = wl+al*.05; chain([p0-al*.3, p0+al*.5+npa((0, -.15, -.2)), p0+npa((.3, -.7, -1.6)), p0+npa((1.0, -1.7, -2.3)), p0+npa((1.7, -2.6, -2.0)), p0+npa((1.9, -3.4, -2.9)), p0+npa((1.2, -4.2, -4.0))], .34, r=.21)
else: cam_, at_ = npa(SH['cam']), npa(SH['at'])
if SH.get('stand'):                                                 # his feet on the snout
    dg = bpy.context.evaluated_depsgraph_get(); [setattr(o, 'hide_viewport', True) for o in VEIL]; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); p = hl((0, FL('SY', 1.12), .5)); zs = []
    for dx in (-.55, .55):
        ok, q0, *_ = S.ray_cast(dg, V((p[0]+dx, p[1], 40)), V((0, 0, -1))); zs.append(q0.z if ok else -30)
    [setattr(o, 'hide_viewport', False) for o in VEIL]; bpy.context.view_layer.update(); VV.rig.location = (p[0], p[1], 0); bpy.context.view_layer.update(); lo = min((o.matrix_world@V(c)).z for o in VEIL if o.name.split('.')[0] in ('Merged', 'Shoe', 'Sole', 'Leg_L', 'Leg_R') or True for c in o.bound_box); VV.rig.location.z = max(zs)-lo-.03; bpy.context.view_layer.update(); SH['v'] = tuple(VV.rig.location+V((0, 0, 2.9))); print('AT feet', zs, lo, SH['v'])
    wl, al = wrist('Arm_R'); lp = snout(2.3, .62, 1.0); chain(lp, .034*DS); chain([wl-al*.2, wl+npa((.4, -.1, -1.6)), (lp[-1]+wl)/2+npa((1.0, -.3, -1.8)), lp[-1]], .42)
c = camera(tuple(cam_), tuple(at_), SH['lens'], SH['roll'], (FL('FST', 1.1) if SH.get('macro') else None), tuple(wl) if SH.get('macro') else None); c.data.clip_start = .05
if SH.get('town') or N_ in (6, 8):                                                  # the people he led it away from
    emit('win', (1., .55, .22), 26.); n = 260; x_, y_ = np.meshgrid(np.linspace(-190, 170, n), np.linspace(195, 290, n), indexing='ij'); hf = lambda x, y: -46+FL('TZ', 116)*np.exp(-((x-FL('TX', -10))/FL('TW', 85))**2-((y-250)/34)**2)+9*fnoise(np.stack([x, y, 0*x], -1).astype('f4'), .06, 5, 4); i_, j_ = np.meshgrid(np.arange(n-1), np.arange(n-1), indexing='ij'); mesh('Hill', np.stack([x_, y_, hf(x_, y_)], -1).reshape(-1, 3), np.stack([i_*n+j_, (i_+1)*n+j_, (i_+1)*n+j_+1, i_*n+j_+1], -1).reshape(-1, 4), 'rock')
    if SH.get('town'): tc = g.normal(size=16)*30; tx = FL('TX', -10)+tc[g.integers(0, 16, 260)]+g.normal(size=260)*3.2; ty = 219+np.abs(g.normal(size=260))**1.5*6.5+3*np.sin(tx*.35); X = [np.column_stack([np.diag([g.uniform(.12, .34), .2, g.uniform(.14, .34)]), (a, b, float(hf(np.array([a]), np.array([b]))[0])+g.uniform(.5, 2.4))]) for a, b in zip(tx, ty)]; cu = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; stamp('Town', cu, np.array([(0, 1, 3, 2), (2, 3, 7, 6), (6, 7, 5, 4), (4, 5, 1, 0), (2, 6, 4, 0), (7, 3, 1, 5)]), np.array(X), 'win', None, False)
# ---------------------------------------------------------------- light
def sun(n, d, e, c_, a=3): l = bpy.data.lights.new(n, 'SUN'); l.energy = e; l.color = c_; l.angle = D(a); o = link(n, l); o.rotation_euler = V(d).to_track_quat('-Z', 'Y').to_euler(); return o
world((.20, .27, .36), .5*FL('WE', 1), (.42, .52, .66)); vd = unit(at_-cam_); sun('Back', unit(-vd*.75+npa((.25, 0, -.70))), 3.4*FL('BK', 1), (.72, .86, 1.), 6); sun('Side', (-.80, .62, -.22) if vd[1] > 0 else (.8, -.62, -.22), 3.0*FL('SD', 1), (.62, .74, .95), 12)
def rig3(P, k, key, rim, ck, cr, size): sd = unit(np.cross(vd, (0, 0, 1)) if abs(vd[2]) < .97 else (1, 0, 0)); u_ = np.cross(sd, vd); lamp('Key', P-vd*9*k+sd*5.5*k+u_*5.5*k, P, 3*k*size, key*k*k, ck); lamp('RimL', P+vd*6.5*k-sd*6*k+u_*4*k, P, 2*k*size, rim*k*k, cr); lamp('RimR', P+vd*6*k+sd*6.5*k-u_*1*k, P, 2*k*size, rim*.8*k*k, cr); lamp('Low', P-vd*7*k-sd*3*k-u_*6*k, P, 4*k*size, key*.18*k*k, cr)
VC = npa(SH['v']); rig3(VC, 1, 900*FL('KEY', 1)*SH.get('vk', 1.15), 2700*FL('RIM', 1)*SH.get('vk', 1.15)**.5, (.86, .93, 1.), (.55, .78, 1.), 1)
hc = hl((0, .6, .1)); 
if SH['mk']: sd = unit(np.cross(vd, (0, 0, 1))); u_ = np.cross(sd, vd); lamp('MKey', hc-vd*1.35*DS+sd*1.15*DS+u_*1.2*DS, hc, .45*DS, 175*DS*DS*SH['mk']*FL('MK', 1), (.80, .92, 1.)); lamp('MFill', hc-vd*1.2*DS-sd*1.0*DS-u_*1.*DS, hc, .6*DS, 40*DS*DS*SH.get('mf', SH['mk'])*FL('MF', 1), (.45, .70, 1.)); lamp('MRim', hc+vd*1.3*DS-sd*1.2*DS+u_*1.3*DS, hc, .5*DS, 330*DS*DS*FL('MR', 1)*max(.35, SH['mk']), (.55, .80, 1.))
if SH.get('mouth'): point('Throat', tuple(hl((0, -.05, -.12))), 260*FL('TH_', 1), (.25, .6, 1.), .8); lamp('In', hl((0, 2.6, .8)), hl((0, .8, -.2)), 7, 8000*FL('IN', 1), (.75, .88, 1.))
# passes
for o in VEIL+[o for o in bpy.data.objects if o.name.startswith('Chain')]: o.pass_index = 1
for o in DRAG: o.pass_index = 2
S.view_layers[0].use_pass_object_index = True; S.view_layers[0].use_pass_z = True
P2 = bpy_extras = None
from bpy_extras.object_utils import world_to_camera_view as w2c
bpy.context.view_layer.update(); S.render.resolution_x, S.render.resolution_y = 1080, 1920
bb = [o.matrix_world@V(c_) for o in VEIL for c_ in o.bound_box]; u = np.array([w2c(S, c, p) for p in bb]); hv = [w2c(S, c, V(hl(p))) for p in ((0, 1.6, .1), (.45, .5, .28), (-.45, .5, .28))]
print('AT veil frame x %.2f..%.2f y %.2f..%.2f' % (u[:, 0].min(), u[:, 0].max(), 1-u[:, 1].max(), 1-u[:, 1].min()), 'snout/eyes', [(round(p.x, 2), round(1-p.y, 2), round(p.z, 1)) for p in hv]); import json; json.dump(dict(veil=[float((u[:, 0].min()+u[:, 0].max())/2), float(1-(u[:, 1].max()+u[:, 1].min())/2)]), open(OUT+'/pos.json', 'w'))
src_ = _k[_k.index('def shoot('):_k.index('# ------------------------------------------------------------ bodies')].replace('1440, 2160', '1080, 1920').replace('r.threads = 13', "r.threads = int(FL('TH', 7))"); 
if q_('ANIM'): exec(compile((Path(__file__).parent/'move.py').read_text(encoding='utf8'), 'move.py', 'exec'), globals())
else: exec(src_, globals()); shoot(bounces=5, z=True)
