"""RENT IS DUE: the pigeon king on his rooftop throne at sunrise. Feather coat, dish halo, baguette sceptre, a court of pigeons."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1]); q_ = os.environ.get
for f_ in ('kit.py', 'folk.py', 'gothkit.py', 'getaway_station.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(21); station_mats(); silver(); FS = float(q_('FS', .03)); HAZ = (1.0, .56, .40)
from mathutils.bvhtree import BVHTree as BVHTree_
# ---- materials
def irid(name, a, b, r=.32):
    """colour turns with the viewing angle, like a pigeon's neck"""
    k = pbr(name, a, r, .55, .5, coat=.3); lw = k.n('LayerWeight'); lw.inputs[0].default_value = .45; n = k.noise(3.5, 4); f = k.math('ADD', lw.outputs['Facing'], k.math('MULTIPLY', k.math('SUBTRACT', n, .5), .9)); c = k.mix(k.ramp(f, .20, .50), a, b); c = k.mix(k.ramp(f, .55, .85), c, (.05, .30, .42)); g = k.n('NewGeometry'); h = k.n('HueSaturation'); k.l(k.ramp(g.outputs['Random Per Island'], -1.4, 1.2), h.inputs['Value']); k.l(c, h.inputs['Color']); k.l(h.outputs[0], k.b.inputs['Base Color']); return k
irid('neck', (.02, .42, .20), (.46, .06, .48)); 
def fmat(name, a, b):
    k = pbr(name, a, .55, 0, .4, sheen=.2); g = k.n('NewGeometry'); c = k.mix(k.ramp(g.outputs['Random Per Island'], 0, 1), a, b); k.l(c, k.b.inputs['Base Color']); return k
fmat('fgrey', (.26, .29, .36), (.40, .43, .50)); fmat('fdark', (.030, .034, .046), (.075, .080, .105)); fmat('fwhite', (.62, .62, .64), (.82, .81, .80))
k = pbr('bird', (.3, .33, .4), .5, 0, .4, coat=.1); tc = k.n('TexCoord'); sp = k.n('SeparateXYZ'); k.l(tc.outputs['Object'], sp.inputs[0]); n = k.noise(9, 5); y, z = sp.outputs[1], sp.outputs[2]; c = k.mix(k.ramp(n, .3, .7), (.30, .33, .40), (.42, .45, .52)); lw = k.n('LayerWeight'); lw.inputs[0].default_value = .5; ir = k.mix(k.ramp(k.math('ADD', lw.outputs['Facing'], k.math('MULTIPLY', n, .3)), .3, .75), (.006, .15, .085), (.20, .025, .24)); ir = k.mix(k.ramp(k.noise(16, 4), .42, .62), ir, (.05, .06, .10)); hd = k.math('SUBTRACT', z, k.math('MULTIPLY', y, .55)); c = k.mix(k.ramp(k.math('ADD', hd, k.math('MULTIPLY', n, .06)), .44, .50), c, ir); c = k.mix(k.ramp(hd, .80, .88), c, (.17, .20, .27)); w = k.math('ABSOLUTE', sp.outputs[0])
for y0 in (.26, .46): b_ = k.math('MULTIPLY', k.ramp(k.math('ABSOLUTE', k.math('SUBTRACT', k.math('ADD', y, k.math('MULTIPLY', z, .5)), y0)), .055, .035), k.ramp(w, .16, .19)); c = k.mix(b_, c, (.02, .022, .03))
c = k.mix(k.ramp(y, .80, .86), c, (.05, .055, .07)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(k.noise(30, 5, rough=.7), .3, .01), k.b.inputs['Normal'])
pbr('beak', (.055, .050, .055), .35, 0, .5, coat=.4); pbr('cere', (.82, .80, .78), .5); pbr('foot', (.78, .16, .13), .5); emit('beye', (1., .28, .02), 1.3); pbr('blk', (.004, .004, .005), .1, 0, .8, coat=1.)
cloth('suit', (.052, .030, .085), weave=60, sheen=.2); cloth('shirt', (.86, .80, .74), weave=80); cloth('tie', (.80, .28, .05), weave=80); metal('gold', (.95, .62, .20), scale=3, r=.20); pbr('shoe', (.90, .88, .84), .35, 0, .5, coat=.3); pbr('sole', (.95, .46, .10), .5); skinmat('handm', (.62, .17, .14)); facemats((1., .30, .02), 1.1); pbr('lidm', (.13, .15, .21), .5)
k = pbr('bread', (.70, .36, .10), .6, 0, .3); n = k.noise(4, 7, rough=.7); c = k.mix(k.ramp(n, .32, .7), (.78, .44, .15), (.42, .16, .035)); k.l(c, k.b.inputs['Base Color']); k.l(k.bump(n, .5, .02), k.b.inputs['Normal']); k = pbr('crumb', (.95, .80, .54), .85); k.l(k.bump(k.noise(22, 5), .6, .02), k.b.inputs['Normal'])
stone('roof', (.17, .13, .14), (.30, .23, .22), 1.6, bump=.6); k = cloth('brick', (.38, .13, .085), (.24, .075, .055), weave=5, r=.85, dirt=.6, sheen=0); grime('acm', (.55, .55, .56), .45, .4, streak=.7); grime('dish', (.74, .72, .74), .32, .2, coat=.3, streak=.5); grime('tankw', (.30, .17, .10), .7, streak=.7); metal('pipe', (.45, .42, .42), scale=2, r=.4)
cu_ = ([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
def bx(m, L, par=None): L and stamp('Bx', npa(cu_[0]), npa(cu_[1]), npa([[[a, 0, 0, x], [0, b, 0, y], [0, 0, c, z]] for x, y, z, a, b, c in L]), m, par, False)
# ---- pigeons: one good bird, three poses, shared meshes. Beak to -Y, about 1.3 long
def pg(neck, headp, beakd):
    def f(p):
        d = ell(p, (0, .18, .30), (.27, .46, .27), rot('X', 12)); d = su(d, path(p, [((0, -.12, .42), .20), (neck, .145), (headp, .128)], .05), .10); d = su(d, box(p, (0, .82, .20), (.12, .34, .028), .03, rot('X', 10)), .10)
        for s in (-1, 1): d = su(d, ell(p, (s*.225, .28, .33), (.085, .44, .20), rot('X', 10)), .025)
        return d+fnoise(p, 9, 3, 2)*.006
    return f
BIRDS = []
for nk, hp, bd in (((0, -.30, .66), (0, -.36, .84), (0, -1, -.12)), ((0, -.45, .50), (0, -.66, .36), (0, -.75, -.7)), ((.03, -.26, .68), (.10, -.28, .88), (.8, -.65, -.05))):
    P0 = []; o = sculpt('Bird', pg(nk, hp, bd), (-.42, -.95, -.12), (.42, 1.25, 1.10), .020, 'bird'); P0.append(o); h = npa(hp); d = npa(bd)/np.linalg.norm(bd); sdv = np.cross(d, [0, 0, 1.]); sdv /= np.linalg.norm(sdv); up = np.cross(sdv, d)
    P0.append(tubes('Beak', [([h+d*.10, h+d*.17, h+d*.24-up*.02, h+d*.27-up*.05], np.array([.046, .038, .022, .006]))], 'beak', None, 12)); P0.append(tubes('Cere', [([h+d*.115+up*.035, h+d*.165+up*.030], np.array([.032, .020]))], 'cere', None, 10)); P0 += [tubes('Eye', [([h+sdv*s*.095+d*.045+up*.025, h+sdv*s*.128+d*.050+up*.027], .032)], 'beye', None, 14) for s in (-1, 1)]+[tubes('Pup', [([h+sdv*s*.120+d*.050+up*.026, h+sdv*s*.133+d*.052+up*.027], .016)], 'blk', None, 10) for s in (-1, 1)]
    P0.append(tubes('Legs', [([(s*.10, .16, .10), (s*.10, .12, -.14)], .022) for s in (-1, 1)]+[([(s*.10, .12, -.14), (s*.10+dx, .12+dy, -.165)], np.array([.018, .008])) for s in (-1, 1) for dx, dy in ((-.07, -.13), (0, -.16), (.07, -.13), (0, .10))], 'foot', None, 7)); BIRDS.append([(x.data, ) for x in P0]); [bpy.data.objects.remove(x) for x in P0]
def bird(kind, loc, rz, s=1., crown=False):
    e = empty('B', loc, (0, 0, rz)); e.scale = (s,)*3
    for (d,) in BIRDS[kind]: link('b', d, None, e)
    e.location.z += .165*s
    if crown: tubes('Cr', [([(.09*cos(a), -.36+.09*sin(a), .975+.045*abs(((a*5/pi) % 2)-1)) for a in np.linspace(0, 2*pi, 61)], .014)], 'gold', e, 6)
    return e
def flyer(loc, rz, tilt, s, flap):
    """flying bird: body plus two wings of real feathers"""
    e = empty('F', loc, (tilt, 0, rz)); e.scale = (s,)*3; [link('b', d, None, e) for (d,) in BIRDS[0][:-1]]; it, it2, it3 = [], [], []
    for sg in (-1, 1):
        up = npa([0, 0, 1.]); W = lambda u: npa([sg*(.20+1.15*u), .02-.22*sin(u*pi)+.10*u, .46+flap*(u-.25*u*u)*.9])
        for i in range(19): u = i/18; a = D(82-88*u**1.4); d = npa([sg*cos(a), sin(a), flap*.35*cos(a)]); L = .56+.30*sin(u*2.2); p = W(u); it.append(([p, p+d*L*.5+up*.03, p+d*L], .072, npa([sin(a), -sg*cos(a), 0]))) 
        for i in range(17): u = i/18; a = D(84-70*u**1.5); d = npa([sg*cos(a), sin(a), flap*.35*cos(a)]); p = W(u)+up*.022; it2.append(([p, p+d*.18+up*.02, p+d*.36], .062, npa([sin(a), -sg*cos(a), 0])))
        for i in range(16): u = i/17; a = D(86-60*u**1.5); d = npa([sg*cos(a), sin(a), flap*.35*cos(a)]); p = W(u)+up*.040-d*.05; it3.append(([p, p+d*.10+up*.02, p+d*.22], .055, npa([sin(a), -sg*cos(a), 0])))
        tubes('Arm', [([W(u)+up*.01 for u in np.linspace(0, .97, 12)], np.linspace(.065, .022, 12))], 'bird', e, 10)
    tl = [([npa([0, .72, .26]), npa([.30*x, 1.05, .24]), npa([.55*x, 1.40, .22])], .075, npa([1., -.3*x, 0])) for x in np.linspace(-.8, .8, 9)]; feathers(it, 'fgrey', e, 30); feathers(it2, 'fdark', e, 20); feathers(it3, 'fwhite' if q.random() < .4 else 'fgrey', e, 16); feathers(tl, 'fdark', e, 24)
# ---- throne: AC unit, crates, dish as a halo
TH = empty('Throne', (0, .55, 0)); 
def ac(x, y, z, hx, hy, hz, par, rz=0):
    e = empty('AC', (x, y, z), (0, 0, rz), par); rbox('Box', (hx, hy, hz), 'acm', e, (0, 0, 0), .05); R1 = min(hx, hz)*.80; cx = -hx+R1*1.15; cyl_ = lathe([(-.02, 0), (-.02, R1), (.06, R1), (.06, 0)], 60); o = mesh('Hole', *cyl_, 'matt', e); o.location = (cx, -hy-.0, 0); o.rotation_euler = (pi/2, 0, 0); tubes('Grill', [([(cx+r1*cos(a), -hy-.075, r1*sin(a)) for a in np.linspace(0, 2*pi, 70)], .013) for r1 in np.linspace(.12, R1, 9)]+[([(cx, -hy-.075, 0), (cx+R1*cos(a), -hy-.075, R1*sin(a))], .013) for a in np.linspace(0, 2*pi, 8, endpoint=False)], 'pipe', e, 6)
    for i in range(5): a = i*2*pi/5; tubes('Blade', [([(cx+.1*cos(a), -hy-.065, .1*sin(a)), (cx+R1*.85*cos(a+.35), -hy-.065, R1*.85*sin(a+.35))], .05)], 'steel_', e, 6)
    x0 = cx+R1*1.2; bx('blackm', [((x0+hx*.94)/2, -hy-.005, -hz*.78+i*hz*.135, (hx*.94-x0)/2, .015, hz*.035) for i in range(12)], e) if hx*.94 > x0+.1 else None; rivets([(sx*hx*.93, -hy-.0, sz*hz*.90) for sx in (-1, 1) for sz in (-1, 1)], [(0, -1, 0)]*4, .035, 'pipe', e); return e
ac(0, 0, .95, 1.75, .95, .85, TH); [rbox('Foot', (.12, .8, .08), 'pipe', TH, (s*1.4, 0, .06), .02) for s in (-1, 1)]; rbox('SeatC', (1.35, .85, .16), 'tie', TH, (0, -.05, 1.93), .12); rbox('BackC', (1.35, .16, 1.15), 'tie', TH, (0, .82, 3.1), .14); [rbox('Btn', (.06, .05, .06), 'gold', TH, (x, .64, z), .03) for x in (-.8, 0, .8) for z in (2.6, 3.2, 3.8)]; [ac(s*2.25, .1, .62, .55, .55, .55, TH, -s*12) for s in (-1, 1)]; [rbox('Arm', (.26, .85, .12), 'gold', TH, (s*1.62, -.05, 2.75), .06) for s in (-1, 1)]; [tubes('ArmP', [([(s*1.62, y_, 1.8), (s*1.62, y_, 2.7)], .07)], 'gold', TH, 12) for s in (-1, 1) for y_ in (-.7, .6)]
DC = empty('Dish', (0, 2.0, 5.35), (6, 0, 0)); DR = 2.75; v, f = [], []; nr_, na_ = 26, 120
for i in range(nr_):
    r1 = DR*i/(nr_-1)
    for j in range(na_): a = 2*pi*j/na_; v.append((r1*cos(a), .55-.55*(r1/DR)**2-.55, r1*sin(a)))
f = [(i*na_+j, i*na_+(j+1) % na_, (i+1)*na_+(j+1) % na_, (i+1)*na_+j) for i in range(nr_-1) for j in range(na_)]; mesh('DishM', v, f, 'dish', DC).modifiers.new('s', 'SOLIDIFY').thickness = .05
tubes('DishR', [([(DR*cos(a), -.55, DR*sin(a)) for a in np.linspace(0, 2*pi, 160)], .06)], 'gold', DC, 12); tubes('DishL', [([(r1*cos(a), .0-.55*(r1/DR)**2-.02, r1*sin(a)) for r1 in np.linspace(.3, DR, 16)], .016) for a in np.linspace(0, 2*pi, 24, endpoint=False)]+[([(r1*cos(a), -.55*(r1/DR)**2-.02, r1*sin(a)) for a in np.linspace(0, 2*pi, 120)], .014) for r1 in (.9, 1.5, 2.1)], 'pipe', DC, 6)
for i in range(24): a = 2*pi*(i+.5)/24; L = .95 if i % 2 == 0 else .55; tubes('Ray', [([(DR*1.02*cos(a), -.5, DR*1.02*sin(a)), ((DR+L)*cos(a), -.5, (DR+L)*sin(a))], np.array([.05, .02]))], 'gold', DC, 10); sculpt('RayT', lambda p: ell(p, (0, 0, 0), (.07,)*3), (-.09,)*3, (.09,)*3, .014, 'led' if i % 2 == 0 else 'gold', DC).location = ((DR+L)*cos(a), -.5, (DR+L)*sin(a))
tubes('Mast', [([(0, 2.35, 0), (0, 2.35, 5.3)], .12)], 'pipe', None, 14)
# ---- the king
G = empty('King', (0, .35, .06)); P = Person(G, dict(top='suit', sleeve='suit', fore='suit', pants='suit', hand='handm', skin='fgrey2' if 0 else 'lidm', boot='shoe', sole='sole'), hip=(0, 0, 2.28), chest=(-6, 0, 3), hands=((-1.75, -1.02, 2.92), (1.95, -1.15, 3.35)), poles=((-1, .6, -.2), (1, .5, -.6)), feet=((-.95, -1.65, .5), (.85, -1.30, .5)), knees=((-.5, -1, 1), (.35, -1, 1)), head=(10, 0, -7), hand=('fist', 'fist'), step=FS*.7, toes=((-.3, -1, 0), (.25, -1, 0))); C, HB, T = P.C, P.HB, P.T; HB.scale = (1.16,)*3; HB.location = (0, -.02, .74)
for f in P.ft:
    for s in (-1, 1): [tubes('Stripe', [([(s*.485, -.15-.16*i, -.30), (s*.485, .02-.16*i, .02)], .032)], 'tie', f, 8) for i in range(3)]
    rim(.475, .48, .40, .07, 'tie', f); rbox('Toe', (.40, .10, .10), 'sole', f, (0, -.86, -.30), .06); rbox('Tng', (.17, .05, .22), 'shoe', f, (0, -.46, .42), .05); text('R', .22, 'tie', (0, -.515, .36), font='ariblk.ttf', depth=.01, parent=f)
BHD = sculpt('BHead', lambda p: su(box(p, (0, 0, .04), (.64, .62, .62), .26), ell(p, (0, -.50, -.12), (.34, .28, .26)), .16)+fnoise(p, 8, 2, 3)*.012, (-.85, -1., -.8), (.85, .8, .85), FS*.6, 'lidm', HB)
def bk(p): t = np.clip((-p[..., 1]-.62)/.98, 0, 1); w = .285*(1-t)**.62+.03; cz = -.15-.26*t**2.0; d = np.maximum(np.hypot(p[..., 0]/1.0, (p[..., 2]-cz)*1.15)-w, np.maximum(-p[..., 1]-1.62, p[..., 1]+.45)); return np.maximum(d, -(np.hypot((p[..., 2]-cz+.075-.03*t)*1., 0*t)-.010-.006*(1-t)))
sculpt('Beak', bk, (-.4, -1.75, -.8), (.4, -.4, .3), .011, 'beak', HB); sculpt('Cere', lambda p: su(ell(p, (-.115, -.80, .085), (.13, .19, .095)), ell(p, (.115, -.80, .085), (.13, .19, .095)), .03)+fnoise(p, 14, 3, 2)*.010, (-.32, -1.1, -.1), (.32, -.5, .28), .010, 'cere', HB); tubes('Nos', [([(s*.10, -.93, .05), (s*.17, -.86, .035)], .014) for s in (-1, 1)], 'blk', HB, 6)
for s in (-1, 1):
    e = empty('Eye', (s*.575, -.50, .16), (0, 0, s*52), HB); [tubes(nm, [([(r1*cos(a), y_, r1*sin(a)) for a in np.linspace(0, 2*pi, 60)], w_)], m_, e, 10) for nm, r1, y_, w_, m_ in (('Ring', .235, -.03, .042, 'cere'), ('Ring2', .275, .0, .035, 'cere'))]; sculpt('Ball', lambda p: ell(p, (0, 0, 0), (.21, .11, .21)), (-.25, -.15, -.25), (.25, .15, .25), .012, 'irisk' if 'irisk' in M else 'beye', e); sculpt('Pup', lambda p: ell(p, (-s*.03, -.075, -.03), (.092, .048, .092)), (-.2, -.2, -.2), (.2, .1, .2), .008, 'blk', e); sculpt('Lid', lambda p: np.maximum(np.maximum(ell(p, (0, 0, 0), (.245, .150, .245)), -ell(p, (0, 0, 0), (.212, .115, .212))), -(p[..., 2]-.045-s*p[..., 0]*.22)), (-.3, -.2, -.2), (.3, .2, .3), .011, 'lidm', e); rbox('Gl', (.030, .006, .030), 'sclera', e, (-.075, -.118, .035), .01)
NF = []                                                                 # iridescent collar, feathers combed down in rings
for row in range(9):
    z = 1.50-.105*row; rx = .66+.055*row; n_ = 34+2*row
    for i in range(n_): a = 2*pi*(i+.5*(row % 2))/n_+q.uniform(-.04, .04); x, y = rrect(a/(2*pi), rx, rx*.88, 3.); d = npa([cos(a)*.45, sin(a)*.45, -1.]); p = npa([float(x), float(y)-.02, z]); L = q.uniform(.26, .36); NF.append(([p, p+d*L*.5+npa([cos(a), sin(a), 0])*.05, p+d*L], .085, npa([-sin(a), cos(a), 0.])))
feathers(NF, 'neck', C, 16, 'Collar')
SC = []                                                                 # small feathers over the head, back and sides
for i in range(520):
    th = q.uniform(0, 2*pi); ph = q.uniform(-.2, 1.5); n = npa([cos(th)*cos(ph), sin(th)*cos(ph), sin(ph)]); p = npa([np.clip(n[0]*1.0, -.63, .63), np.clip(n[1]*1.0, -.60, .61), np.clip(n[2]*.95+.04, -.5, .65)])
    if p[1] < -.35 and p[2] < .47: continue
    d = npa([n[0]*.3, .75, -.35-.2*n[2]]); d -= n*(d@n)*.8; d /= np.linalg.norm(d); L = q.uniform(.12, .20); SC.append(([p, p+d*L*.5+n*.025, p+d*L+n*.012], .050, np.cross(n, d)))
FF = []; bv = BVHTree_.FromPolygons([v.co[:] for v in BHD.data.vertices], [p_.vertices[:] for p_ in BHD.data.polygons])
for row in range(17):
    z = .56-.066*row
    for i in range(27):
        th = (i+.5*(row % 2))/26*pi*1.24-pi*.12; o_ = V((-1.6*cos(th), -1.6*sin(th), z)); h_ = bv.ray_cast(o_, V((cos(th), sin(th), 0)))
        if h_[0] is None: continue
        p = npa(h_[0]); n = npa(h_[1])
        if (abs(p[0])-.56)**2+(p[1]+.50)**2+(p[2]-.12)**2 < .105 or (abs(p[0]) < .31 and p[1] < -.6 and -.55 < p[2] < .17): continue
        d = npa([p[0]*.5, 0, -1.])+npa([q.gauss(0, .10), 0, 0]); d -= n*(d@n); d /= np.linalg.norm(d); L = q.uniform(.105, .14); FF.append(([p-d*.02, p+d*L*.5+n*.020, p+d*L+n*.008], .046, np.cross(n, d)))
fmat('fface', (.17, .195, .27), (.30, .33, .41)); feathers(FF, 'fface', HB, 9, 'FaceF'); feathers(SC, 'fgrey', HB, 10, 'HeadF')
# crown: bent tv antennas and bottle caps, gilded
v = []; na_ = 60; tubes('CrB', [([(.56*cos(a), .05+.54*sin(a), z_) for a in np.linspace(0, 2*pi, 90)], w_) for z_, w_ in ((.62, .055), (.80, .035))], 'gold', HB, 12); drape('CrW', lambda u, v_: (.55*cos(u*2*pi), .05+.53*sin(u*2*pi), .62+.18*v_), 90, 3, 'gold', HB, .03)
for i in range(9): a = 2*pi*i/9-pi/2; H_ = .62 if i % 2 == 0 else .42; b0 = npa([.55*cos(a), .05+.53*sin(a), .80]); t_ = b0+npa([cos(a)*.16, sin(a)*.16, H_]); tubes('CrP', [([b0+npa([-sin(a), cos(a), 0])*s*.15, b0*.5+t_*.5+npa([-sin(a), cos(a), 0])*s*.05, t_], np.array([.030, .026, .022])) for s in (-1, 1)], 'gold', HB, 8); sculpt('CrG', lambda p: ell(p, (0, 0, 0), (.075,)*3), (-.1,)*3, (.1,)*3, .012, ('redm', 'neck')[i % 2], HB).location = t_
rivets([(.59*cos(a), .05+.57*sin(a), .71) for a in np.linspace(0, 2*pi, 18, endpoint=False)], [(cos(a), sin(a), 0) for a in np.linspace(0, 2*pi, 18, endpoint=False)], .045, 'redm', HB)
# suit: shirt, tie, lapels, pinstripes, buttons, chains
mesh('Shirt', [(-.34, -.535, 1.0), (.34, -.535, 1.0), (0, -.560, -.12)], [(0, 2, 1)], 'shirt', C, False); mesh('Tie', [(-.09, -.60, .62), (.09, -.60, .62), (.15, -.61, .05), (0, -.61, -.12), (-.15, -.61, .05)], [(0, 1, 2, 3, 4)], 'tie', C, False).modifiers.new('s', 'SOLIDIFY').thickness = .03
for s in (-1, 1): slab('Lapel', [(s*.30, 1.0), (s*.66, .86), (s*.74, .52), (s*.60, .46), (s*.66, .36), (s*.02, -.30), (s*.0, -.10)], .035, 'satin_' if 'satin_' in M else 'suit', C).location = (0, -.575, 0); stitch([(s*.68, -.64, .84), (s*.75, -.64, .52)], 'gold', C, .05, .006)
[tubes('Pin', [([(x, -.548, z) for z in np.linspace(-.95, .9, 14)], .0055)], 'shirt', C, 4) for x in np.linspace(-.92, .92, 15) if abs(x) > .30]; [sculpt('Btn', lambda p: ell(p, (0, 0, 0), (.055, .03, .055)), (-.07,)*3, (.07,)*3, .010, 'gold', C).__setattr__('location', (x, -.60, z)) for x in (-.24, .24) for z in (-.38, -.66)]; belt(T, .06, 1.05, .56, .10, 'strapk' if 'strapk' in M else 'rubber', 0, .16, 0)
for i, dz in enumerate((.32, .04, -.26)): chain([(-.52, -.52, .95), (-.42, -.68, .62+dz*.3), (0, -.72, .42+dz), (.42, -.68, .62+dz*.3), (.52, -.52, .95)], .055+.012*i, 'gold', C)
sculpt('Med', lambda p: np.maximum(np.hypot(p[..., 0], p[..., 2])-.21, np.abs(p[..., 1])-.03)-.02, (-.3, -.1, -.3), (.3, .1, .3), .012, 'gold', C).location = (0, -.76, -.02); text('R', .30, 'suit', (0, -.815, -.125), font='ariblk.ttf', depth=.012, parent=C)
for i in (0, 1): [tubes('Rg', [([(-.285+.19*j+.105*cos(a), -.23+.09*0-.02, .15+.0+.12*sin(a)) for a in np.linspace(0, 2*pi, 26)], .026)], 'gold', P.ha[i], 8) for j in (0, 2, 3)]; [(rbox('RgB', (.105, .10, .040), 'gold', P.ha[i], (x_, -.36, .03), .025), sculpt('RgG', lambda p: ell(p, (0, 0, 0), (.07, .05, .06)), (-.09,)*3, (.09,)*3, .012, g_, P.ha[i]).__setattr__('location', (x_, -.475, .03))) for x_, g_ in ((-.27, 'redm'), (-.08, 'neck'), (.29, 'redm'))]; rbox('Cuff', (.445, .445, .07), 'shirt', P.lo[i], (0, 0, -.80), .05); [sculpt('Link', lambda p: ell(p, (0, 0, 0), (.06,)*3), (-.08,)*3, (.08,)*3, .012, 'gold', P.lo[i]).__setattr__('location', (sx*.50, 0, -.80)) for sx in (-1, 1)]
# feather coat: a cape in overlapping rows from the shoulders over the throne to the roof
bpy.context.view_layer.update(); CF = {0: [], 1: [], 2: []}
for row in range(15):
    f = row/14; n_ = 30+row*2
    for i in range(n_):
        u = (i+.5*(row % 2))/(n_-1)*2-1; u += q.uniform(-.01, .01)
        if abs(u) > 1.02: continue
        a = pi/2-u*D(158-34*f); r1 = 1.12+1.25*f**.9; x = r1*cos(a)*1.18; y = .20+r1*sin(a)*.62*(1+.2*f); z = 4.66-.10*cos(a)**2-4.2*f**1.05; n = npa([cos(a), sin(a)*.8, .1]); n /= np.linalg.norm(n); d = npa([cos(a)*(.35+.25*f), sin(a)*.25, -1.]); d /= np.linalg.norm(d); L = q.uniform(.62, .80)*(1+.35*f); p = npa([x, y, z]); CF[1 if row in (6, 7, 11, 12) else 2 if row == 0 else 0].append(([p, p+d*L*.5+n*.10, p+d*L+n*q.uniform(.0, .06)], .125+.05*f, np.cross(n, d)))
[feathers(CF[i], m_, G, 34, 'Coat') for i, m_ in ((0, 'fgrey'), (1, 'fdark'), (2, 'fwhite'))]; 
# baguette sceptre
hx_ = P.ha[1].matrix_world.translation; bd = V((.24, -.18, 1.)).normalized(); BG = empty('Bag'); BG.matrix_world = Matrix.Translation(hx_)@bd.to_track_quat('Z', 'Y').to_matrix().to_4x4()
def bag(p): z = p[..., 2]; r1 = .27*np.clip(1-np.abs((z-.95)/2.25)**3.2, 0, 1)**.5; d = np.hypot(p[..., 0], p[..., 1])-r1; return np.maximum(d, np.abs(z-.95)-2.24)*.8+fnoise(p, 5, 3, 4)*.022
sculpt('Bread', bag, (-.42, -.42, -1.35), (.42, .42, 3.25), .018, 'bread', BG); 
for i in range(6): z = -.45+.55*i; sculpt('Cut', lambda p: ell(p, (0, -.232, 0), (.085, .055, .30), rot('Y', 32))+fnoise(p, 14, 4, 2)*.012, (-.35, -.35, -.35), (.35, -.1, .35), .012, 'crumb', BG).location = (0, 0, z)
tubes('Rib', [([(.30*cos(a), .30*sin(a), .42+.02*a) for a in np.linspace(0, 2*pi*2, 60)], .035)], 'gold', BG, 8)
# ---- rooftop: brick parapet in front with the words, tar floor, tank, aerials, washing line
BR = {0: [], 1: []}
for j in range(9):
    for i in range(-16, 17): BR[q.random() < .25].append((i*.50+(.25 if j % 2 else 0), -3.35, -.23-.20*j, .238, .16+q.uniform(-.012, .012), .088))
o0 = sculpt('BrS', lambda p: box(p, (0, 0, 0), (.94, .94, .94), .10)+fnoise(p, 2.4, 5, 3)*.05, (-1.1,)*3, (1.1,)*3, .10, 'brick'); vb, fb_ = npa([v.co[:] for v in o0.data.vertices]), npa([p_.vertices[:] for p_ in o0.data.polygons]); bpy.data.objects.remove(o0); cloth('brick2', (.26, .085, .065), (.16, .05, .04), weave=5, r=.85, sheen=0); [stamp('Bricks', vb, fb_, npa([[[a, 0, 0, x], [0, b, 0, y], [0, 0, c, z]] for x, y, z, a, b, c in BR[i]]), m_) for i, m_ in ((0, 'brick'), (1, 'brick2'))]; mesh('Mort', [(-9, -3.42, -3), (9, -3.42, -3), (9, -3.42, -.1), (-9, -3.42, -.1)], [(0, 1, 2, 3)], 'roof'); 
sculpt('Coping', lambda p: box(p, (0, 0, 0), (8, .34, .09), .04)+fnoise(p, 2, 6, 5)*.03, (-8.1, -.42, -.16), (8.1, .42, .16), .035, 'roof').location = (0, -3.32, -.04); mesh('RoofF', [(-14, -3.3, -.02), (14, -3.3, -.02), (14, 9, -.02), (-14, 9, -.02)], [(0, 1, 2, 3)], 'roof')
pbr('paintw', (.93, .88, .80), .7); t = text('RENT IS DUE', float(q_('TS', 1.26)), 'paintw', (0, -3.525, float(q_('TZ', -1.36))), font='impact.ttf', depth=.008, spacing=1.08)
TK = empty('Tank', (-5.6, 7.5, 0)); [rbox('TS', (.31, .05, 1.75), 'tankw', TK, (1.75*cos(a), 1.75*sin(a), 6.2), .02, rot_=(0, 0, np.degrees(a)+90)) for a in np.linspace(0, 2*pi, 18, endpoint=False)]; [tubes('TH', [([(1.82*cos(a), 1.82*sin(a), z) for a in np.linspace(0, 2*pi, 60)], .035)], 'pipe', TK, 6) for z in np.linspace(4.7, 7.7, 7)]; v, f = lathe([(7.9, 2.0), (7.95, 2.0), (9.3, .06), (9.35, 0)], 40); mesh('TR', v, f, 'pipe', TK); tubes('TL', [([(1.5*cos(a), 1.5*sin(a), 0), (1.45*cos(a), 1.45*sin(a), 4.5)], .09) for a in (.8, 2.3, 3.9, 5.5)]+[([(1.5*cos(a), 1.5*sin(a), .2), (1.45*cos(b), 1.45*sin(b), 4.4)], .035) for a, b in ((.8, 2.3), (2.3, 3.9), (3.9, 5.5), (5.5, .8), (2.3, .8), (5.5, 3.9))], 'pipe', TK, 8)
def aerial(x, y, h, n_=6, rz=0): e = empty('Aer', (x, y, 0), (0, 0, rz)); tubes('A', [([(0, 0, 0), (0, 0, h)], .035), ([(-1., 0, h-.15), (1., 0, h-.15)], .022)]+[([(-1+2*i/(n_-1), -.45+.04*i, h-.15), (-1+2*i/(n_-1), .45-.04*i, h-.15)], .013) for i in range(n_)], 'pipe', e, 7); return e
aerial(4.6, 4.5, 6.6, 7, 20); aerial(5.6, 6.5, 8.3, 8, -35); aerial(-3.9, 5.5, 5.2, 6, 60); wl = [(-7, 5, 5.4), (0, 4.6, 5.0-.4), (7, 5, 5.6)]
WLP = spline([(3.2, 3.2, 3.9), (5.2, 2.6, 3.5), (8., 2.2, 4.0)], 60)[:, :3]; tubes('WL', [(WLP, .014)], 'rubber', None, 5); [drape('Sock', lambda u, v_, p=WLP[10+i*9], i=i: (p[0]+.30*(u-.5), p[1]+.05*sin(v_*4+u*3+i), p[2]-.62*v_), 8, 12, ('c_a', 'c_b')[i % 2] if 0 else ('tie', 'shirt', 'pinkm', 'suit', 'yellowm')[i % 5], None, .015) for i in range(5)]
# ---- the city: three hazy layers with lit windows
g = rnd(8); WN = {}
for li, (y0, hz, n_) in enumerate(((40, .16, 15), (66, .42, 20), (100, .70, 26))):
    base = (.085, .050, .115); cc = tuple(b*(1-hz)+h_*hz*.62 for b, h_ in zip(base, HAZ)); k = pbr('bl%d' % li, tuple(x*.45 for x in cc), .9, 0, .2); k.b.inputs['Emission Color'].default_value = (*cc, 1); k.b.inputs['Emission Strength'].default_value = .25+.45*hz; emit('wn%d' % li, (1., .70+.1*li, .36+.12*li), 2.1-.45*li); emit('wd%d' % li, tuple(x*.72 for x in cc), .55+.3*hz); L, W1, W2 = [], [], []
    for i in range(n_):
        w = g.uniform(2.2, 4.2)*(1+li*.5); x = (i/(n_-1)*2-1)*(17+li*13)+g.uniform(-1, 1); h = g.uniform(2, 9.5)*(1+li*.65)*(.55+.55*min(1, abs(x)/(9+li*6))); y = y0+g.uniform(-3, 3); L.append((x, y, h/2-8, w/2, w/2, h/2+8)); 
        if g.random() < .5: L += [(x, y, h+.5, w*.28, w*.28, .7), (x+w*.2, y, h+1.6, .05, .05, 1.6)]
        nx, nz = int(w/.42), int((h+7)/.62)
        for a in range(nx):
            for b in range(nz): (W1 if g.random() < .20 else W2).append((x-w/2+(a+.5)*w/nx, y-w/2-.02, h-.5-b*.62, w/nx*.30, .02, .17))
    bx('bl%d' % li, L); bx('wn%d' % li, W1); bx('wd%d' % li, W2)
# sky: sunrise with real cloud banks and the sun behind the dish
k = pbr('sky', (0, 0, 0), 1.); s_ = k.n('SeparateXYZ'); k.l(k.coord(), s_.inputs[0]); z = s_.outputs[2]; c = k.mix(k.ramp(z, -6, 26), (1.25, .56, .14), (1.0, .27, .27)); c = k.mix(k.ramp(z, 18, 62), c, (.115, .12, .42)); mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (.018, 1, .070); k.l(k.co, mp.inputs[0]); n1 = k.noise(1., 10, mp.outputs[0], .60); mp2 = k.n('Mapping'); mp2.inputs['Scale'].default_value = (.018, 1, .070); mp2.inputs['Location'].default_value = (0, 0, .055); k.l(k.co, mp2.inputs[0]); n2 = k.noise(1., 10, mp2.outputs[0], .60); den = k.ramp(n1, .50, .66); lit = k.ramp(k.math('SUBTRACT', n1, n2), -.05, .07); cl = k.mix(lit, (.42, .20, .40), (1.25, .72, .46)); c = k.mix(k.math('MULTIPLY', den, .88), c, cl); k.l(c, k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value = 1.05; mesh('Sky', [(-160, 130, -40), (160, 130, -40), (160, 130, 120), (-160, 130, 120)], [(0, 1, 2, 3)], 'sky', None, False)
# ---- the court
for kd, x, y, z, rz, s, cr in ((0, -2.6, -3.30, .06, 25, 1.0, 0), (1, -1.35, -3.35, .06, -30, .95, 0), (2, 1.75, -3.30, .06, 12, 1.0, 0), (0, 2.75, -3.35, .06, -38, 1.08, 1), (0, -3.6, -3.3, .06, 60, .95, 0), (1, 3.75, -3.3, .06, 70, .95, 0), (0, -2.25, .55, 1.17, 20, .95, 0), (2, 2.35, .55, 1.17, -20, 1.0, 0), (2, -1.62, .35, 2.87, 35, .82, 0), (0, -2.9, -1.4, 0, 40, .95, 0), (1, 2.9, -1.7, 0, -120, .95, 0), (0, 3.4, -.6, 0, -40, .95, 0), (2, -3.6, -.2, 0, 60, .95, 0), (0, 4.6, 4.5, 6.45, 40, .8, 0), (0, 5.3, 4.65, 6.45, -30, .8, 0), (0, -5.0, 6.5, 9.0, 10, .9, 0), (0, 1.75, 1.7, 7.35, -25, .85, 0), (2, -1.9, 1.7, 7.25, 25, .85, 0)): bird(kd, (x, y, z), rz, s, cr)
for l, rz, tl, s, fl in (((-3.35, -2.6, 5.5), 62, 10, 1.35, .75), ((3.5, -1.6, 6.6), -58, 6, 1.15, 1.0), ((-2.5, 3., 9.0), 40, 0, 1.0, .3), ((3.0, 4., 9.6), -120, 0, .95, .9), ((4.0, -3.6, 2.6), -75, 14, 1.25, -.25), ((-5.2, 6, 7.4), 100, 0, 1., .6)): flyer(l, rz, tl, s, fl)
cr_ = [npa([[ (a_ := q.uniform(.02, .06)), 0, 0, q.uniform(-3.6, 3.6)], [0, a_, 0, q.uniform(-3.55, -3.0)], [0, 0, a_*.7, .075]]) for _ in range(90)]; stamp('Crumbs', vb, fb_, npa(cr_), 'crumb'); LF = []
for _ in range(26): p = npa([q.uniform(-4, 4), q.uniform(-3.5, 1), q.uniform(.8, 9)]); d = npa([q.gauss(0, 1) for _ in range(3)]); d /= np.linalg.norm(d); sd2 = np.cross(d, [.3, .5, .8]); LF.append(([p, p+d*.14+sd2*.03, p+d*.30], .045, sd2))
feathers(LF, 'fwhite', None, 22, 'Loose')
# ---- light
world((.50, .38, .62), .26); studio(.35, scale=1.6); lamp('Sun', (9, 16, 10), (0, 0, 4), 1.6, 9500, (1, .50, .20)); lamp('SunL', (-9, 10, 9), (0, 0, 4), 2., 3600, (1, .38, .34)); lamp('Key', (-5.5, -11, 8.5), (0, 0, 4), 1.5, 900, (1, .84, .70)); lamp('Fill', (6, -9, 2.5), (0, 0, 3.4), 4, 150, (.62, .66, 1)); lamp('Wall', (0, -9, .5), (0, -3.4, -1), 3, 150, (1, .85, .75))
camera((float(q_('CX', -.6)), -17., float(q_('CZ', 2.2))), (0, 0, float(q_('AZ', 3.42))), float(q_('LENS', 47.5)), fstop=7, focus=(0, -1, 4)); shoot(bounces=6)
