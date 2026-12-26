# The prison: five gods hung on chains that are bolted through mountains, and chains that live (carry light, go tight, burst).
import bpy, bmesh, math, random, numpy as np
from math import sin, cos, pi, radians, exp
from mathutils import Vector, Matrix, noise
import people, cine, dress
from people import merge, sweep, rbox, glow, nodes, ramp, mth, mixc
V3 = Vector; FAR = V3((0, -9999, 0)); G = {}
ss = lambda x, a=0., b=1.: (lambda u: u*u*(3-2*u))(min(1., max(0., (x-a)/(b-a))))
lp = lambda a, b, u: a+(b-a)*u
def chainmat(n, base, hot):
    """old iron. Attribute 'heat' (0..1) turns a link to light"""
    M = base.copy(); M.name = n; t = M.node_tree; b = t.nodes['Principled BSDF']; a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'linkglow'; m0 = t.nodes.new('ShaderNodeMath'); m0.operation = 'POWER'; m0.inputs[1].default_value = 2.2; t.links.new(a.outputs['Fac'], m0.inputs[0]); m = t.nodes.new('ShaderNodeMath'); m.operation = 'MULTIPLY'; m.inputs[1].default_value = 8; t.links.new(m0.outputs[0], m.inputs[0]); t.links.new(m.outputs[0], b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value = (*hot, 1); M.cycles.emission_sampling = 'NONE'; return M
class Chain:
    """N links as one mesh. set(points, sizes, heat) places them again every frame. drop(i) can throw links away"""
    def __init__(s, n, N, m, a=16, b=7):
        s.N = N; g = np.linspace(0, 2*pi, a, endpoint=False); h = np.linspace(0, 2*pi, b, endpoint=False); c = np.stack([np.sign(np.cos(g))*np.abs(np.cos(g))**.8*.66, np.sin(g)*.40, 0*g], -1); o = np.stack([np.cos(g), np.sin(g), 0*g], -1); s.u = (c[:, None]+(o[:, None]*np.cos(h)[None, :, None]+np.array([0, 0, 1.])*np.sin(h)[None, :, None])*.105).reshape(-1, 3); k = a*b; F = []
        for i in range(a):
            for j in range(b): F.append((i*b+j, ((i+1) % a)*b+j, ((i+1) % a)*b+(j+1) % b, i*b+(j+1) % b))
        F = np.array(F); A = (F[None]+k*np.arange(N)[:, None, None]).reshape(-1, 4); me = bpy.data.meshes.new(n); me.vertices.add(k*N); me.loops.add(A.size); me.loops.foreach_set('vertex_index', A.ravel().astype('i4')); me.polygons.add(len(A)); me.polygons.foreach_set('loop_start', np.arange(len(A), dtype='i4')*4); me.polygons.foreach_set('use_smooth', [True]*len(A)); me.update(); me.attributes.new('linkglow', 'FLOAT', 'POINT'); me.materials.append(m); s.me = me; s.k = k; s.o = people.link(bpy.data.objects.new(n, me)); mo = s.o.modifiers.new('blur', 'SMOOTH'); mo.factor = 0; mo.iterations = 1; s.hide()
    def hide(s): s.o.location = FAR
    def set(s, P, S=None, heat=None, off=None, spin=None, up=(0, 0, 1)):
        """P: N+1 points. S: link length each. heat: N. off: N x 3 throw. spin: N x 3 euler"""
        P = np.asarray(P, float); D = P[1:]-P[:-1]; L = np.linalg.norm(D, axis=1)+1e-9; x = D/L[:, None]; C = (P[1:]+P[:-1])/2; u = np.broadcast_to(np.array(up, float), x.shape).copy(); u[np.abs(x[:, 2]) > .97] = (0, 1, 0); y = np.cross(u, x); y /= np.linalg.norm(y, axis=1)[:, None]+1e-9; z = np.cross(x, y); i = np.arange(s.N) % 2 == 1; y2 = np.where(i[:, None], z, y); z2 = np.where(i[:, None], -y, z); S = L if S is None else np.asarray(S, float); R = np.stack([x, y2, z2], 1)
        if spin is not None:
            a = np.asarray(spin); ca, sa = np.cos(a), np.sin(a); Rx = np.zeros((s.N, 3, 3)); Rx[:, 0, 0] = 1; Rx[:, 1, 1] = ca[:, 0]; Rx[:, 1, 2] = sa[:, 0]; Rx[:, 2, 1] = -sa[:, 0]; Rx[:, 2, 2] = ca[:, 0]; Rz = np.zeros((s.N, 3, 3)); Rz[:, 2, 2] = 1; Rz[:, 0, 0] = ca[:, 2]; Rz[:, 0, 1] = sa[:, 2]; Rz[:, 1, 0] = -sa[:, 2]; Rz[:, 1, 1] = ca[:, 2]; R = np.einsum('nij,njk,nkl->nil', R, Rx, Rz)
        if off is not None: C = C+off
        v = np.einsum('vi,nij->nvj', s.u, R)*(S*1.0)[:, None, None]+C[:, None]; s.me.vertices.foreach_set('co', v.reshape(-1).astype('f4')); s.me.attributes['linkglow'].data.foreach_set('value', np.repeat(np.zeros(s.N) if heat is None else heat, s.k).astype('f4')); s.me.update(); s.o.location = (0, 0, 0)
def line(a, b, N, sag=0., grow=None):
    """points from a to b. grow: size of last link compared with first, so a chain can swell from hand size to mountain size"""
    a, b = np.array(a, float), np.array(b, float); u = np.arange(N+1)/N
    if grow and abs(grow-1) > .01: u = (grow**u-1)/(grow-1)
    P = a+(b-a)*u[:, None]; P[:, 2] -= sag*4*u*(1-u); return P
# ------------------------------------------------------------ mountains
def peak(w, x, y, r, h, seed, z0=-330):
    n, c = 74, 150; o = V3((seed*5.1, seed*2.3, seed)); V = np.zeros((n, c, 3))
    for i in range(n):
        q = (i/(n-1))**.9
        for j in range(c):
            a = 2*pi*j/c; d = V3((cos(a), sin(a), 0)); rr = r*q*(1+.22*noise.noise(d*1.3+o)); p = V3((cos(a)*rr, sin(a)*rr, 0)); rd = 1-abs(noise.noise(p/(r*.34)+o)); r2 = 1-abs(noise.noise(p/(r*.13)+o*2)); f = noise.fractal(p/(r*.06)+o, .8, 2.1, 4); hh = h*((1-q)**1.25*(.55+.45*rd**1.5)+.16*(r2**2-.5)*min(1, q*5)*(1-q)+.028*f*(1-q*.6)); V[i, j] = (x+p.x, y+p.y, z0+max(-40, min(hh, 1560+.06*(hh-1560))))
    ob = people.link(people.grid('peak', V, w.MATS['mount'])); ob.data.set_sharp_from_angle(angle=radians(34)); return ob
def bolt(w, p, d, R):
    """iron collar where a chain goes into the rock"""
    q = V3(d).normalized().to_track_quat('Z', 'Y').to_matrix(); r = [tuple(V3(p)+q @ V3((cos(a)*R, sin(a)*R, 0))) for a in np.linspace(0, 2*pi, 30, endpoint=False)]; merge('collar', [sweep(r, R*.24, 8, True)]+[rbox((R*.3, R*.3, R*.5), R*.05, 2, (0, 0, 0), lambda v, a=a: tuple(V3(p)+q @ (V3((cos(a)*R*1.25, sin(a)*R*1.25, 0))+V3(v)))) for a in np.linspace(0, 2*pi, 8, endpoint=False)], w.RUST(), None)
# ------------------------------------------------------------ the five
SH = {-1: V3((-262, 40, 590)), 1: V3((262, 40, 590))}; HAND = {-1: V3((-690, -10, 800)), 1: V3((690, -10, 800))}; ROOT = V3((0, 1600, 180)); PK = {-1: V3((-1150, 1690, 1035)), 1: V3((1110, 1720, 1050))}
GP = V3((2250, 1900, 540))
def build(w):
    dress.into(w, 'S_prison'); w.CUR[0] = w.COLS['S_prison']; col = w.COLS['S_prison']
    for o in list(col.objects):
        if o.name.split('.')[0] in ('cube', 'chainR', 'chainL2', 'chainL', 'peb'): bpy.data.objects.remove(o, do_unlink=True)
    for x, y, r, h, s in ((-1330, 1800, 640, 1390, 1), (1290, 1830, 620, 1420, 2), (3000, 2350, 640, 1300, 4), (-3050, 2400, 700, 1300, 5), (-1560, 3050, 560, 1300, 6), (-330, 3900, 620, 1340, 7), (430, 4100, 560, 1250, 8), (2080, 4200, 640, 1300, 9), (-2900, 3700, 900, 1500, 10), (3100, 3500, 900, 1500, 11), (120, 5200, 900, 1300, 12)): peak(w, x, y, r*1.05, h*1.42, s)
    L = w.LIME()
    for i, s in enumerate((-1, 1)):   # thighs become whole hanging legs
        k = [o for o, *_ in w.DIST['B'] if o.name.split('.')[0] == 'kn'][i]; me = k.data; k.scale = (.78, .55, 1.25)
        for n, z, q, sd in (((150, 160, 270), -215, (0, 0, -215), 31), ((165, 270, 95), -385, (0, -45, -385), 33)): o = cine.rock('leg', n, q, L, sd+i, None); o.parent = k; o.location = tuple(a/b for a, b in zip(q, k.scale)); o.scale = tuple(1/b for b in k.scale)
    for o, *_ in w.DIST['B']:   # layers and broken edges, so it is a mountain and not a potato
        if o.type != 'MESH' or o.name.startswith('sh.') or o.name == 'sh': continue
        for v in o.data.vertices: c = v.co; f = noise.noise(V3((c.x*.006, c.y*.006, c.z*.022)))*5+abs(noise.noise(c*.013))*-9+noise.noise(c*.06)*1.5; n = V3((c.x, c.y, c.z*.3)); c += n.normalized()*f if n.length > 1 else V3()
    I = chainmat('chainI', w.RUST(), (1, .72, .34)); G['I'] = I; G['c'] = {k: Chain('gc_'+k, n, I) for k, n in dict(main=170, l=7, r=7, l2=7, r2=7, g0=9, g1=9, g2=9, g3=9, m0=9, m1=9, t0=54, t1=13, t2=11, d0=26, d1=26, d2=26).items()}
    for s in (-1, 1): d = PK[s]-(ROOT+HAND[s]); bolt(w, PK[s], d, 62)
    # Gravity: the ball in bronze jaws, hung from four chains
    g = w.DIST['grav']; g.location = GP; G['ga'] = []
    for i, (p, r) in enumerate(((V3((1480, 1840, 960)), 50), (V3((2830, 2190, 1010)), 50), (V3((2720, 2150, 260)), 44), (V3((1650, 1850, 330)), 44))): G['ga'].append(p); bolt(w, p, p-GP, r)
    # Memory: a hanging figure made only of silver leaves
    r = random.Random(6); M = V3((-2620, 1700, 500)); G['mem'] = M; L = []; sil = bpy.data.materials.new('silver'); sil.use_nodes = True; b = sil.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.72, .76, .82, 1); b.inputs['Metallic'].default_value = 1; b.inputs['Roughness'].default_value = .22
    def seg(a, b_, w0, n):
        a, b_ = V3(a), V3(b_)
        for i in range(n): u = r.random(); p = a.lerp(b_, u)+V3((r.gauss(0, w0), r.gauss(0, w0*.6), r.gauss(0, w0*.5))); L.append(p)
    seg((0, 0, 440), (0, 0, 540), 40, 260); seg((-150, 0, 330), (150, 0, 330), 45, 170); seg((0, 0, 330), (0, 0, 60), 70, 640); seg((-150, 0, 330), (-430, 0, 560), 26, 330); seg((150, 0, 330), (430, 0, 560), 26, 330); seg((-60, 0, 60), (-110, 0, -330), 32, 380); seg((60, 0, 60), (110, 0, -330), 32, 380); V, F = [], []
    for i, p in enumerate(L): q = Matrix.Rotation(r.gauss(0, .5), 3, 'Z') @ Matrix.Rotation(r.gauss(0, .5), 3, 'X'); k = r.uniform(24, 46); V += [tuple(p+M+q @ V3(v)*k) for v in ((0, 0, .9), (.34, .12, .1), (0, 0, -1.3), (-.34, .12, .1))]; F.append((4*i, 4*i+1, 4*i+2, 4*i+3))
    merge('memory', [(V, F)], sil, None); [bolt(w, p, p-M, 44) for p in (V3((-3120, 2230, 1060)), V3((-1540, 1820, 980)))]; G['ma'] = ((V3((-3120, 2230, 1060)), M+V3((-430, 0, 570))), (V3((-1540, 1820, 980)), M+V3((430, 0, 570))))
    # Time: the same black pillar, standing a beat apart from itself, tied in one bundle
    T = V3((-700, 3500, 380)); G['tim'] = T; blk = w.old('timeblk', (.006, .006, .008), .12, .2); P = []
    for i in range(11): a = (i-5)*52; P.append(rbox((30, 30, 760+90*sin(i*1.7)), 3, 2, T+V3((a, 70*sin(i*1.1), 24*sin(i*2.3)))))
    merge('time', P, blk, None); merge('timeh', [rbox((24, 6, 24), 2, 1, T+V3(((i-5)*52, 70*sin(i*1.1)-18, 300+24*sin(i*2.3)))) for i in range(11)], glow('timeg', (.75, .85, 1), 7), None); bolt(w, V3((-1290, 3330, 830)), V3((-1, 0, .6)), 48); bolt(w, V3((-420, 3720, 860)), V3((1, 0, .6)), 48)
    # Death: something very big, lying under a heavy cloth, light at the hem
    D = V3((1250, 3900, 380)); G['dea'] = D; n, c = 70, 150; V = np.zeros((n, c, 3))
    for i in range(n):
        for j in range(c):
            u = i/(n-1)*2-1; a = pi*j/(c-1); rr = 215*(1-abs(u)**2.6)**.5+4; bx = 640*u; z = sin(a)*rr*(1+.35*exp(-((u+.55)/.16)**2)+.18*exp(-((u-.45)/.2)**2)); y = -cos(a)*rr*1.25; f = 13*sin(bx*.045+5*noise.noise(V3((u*3, a, 1))))*(1-sin(a)*.75)+9*noise.noise(V3((u*9, a*3, 4))); V[i, j] = D+V3((bx, y+f*(-1 if y < 0 else 1), z-60+f*.3))
    merge('hem', [sweep([tuple(D+V3((640*u, -(215*(1-abs(u)**2.6)**.5+4)*1.25-14, -70))) for u in np.linspace(-1, 1, 60)], 7, 6)], glow('hemg', (.95, .97, 1), 9), None); people.link(people.grid('death', V, people.surface('shroud', (.02, .02, .042), .88, 0, 0, .12, (.05, .055, .1), 0, .6, 0, 0, 2., 3.), False)); G['da'] = [(D+V3((-360, -290, -110)), D+V3((-300, 0, 270)), V3((620, 4060, 900))), (D+V3((20, -300, -120)), D+V3((40, 0, 240)), D+V3((90, 300, -100))), (D+V3((330, -280, -110)), D+V3((300, 0, 245)), V3((1960, 4080, 900)))]
    # pieces used by the transformation and the fight
    dress.into(w, 'P_calm'); st = chainmat('chainW', cine.LOOK['linkm'](0), (.75, .88, 1)); G['w'] = [Chain('wc%d' % i, 90, st, 14, 6) for i in range(4)]
    def cl(e):
        for o in list(w.COLS['C_Mira'].objects):
            if o.name.split('.')[0] in ('petals', 'seeds'): q = people.link(bpy.data.objects.new('cp', o.data), e); q.scale = (.31*.86*1.25,)*3
    w.prop('clip', cl); dress.into(w, 'P_calm'); r0 = random.Random(2); st_ = [((s, .004, s), (r0.uniform(-.1, 1.), r0.uniform(-.62, .62), r0.uniform(0, 2.4)), 0) for s in [r0.choice((.0012, .0016, .0024, .0045)) for _ in range(900)]]; w.CUR[0] = w.COLS['P_calm']; e = w.empty('starhall', FAR); w.many('sth', [((.004, s[0], s[2]), (p[0]*.2+.02, p[1], p[2]), 0) for s, p, _ in st_], w.MATS['stars'], e); w.box('stv', (.02, 1.3, 2.6), (.3, 0, 1.2), w.MATS['void'], par=e); G['sh'] = e
    for n, p, tg, e, sz, c in (('godlM', V3((-1900, 700, 1000)), V3((-2620, 1700, 500)), 8e8, 200, (.7, .85, 1)), ('godlG', V3((1500, 1000, 1100)), GP, 4e8, 200, (1, .82, .6)), ('godlC', V3((0, 900, 1500)), V3((0, 1700, 1000)), .9e8, 260, (.75, .88, 1)), ('godlD', V3((900, 3000, 1300)), V3((1250, 3900, 400)), .8e8, 200, (.7, .8, 1))):
        o = w.lamp(n, 'SPOT', p, e, c, sz); o.data.spot_size = radians(56); o.data.spot_blend = 1; o.rotation_euler = (tg-p).to_track_quat('-Z', 'Y').to_euler(); w.COLS['P_calm'].objects.unlink(o); w.COLS['S_prison'].objects.link(o)
    dress.into(w, 'P_calm'); e = w.empty('hallrep', FAR); G['hr'] = e; dk = people.surface('trim', (.05, .028, .016), .45, 0, 0, .4, (.12, .07, .04), .3, .3); P, K, Q = [], [], []
    for k in range(34):   # the same frame, the same photo, the same hook, again and again
        x = 5.2+6.2*k; P += [rbox((.16, .07, 2.4), .012, 2, (x, y, 1.2)) for y in (-.575, .575)]+[rbox((.16, 1.22, .12), .012, 2, (x, 0, 2.36))]; P += [rbox((.34, .03, .44), .01, 2, (x+2.1, .585, 1.42))]; Q.append(rbox((.26, .02, .36), .002, 1, (x+2.1, .568, 1.42))); K += [rbox((.09, .01, .16), .002, 1, (x+2.05, .555, 1.38)), rbox((.07, .01, .11), .002, 1, (x+2.16, .555, 1.35))]
    [setattr(merge(n, L, m, None), 'parent', e) for n, L, m in (('trims', P, dk), ('photo', Q, w.old('photob', (.5, .46, .38), .5)), ('two', K, w.old('photof', (.35, .12, .03), .6)))]
    G['b'] = []
    for i in range(60): q = dress.cine_rock(w, (1, r.uniform(.7, 1.1), r.uniform(.6, 1.)), i, w.MATS['darkrock']); people.link(q, None, FAR); G['b'].append((q, q.scale.copy()))
    m = cine.glassy('sphere', (.80, .95, 1), .02); ob = w.ball('wsphere', 1, FAR, m, seg=96); G['sph'] = ob; G['spn'] = [v.co.copy() for v in ob.data.vertices]; G['orb'] = []; bm = bmesh.new()
    for i in range(520): bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1)
    ob = w.mesh('orbit', bm, w.MATS['drop'], True); people.link(ob, None, FAR); a = np.zeros(len(ob.data.vertices)*3); ob.data.vertices.foreach_get('co', a); G['orb'] = (ob, a.reshape(520, -1, 3)); G['or'] = np.random.default_rng(3).random((520, 6))
    G['key'] = w.lamp('fkey', 'POINT', FAR, 1, (.75, .88, 1), .5); G['gold'] = w.lamp('fgold', 'POINT', FAR, 1, (1, .66, .28), .12)
    G['key2'] = w.lamp('fkey2', 'POINT', FAR, 1, (.75, .88, 1), .5)
    for o in (G['key'], G['key2'], G['gold']): o.visible_camera = o.visible_glossy = o.visible_transmission = False
# ------------------------------------------------------------ controls for shots
def attach(World, g):
    CH, SET, DIST, JAW, w = g['CH'], g['SET'], g['DIST'], g['JAW'], g['world']; B = DIST['B']; parts = {}; count = {}
    for o, K, Bw, rk, rb in B: n = o.name.split('.')[0]; k = n; count[n] = count.get(n, 0)+1; parts.setdefault(n, []).append(o)
    reset0 = World.reset
    def reset(W):
        reset0(W); W.pu = None; W.br = 0.; W.lines = {}; W.gk = 0.; W.lk = False
        for c in G['w']: c.hide()
        for q, s in G['b']: q.location = FAR
        G['sph'].location = G['orb'][0].location = G['hr'].location = G['sh'].location = G['key2'].location = G['key'].location = G['gold'].location = FAR; W.dset = False; SET['cab'].rotation_euler = (0, 0, 0); SET['cab'].location = HOMECAB; bands(W, 1.)
    HOMECAB = SET['cab'].location.copy(); irons = [o for o in w.COLS['C_Warden'].objects if o.name.startswith('iron')]
    def bands(W, k): [setattr(o, 'scale', tuple(x*k for x in s)) for o, s in zip(irons, IR)]
    IR = [o.scale.copy() for o in irons]
    def dist(W, bow, turn, t=0., grav=0., dent=0., reach=0., free=0., gone=False, pulse=None, burst=0., close=0., away=0.):
        """the giant hangs by both wrists. pulse: 0..1 light travelling along Veil's chain (0 ledge, 1 giant). burst: 0..1 links that have broken, from the giant to the ledge"""
        W.dset = True; b = ss(bow); br = .5+.5*sin(t*.55); R = DIST['root']; R.location = FAR if gone else V3((ROOT.x, ROOT.y+15000*away**2.2, ROOT.z)); sw = V3((9*sin(t*.31), 5*sin(t*.23), 4*br))
        def put(o, p, r=None, q=None):
            o.location = p
            if q is not None: o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q
            elif r is not None: o.rotation_mode = 'XYZ'; o.rotation_euler = [radians(a) for a in r]
        put(parts['pelvis'][0], V3((0, 60, 245))+sw, (0, 0, 0)); put(parts['chest'][0], V3((0, lp(50, -40, b), lp(470, 445, b)))+sw, (34*b, 0, 0)); put(parts['neck'][0], V3((0, lp(0, -190, b), lp(690, 560, b)))+sw, (62*b, 0, 0)); put(DIST['head'], V3((0, lp(-30, -400, b), lp(900, 520, b)))+sw, (30*b-18*free, 0, turn))
        tip = {}
        for i, s in enumerate((-1, 1)):
            S = SH[s]+sw+V3((0, -95*b, -45*b)); H = HAND[s]+V3((-s*20*b, -60*b, -30*b))
            if s < 0 and reach: H = H.lerp(V3((-250, -760, 470)), reach)
            if free: f = ss(free, 0, .55) if s < 0 else ss(free, .15, .7); H = H.lerp(V3((s*420, -170, 215)), f); k = ss(free, .55, 1) if s < 0 else 0; H = H.lerp(V3((-240, -520, 700)), k)
            d = H-S; q = d.to_track_quat('Z', 'Y'); put(parts['sho'][i], S, (0, s*20, 0)); put(parts['up'][i], S+d*.36, q=q); put(parts['fo'][i], S+d*.70, q=q); put(parts['ha'][i], S+d*1.02, q=q); put(parts['sh'][i], S+d*.86, q=q); tip[s] = ROOT+S+d*.86; put(parts['kn'][i], V3((s*96, 20+18*sin(t*.4+s), 62))+sw, (4*sin(t*.4+s), 0, s*3))
        if gone: tip = {-1: ROOT+HAND[-1], 1: ROOT+HAND[1]}
        c = G['c']; N = c['main'].N; a = V3((-9.5, 1.5, -1)); P = line(a, tip[-1], N, 150*(1-reach*.7), 3.2); u = np.arange(N)/N; heat = np.zeros(N)
        if pulse is not None: heat = np.exp(-((u-pulse)/.035)**2)*1.2+.10*(u < pulse)
        if burst > 0:
            k = np.clip((burst*1.25-(1-u))*7, 0, None); fall = k**2*14; rg = np.random.default_rng(5).normal(size=(N, 3)); heat = np.maximum(heat, np.exp(-((k-.12)/.16)**2)*1.2*(k > 0)); c['main'].set(P, None, heat, np.stack([rg[:, 0]*k*16, rg[:, 1]*k*16, rg[:, 2]*k*9+k*16-fall], -1)*np.interp(u, [0, 1], [.35, 1.])[:, None], rg*k[:, None]*1.4)
        else: c['main'].set(P, None, heat)
        for s, n, m in ((-1, 'l', 'l2'), (1, 'r', 'r2')):
            f = ss(free, 0, .25) if s < 0 else ss(free, .1, .4); Q = line(PK[s], tip[s], c[n].N, 26*(1-reach) if s < 0 else 30); u_ = np.arange(c[n].N)/c[n].N; ff = np.clip(free*9*(1 if s < 0 else .8)-(1-u_)*2.2, 0, 6) if free else 0*u_; rg = np.random.default_rng(8+s).normal(size=(c[n].N, 3)); c[n].set(Q, None, np.exp(-((ff-.2)/.2)**2)*(ff > 0), np.stack([rg[:, 0]*ff*9, rg[:, 1]*ff*9, 9*ff-ff**2*32], -1), rg*ff[:, None]*.6); o = PK[s]+(PK[s]-ROOT-HAND[s]).normalized()*(560 if s < 0 else 540); o.z = 560; c[m].set(line(o, o+V3((s*60, -60, -520)), c[m].N, 0), None)
        # Gravity in its cage
        o_ = max(grav*(1-close), 0); gr = DIST['grav']; gr.location = GP+V3((10*sin(t*.4), 0, 8*sin(t*.33))); shk = V3((sin(t*37), sin(t*43), sin(t*31)))*3*(grav > .2)*(close < 1); gr.location += shk; gr.rotation_euler = (0, 0, radians(-34))
        for j, s in JAW: j.rotation_euler = (radians(-s*(2+58*o_)), 0, 0)
        for i, p in enumerate(G['ga']): d = (p-GP).normalized(); c['g%d' % i].set(line(p, GP+d*300+shk, c['g%d' % i].N, 18), None)
        for i, (p, q) in enumerate(G['ma']): c['m%d' % i].set(line(p, q, 9, 24))
        T = G['tim']; k = np.linspace(0, 1, 55); a_ = k*2*pi*3; c['t0'].set(np.stack([T.x+330*np.cos(a_), T.y+120*np.sin(a_), T.z+60+(k-.5)*190], -1)); c['t1'].set(line(V3((-1290, 3330, 830)), T+V3((-300, 0, 160)), 13, 20)); c['t2'].set(line(T+V3((300, 0, 160)), V3((-420, 3720, 860)), 11, 10))
        for i, (p, q, r) in enumerate(G['da']): A = np.linspace(0, 1, 27)[:, None]; p, q, r = map(np.array, (p, q, r)); q = q*2-(p+r)/2; c['d%d' % i].set((1-A)**2*p+2*A*(1-A)*q+A*A*r)
        SET['ocean'].location = (0, 0, 0); SET['oceannoise'].inputs['W'].default_value = t*.09; SET['ocean'].rotation_euler = (radians(2*dent), 0, 0)
    def chain(W, i, a, b, sag=0., big=1., heat=0., slack=0.):
        """a chain of the Warden from a to b. big: how much the links grow on the way"""
        c = G['w'][i]; a, b = V3(a), V3(b); P = line(a, b, c.N, sag, big)
        if slack: u = np.arange(c.N+1)/c.N; P[:, 2] += slack*np.sin(u*pi*2.6+i)*np.sin(u*pi); P[:, 0] += slack*np.cos(u*pi*2.1+i)*np.sin(u*pi)
        u = np.arange(c.N)/c.N; c.set(P, None, np.full(c.N, heat) if np.isscalar(heat) else heat(u))
    def fist(W, d='r'): o = CH['Warden'].no['a'+('r' if d == 'r' else 'l')][0]; lo = min((c.matrix_world @ V3(v) for c in [x for x in o.children_recursive]+[o] if c.type == 'MESH' for v in c.bound_box), key=lambda p: (p-o.matrix_world.translation).length*-1); return o.matrix_world.translation.lerp(lo, .86)
    def fly(W, n, p, yaw=0., pitch=0., roll=0.):
        r = CH[n].root; r.location = p; r.rotation_mode = 'XYZ'; r.rotation_euler = (radians(pitch), radians(roll), radians(yaw)); bpy.context.view_layer.update()
    def boulder(W, i, p, s, r): q, k = G['b'][i % 60]; q.location = p; q.scale = tuple(x*s for x in k); q.rotation_euler = r
    def sphere(W, p, r, t, wob=.05): o = G['sph']; o.location = p; o.scale = (r,)*3; f = [(1+wob*noise.noise(v*2.2+V3((0, 0, t*1.3)))+wob*.5*noise.noise(v*5+V3((t, 0, 0)))) for v in G['spn']]; o.data.vertices.foreach_set('co', np.array([tuple(v*k) for v, k in zip(G['spn'], f)], 'f4').ravel()); o.data.update()
    def orbit(W, p, r, t, size=.03, speed=1., spread=.5, blast=0., n=520):
        """drops that circle p. blast throws them outwards"""
        o, b = G['orb']; q = G['or']; a = q[:, 0]*2*pi+t*speed*(.5+q[:, 1]); R = r*(1+spread*(q[:, 2]-.5))+blast*(.5+q[:, 3]); h = (q[:, 4]-.5)*2*r*spread*1.6; C = np.stack([np.cos(a)*R, np.sin(a)*R, h+.15*r*np.sin(a*2+q[:, 5]*6)+blast*(q[:, 5]-.35)*.6], -1); s = size*(.4+1.3*q[:, 3]**2); s[n:] = 0; v = b*s[:, None, None]+C[:, None]; o.data.vertices.foreach_set('co', v.reshape(-1).astype('f4')); o.data.update(); o.location = p
    def cab(W, p, r=(0, 0, 0)): SET['cab'].location = p; SET['cab'].rotation_euler = [radians(a) for a in r]; bpy.context.view_layer.update()
    def ride(W, n, off, yaw=0.): m = SET['cab'].matrix_world; c = CH[n].root; c.location = m @ V3(off); e = (m.to_3x3() @ Matrix.Rotation(radians(yaw), 3, 'Z')).to_euler(); c.rotation_mode = 'XYZ'; c.rotation_euler = e
    def light(W, p, e, gold=False, c=None): o = G['gold' if gold else 'key2' if W.lk else 'key']; W.lk = W.lk or not gold; o.location = p; o.data.energy = max(.01, e*(.8 if gold else .55))
    def clip(W, on):
        for o in w.COLS['C_Mira'].objects:
            if o.name.startswith('Miraclip'): o.scale = (1.25 if on else .0001,)*3
    h0 = World.hallway
    def hallway(W, L):
        h0(W, L)
        import sys; p5 = sys.modules.get('place5')
        if p5: p5.hallway(W, L)
        if L > 5.3: G['hr'].location = (2.65, -1, 0)
    def starhall(W, x, k): G['sh'].location = (x, -1, 0) if k > .02 else FAR
    Fp = w.Final.pose
    def fpose(s, p, t, talk=0., walk=None):
        q = dict(p)
        if walk is not None: a = walk/.42*pi/2; A = 38+22*p.get('run', 0); q['ll'] = (A*sin(a), 0, 0); q['lr'] = (-A*sin(a), 0, 0); q['al'] = (-A*sin(a), 6, 10); q['ar'] = (A*sin(a), 6, 10); q['t'] = (8+12*p.get('run', 0), 0, 0)
        Fp(s, q, t, talk, None)
    w.Final.pose = fpose
    w.POSE.update(shield=w.ps(ll=(70, 8, 96), lr=(20, 8, 96), t=(26, 0, 0), al=(84, -16, 112), ar=(84, -16, 112), h=(34, 0, 0)), risen=w.ps(al=(-22, 46, 14), ar=(-22, 46, 14), ll=(-6, 5, 16), lr=(8, 5, 26), t=(-16, 0, 0), h=(-24, 0, 0)), hero=w.ps(al=(-6, 16, 14), ar=(-6, 16, 14), ll=(6, 9, 6), lr=(-6, 9, 6), t=(-2, 0, 0), h=(10, 0, 0)), land=w.ps(ll=(74, 12, 96), lr=(-4, 10, 86), t=(30, 0, 0), al=(48, 4, 6), ar=(-46, 26, 14), h=(8, 0, 0)), throw=w.ps(al=(-30, 26, 30), ar=(98, 4, 4), ll=(34, 8, 26), lr=(-30, 8, 12), t=(12, 16, 0), h=(-4, 0, 0)), whip=w.ps(al=(100, 6, 4), ar=(-40, 34, 30), ll=(-26, 10, 14), lr=(34, 10, 28), t=(12, -18, 0), h=(-4, 0, 0)), swing=w.ps(al=(20, 34, 26), ar=(172, 6, 6), ll=(-18, 8, 40), lr=(24, 8, 60), t=(-4, 0, 0), h=(-14, 0, 0)), beaten=w.ps(ll=(66, 8, 110), lr=(40, 8, 116), t=(56, 0, 0), al=(66, 20, 10), ar=(74, 16, 10), h=(30, 0, 10)), reachdown=w.ps(ar=(62, 0, 14), t=(14, 0, 0), h=(20, 0, 0)), fists=w.ps(al=(60, 6, 96), ar=(60, 6, 96), ll=(10, 8, 12), lr=(-8, 8, 10), t=(8, 0, 0), h=(-14, 0, 0)), lookhand=w.ps(al=(62, -12, 60), h=(28, 0, 14)))
    for f in (clip, hallway, starhall, reset, dist, chain, fist, fly, boulder, sphere, orbit, cab, ride, bands, light): setattr(World, f.__name__, f)
    World.nochain = lambda W: None; World.giant = lambda W, t, a: None
