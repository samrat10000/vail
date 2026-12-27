# Rough video renderer. blender -b --factory-startup -P rough.py -- OUT [still] SHOT...   (no shots = all)
import sys, os, time, traceback, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
import world, shots; CINE = os.environ.get('CINE')
if CINE: import cine; cine.patch(world)
from world import *
if CINE: import moon; world.Final = moon.Final
A = sys.argv[sys.argv.index('--')+1:]; OUT = os.path.abspath(A[0]); STILL = 'still' in A; WANT = [a for a in A[1:] if a != 'still']; os.makedirs(OUT, exist_ok=True)
import cast5
if CINE: import people; cast5.before(world, people)
T0 = time.time(); CH = build_all(); sc = bpy.context.scene; FPS = 12; FAR = (0, -9999, 0); print('BUILT %.0fs' % (time.time()-T0), flush=True)
sc.render.engine = 'BLENDER_EEVEE_NEXT'; e = sc.eevee; e.taa_render_samples = 8; e.use_shadows = True; e.use_raytracing = False; e.shadow_ray_count = 1; e.shadow_step_count = 3; e.shadow_pool_size = '1024'; e.use_shadow_jitter_viewport = False
sc.render.resolution_x, sc.render.resolution_y = (960, 540) if STILL else (640, 360); sc.render.fps = FPS; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .35
if CINE:   # Windows stays awake only while this process lives
    import ctypes; ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)
if CINE: X = [int(v) for v in CINE.split('x')]; cine.engine(sc, *X); sc.render.use_persistent_data = os.environ.get('CKEEP', '1') == '1'; sc.render.use_motion_blur = os.environ.get('CBLUR', '1') == '1'; sc.render.motion_blur_shutter = float(os.environ.get('CSHUT', .32)); FPS = int(os.environ.get('CFPS', FPS)); sc.render.fps = FPS
wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; BG = wd.node_tree.nodes['Background']; SKY = dict(stadium=(.012, .026, .07, 1), kitchen=(.03, .06, .13, 1), entrance=(.2, .25, .33, 1), van=(.12, .16, .24, 1), lift=(.012, .014, .018, 1), deep=(.03, .035, .043, 1), prison=(.008, .017, .035, 1))
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_width = 36; cam.data.clip_start = .04; cam.data.clip_end = 12000
black = box('blackcard', (4, 4, .01), FAR, mat('void', (0, 0, 0), 1)); title = text('title', 'VEIL', 1.5, FAR, mat('titlem', (1, 1, 1), e=1.4)); one = ball('one', .045, FAR, mat('onedrop', (.7, .88, 1), .05, .1, e=1.2), (.85, .85, 1.2)); 
for o in (black, title, one):
    for c in list(o.users_collection): c.objects.unlink(o)
    sc.collection.objects.link(o)
GOLD = mat('gold', (1, .55, .12), e=5); gold = []; col('C_Veil')
V = CH['Veil']
SQ = lambda x, y, z: [(x*U, -y*U, z*U), (x*U, y*U, z*U), (-x*U, y*U, z*U), (-x*U, -y*U, z*U)]
for k in range(9): gold.append(tube('stitch', SQ(1.015, .5, .15+.21*k), .007, GOLD, V.tor, True)); [gold.append(tube('stitch', SQ(.51, .5, -.75+.13*k), .006, GOLD, V.J['a'+d], True)) for d in 'lr']
if CINE:
    import dress
    for g in gold: bpy.data.objects.remove(g)
    dress.all_(world); import gods; gods.build(world); import set4; set4.build(world, CH, DIST); cast5.build(world, people); __import__('show5').build(world, people, bpy); __import__('deep5').build(world, people, bpy); shots.OPEN and [__import__('faces5').apply(c.P, people, n) for n, c in CH.items() if hasattr(c, 'P')]; moon.build(world, CH, DIST); gold[:] = dress.stitchgold(world, V, GOLD)
def rot(o, r): o.rotation_euler = [radians(a) for a in r]
WH = [o for o, a, *_ in WALL]; HOME = {k: (o.location.copy(), o.rotation_euler.copy()) for k, o in SET.items() if hasattr(o, 'rotation_euler')}
class World:
    def reset(W):
        for p in PROP.values(): p.location = FAR; p.scale = (1, 1, 1)
        for k, (l, r) in HOME.items(): SET[k].location = l; SET[k].rotation_euler = r; SET[k].scale = (1, 1, 1)
        W.shake = 0; W.push = []; W.side = 0; W.quiet = False; W._black = False; W.folded = False; W.dset = False; black.location = title.location = one.location = FAR; W._gold = 0; W._star = 1; SET['south'].__setattr__('location', FAR) if 'south' in SET else None; W.hallway(3)
        for k in ('blobs', 'crack', 'winch0', 'winch1', 'winch2'): SET[k].location = FAR
    def put(W, n, loc, r=(0, 0, 0), s=1): p = PROP[n]; p.location = loc; rot(p, r); p.scale = (s,)*3
    def set(W, n, loc, r=(0, 0, 0)): SET[n].location = loc; rot(SET[n], r)
    def hand(W, c, d): e = CH[c].J['e'+d]; return tuple(e.matrix_world @ Vector((0, 0, -.98*U)))
    def hold(W, n, c, d, r=(0, 0, 0), s=1, off=(0, 0, 0)): W.put(n, Vector(W.hand(c, d))+Vector(off), r, s); W.push = W.push+[n] if CINE and n in ('link', 'phone') else W.push
    def ropeline(W, n, a, b, sag=0., then=None):
        o = next(c for c in PROP[n].children); PROP[n].location = (0, 0, 0); a, b = Vector(a), Vector(b); P = [a.lerp(b, i/11)-Vector((0, 0, sag*4*(i/11)*(1-i/11))) for i in range(12)]; P += [b.lerp(Vector(then), (i+1)/12) if then else b for i in range(12)]
        for p, q in zip(o.data.splines[0].points, P): p.co = (*q, 1)
    def score(W, s):
        if SET['score'].data.body != s: SET['score'].data.body = s
    def fallrain(W, n, t, v, c): W.put(n, (c[0], c[1], c[2]-(t*v) % 14)); W.put(n+'2', (c[0], c[1], c[2]+14-(t*v) % 14))
    def rain(W, t): W.fallrain('rain', t, 11, (0, 0, -1.2))
    def crain(W, t): W.fallrain('rain', t, 9, (1, 17, -6))
    def back(W, c, on=True):
        if on and c == 'Veil': v = CH['Veil']; p = PROP['pack']; m = v.tor.matrix_world; p.location = m @ Vector((0, .68*U, .05)); p.rotation_euler = m.to_euler(); p.rotation_euler.rotate_axis('Z', pi); p.scale = (.92,)*3
    def drops(W, t, fl): PROP['drops'].location = (0, -19, -1+(t*fl) % 10-3); PROP['drops2'].location = (3, -21, 9+(t*fl) % 10-3) if fl else (3, -21, -14)
    def one(W, p): one.location = p
    def nogr(W): SET['grille'].location = FAR
    def nopool(W): SET['pool'].location = FAR
    def anchor(W, on): SET['anchor'].location = HOME['anchor'][0] if on else FAR
    def crack(W, k): SET['crack'].location = (0, 0, 0) if k > .02 else FAR; SET['crack'].location.y += -9*(1-k)*0; SET['crack'].scale = (1, 1, 1)
    def rise(W, z, t): SET['pool'].location = (0, 0, -3.7-ss(z, -1, 12)*8); SET['blobs'].location = (0, 0, min(z, 60)-44) if z < 44 else (0, 0, z-44+18); SET['blobs'].rotation_euler = (0, 0, t*.35)
    def winch(W): [setattr(SET['winch%d' % i], 'location', HOME['winch%d' % i][0]) for i in range(3)]
    def spin(W, t): W.winch(); [setattr(SET['winch%d' % i].children[1], 'rotation_euler', (t*30+i, pi/2, 0)) for i in range(3)]
    def pk(W): PROP['pack'].location = (-3.45, -17.1, 0); rot(PROP['pack'], (0, 14, 90)); W.pack = 1; W.put('link', (-3.95, -17.1, .98)); W.put('box', (-3.95, -17.1, .84), (0, 0, 90), .8)
    @property
    def pack(W): return 0
    @pack.setter
    def pack(W, v):
        if not v: PROP['pack'].location = (-1.9, -21.6, 0); rot(PROP['pack'], (84, 0, 40)); PROP['link'].location = PROP['box'].location = FAR
    def fold(W, p): W.folded = p
    def dist(W, bow, turn, t=0., grav=0., dent=0., reach=0., free=0., gone=False):
        W.dset = True; D = DIST['root']; D.location = (0, 1600, -265) if not gone else FAR; b = ss(min(1, max(0, bow)))
        for i, (o, K, B, rk, rb) in enumerate(DIST['B']):
            p = K.lerp(B, b); r = [x+(y-x)*b for x, y in zip(rk, rb)]
            left = K.x < -300 or (o.name.startswith('sh') and K.x < 0)
            if K.x < -300 and reach: p = p+Vector((170, -640, 360))*reach*(1 if K.z < 150 else .62 if K.z < 250 else .3)
            if K.x > 300 and free: p = p+Vector((60, -40, 1050-K.z*1.35 if K.z < 250 else 330))*ss(free)
            if o is DIST['head']: r = [r[0]-20*free, 0, turn]
            o.location = p; rot(o, r)
        DIST['grav'].location = (1250, 1750, 260-760*(1-ss(grav, 0, .55))) if grav > .001 else FAR
        for j, s in JAW: j.rotation_euler = (radians(-s*(8+58*grav)), 0, 0)
        SET['ocean'].location = (0, 0, 0); SET['oceannoise'].inputs['W'].default_value = t*.09; SET['ocean'].rotation_euler = (radians(2*dent), 0, 0)
    def giant(W, t, a):
        n = 'giantlink' if t < a else 'giantopen'; z = 0 if t < a else -4.9*(t-a)**2; W.put(n, (-52, 92, 14+z), (0, 12, 20), 2.4); W.nochain() if t >= a else None
    def nochain(W): DIST['chain'].location = FAR
    def calm(W, r): W.put('calm', (-4.2, -17, .03), (0, 0, 0), max(.01, r))
    def rocks(W, t): pass
    def debris(W): W.put('column', (-7.4, -12.2, -51), (0, 0, 30), .999); PROP['column'].scale = (.9, .9, 1)
    def gold(W, k): W._gold = k
    def star(W, k): W._star = k
    def black(W, on): W._black = on
    def hallway(W, L): SET['hall'].scale = (L+.05, 1, 1); SET['door'].location = (2.65+L, -1, 0)
    def title(W, s, t): title.location = (0, -60, 1); title.rotation_euler = (pi/2, 0, pi); title.location = title.location if t > 1 else FAR
    def south(W):
        if 'south' in SET: SET['south'].location = (0, -2.12, 0)
    def cutaway(W): SET['near'].location = (.5, 0, -90)
    def jolt(W, t): W.shake = .006
    def jerk(W, t, a): x = t-a; return exp(-x*7)*abs(sin(x*16)) if x > 0 else 0
from math import exp
from shots import ss, lp
if CINE: gods.attach(World, globals()); moon.attach(World, CH); set4.attach(World, globals())
import look5; RB = bool(CINE and look5.ON)
if RB: look5.build(world, bpy, sc); look5.restage(shots, POSE, ps); look5.G['CH'] = CH; look5.steady(World)
W = World(); CURS = [None]
for c in CH.values(): c.on = False
World.at = lambda W, n: tuple(PROP[n].location)
def show(q):
    on = {'S_'+s for s in q['sets']} | {'C_'+n for n in q['cast']}
    for n, c in COLS.items(): c.hide_render = not (n.startswith('P_') or n in on)
    if q['id'] == '10E': COLS['S_kitchen'].hide_render = True
    for o in COLS['S_stadium'].objects:
        if o.name.startswith('crowd'): o.hide_render = q['id'] in ('1H', '1S')
    for o in COLS['S_kitchen'].objects:
        if o.type == 'LIGHT' and o.name.split('.')[0] == 'W': o.data.energy = WLAMP[0]*(.75 if q['id'] == '2D' else .28 if q['id'] == '2E' else 1)
    BG.inputs[0].default_value = SKY[q['sets'][-1]]; BG.inputs[1].default_value = 0 if q['id'] == '10E' else 1
def w0_(P, Q): return P is not Q
def castat(q, t):
    for n, K in q['cast'].items():
        c = CH[n]; i = 0
        while i+1 < len(K) and K[i+1][0] <= t: i += 1
        a = K[i]; b = K[i+1] if i+1 < len(K) else a; g = lambda k: (list(k)+[0])[:6] if len(k) == 5 else k; a, b = g(a), g(b); d = b[0]-a[0]; u = (t-a[0])/d if d > 0 else 0; go = a[4] in ('walk', 'run'); v = u if go else ss(u); x, y, z = [lp(a[k], b[k], v) for k in (1, 2, 5)]
        ds = math.hypot(b[1]-a[1], b[2]-a[2]); yaw = a[3]; face = lambda: math.degrees(math.atan2(b[1]-a[1], -(b[2]-a[2])))
        if go and ds > .1: yaw = face(); yaw = yaw+((b[3]-yaw+180) % 360-180)*ss(u, .82, 1)
        else: yaw = a[3]+((b[3]-a[3]+180) % 360-180)*ss(u)
        c.root.rotation_mode = 'XYZ'; c.root.location = (x, y, z); c.root.rotation_euler = (0, 0, radians(yaw)); P = POSE.get(a[4]) or ps(); Q = POSE.get(b[4]) or ps(); w = 0
        if not go: w = ss((t-(b[0]-.55))/.55) if d > .55 else u
        elif u > .85: w = 0
        def mx(p, r): return p if w == 0 else (tuple(lp(i, j, w) for i, j in zip(p, r)) if isinstance(p, tuple) else lp(p, r, w))
        M = {}; rb = RB and 'Warden' not in q['cast'] and not go and d > .3 and w0_(P, Q)
        for k in P0:
            p, r = P[k], Q[k]
            if rb: w = look5.weight(k, t, b[0], d)
            if k == 'up':
                if w == 0: M[k] = p
                elif p is None and r is None: M[k] = None
                else: M[k] = lp(2*U if p is None else p, 2*U if r is None else r, w)
            else: M[k] = mx(p, r)
        if a[4] == 'run': M['run'] = 1
        talk = 0
        for s0, who, line in q.get('say0', q['say']):
            if who == n and s0 <= t <= s0+.35+len(line)*.062: talk = 1
        if RB and 'Warden' not in q['cast'] and not (go and ds > .1): look5.act(M, n, a[4] if w < .5 else b[4], t, q.get('say0', q['say']))
        c.pose(M, t+q['t0'], talk, (ds*u if go and ds > .1 else None))
def frame(q, t):
    t = t+q.get('in', 0); W.reset(); u = t/q.get('src', q['d']); bpy.context.view_layer.update(); castat(q, t); bpy.context.view_layer.update()
    if RB: look5.G.update(q=q, t=t)
    if q['do']: q['do'](W, t, u)
    if 'deep' in q['sets']:
        f = W.folded; hide = f > .03
        if getattr(W, 'brk', None) is not None: f = W.wall(W.brk); hide = f > .02
        for o, a, lv, l, r in WALL if getattr(W, 'brk', None) is None else ():
            s = sin(a)
            if s > -.02 and f:
                d = ss(f, .06*lv+.12*abs(cos(a)), .06*lv+.12*abs(cos(a))+.6); o.location = l+Vector((cos(a)*d*46, sin(a)*d*70, -d*d*(60+lv*15))); o.rotation_euler = (radians(-100*d), radians(20*d*cos(a)), r.z)
                if f > .99: o.location = FAR
            else: o.location = l; o.rotation_euler = r
        if hide:
            for k in ('lid', 'deckN', 'black', 'inner', 'rings'): SET[k].location = FAR
    if 'prison' in q['sets'] and not W.dset: W.dist(0, 0)
    for i, g in enumerate(gold): g.hide_render = not (W._gold*len(gold) > i+.5)
    if 'Warden' in q['cast']: CH['Warden'].star.scale = (max(.001, W._star),)*3
    K = q['cam']; i = 0
    while i+2 < len(K) and K[i+1][0] <= u: i += 1
    a, b = K[i], K[min(i+1, len(K)-1)]; v = (u-a[0])/max(1e-6, b[0]-a[0]); v = v*.55+ss(v)*.45; r = lambda k: k[4] if len(k) > 4 else 0
    p = Vector(a[1]).lerp(Vector(b[1]), v); g = Vector(a[2]).lerp(Vector(b[2]), v); T = t+q['t0']; D = (g-p).length; h = (.0016*D if D < 60 else .05)*(.4 if RB else 1)
    g = g+Vector((sin(T*.9)+.5*sin(T*2.3), 0, .7*sin(T*1.2+1)+.4*sin(T*2.9)))*min(h, .6)
    if q.get('camf'): cx = q['camf'](t); p, g = Vector(cx[0]), Vector(cx[1]); lens_, roll_ = cx[2], cx[3]; hh = .0012*(g-p).length if (g-p).length < 60 else .05; g = g+Vector((sin(T*.9)+.5*sin(T*2.3), 0, .7*sin(T*1.2+1)))*min(hh, .5)
    alt = next((c for c in q.get('cuts', []) if c[0] <= CLIPT[0] < c[1]), None) if CINE else None
    for l_, e_ in MOONS: l_.energy = e_*(.42 if alt and alt[2] not in ('GIANT', 'BOX') else 1)
    if alt:
        t0_, t1_, who, az, dist, len_ = alt[:6]; low = alt[6] if len(alt) > 6 else 0
    if alt and who == 'GIANT': bpy.context.view_layer.update(); g = DIST['head'].matrix_world @ Vector((0, 0, 20)); lens_, roll_ = len_*(1+.05*(CLIPT[0]-t0_)), .5*sin(T*.6)
    elif alt and who == 'BOX': g = PROP['box'].location+Vector((0, 0, .02)); p = p if not dist else g+(p-g).normalized()*dist; lens_, roll_ = len_, lp(r(a), r(b), ss(v))
    elif alt:
        c = CH[who]; g = c.head.matrix_world @ Vector((0, 0, .52)); d = c.root.matrix_world.to_3x3() @ Vector((0, -1, 0)); d.z = 0; d.normalize(); d.rotate(Matrix.Rotation(radians(az), 3, 'Z')); k_ = (CLIPT[0]-t0_)/(t1_-t0_)
        p = g+d*dist*(1.04-.08*k_)+Vector((.012*sin(T*1.1), .012*sin(T*.8), -.19-low+.012*sin(T*1.7))); g = g+Vector((0, 0, -.27)); lens_, roll_ = len_*(.84 if who == 'Veil' else 1), .4*sin(T*.7)
        if not W.lk and q['sets'][-1] in ('deep', 'prison', 'lift') and not q.get('camf'): W.light(p+Vector((d.y*.7, -d.x*.7, .7)), 14 if q['sets'][-1] == 'prison' else 30)
    if q['id'] == '2K': o_ = PROP['alert']; bpy.context.view_layer.update(); m_ = o_.matrix_world; g = m_.translation+Vector((0, 0, .0)); p = m_ @ Vector((.10-.03*t, -.62+.02*t, .03)); lens_, roll_ = 40, 1.5*sin(t)
    pt = look5.cutcam(q, CLIPT[0]) if RB else None
    if pt: alt = alt or (0, 0, 'PT'); T_ = CLIPT[0]; p, g = Vector(pt[0]), Vector(pt[1])+Vector((.004*sin(T_*1.9), 0, .003*sin(T_*2.7))); lens_, roll_ = pt[2], .3*sin(T_*.7)
    if RB: look5.light(q, W, t, CH, BG)
    if RB and (alt or pt): look5.fill(q, CLIPT[0], p, g, lens_)
    if RB: import place5; place5.turn(q, t, p, g, MOONS)
    if W.shake: p = p+Vector((sin(T*41), sin(T*37), sin(T*53)))*W.shake
    cam.location = p; qn = (g-p).to_track_quat('-Z', 'Y').to_matrix().to_4x4(); cam.matrix_world = Matrix.Translation(p) @ qn @ Matrix.Rotation(radians(lp(r(a), r(b), ss(v))), 4, 'Z'); cam.data.lens = lp(a[3], b[3], v)
    if q.get('camf') or alt: cam.matrix_world = Matrix.Translation(p) @ qn @ Matrix.Rotation(radians(roll_), 4, 'Z'); cam.data.lens = lens_
    if TALL: cam.data.lens *= reels5.TALL.get(q['id'], .86)
    for n in W.push: l = PROP[n].location; l += (p-l).normalized()*.045
    if CINE: focus(q, p, (g-p).normalized(), (g-p).length, (g-p).length if q['id'] == '2K' else (g-p).length-q.get('foc5', .16) if alt else None)
    if CINE and RAW[0]:
        if 'Warden' in q['cast']: p_ = CH['Warden'].star.matrix_world.translation; W.fx.setdefault('aura', .30*W._star); W.fx.setdefault('core', tuple(p_)); W.fx.setdefault('coreP', .30*W._star)
        bpy.context.view_layer.update(); moon.dump(W, cam, sc, '%s/%04d.json' % (RAW[0], round(scene_f[0])), t, tuple(CH['Warden'].no['t'][0].matrix_world.to_3x3() @ Vector((0, -1, 0))) if 'Warden' in q['cast'] else None)
    if RB: look5.near(q, CLIPT[0], cam)
    if RB and os.environ.get('PROBE'): import storm5; storm5.probe(q)
    if W._black: black.matrix_world = cam.matrix_world @ Matrix.Translation((0, 0, -.1))
if CINE and shots.OPEN: cine.ACT.update({k: dict(x.split('=') for x in v.split()) for k, v in shots.O5['ACTS'].items()})
TALL = sc.render.resolution_y > sc.render.resolution_x; import reels5; SEG = reels5.segs(os.environ['SEG']) if os.environ.get('SEG') else {}   # reels: tall picture, only the seconds the reel needs
BLUR = set('1J 1K 1L 1M 1P 1A 1B 1D 1E 2J 3E 4A 5A 5B 5C 5D 5E 5F 6A 6B 6C 6D 6E 6G 7A 7D 8B 8C 8E 8F 8G 8H 8J 9H 9I 9J 9K 9L 11A 11B 11C 11E 11F 11G 11H 11I 11J 11L 11M 11O 11Q 10B 10C 10F 10G 10H 10I'.split())
FOC = {}; CLIPT = [0.]; WLAMP = [next((o.data.energy for o in COLS['S_kitchen'].objects if o.type == 'LIGHT' and o.name.split('.')[0] == 'W'), 32)]; MOONS = [(l, l.energy) for l in bpy.data.lights if l.name.startswith('moon')]
def focus(q, p, ax, D, on=None):
    """the lens is sharp on the person nearest to the middle of the picture, everything else falls off softly"""
    d = cam.data.dof; best = None; far = q.get('foc')
    if D < 40 and not far:
        for n in q['cast']:
            c = CH[n]; h = c.root.matrix_world.translation+Vector((0, 0, 1.25*getattr(c, 'k', 1))); v = h-p; l = v.length
            if l < .5 or l > 30: continue
            a = math.acos(max(-1, min(1, v.normalized().dot(ax))))
            if a < .55 and (best is None or a*3+l*.06 < best[0]): best = (a*3+l*.06, v.dot(ax))
    if on: best = (0, on)
    z = best[1] if best else D; z = max(.35, z); d.use_dof = z < 30; d.focus_distance = z; d.aperture_fstop = 1.1 if z < 3 else 1.1+(z-3)*.12; d.aperture_blades = 7
def comp(out, *a): subprocess.run([os.environ['PY'], os.path.join(os.path.dirname(os.path.abspath(__file__)), 'auracomp.py'), RAW[0], out]+[str(x) for x in a], check=True)
def still(q, nm, k):
    out = os.path.join(OUT, nm+'.jpg'); sc.frame_set(k)
    if not RAW[0]: sc.render.filepath = out; bpy.ops.render.render(write_still=True); return
    sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = '%s/%04d.png' % (RAW[0], k); bpy.ops.render.render(write_still=True); comp(out, '%04d' % k)
EXP0 = sc.view_settings.exposure; CLIPEND = cam.data.clip_end
Q = [None]; RAW = [None]; scene_f = [1]
def hand(scene, dg=None):
    scene_f[0] = round(scene.frame_current_final); CLIPT[0] = (round(scene.frame_current_final)-.5)/FPS
    try: frame(Q[0], (scene.frame_current_final-.5)/FPS)
    except Exception: traceback.print_exc(); os._exit(3)
bpy.app.handlers.frame_change_pre.append(hand)
if os.environ.get('DRY'):   # play every shot without a picture: finds errors, and people off the picture or inside walls
    from bpy_extras.object_utils import world_to_camera_view as w2c
    bpy.app.handlers.frame_change_pre.remove(hand)
    for q in shots.SH:
        if WANT and q['id'] not in WANT: continue
        Q[0] = q; note = []
        try:
            show(q)
            for x in (.05, .3, .55, .8, .97):
                t = x*q['d']; CLIPT[0] = t; scene_f[0] = 1; frame(q, t); bpy.context.view_layer.update(); r = []
                for n in q['cast']:
                    c = CH[n]; v = w2c(sc, cam, c.head.matrix_world @ Vector((0, 0, .5)) if hasattr(c, 'head') else c.star.matrix_world.translation); r.append('%s %.2f %.2f %.1fm%s' % (n, v.x, v.y, v.z, '' if 0 < v.x < 1 and 0 < v.y < 1 and v.z > 0 else ' OUT'))
                note.append(' | '.join(r))
        except Exception as e: print('SHOTFAIL', q['id'], x, traceback.format_exc()[-420:].replace(chr(10), ' / '), flush=True); continue
        if os.environ.get('PICK'):   # PICK=second,x,y  names the thing in that place of the picture (0..1 from the lower left)
            t, px, py = [float(v) for v in os.environ['PICK'].split(',')]; CLIPT[0] = t; frame(q, t); bpy.context.view_layer.update(); fr = [cam.matrix_world @ v for v in cam.data.view_frame(scene=sc)]; tr, br, bl, tl = fr; o_ = cam.matrix_world.translation; d_ = (bl.lerp(br, px).lerp(tl.lerp(tr, px), py)-o_).normalized(); p_ = o_+d_*.05; dg_ = bpy.context.evaluated_depsgraph_get()
            for _ in range(60):
                ok, loc, nr, ix, ob, mx_ = sc.ray_cast(dg_, p_, d_)
                if not ok or not (ob.hide_render or all(c.hide_render for c in ob.users_collection)): break
                p_ = loc+d_*.01
            print('SHOT PICK', ok and (ob.name, [c.name for c in ob.users_collection], ob.parent and ob.parent.name), tuple(round(v, 2) for v in loc))
        print('SHOT', q['id'], ' ## '.join(note) if os.environ['DRY'] == '2' else '', flush=True)
    print('ALLDONE', flush=True); os._exit(0)
BGC = []
def finish():
    """wait for the effects of the shot before, then give the film its real name and remove its raw frames"""
    while BGC:
        p, f, raw = BGC.pop()
        if p.wait() != 0: print('COMPFAIL Error', f, flush=True); continue   # raw frames stay, so the next run can do it again
        os.replace(f+'.part.mp4', f)
        if not os.environ.get('CRAW'): import shutil; shutil.rmtree(raw)
for q in shots.SH:
    if WANT and q['id'] not in WANT: continue
    n = min(int(q['d']*FPS), int(os.environ.get('CLIM', 99999))); f = os.path.join(OUT, q['id']+('.jpg' if STILL else '.mp4'))
    if not STILL and os.path.exists(f): continue
    if RB: import storm5; storm5.air(q)
    if CINE: cine.SHOT[:] = [q['id'], q['t0']]; cine.haze(sc, q['sets'], q['id'] == '10E'); cam.data.clip_end = CLIPEND if q['id'] != '10E' else 60
    if CINE: sc.view_settings.look = 'AgX - High Contrast'; sc.view_settings.exposure = EXP0+{'deep': -.35, 'lift': -.3, 'entrance': -.2, 'van': .15, 'kitchen': .3}.get(q['sets'][-1], 0)
    if CINE: sc.render.use_motion_blur = os.environ.get('CBLUR', '1') == '1' and q['id'] in BLUR; sc.render.motion_blur_shutter = float(os.environ.get('CSHUT', .12 if q['id'] in ('11H', '11I') else .32))
    fxs = bool(CINE and (q.get('aura') or 'Warden' in q['cast'])); RAW[0] = None
    if fxs:
        RAW[0] = os.path.join(OUT, 'raw_'+q['id']); os.makedirs(RAW[0], exist_ok=True); vl = bpy.context.view_layer; vl.use_pass_z = vl.use_pass_object_index = True; nt = sc.node_tree; fo = nt.nodes.new('CompositorNodeOutputFile'); fo.base_path = RAW[0]; fo.format.file_format = 'OPEN_EXR_MULTILAYER'; fo.format.color_depth = '32'; fo.format.exr_codec = 'ZIP'; fo.file_slots.clear() if hasattr(fo.file_slots, 'clear') else None; rl = next(n for n in nt.nodes if n.type == 'R_LAYERS')
        while len(fo.layer_slots): fo.layer_slots.remove(fo.inputs[0])
        fo.layer_slots.new('depth'); fo.layer_slots.new('index'); nt.links.new(rl.outputs['Depth'], fo.inputs['depth']); nt.links.new(rl.outputs['IndexOB'], fo.inputs['index']); fo.base_path = RAW[0]+'/x####.exr'
    Q[0] = q; show(q); t1 = time.time(); r = sc.render; sc.frame_start, sc.frame_end = 1, n
    if STILL:
        r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 88
        for nm, k in [('%s_%d' % (q['id'], j), (c[0]+c[1])/2/q['d']) for j, c in enumerate(q['cuts'])] if os.environ.get('CUTSTILL') else [(q['id']+'_%03d' % int(100*float(x)), float(x)) for x in os.environ['CAT'].split(',')] if os.environ.get('CAT') else ((q['id'], .55),) if len(WANT) == 0 or len(WANT) > 6 else ((q['id']+'_a', .08), (q['id']+'_b', .5), (q['id']+'_c', .92)): still(q, nm, max(1, int(n*k)))
    elif fxs:
        r.image_settings.file_format = 'PNG'; r.image_settings.compression = 15; step = int(os.environ.get('CSTEP', 1))
        for k in range(1, n+1, step):
            if SEG and not any(a*FPS < k <= b*FPS for a, b in SEG.get(q['id'], ())): continue
            if os.path.exists('%s/%04d.png' % (RAW[0], k)): continue
            sc.frame_set(k); r.filepath = '%s/%04d.tmp.png' % (RAW[0], k); bpy.ops.render.render(write_still=True); os.replace(r.filepath, '%s/%04d.png' % (RAW[0], k))
        finish(); BGC.append((subprocess.Popen([os.environ['PY'], os.path.join(os.path.dirname(os.path.abspath(__file__)), 'auracomp.py'), RAW[0], f+'.part.mp4', str(FPS//step)]), f, RAW[0]))   # the effects run on the processor while the card starts the next shot
        if os.environ.get('BGCOMP') != '1': finish()
    else:
        r.image_settings.file_format = 'FFMPEG'; r.ffmpeg.format = 'MPEG4'; r.ffmpeg.codec = 'H264'; r.ffmpeg.constant_rate_factor = 'HIGH'; r.ffmpeg.gopsize = 12; r.filepath = f+'.part.mp4'; r.use_file_extension = False; bpy.ops.render.render(animation=True); os.replace(f+'.part.mp4', f)
    print('SHOT %s %.1fs %d' % (q['id'], time.time()-t1, n), flush=True)
finish(); print('ALLDONE', flush=True); os._exit(0)
