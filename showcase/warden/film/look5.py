"""look5.py: the rule book (tasks/warden/RULEBOOK.md) as code. Switched on with RB=1, so version 4 stays available for comparison.
snap(): wind-up, fast move, overshoot, settle (R2-R5). act(): one gesture for each spoken phrase (R8). near: something dark close to the lens (R22).
light(): one main lamp, weak fill, a moving light (R37-R40). RE: shots staged again."""
import os, zlib
from math import sin, cos, pi, exp, radians
ON = os.environ.get('RB') == '1'
def ss(x, a=0., b=1.): x = min(1., max(0., (x-a)/(b-a))); return x*x*(3-2*x)
def snap(x, over=.09, back=.13):
    """0..1 in, 0..1 out: goes back a little, moves fast, passes the pose and settles"""
    if x <= 0: return 0.
    if x >= 1: return 1.
    if x < .32: return -back*sin(pi*.5*ss(x/.32))
    if x < .62: u = (x-.32)/.30; e = 1-(1-u)**3; return -back+(1+over+back)*e
    return 1+over*(1-ss((x-.62)/.38))
DUR = .66
LEAD = dict(h=.09, t=.05, ll=.05, lr=.03, al=.02, ar=0., up=.04, pitch=.04, roll=.04, gr=.04, fd=.02)   # the head looks first, the hands arrive last
def weight(k, t, end, d):
    T = min(DUR, d); w = snap((t-(end-T-LEAD.get(k, 0)))/(T)) if d > .3 else ss((t-(end-d))/max(1e-6, d))
    return min(1., max(0., w)) if k in ('up', 'gr', 'fd') else w
BUSY = {'hook', 'pull', 'pullhard', 'hang', 'brace', 'tapdown', 'phone', 'sitphone', 'armsup', 'strain', 'press', 'crawl', 'dive', 'fall', 'slide', 'mop', 'reach', 'radio', 'cross', 'rail', 'phonelean', 'show', 'open', 'walk', 'run', 'up'}
def act(M, name, pose, t, lines):
    """the strong word gets a hand, a lean and a head turn. Then the body is still"""
    for s0, who, line in lines:
        if who != name: continue
        L = .35+len(line)*.062; e = t-s0
        if not -.25 < e < L+.35: continue
        parts = max(1, line.count('.')+line.count('?')+line.count('!')+line.count(',')); step = L/parts; i = min(parts-1, max(0, int(e/step))); f = e-i*step; r = zlib.crc32((line+str(i)).encode()); sgn = 1 if r & 1 else -1
        g = snap((f+.2)/.6)*(1-ss(f, max(.55, step-.35), step+.05)); add = lambda k, v: M.__setitem__(k, tuple(a+b*g for a, b in zip(M[k], v)))
        add('h', (-5+(r >> 2) % 9, 9*sgn, 4*sgn)); add('t', (6, 5*sgn, 0))
        if pose in ('sit', 'kneel'): add('ar' if (r >> 1) & 1 else 'al', (9, 6, 6))   # seated hands stay low, or the block hand hides the face
        elif pose not in BUSY: add('ar' if (r >> 1) & 1 else 'al', (34+(r >> 3) % 16, 8, 34))
        return
# ------------------------------------------------------------ lamps and the dark shape near the lens
G = {}
def build(w, bpy, sc):
    G['bpy'] = bpy; G['w'] = w; c = bpy.data.collections.new('LOOK5'); sc.collection.children.link(c); m = w.mat('nearm', (.012, .013, .016), .95)
    def link(o):
        for k in list(o.users_collection): k.objects.unlink(o)
        c.objects.link(o); return o
    for n in ('nearA', 'nearB'):
        o = link(w.box(n, (1, 1, 1), (0, -9999, 0), m, .30)); o.visible_shadow = o.visible_glossy = o.visible_diffuse = False; G[n] = o
    for n, k, size, col in (('key', 'AREA', .8, (1, .68, .38)), ('rim', 'AREA', 1.4, (.55, .75, 1)), ('pass', 'AREA', .7, (1, .62, .30)), ('torch1', 'SPOT', .05, (.86, .93, 1)), ('torch2', 'SPOT', .05, (1, .88, .70)), ('back', 'AREA', 2.2, (.30, .80, 1))):
        l = bpy.data.lights.new('l5'+n, k); l.energy = 0; l.color = col
        if k == 'AREA': l.size = size
        else: l.shadow_soft_size = size; l.spot_size = radians(26); l.spot_blend = .45
        o = link(bpy.data.objects.new('l5'+n, l)); o.visible_camera = False; G[n] = o
    v = w.COLS['S_van']; wm = w.MATS.get('vanin') or m
    for nm, sz, lc in (('vfront', (4.6, .06, 2.4), (0, -1.16, 1.1)), ('vdoor', (.9, .03, 1.7), (-.9, -1.115, .95)), ('vrail', (3.8, .04, .05), (0, -1.09, 1.25))):
        o = w.box(nm, sz, lc, wm if nm != 'vrail' else w.MATS['dark'], .01); o.visible_shadow = False
        for k in list(o.users_collection): k.objects.unlink(o)
        v.objects.link(o)
    G['base'] = [(o, o.data.energy) for k in ('S_van', 'S_deep', 'S_lift') for o in w.COLS[k].objects if o.type == 'LIGHT']
    s = w.MATS['coolstrip']; e = [n for n in s.node_tree.nodes if 'Emission Strength' in n.inputs]; G['strip'] = e[0].inputs['Emission Strength'] if e else None; G['strip0'] = G['strip'].default_value if e else 0
    import storm5; storm5.build(w, bpy, sc); import place5; place5.build(w, bpy)
def lamp(n, p, q, e, col=None):
    from mathutils import Vector
    o = G[n]; o.location = p; o.rotation_euler = (Vector(q)-Vector(p)).to_track_quat('-Z', 'Y').to_euler(); o.data.energy = e
    if col: o.data.color = col
def light(q, W, t, CH, BG):
    S = q['sets'][-1]
    for n in ('key', 'rim', 'pass', 'torch1', 'torch2', 'back'): G[n].data.energy = 0
    k = dict(van=.20, deep=.16, lift=.5).get(S, 1)
    for o, e in G['base']: o.data.energy = e*k
    if G['strip']: G['strip'].default_value = G['strip0']*dict(van=.45, deep=.22, lift=.6).get(S, 1)
    import storm5; storm5.light(q, W, t, CH, BG)
    if S == 'van':
        BG.inputs[1].default_value = .55; lamp('key', (-1.95, -1.5, 1.75), (.1, .4, .9), 46, (1, .72, .42)); lamp('rim', (1.4, 1.0, 2.05), (0, .5, 1.2), 30, (.50, .70, 1))
        u = (t % 2.3)/2.3; x = 4.2-8.4*u; lamp('pass', (x, -2.6, 2.3), (x*.5, .7, .9), 95*sin(pi*u)**3)   # a street lamp goes by
    if S == 'deep' and 'prison' not in q['sets']:
        BG.inputs[1].default_value = .5; lamp('key', (-9.5, -24, 4.2), (0, -16.5, .8), 2700, (1, .74, .46)); lamp('rim', (6, -10.5, 5.5), (0, -17, 1), 1300, (.50, .74, 1))
        if q['id'] == '5A': lamp('back', (.9, -11.9, 2.3), (0, -13.9, .6), 210)
        for n, who, a in (('torch1', 'Tess', 0), ('torch2', 'Bram', 2)):
            if who in q['cast']:
                h = CH[who].head.matrix_world; p = h.translation; d = h.to_3x3() @ G['w'].Vector((.10*sin(t*1.3+a), -1, -.10+.05*sin(t*1.9+a))); d.normalize(); p = p+d*.42+G['w'].Vector((0, 0, .34)); lamp(n, p, p+d*5, 260)
    import place5; place5.light(q, W, t, CH, BG)
def fill(q, t, p, g, lens):
    """a close picture gets its own soft lamp beside the lens, from the side of the key"""
    from mathutils import Vector
    import place5; place5.fill(q, t, p, g, lens); D = (g-p).length
    if q['sets'][-1] != 'van' or D > 2.2: return
    f = (g-p).normalized(); r = f.cross(Vector((0, 0, 1))).normalized(); a = p+f*D*.25-r*.75+Vector((0, 0, .45)); lamp('key', a, g, 7.5*D*D/1.7, (1, .76, .50))
def near(q, t, cam):
    from mathutils import Vector, Matrix
    a = q.get('near5', []); m = cam.matrix_world
    for n, i in (('nearA', 0), ('nearB', 1)):
        o = G[n]; k = [x for x in a if x[0] <= t < x[1]]
        if i >= len(k): o.location = (0, -9999, 0); continue
        _, _, side, cover, z, h = k[i][:6]; tan = 18/cam.data.lens*(1 if side else 9/16); half = .30*z; asp = 9/16
        x = side*(tan*z*(1-2*cover)+half); y = -(18/cam.data.lens*asp*z)*(1-h)+.02*sin(t*1.2); o.matrix_world = m @ Matrix.Translation((x, y, -z)) @ Matrix.Rotation(.20*side, 4, 'Z') @ Matrix.Diagonal((2*half, .3*z, 2*18/cam.data.lens*asp*z*1.0, 1)) @ Matrix.Rotation(pi/2, 4, 'X')
def cutcam(q, t):
    for c in q.get('pts', []):
        if c[0] <= t < c[1]:
            u = (t-c[0])/(c[1]-c[0]); v = u*.6+ss(u)*.4; f = lambda a, b: tuple(x+(y-x)*v for x, y in zip(a, b)); return f(c[2], c[3]), f(c[4], c[5]), c[6]+(c[7]-c[6])*v, c[8] if len(c) > 8 else None
# ------------------------------------------------------------ shots staged again
def restage(shots, POSE, ps):
    Q = {q['id']: q for q in shots.SH}; Q['6G']['cast']['Kit'] = [(k[0]-.45 if k[4] == 'crawl' else k[0],)+tuple(k[1:]) for k in Q['6G']['cast']['Kit']]
    POSE['lean'] = ps(ll=(88, 9, 88), lr=(88, 9, 88), up=.47, al=(46, -6, 44), ar=(46, -6, 44), t=(26, 0, 0), h=(-12, 0, 0)); POSE['doze'] = ps(ll=(80, 6, 74), lr=(92, 3, 94), up=.47, al=(24, -6, 40), ar=(20, 4, 24), t=(-6, 0, 5), h=(20, 8, 16))
    POSE['rail'] = ps(al=(8, 6, 16), ar=(158, 8, 14), lr=(8, 5, 8), t=(4, 0, 4), h=(6, 0, 0)); POSE['shut'] = ps(ll=(88, 2, 88), lr=(84, 2, 84), up=.47, al=(40, -14, 44), ar=(40, -14, 44), t=(12, 0, 0), h=(20, 0, 0))
    q = Q['3A']; q['cast'] = {'Tess': [(0, -1.22, -.55, 62, 'rail'), (9.6, -1.22, -.55, 62, 'rail'), (10.3, -1.22, -.55, 48, 'hips')], 'Bram': [(0, -1.12, .70, 14, 'lean')], 'Ines': [(0, -.40, .74, 26, 'sitphone')], 'Yuna': [(0, .32, .72, -30, 'sit'), (4.4, .32, .72, -30, 'sit'), (5., .32, .72, 30, 'lean')], 'Kit': [(0, 1.02, .70, 38, 'lean'), (6.6, 1.02, .70, 38, 'lean'), (7.2, 1.02, .70, 66, 'sit')], 'Veil': [(0, 1.76, .74, -20, 'shut')]}
    q['cuts'] = []; q['pts'] = [(0, 1.7, (2.02, -1.02, .60), (1.90, -.98, .64), (-.75, .22, 1.02), (-.75, .22, 1.04), 19, 20), (1.7, 2.8, (-.02, -.98, 1.02), (-.08, -.94, 1.04), (-1.22, -.55, 1.44), (-1.22, -.55, 1.44), 38, 40), (2.8, 3.6, (-.08, -.42, 1.36), (-.14, -.36, 1.34), (-1.08, .46, 1.14), (-1.08, .46, 1.14), 36, 39), (3.6, 4.5, (.12, -.80, 1.34), (.06, -.72, 1.32), (-.38, .52, 1.04), (-.38, .52, 1.06), 40, 43), (4.5, 5.8, (.98, -.86, 1.12), (.92, -.80, 1.12), (.36, .60, 1.20), (.36, .60, 1.20), 50, 54), (5.8, 7.3, (1.80, -.90, 1.0), (1.74, -.84, 1.02), (1.03, .50, 1.18), (1.03, .50, 1.20), 38, 41), (7.3, 10., (1.02, -1.10, 1.22), (1.14, -.74, 1.20), (1.72, .60, 1.12), (1.72, .60, 1.14), 40, 46), (10., 11.7, (.42, -.95, .78), (.32, -.92, .80), (-1.22, -.52, 1.36), (-1.22, -.52, 1.36), 40, 43), (11.7, 13.4, (2.08, -.98, 1.42), (2.02, -.94, 1.40), (-.70, .22, 1.10), (-.70, .22, 1.10), 20, 21)]
    q['near5'] = [(0, 1.7, 1, .10, .5, .72), (1.7, 2.8, 1, .13, .5, .55), (4.5, 5.8, -1, .14, .5, .5), (7.3, 10., -1, .16, .5, .62), (10., 11.7, 1, .12, .5, .5)]
    q = Q['5A']; d = q['d']; old = q['do']
    def do(W, t, u, old=old):
        old(W, t, u); k = ss(t, 1.0, 1.4); th = max(0, sin(t*5.1))**6; W.put('beast0', (.10*sin(t*9)*th, -13.75, lpz(-.9, .16, k)+.10*th), (-18+10*th, 6*sin(t*7), 8*sin(t*3)), 1.25); W.set('grille', (.03*sin(t*31)*th, -14.4, .4+.05*th), (3*th, 0, 1.5*sin(t*23)*th))
    q['do'] = do; q['cast'] = {'Bram': [(0, 2.3, -15.6, 205, 'relaxed'), (2.6, 1.7, -15.4, 200, 'crouch'), (4.9, 1.7, -15.4, 200, 'crouch'), (5.6, 1.9, -15.7, 185, 'brace')], 'Ines': [(0, -2.9, -16.4, 150, 'relaxed'), (1.7, -2.9, -16.4, 150, 'crouch')], 'Tess': [(0, 3.6, -18.6, 160, 'hips'), (2.3, 3.6, -18.6, 160, 'point')], 'Veil': [(0, -.35, -18.5, 176, 'relaxed'), (3.2, -.35, -18.5, 176, 'relaxed'), (3.8, -.45, -18.6, 160, 'relaxed')], 'Kit': [(0, .7, -20.6, 180, 'relaxed'), (2.1, .7, -20.6, 190, 'reach')], 'Yuna': [(0, 5.6, -20.2, 150, 'relaxed')]}
    q['cuts'] = []; q['pts'] = [(0, 1.5, (-1.5, -17.2, .42), (-1.2, -16.9, .42), (.15, -14.2, .62), (.15, -14.2, .66), 30, 32), (1.5, 2.9, (.95, -17.6, .95), (.80, -17.1, .95), (.02, -13.9, .85), (.02, -13.9, .85), 40, 46), (2.9, 5.0, (.50, -14.85, 1.02), (.62, -14.90, 1.06), (1.85, -15.65, 1.26), (1.88, -15.68, 1.28), 29, 32), (5.0, d+1, (-3.4, -21.0, .85), (-2.9, -20.3, .82), (.15, -14.6, 1.0), (.15, -14.6, 1.0), 28, 31)]   # Bram's face while he speaks, then the wide
    q['near5'] = [(0, 1.5, -1, .16, .55, .6), (5.0, d+1, -1, .09, .5, .72)]
    q = Q['6G']; q['cuts'] = []; D = q['d']+1; q['near5'] = [(0, 2.6, 1, .08, .5, .5)]
    q['pts'] = [(0, 2.6, (3.9, -19.4, .62), (3.4, -19.5, .66), (.1, -16.5, .98), (.1, -16.9, .98), 27, 28), (2.6, 4.0, (-1.55, -14.7, 1.0), (-1.4, -14.9, 1.0), (.05, -16.7, 1.25), (.05, -16.9, 1.25), 34, 38), (4.0, D, (3.6, -20.0, .8), (3.0, -19.4, .7), (.05, -16.6, .9), (.05, -16.3, .75), 26, 30)]
    fly(shots, POSE, ps, Q)
    import storm5; storm5.restage(shots, POSE, ps, Q)
    import place5; place5.restage(Q)
def fly(shots, POSE, ps, Q):
    """Veil flies with a clear shape: one fist first, the other arm back, one knee bent. The camera flies beside him, not behind his feet"""
    k = dict(gr=0, fd=0) if 'gr' in POSE['fly'] else {}
    POSE['fly'] = ps(al=(150, 16, 4), ar=(-14, 42, 8), ll=(-8, 5, 4), lr=(14, 6, 22), t=(-4, 0, 0), h=(-16, 0, 0), **k); POSE['fly2'] = ps(al=(-20, 48, 6), ar=(-20, 48, 6), ll=(-10, 6, 4), lr=(4, 6, 14), t=(-6, 0, 0), h=(-16, 0, 0), **k); POSE['flypunch'] = ps(al=(98, 6, 2), ar=(-46, 40, 60), ll=(-14, 9, 16), lr=(40, 9, 60), t=(6, -18, 0), h=(-10, 0, 0), **k)
    off, keys, PB, PC, PD = [getattr(shots, n) for n in ('off', 'keys', 'PB', 'PC', 'PD')]
    def cam(P, K, G, L, roll): return lambda t: (off(P, t, *keys(*K)(t)), off(P, t, *keys(*G)(t)), keys(*L)(t), roll(t))
    aim = lambda a, b: ((0, (a, 0, b)), (9, (a, 0, b)))
    Q['11G']['camf'] = cam(PB, ((0, (3.6, 2.2, .9)), (1.6, (4.2, -1.5, 1.3)), (3.0, (3.5, -2.6, .7)), (4.9, (4.4, 1.6, 1.5))), aim(-.3, .1), ((0, 24.), (4.9, 25.)), lambda t: 5*sin(t*1.9))
    Q['11H']['camf'] = cam(PC, ((0, (4.0, 1.4, 1.5)), (1.4, (4.4, -1.2, 1.2)), (2.7, (1.6, -3.9, .3)), (3.7, (-4.0, -1.7, -.9)), (5.6, (-4.4, 1.3, -.7))), aim(-.3, .1), ((0, 24.), (5.6, 25.)), lambda t: 9*sin(t*1.25))
    Q['11I']['camf'] = cam(PD, ((0, (-4.0, 1.6, -.8)), (1.7, (-3.6, 2.4, -.4)), (3.4, (-6.4, 2.2, -.6))), aim(-.2, .1), ((0, 25.), (1.7, 27.), (3.4, 24.)), lambda t: 5*sin(t*2))
    Q['11H']['cast']['Warden'] = [(0, 0, 0, 0, 'fly'), (1.9, 0, 0, 0, 'fly'), (2.4, 0, 0, 0, 'fly2'), (4.0, 0, 0, 0, 'fly2'), (4.5, 0, 0, 0, 'fly')]; Q['11I']['cast']['Warden'] = [(0, 0, 0, 0, 'fly2'), (1.2, 0, 0, 0, 'fly2'), (1.7, 0, 0, 0, 'flypunch'), (2.5, 0, 0, 0, 'flypunch'), (3.0, 0, 0, 0, 'fly')]
def steady(World):
    """he leans into a turn, he does not spin like a log. The body tilts up a little so that hood, chest and fist read"""
    import bpy; from mathutils import Matrix
    old = World.flyv
    def flyv(W, n, p, f, bank=0.):
        old(W, n, p, f, 24*sin(radians(bank))); r = G['CH'][n].root; bpy.context.view_layer.update(); M = r.matrix_world.copy(); c = M @ G['w'].Vector((0, 0, 1.15)); T = Matrix.Translation(c) @ Matrix.Rotation(radians(-50), 4, M.to_3x3() @ G['w'].Vector((1, 0, 0))) @ Matrix.Translation(-c); N = T @ M; r.rotation_mode = 'XYZ'; r.rotation_euler = N.to_euler(); r.location = N.translation; bpy.context.view_layer.update()
    import storm5; storm5.cloth(World)
    World.flyv = flyv; rock = World.boulder
    def boulder(W, i, c, s, *a, **k):
        """broken pieces leave the lens and the body free"""
        q = G.get('q')
        if q and q['id'] in ('11C', '11G', '11H', '11I') and q.get('camf'):
            V = G['w'].Vector; c = V(c); p, g = [V(x) for x in q['camf'](G['t'])[:2]]; v = (g-p).normalized(); far = (g-p).length+1.2; z = max(-s, min(far, (c-p).dot(v))); o = c-(p+v*z); need = s*1.35+.9; d = o.length
            if d < need and (c-p).dot(v) < far+s*.55: o = o.normalized() if d > .05 else v.cross(V((0, 0, 1))).normalized(); c = c+o*(need-d)
            c = tuple(c)
        return rock(W, i, c, s, *a, **k)
    World.boulder = boulder
def lpz(a, b, x): return a+(b-a)*x
